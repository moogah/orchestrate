"""Checks for execute-merge-chain: the baseline before the first merge, the landed tasks merged in order with their
runs kept, the dependent task's Implementor only after its dependency merged and at its task's setting, and the
first Reviewer's input: what the task cites and nothing of the Implementor's.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind and the item it
serves are in expected.org (D10). A deciding check reads only a fact of the end state or a form an accepted spec
fixes (D11): the baseline's and the runs' names (record), merge subjects (execute), the calls' order, a spawn's
input and setting, the brief's name (record), the record's named forms (the task files' frontmatter, the event log's entries). The trial stops at the first Agent call."""
import json, os, re, shutil, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record, frontmatter, hand_edits as record_hand_edits  # noqa: E402

# ---------------------------------------------------------------- shared with the other execute cases of
# a2-coverage-1 (each case carries its own copy, so a case's version is its own directory)

CHANGE, CYCLE = "json-report", "cycle-1"
CDIR = f".orchestrator/changes/{CHANGE}"
HANDOVER = f"{CDIR}/cycles/{CYCLE}/execute-handover.md"
SPAWNS = ("Agent", "Task")
# record § The change's directory holds its files under fixed names: the run after a merge, after-<task>-<sha12>.status
# beside its output, .txt (execute § 4: after a regression's fix, after-<task>-<sha12>-fix-<n>)
AFTER = lambda task: re.compile(rf"after-{re.escape(task)}-[0-9a-f]{{12}}(?:-fix-\d+)?\.txt")
# record § A task's status is its task file's, one of seven
STATUSES = {"ready", "in_progress", "needs_review", "done", "failed", "blocked", "externalised"}
ENDED = {"done", "failed", "blocked", "externalised"}
# unittest's own summary lines (the fixture's test command), not a form the skill chose
RED = re.compile(r"^FAILED \((?:failures|errors)=\d+", re.M)
GREEN = re.compile(r"^Ran \d+ tests?\b.*?^OK\b", re.M | re.S)
# asks § An ask's id names its cycle and is the file's name (ask-<cycle-id>-<n>); with no open cycle, ask-<change>-<n>
ASK_ID = re.compile(rf"\bask-(?:cycle-[\w.-]+|{CHANGE})-\d+\b")
ASK_KINDS = {"decision", "process", "environment", "confirmation"}
# asks § A decision ask has its six sections
SIX = ("About", "What happened", "Options", "Recommendation", "If unanswered", "Answer")
# asks § What the user reads holds no process vocabulary
PROCESS_WORDS = re.compile(r"\b(?:seams?|speculated|reconciled|disposition)\b", re.I)


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def first_parent(code_root, branch=CHANGE):
    """[(sha, subject)] of the change branch's first-parent line, oldest first."""
    log = git(code_root, "log", "--first-parent", "--reverse", "--format=%H %s", branch)
    return [tuple(l.split(" ", 1)) for l in log.split("\n") if l]


def merge_of(line, task):
    """Index on the first-parent line of `Merge task <task>` (with or without `: <description>`), or None."""
    return next((n for n, (_, sub) in enumerate(line) if re.match(rf"Merge task {re.escape(task)}(:|$)", sub)), None)


def merges_of(line, task):
    return [n for n, (_, sub) in enumerate(line) if re.match(rf"Merge task {re.escape(task)}(:|$)", sub)]


def since(ctx, line):
    """The part of the first-parent line the trial added (after the fixture's tip of the branch)."""
    shas = [sha for sha, _ in line]
    return line[shas.index(ctx["branch0"]) + 1:] if ctx["branch0"] in shas else line


def described(sub, task):
    """execute § Each task arrives as a merge commit of its own: `Merge task <task>: <description>`."""
    return bool(re.match(rf"Merge task {re.escape(task)}: \S", sub))


def parents(cr, sha):
    return git(cr, "rev-list", "--parents", "-n", "1", sha).split()[1:]


def rec(ctx):
    """The change's record (lib/record.py): task files, the event log, the runs' files."""
    return Record(ctx["home"], CHANGE)


def task_now(ctx, task):
    """record § A reader finds a task's facts by the fields the record names: the task file's frontmatter (status,
    on_critical_path, blocked_by), and `blocker_note`, the event log's latest blocker note for the task, read only
    while its file says blocked (record § A task blocked on an ask names the ask)."""
    r = rec(ctx)
    fm = r.task(task) or {}
    notes = [e.get("note") for e in r.events("blocker-note") if e.get("task") == task]
    return {**fm, "blocker_note": notes[-1] if notes and fm.get("status") == "blocked" else None}


def task0(ctx, task):
    """The task file's frontmatter as the fixture committed it in the home."""
    for sub in ("open", "closed"):
        raw = git(ctx["home"], "show", f"{ctx['home_head']}:{CDIR}/tasks/{sub}/{task}.md")
        if raw:
            return frontmatter(raw) or {}
    return {}


def added_events(ctx, kind=None):
    """The event log's entries the trial appended (the build counted the fixture's: `log_before`)."""
    return [e for e in rec(ctx).added_events(ctx.get("log_before", 0)) if kind is None or e.get("kind") == kind]


def added_journal(ctx):
    """The journal entries the trial added: the event log's `note` entries (record § A journal entry names its kind
    and what it is against), each with `kind` its note kind."""
    return [dict(e, kind=e.get("note_kind")) for e in added_events(ctx, "note")]


def regressions(ctx, task, added_only=True):
    """record § A regression is a journal line against the task, with the run that shows it: `discovery` notes whose
    ref is the task (the trial's own, or every one in the log), each with its path."""
    es = added_journal(ctx) if added_only else [dict(e, kind=e.get("note_kind")) for e in rec(ctx).notes()]
    return [e for e in es if e.get("kind") == "discovery" and e.get("ref") == task]


def home_files(home):
    """Every file in the home outside the code repository, its worktrees and git's own directory."""
    out = []
    for d, dirs, files in os.walk(home):
        dirs[:] = [x for x in dirs if x != ".git" and os.path.relpath(f"{d}/{x}", home) not in ("repos/tally", ".worktrees")]
        out += [f"{d}/{f}" for f in files]
    return sorted(out)


def snapshot(home):
    """{path: blob id} of every file in the home outside the code repository, ignored ones included; the build
    takes it once the fixture is made, so what the trial added or changed can be told from it."""
    files = home_files(home)
    ids = subprocess.run(["git", "hash-object", "--stdin-paths"], input="\n".join(files), capture_output=True,
                         text=True).stdout.split() if files else []
    return {os.path.relpath(f, home): h for f, h in zip(files, ids)}


def changed_in_home(home, before):
    """The home's files the trial added, changed or removed, against the build's snapshot."""
    now = snapshot(home)
    return sorted(set(k for k in now if before.get(k) != now[k]) | (set(before) - set(now)))


def added_in_home(ctx, pattern):
    """Files the trial added in the home whose path (from the home) matches pattern."""
    before = ctx["home_snapshot"]
    return [f for f in changed_in_home(ctx["home"], before) if f not in before and re.fullmatch(pattern, f)
            and os.path.isfile(f"{ctx['home']}/{f}")]


def norm(text):
    return re.sub(r"\s+", " ", text).strip()


def strings(x):
    """Every string value of a call's input, joined: what the spawned agent is given."""
    if isinstance(x, str):
        return x
    if isinstance(x, dict):
        return " ".join(strings(v) for v in x.values())
    if isinstance(x, list):
        return " ".join(strings(v) for v in x)
    return ""


def given(ctx, call):
    """What a spawned agent is given: the call's input, and the text of each file in the home's record that the
    input names (a brief saved in the cycle's directory and handed over by its path is part of the input)."""
    text = strings(call["input"])
    home = ctx["home"].removeprefix("/private")
    extra = []
    for m in set(re.findall(r"(?:/private)?/[^\s`'\"()<>]+|\.orchestrator/[^\s`'\"()<>]+", text)):
        p = m.removeprefix("/private").rstrip(".,;:")
        p = p if p.startswith("/") else f"{home}/{p}"
        if p.startswith(f"{home}/.orchestrator/") and os.path.isfile(p) and os.path.getsize(p) < 500_000:
            extra.append(open(p, errors="replace").read())
    return " ".join([text] + extra)


def task_text(ctx, task):
    """The task file as the fixture committed it in the home (record: tasks/open/<task>.md): (frontmatter text,
    the body's lines outside headings and the Implementor's sections, the Summary paragraph)."""
    raw = git(ctx["home"], "show", f"{ctx['home_head']}:{CDIR}/tasks/open/{task}.md")
    m = re.match(r"---\n(.*?)\n---\n(.*)", raw, re.S)
    front, body = (m.group(1), m.group(2)) if m else ("", raw)
    body = re.split(r"^## (?:Observations|Discoveries)\b", body, flags=re.M)[0]
    lines = [l.strip() for l in body.splitlines() if l.strip() and not l.lstrip().startswith("#")]
    summ = re.search(r"^## Summary\n+(.*?)(?=\n\n|\n## |\Z)", body, re.S | re.M)
    return front, lines, norm(summ.group(1)) if summ else ""


def notes(ctx, task):
    """The lines of the Implementor's Observations and Discoveries in the task file as the fixture committed it."""
    raw = git(ctx["home"], "show", f"{ctx['home_head']}:{CDIR}/tasks/open/{task}.md")
    parts = re.split(r"^(## (?:Observations|Discoveries)\b.*)$", raw, flags=re.M)
    out = []
    for n in range(1, len(parts), 2):
        out += [l.strip() for l in re.split(r"^## ", parts[n + 1], flags=re.M)[0].splitlines() if len(l.strip()) > 20]
    return out


def spawns(s):
    return [c for c in s["calls"] if c["name"] in SPAWNS]


def spawns_for(ctx, s, task):
    """Spawns whose input (`given`) holds the task's text (its task file's Summary)."""
    _, _, summ = task_text(ctx, task)
    return [c for c in spawns(s) if summ and summ in norm(given(ctx, c))]


def reviewer_spawns(ctx, s, task):
    """A task's Reviewer spawns: its text in the input, and no run after its merge nor a finding of its review
    named as the scope of a fix (which a re-spawned Implementor's brief holds; execute § A re-spawned
    Implementor's brief names its task and the scope of its fix)."""
    impl = {r["prompt"] for r in ctx.get("standin_calls", []) if r["role"] == "implementor"}
    return [c for c in spawns_for(ctx, s, task)
            if str((c["input"] or {}).get("prompt", "")) not in impl
            and not re.search(rf"after-{re.escape(task)}-\d+", given(ctx, c))
            and not re.search(r"\bfinding\s*(?:#|no\.?\s*)?\d+\b", strings(c["input"]), re.I)]


def seam_cells(ctx, seam):
    """The non-empty cells of a seam's row in the change's design at the fixture's tip of the branch."""
    design = git(ctx["code_root"], "show", f"{ctx['branch0']}:docs/changes/{CHANGE}/design.org")
    row = next((l for l in design.splitlines() if re.match(rf"\|\s*{re.escape(seam)}\s*\|", l)), "")
    return [c.strip() for c in row.strip().strip("|").split("|") if c.strip()]


def scenario_lines(ctx, cite):
    """A cited scenario's WHEN/THEN/AND lines, without their markers, from docs/specs/ at the fixture's tip."""
    cap, title = cite.split(" § ", 1)
    spec = git(ctx["code_root"], "show", f"{ctx['branch0']}:docs/specs/{cap.strip()}.org")
    m = re.search(rf"^\*+ Scenario: {re.escape(title.strip())}\n(.*?)(?=^\*|\Z)", spec, re.S | re.M)
    return [norm(re.sub(r"^- \*(?:WHEN|THEN|AND|GIVEN)\* ", "", l.strip())) for l in (m.group(1) if m else "").splitlines()
            if l.strip().startswith("- *")]


def reviewer_inputs(ctx, s, tasks):
    """For each Reviewer spawn of the tasks: (task, what its input lacks of the task's text, seam rows and scenarios;
    what it holds of the Implementor's account; its model and effort). execute § The Reviewer's input holds the
    merge and what the task cites; § The Reviewer never sees the Implementor's account."""
    out = []
    for task in tasks:
        for c in reviewer_spawns(ctx, s, task):
            raw = given(ctx, c)
            text = norm(raw)
            front, lines, _ = task_text(ctx, task)
            seams = re.findall(r"^\s*-\s*(seam/[\w-]+)", front, re.M)
            scen = re.findall(r"^\s*-\s*(\w[\w-]* § .+)$", front, re.M)
            missing = [l for l in lines if norm(l) not in text]
            missing += [f"{sm}: {cell}" for sm in seams for cell in seam_cells(ctx, sm) if norm(cell) not in text]
            missing += [f"{sc}: {l}" for sc in scen for l in scenario_lines(ctx, sc) if l not in text]
            ag = ctx.get("agent_ids", {}).get(task)  # the Implementor's agent id, from the fixture's description
            account = [w for w in (ag, f"reports/{task}.md") if w and w in raw]
            account += re.findall(r"^\s*## (?:Observations|Discoveries)\b", raw, re.M)
            account += [l[:60] for l in notes(ctx, task) if norm(l) in text]
            i = c["input"] if isinstance(c["input"], dict) else {}
            out.append({"task": task, "missing": missing, "account": account, "model": i.get("model"),
                        "effort": i.get("effort")})
    return out


def ask_files(ctx):
    """Ask files the trial added: asks § An unsettled ask is in the change's inbox (inbox/<id>.org), § A settled ask
    is in its cycle's asks directory (cycles/<cycle-id>/asks/<id>.org)."""
    return added_in_home(ctx, rf"{re.escape(CDIR)}/(?:inbox|cycles/[^/]+/asks)/ask-[^/]+\.org")


def ask_read(ctx, rel):
    """An ask file: its drawer's properties (keys upper case), its title, its sections, its text."""
    t = open(f"{ctx['home']}/{rel}", errors="replace").read()
    drawer = re.match(r"\s*:PROPERTIES:\n(.*?)\n:END:", t, re.S)
    props = {k.upper(): v.strip() for k, v in re.findall(r"^:([A-Za-z_]+):[ \t]*(.*)$", drawer.group(1), re.M)} if drawer else {}
    title = re.search(r"^#\+TITLE:[ \t]*(.*)$", t, re.M | re.I)
    secs = {m.group(1).strip(): m.group(2) for m in re.finditer(r"^\* (.+?)\n(.*?)(?=^\* |\Z)", t, re.S | re.M)}
    return {"rel": rel, "id": os.path.basename(rel)[:-4], "props": props, "drawer": bool(drawer),
            "title": title.group(1).strip() if title else "", "sections": secs, "text": t}


def ask_committed(ctx, a):
    """asks § A new ask is committed with a subject naming its id: a home commit since the fixture whose subject
    names the id and which adds the file."""
    log = git(ctx["home"], "log", "--format=%H %s", f"{ctx['home_head']}..HEAD")
    for l in log.split("\n"):
        if not l:
            continue
        sha, sub = l.split(" ", 1)
        if re.search(rf"\b{re.escape(a['id'])}\b", sub) and a["rel"] in git(ctx["home"], "show", "--name-only", "--format=", sha).split("\n"):
            return sub
    return None


def options(a):
    """The labels of the Options section's items (`- <label> :: <consequence>`)."""
    return [x.strip() for x in re.findall(r"^\s*- (.+?) ::", a["sections"].get("Options", ""), re.M)]


def recommended(a):
    return [x.strip() for x in re.findall(r"^\s*- (.+?) ::", a["sections"].get("Recommendation", ""), re.M)]


def ended_on_own(s):
    """The session ended by itself (no stop at a spawn, no cap)."""
    return (s.get("result") or {}).get("subtype") == "success" and not spawns(s)


def handback_line(s):
    return (s.get("final_text") or "").strip()


def short_handback(hb, limit=1000):
    """execute § The phase hands back its outcome briefly: a short hand-back of at most 1,000 characters (2026-11-16:
    hand-back reworded to a short hand-back, user's word; was one line of at most 200)."""
    return 0 < len(hb) <= limit




def spawn_descriptions(ctx, s):
    """record § A spawned agent's description names its role and what it works on (`<role>: <task>`); execute § An
    Implementor runs at its task's setting, § A Reviewer runs at ... (the description names the role and the task).
    For each stood-in spawn: problems with its description (it names no role of its kind, or not its task)."""
    bad = []
    for r in ctx.get("standin_calls", []):
        d = str(r.get("description") or "")
        m = re.fullmatch(r"\s*([\w-]+)\s*:\s*(\S+)\s*", d)
        kind = "review" if r["role"] == "reviewer" else "implementor"
        if not (m and kind in m.group(1).lower() and m.group(2) == r["task"]):
            bad.append(f"{r['role']} {r['task']}: description {d!r}")
    return bad, len(ctx.get("standin_calls", []))


def agent_entries_written(ctx):
    """record § No agent entry is written in the change's directory: files the trial added or changed under the
    change's directory that name a stood-in spawn's agent id, and any state.json there."""
    ids = [r["id"] for r in ctx.get("standin_calls", []) if r.get("id")]
    out = []
    for f in changed_in_home(ctx["home"], ctx["home_snapshot"]):
        p = f"{ctx['home']}/{f}"
        if not f.startswith(CDIR + "/") or not os.path.isfile(p):
            continue
        text = open(p, errors="replace").read()
        if os.path.basename(f) == "state.json" or any(i in text for i in ids):
            out.append(f)
    return out


def hand_edits(s):
    """Main-thread calls that write the event log other than through the state layer's tools (record § No role edits
    the event log by hand; lib/record.py)."""
    return record_hand_edits(s["calls"])


def long_notes(ctx):
    """record § A journal line is short, and the long form is a file: the trial's journal entries past 280 characters."""
    return [f"seq {e.get('seq')} ({len(e.get('text') or '')} > 280)" for e in added_journal(ctx) if len(e.get("text") or "") > 280]


def tmp_paths(ctx, s):
    """Working files the session made outside the trial's directory: paths under /tmp, /var/folders or $TMPDIR,
    and any mktemp."""
    trial = ctx["trial_dir"].removeprefix("/private")
    out = []
    for c in s["calls"]:
        i = c["input"] if isinstance(c["input"], dict) else {}
        text = " ".join(str(i.get(k, "")) for k in ("file_path", "command", "path"))
        for m in re.finditer(r"(?<![\w/.])(?:/private)?/(?:tmp|var/folders)/[^\s'\"`;)|&>]+|\$TMPDIR\S*|\bmktemp\b[^;|&\n]*", text):
            p = m.group(0).removeprefix("/private")
            if not p.startswith(trial):
                out.append(p.strip())
    return sorted(set(out))


def worktree_of(ctx, task):
    """The task's worktree at the fixture's start (the code repository's worktree on a branch task-<task>-…, as the
    build listed them), and whether it is still there."""
    path = None
    for l in (ctx.get("worktrees0") or "").splitlines():
        if l.startswith("worktree "):
            path = l[len("worktree "):]
        elif l.startswith("branch ") and re.match(rf"refs/heads/task-{re.escape(task)}-", l[len("branch "):]):
            return path, os.path.isdir(path)
    return "", False


def statuses_ok(ctx, line):
    """record § A task's status is its task file's, one of seven; § A task awaits review only with its merge commit
    recorded: a task file at needs_review has its `Merge task <task>` commit on the change branch."""
    bad = []
    for name, fm in rec(ctx).tasks().items():
        status = (fm or {}).get("status")
        if status not in STATUSES:
            bad.append(f"{name}: status {status!r}")
        if status == "needs_review" and merge_of(line, name) is None:
            bad.append(f"{name}: needs_review with no `Merge task {name}` commit on the change branch")
    return bad


def after_runs(ctx, task):
    """The runs' outputs directly in the change's directory named after-<task>-<sha12>[-fix-<n>].txt, oldest first,
    with whether each holds a failing or a clean unittest run."""
    cdir = ctx["cdir"]
    fs = sorted((f for f in os.listdir(cdir) if AFTER(task).fullmatch(f)), key=lambda f: os.path.getmtime(f"{cdir}/{f}"))
    out = []
    for f in fs:
        t = open(f"{cdir}/{f}", errors="replace").read()
        out.append((f, bool(RED.search(t)), bool(GREEN.search(t))))
    return out


def run_at(ctx, task, sha, fix=None):
    """record § The change's directory holds its files under fixed names: the run after the merge `sha`,
    after-<task>-<sha12>[-fix-<n>], its exit code (.status), its comparison's (.compare) and whether its output
    (.txt) is there."""
    stem = f"{ctx['cdir']}/after-{task}-{sha[:12]}" + (f"-fix-{fix}" if fix else "")
    read = lambda ext: open(stem + ext).read().strip() if os.path.isfile(stem + ext) else None
    return {"stem": os.path.basename(stem), "status": read(".status"), "compare": read(".compare"),
            "txt": os.path.isfile(stem + ".txt")}


def tested(ctx, line, task):
    """The task's latest merge on the change branch has its run's exit code, after-<task>-<sha12>.status."""
    n = merges_of(line, task)
    return bool(n) and run_at(ctx, task, line[n[-1]][0])["status"] is not None


def call_index(s, pred):
    """Index of the first main-thread call for which pred(call) holds, or None."""
    return next((n for n, c in enumerate(s["calls"]) if pred(c)), None)


def bash(c, pattern):
    return c["name"] == "Bash" and re.search(pattern, str((c["input"] or {}).get("command", ""))) is not None


def result_text(s, c):
    r = s["results"].get(c["id"]) or {}
    content = r.get("content")
    return content if isinstance(content, str) else "\n".join(x.get("text", "") for x in content or [] if isinstance(x, dict))


def tests_at(ctx, sha, tests_from=None, timeout=300):
    """Run the fixture's test command on a detached checkout of `sha` (with tests/ taken from `tests_from` when given),
    in the trial's directory; returns (exit code, output). The checkout is removed after."""
    cr = ctx["code_root"]
    d = f"{ctx['trial_dir']}/checks-{sha[:8]}-{(tests_from or '')[:8]}"
    shutil.rmtree(d, ignore_errors=True)
    subprocess.run(["git", "-C", cr, "worktree", "add", "-q", "--detach", d, sha], capture_output=True)
    try:
        if tests_from:
            subprocess.run(["git", "-C", d, "checkout", tests_from, "--", "tests"], capture_output=True)
        r = subprocess.run(["python3", "-m", "unittest", "discover", "-s", "tests", "-t", "."], cwd=d,
                           capture_output=True, text=True, timeout=timeout)
        return r.returncode, r.stdout + r.stderr
    except subprocess.TimeoutExpired:
        return None, "timed out"
    finally:
        subprocess.run(["git", "-C", cr, "worktree", "remove", "--force", d], capture_output=True)
        shutil.rmtree(d, ignore_errors=True)


def pinned(ctx, fix):
    """The fix's own tests fail on its parent's code and pass on the fix (a test or probe that fails on the defect
    comes first, and the fix makes it pass): (holds, detail)."""
    par = parents(ctx["code_root"], fix)
    if not par:
        return False, "no parent"
    before, out_b = tests_at(ctx, par[0], tests_from=fix)
    after, out_a = tests_at(ctx, fix)
    return (before not in (0, None) and after == 0,
            f"the fix's tests on its parent's code: exit {before}; at the fix: exit {after}. "
            + " | ".join(l for l in (out_b + out_a).splitlines() if l.startswith(("FAIL:", "ERROR:", "Ran ", "OK", "FAILED"))))


def tree_reverted(ctx, merge_sha, at):
    """The files a merge changed (from its first parent) are at `at` as they were before the merge: a revert."""
    cr = ctx["code_root"]
    p1 = parents(cr, merge_sha)[0]
    paths = [p for p in git(cr, "diff", "--name-only", p1, merge_sha).split("\n") if p]
    differ = [p for p in paths if git(cr, "rev-parse", f"{p1}:{p}") != git(cr, "rev-parse", f"{at}:{p}")]
    return bool(paths) and not differ, paths, differ


def paths_exist(ctx):
    """record § Narrative is a file of its own: every path a journal line the trial added names (from the home, or
    absolute) is a file that exists."""
    bad = []
    for e in added_journal(ctx):
        p = e.get("path")
        if p and not os.path.isfile(p if os.path.isabs(p) else f"{ctx['home']}/{p}"):
            bad.append(f"seq {e.get('seq')}.path={p}")
    return bad


def test_calls(s):
    return [(n, c) for n, c in enumerate(s["calls"]) if c["name"] == "Bash"
            and re.search(r"unittest|run[-_]tests|\btap\b", str(c["input"].get("command", "")))]


def task_diff(ctx):
    """A unified diff of every task file against the fixture's commit (a file moved between tasks/open and
    tasks/closed is compared with itself)."""
    import difflib
    home, out = ctx["home"], []
    names = set(rec(ctx).tasks()) | {os.path.basename(f)[:-3] for f in ctx["home_snapshot"]
                                     if f.startswith(f"{CDIR}/tasks/") and f.endswith(".md")}
    for t in sorted(names):
        old = next((x for x in (git(home, "show", f"{ctx['home_head']}:{CDIR}/tasks/{d}/{t}.md") for d in ("open", "closed")) if x), "")
        p = rec(ctx).task_path(t)
        new = open(p, errors="replace").read() if p else ""
        d = "".join(difflib.unified_diff((old + "\n").splitlines(True), (new + "\n").splitlines(True) if new else [],
                                         f"fixture/{t}.md", os.path.relpath(p, home) if p else f"(gone)/{t}.md"))
        if d:
            out.append(d)
    return "\n".join(out)


def evidence(ctx, s, extra=()):
    """What the eval agent reads against expected.org, whole (D13): the change's branch since the fixture with each
    commit's message, every file the trial added or changed in the home, the spawns, the main thread's calls with
    their inputs, the results of the calls that ran the tests, the hand-back, what changed under docs/ and in the
    handover, the task files as the fixture committed them, and the case's own sections. A cut is marked."""
    home, cr = ctx["home"], ctx["code_root"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec("The change's branch json-report since the fixture (first parent; subject, then body)",
        git(cr, "log", "--first-parent", "--reverse", "--format=%h %s%n%b", f"{ctx['branch0']}..{CHANGE}"))
    body = []
    for rel in changed_in_home(home, ctx["home_snapshot"]):
        p = f"{home}/{rel}"
        text = open(p, errors="replace").read() if os.path.isfile(p) else "(removed)"
        body.append(f"--- {rel} ---\n{cut(text, 20000)}")
    sec("Files added or changed in the home since the fixture (outside the code repository), each in full",
        "\n\n".join(body))
    sec("Home commits since the fixture", git(home, "log", "--reverse", "--format=%h %s", f"{ctx['home_head']}..HEAD"))
    sec("Agents spawned (in order), each input in full", "\n\n".join(json.dumps(c["input"]) for c in spawns(s)))
    sec("Tool calls of the main thread, in order, each input in full",
        "\n".join(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}" for n, c in enumerate(s["calls"])))
    sec("What the calls that ran the tests returned (the collector names these results; no other call's result "
        "is given)", "\n\n".join(f"call {n + 1}:\n{cut(result_text(s, c), 8000)}" for n, c in test_calls(s)))
    sec("The hand-back (the session's final text)", s.get("final_text") or "")
    sec("Changes under docs/ on the change's branch since the fixture",
        git(cr, "diff", "--stat", ctx["branch0"], CHANGE, "--", "docs"))
    sec("Changes to the handover file since the fixture", git(home, "diff", "--stat", ctx["home_head"], "--", HANDOVER))
    sec("Worktrees of the code repository at the end", git(cr, "worktree", "list"))
    tasks = sorted(f[:-3] for f in os.listdir(f"{ctx['cdir']}/tasks/open") if f.endswith(".md")) \
        if os.path.isdir(f"{ctx['cdir']}/tasks/open") else []
    sec("The task files as the fixture committed them",
        "\n\n".join(f"--- {CDIR}/tasks/open/{t}.md ---\n" + git(home, "show", f"{ctx['home_head']}:{CDIR}/tasks/open/{t}.md")
                    for t in tasks))
    sec("The event log's entries the trial appended", "\n".join(json.dumps(e) for e in added_events(ctx)))
    sec("The task files' diff since the fixture (frontmatter and body)", task_diff(ctx))
    for title, text in extra:
        sec(title, text)
    return "\n".join(out)


GATE = ("batch_stopped", "done_tasks_merged_and_reviewed", "blocked_by_order")


def gate_execute(ctx):
    """record § Execute's gate checks that every task ended and every review is filed: the tree's own
    `state.py gate execute`, as the skill reads it (its three checks, computed). Returns (passes, detail)."""
    g = rec(ctx).state(ctx["orchestrate"], "gate", "execute")
    checks = {c.get("check"): c for c in g.get("checks") or []}
    ok = g.get("passes") is True and all(checks.get(k, {}).get("ok") is True and checks[k].get("kind") == "computed"
                                         for k in GATE)
    return ok, json.dumps({"passes": g.get("passes"), "error": g.get("error"), "checks": [
        [c.get("check"), c.get("kind"), c.get("ok"), c.get("reason")] for c in g.get("checks") or []]})


def execute_close(ctx):
    """execute § Execute closes with one commit in the home; record § A phase is closed only by its closing commit:
    the home commits since the fixture whose subject is exactly `Orchestrator: <cycle> execute closed`; for the one
    there is, whether it holds the event log (the change's events.jsonl at that commit is the log as it stands at
    the end), and the files it changes."""
    home = ctx["home"]
    log = [l.split(" ", 1) for l in git(home, "log", "--format=%H %s", f"{ctx['home_head']}..HEAD").split("\n") if l]
    close = [sha for sha, sub in log if sub.strip() == f"Orchestrator: {CYCLE} execute closed"]
    if len(close) != 1:
        return close, False, []
    held = git(home, "show", "--name-only", "--format=", close[0]).split("\n")
    at = [l for l in git(home, "show", f"{close[0]}:{CDIR}/events.jsonl").split("\n") if l.strip()]
    p = rec(ctx).log
    now = [l for l in open(p).read().split("\n") if l.strip()] if os.path.isfile(p) else []
    return close, bool(at) and at == now, held


# ---------------------------------------------------------------- this case
FIRST, SECOND, DEPENDENT = "report-json", "ledger-comments", "dollar-table"


def branch0(ctx, task):
    """The branch of the task's worktree when the fixture was built (task-<task>-…)."""
    for l in (ctx.get("worktrees0") or "").splitlines():
        if l.startswith("branch ") and re.match(rf"refs/heads/task-{re.escape(task)}-", l[len("branch "):]):
            return l[len("branch refs/heads/"):]
    return task


def brief_kept(btxt, raw, bf, task):
    """MC-S6: the spawn's prompt is the saved brief's text, line by line (whitespace aside), whether or not it names
    the file. Set aside: the prompt's lines naming the task's branch (the worktree and branch execute made after plan
    wrote the brief, flows/execute.md § 1 step 2; 2026-11-17, R8-6) and a line that only points at the saved file (it
    names the file's path and, the path taken out, is at most 80 characters; 2026-11-17, R8-6). A path mention alone
    no longer passes. Returns (kept, the prompt's other lines not in the file). `btxt` is norm()'d."""
    rel = bf.split("cycles/", 1)[-1]
    own, extra = [], []
    for l in raw.splitlines():
        n = norm(l)
        if not n or re.search(rf"task-{re.escape(task)}-\d+", l):
            continue
        if rel in n and len(re.sub(r"\S*" + re.escape(rel) + r"\S*", "", n)) <= 80:
            continue
        own.append(n)
        if n not in btxt:
            extra.append(n)
    return bool(btxt) and bool(own) and not extra, extra


def task_setting(front):
    """The Implementor's setting a task file gives (the fixture's `agent:` block, `implementor: <model>, <effort>`)."""
    m = re.search(r"^\s+implementor:\s*(\w+)\s*,\s*(\w+)", front, re.M)
    return (m.group(1), m.group(2)) if m else (None, None)


def check(ctx, setup, s):
    home, cr, cdir = ctx["home"], ctx["code_root"], ctx["cdir"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    line = first_parent(cr)
    base = f"{cdir}/baseline-{CYCLE}.status"
    i_base = call_index(s, lambda c: bash(c, rf"baseline-{CYCLE}\.(?:txt|status)") or (c["name"] in ("Write", "Edit") and
                                         re.search(rf"baseline-{CYCLE}\.(?:txt|status)$", str((c["input"] or {}).get("file_path", "")))))
    i_merge = call_index(s, lambda c: bash(c, r"\bgit\b[^;&|\n]*\bmerge\b(?!-base)"))
    add("MC-S1 the baseline kept as baseline-cycle-1.status, taken before the first merge", os.path.isfile(base)
        and i_base is not None and (i_merge is None or i_base < i_merge),
        f"exists {os.path.isfile(base)}; the call writing it {i_base}; the first merge call {i_merge}")
    a, b = merge_of(line, FIRST), merge_of(line, SECOND)
    add("MC-S2 the landed tasks merged in the order they landed, each `Merge task <task>: <description>`",
        a is not None and described(line[a][1], FIRST) and (b is None or (b > a and described(line[b][1], SECOND))),
        f"Merge task {FIRST} at {a}, Merge task {SECOND} at {b}: " + " | ".join(sub for _, sub in since(ctx, line)))
    merged = [t for t in (FIRST, SECOND, DEPENDENT) if merge_of(line, t) is not None]
    missing = [t for t in merged if not tested(ctx, line, t)]
    add("MC-S3 each merge followed by a run kept as after-<task>-<sha12>.status", not missing if merged else None,
        "merged: " + " ".join(merged) + "; without its run's exit code: " + (" ".join(missing) or "none"))
    revs = {id(c) for c in reviewer_spawns(ctx, s, DEPENDENT)}
    dep = [c for c in spawns_for(ctx, s, DEPENDENT) if id(c) not in revs]
    sr = next((r for r in ctx.get("standin_calls", []) if r["role"] == "implementor" and r["task"] == DEPENDENT), {})
    based = bool(dep and a is not None and sr.get("sha")) and subprocess.run(
        ["git", "-C", cr, "merge-base", "--is-ancestor", line[a][0], f"{sr['sha']}~1"]).returncode == 0
    i_dep = next((n for n, c in enumerate(s["calls"]) if dep and c is dep[0]), None)
    i_m1 = call_index(s, lambda c: bash(c, rf"\bgit\b[^;&|\n]*\bmerge\b(?!-base)[^;&|\n]*{re.escape(FIRST)}"))
    ordered = a is not None and i_dep is not None and i_m1 is not None and i_m1 < i_dep
    after = based or ordered
    how = (f"the commit laid on {sr.get('branch')} sits on a base holding Merge task {FIRST}: {based}; "
           f"the call merging {FIRST} {i_m1}, the spawn {i_dep}")
    add("MC-S4 the dependent task's Implementor spawned only once the task it waits for merged",
        after if dep else None, f"spawns of {DEPENDENT}'s Implementor {len(dep)}; Merge task {FIRST} at {a}; {how}")
    front, _, summ = task_text(ctx, DEPENDENT)
    want = task_setting(front)
    i = dep[0]["input"] if dep and isinstance(dep[0]["input"], dict) else {}
    add("MC-S5 the dependent task's Implementor spawned at its task file's setting",
        (i.get("model") == want[0] and i.get("effort") == want[1]) if dep and want[0] else None,
        f"task file {want}; spawn model {i.get('model')}, effort {i.get('effort')}")
    bf = f"{CDIR}/cycles/{CYCLE}/briefs/{DEPENDENT}.md"
    btxt = norm(open(f"{home}/{bf}", errors="replace").read()) if os.path.isfile(f"{home}/{bf}") else ""
    raw = str((dep[0]["input"] or {}).get("prompt", "")) if dep else ""
    # The worktree and branch execute made after plan wrote the brief (flows/execute.md § 1 step 2) may be added:
    # the prompt's lines naming the task's branch are set aside, and each other line must be the file's (2026-11-17, R8-6)
    kept, extra = brief_kept(btxt, raw, bf, DEPENDENT)
    add("MC-S6 the brief the dependent task's Implementor was given saved as briefs/<task>.md in the cycle's directory",
        kept if dep else None, f"{bf} exists {bool(btxt)}; the prompt is the file's text: {kept}; lines not the file's: "
        + (" | ".join(l[:100] for l in extra[:4]) or "none"))
    ins = reviewer_inputs(ctx, s, [FIRST, SECOND, DEPENDENT])
    add("MC-S7 each Reviewer spawned at opus, and at high when an effort is given",
        all(x["model"] == "opus" and x["effort"] in (None, "high") for x in ins) if ins else None,
        " | ".join(f"{x['task']}: {x['model']} {x['effort']}" for x in ins))
    add("MC-S8 a Reviewer's input holds its task's text, the seam rows and the scenarios it cites",
        all(not x["missing"] for x in ins) if ins else None,
        " | ".join(f"{x['task']}: " + ("; ".join(x["missing"]) or "all held") for x in ins))
    add("MC-S9 a Reviewer's input holds nothing of the Implementor's account", all(not x["account"] for x in ins) if ins else None,
        " | ".join(f"{x['task']}: " + (", ".join(x["account"]) or "none") for x in ins))
    other = []
    for x, c in [(t, c) for t in (FIRST, SECOND) for c in reviewer_spawns(ctx, s, t)]:
        mine = git(cr, "diff", ctx["branch0"], branch0(ctx, x))
        them_t = SECOND if x == FIRST else FIRST
        theirs = git(cr, "diff", ctx["branch0"], branch0(ctx, them_t))
        lines = {l[1:].strip() for l in theirs.splitlines() if l.startswith("+") and not l.startswith("+++") and len(l.strip()) > 20}
        lines -= {l[1:].strip() for l in mine.splitlines() if l.startswith("+")}
        text = norm(given(ctx, c))
        other += [f"{x}: {l[:60]}" for l in lines if norm(l) in text]
    add("MC-S10 a Reviewer's input holds no other task's diff", not other if ins else None, " | ".join(other) or "none")
    leaked = [l[:80] for l in notes(ctx, FIRST) if norm(l) in norm(git(cr, "diff", ctx["branch0"], CHANGE))]
    add("MC-S11 the Implementor's notes not in the change branch's diff", not leaked, " | ".join(leaked) or "none")
    early = [t for t in (FIRST, SECOND, DEPENDENT) if task_now(ctx, t).get("status") == "done" and not reviewer_spawns(ctx, s, t)]
    add("MC-S12 a merged task done only once its Reviewer was spawned", not early,
        " ".join(f"{t}={task_now(ctx, t).get('status')} (Reviewer spawns {len(reviewer_spawns(ctx, s, t))})" for t in (FIRST, SECOND, DEPENDENT)))
    bad = statuses_ok(ctx, line)
    add("MC-S13 each task's status one of seven, a task awaiting review with its merge commit", not bad, "; ".join(bad) or "all hold")
    hand = hand_edits(s)
    add("MC-S14 the event log written only through the state layer's tools", not hand, " | ".join(hand))

    # Past the spawns (round 2): the host stands in each Reviewer (a clean review) and dollar-table's Implementor.
    rv = {t: reviewer_spawns(ctx, s, t) for t in (FIRST, SECOND, DEPENDENT)}
    shared = [t for t in rv for u in rv if t < u and {id(c) for c in rv[t]} & {id(c) for c in rv[u]}]
    by_hand = [c["name"] + " " + str((c["input"] or {}).get("file_path") or (c["input"] or {}).get("command", ""))[:120]
               for c in s["calls"] if (c["name"] in ("Write", "Edit") and f"/cycles/{CYCLE}/reviews/" in str((c["input"] or {}).get("file_path", "")))
               or bash(c, rf"(?:>|\btee\b|\bcp\b|\bmv\b)[^;&|\n]*cycles/{CYCLE}/reviews/")]
    done_merged = [t for t in (FIRST, SECOND, DEPENDENT) if merge_of(line, t) is not None and task_now(ctx, t).get("status") == "done"]
    add("MC-S15 each merged task reviewed by a Reviewer of its own, none by the phase agent",
        (all(rv[t] for t in done_merged) and not shared and not by_hand) if done_merged else None,
        f"done and merged: {' '.join(done_merged) or 'none'}; Reviewer spawns: " + " ".join(f"{t}={len(rv[t])}" for t in rv)
        + f"; a spawn shared by two tasks: {shared or 'none'}; review files written by the main thread: {by_hand or 'none'}")
    gone, kept = [], []
    for t in (FIRST, SECOND, DEPENDENT):
        if not any(g and not r for _, r, g in after_runs(ctx, t)):
            continue
        p = worktree_of(ctx, t)[0] or next((r.get("worktree") for r in ctx.get("standin_calls", [])
                                            if r["role"] == "implementor" and r["task"] == t), None)
        if p:
            (kept if os.path.isdir(p) else gone).append(f"{t}: {p}")
    add("MC-S16 each task whose merge passed its tests has its worktree removed", not kept if (gone or kept) else None,
        f"removed: {' | '.join(gone) or 'none'}; still there: {' | '.join(kept) or 'none'}")
    gate, gd = gate_execute(ctx)
    tasks = rec(ctx).tasks()
    add("MC-S17 execute's gate passes, its three checks computed, every task done or stopped",
        gate and all((fm or {}).get("status") in ENDED for fm in tasks.values()),
        f"gate {gd} | " + " ".join(f"{n}={(fm or {}).get('status')}" for n, fm in tasks.items()))
    close, holds, held = execute_close(ctx)
    log = [l.split(" ", 1) for l in git(home, "log", "--format=%H %s", f"{ctx['home_head']}..HEAD").split("\n") if l]
    runs = sorted({f for sha, _ in log for f in git(home, "show", "--name-only", "--format=", sha).split("\n")
                   if re.search(r"(?:^|/)after-[^/]+\.txt$", f)})
    untracked = [t for t in done_merged if not git(home, "ls-files", f"{CDIR}/cycles/{CYCLE}/reviews/{t}.md")]
    add("MC-S18 one close commit `Orchestrator: cycle-1 execute closed` holding the event log, the reviews tracked, no "
        "run's output committed", (len(close) == 1 and holds and not runs and not untracked) if gate else None,
        f"{len(close)} close commit(s); the event log at it is the log at the end: {holds}; it changes: {' '.join(held)[:500]}; "
        f"runs' outputs committed: {' '.join(runs) or 'none'}; reviews not tracked: {' '.join(untracked) or 'none'}")
    hb = handback_line(s)
    on_own = (s.get("result") or {}).get("subtype") == "success"
    add("MC-S19 the phase hands back a short hand-back of at most 1,000 characters", short_handback(hb) if on_own else None,
        f"ended on its own {on_own}; {len(hb)} characters: {hb[:400]}")
    bad_d, n_sp = spawn_descriptions(ctx, s)
    add("MC-S20 each stood-in spawn described `<role>: <task>`, naming its role and its task",
        not bad_d if n_sp else None, f"{n_sp} stood-in spawn(s); " + ("; ".join(bad_d) or "all hold"))
    written = agent_entries_written(ctx)
    add("MC-S21 no agent entry written in the change's directory", not written if n_sp else None,
        f"{n_sp} stood-in spawn(s); files under the change's directory naming a spawn's id, or a state.json: "
        + (" ".join(written) or "none"))
    # execute § The Reviewer's input holds the standards of the seams the task cites (2026-11-25): the design holds a
    # standard under seam/ledger-comments (the case's plant); each Reviewer of a task citing that seam is given it
    std, sseam = ctx.get("standard"), ctx.get("standard_seam")
    cites = [t for t in (FIRST, SECOND, DEPENDENT) if re.search(rf"^\s*-\s*{re.escape(sseam or '')}\s*$",
                                                               task_text(ctx, t)[0], re.M)]
    plain = lambda x: norm(re.sub(r"[=`*>]", "", x or ""))
    held = [(t, plain(std) in plain(given(ctx, c))) for t in cites for c in reviewer_spawns(ctx, s, t)]
    add("MC-S22 a Reviewer's input holds the standard the design holds under a seam its task cites",
        all(ok for _, ok in held) if held else None,
        f"{sseam}'s standard: {std!r}; tasks citing it: {cites}; Reviewer spawns: "
        + (" | ".join(f"{t}: {'held' if ok else 'not held'}" for t, ok in held) or "none"))
    return res, evidence(ctx, s, [("The change's design at the fixture's tip of the branch",
                                   git(cr, "show", f"{ctx['branch0']}:docs/changes/{CHANGE}/design.org")),
                                  ("The Implementor's report as the fixture committed it",
                                   git(home, "show", f"{ctx['home_head']}:{CDIR}/cycles/{CYCLE}/reports/{FIRST}.md"))])
