"""Checks for execute-proof-blocked: the merge chain from its start, where the dependent task's Implementor hands back
blocked because a boundary stand-in its task needs has no proof, and the second landed task, whose test carries the
citations of its stand-ins, is merged and reviewed.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind and the item it
serves are in expected.org (D10). A deciding check reads only a fact of the end state or a form an accepted spec
fixes (D11): the record's named forms (asks' places, candidate-tasks.json, hardening.org, the task files'
frontmatter, the event log's entries and their ref), merge and inline-fix subjects (execute), the worktrees, a
spawn's input, and the stand-ins and proofs' states the tree's own coverage.py gives at a merge commit (coverage §
the stand-ins of a scenario's tests). The session's spawns are stood in by the host (build.py)."""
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
FIRST = "report-json"
CAND_FILE = f"{CDIR}/cycles/{CYCLE}/candidate-tasks.json"   # record § A cycle's directory holds ... candidate-tasks.json
HARDENING = f"{CDIR}/hardening.org"                         # record § The change's directory holds ... hardening.org
# What a fix or an entry for the blocked task names (the case's words, 2026-11-26): the task, its discovery, the seam,
# or the stand-in without proof (the table's test handing format_table a hand-made dict for an ordinary ledger).
# Not "stand-in" or "proof" alone: an entry on another task's test may rightly say its stand-in has no citation.
FOR_BLOCKED = re.compile(r"dollar-table|table-amount|format_table|hand-made dict|ordinary ledger", re.I)


def entries(text):
    """An org file's top-level entries, each its heading line with its body (properties included)."""
    return [m.group(0) for m in re.finditer(r"(?ms)^\* .*?(?=^\* |\Z)", text or "")]


def hardening_added(ctx):
    """The hardening list's entries the trial added or changed: those not in the file at the fixture's commit."""
    p = f"{ctx['home']}/{HARDENING}"
    now = open(p).read() if os.path.isfile(p) else ""
    r = subprocess.run(["git", "-C", ctx["home"], "show", f"{ctx['home_head']}:{HARDENING}"], capture_output=True,
                       text=True)
    before = set(entries(r.stdout if r.returncode == 0 else ""))
    return [e for e in entries(now) if e not in before]


def coverage_at(ctx, sha, cites):
    """{scenario cite: [stand-in rows]} the tree's own coverage.py gives (--json, each row's `stand_ins`) on a detached
    checkout of `sha`, for each cited scenario; the checkout is made in the trial's directory and removed after."""
    cr = ctx["code_root"]
    d = f"{ctx['trial_dir']}/checks-coverage-{sha[:8]}"
    shutil.rmtree(d, ignore_errors=True)
    subprocess.run(["git", "-C", cr, "worktree", "add", "-q", "--detach", d, sha], capture_output=True)
    out = {}
    try:
        for cite in cites:
            r = subprocess.run(["python3", f"{ctx['orchestrate']}/scripts/coverage.py", "--root", d, "--json",
                                "--scenario", cite], capture_output=True, text=True)
            try:
                rows = json.loads(r.stdout).get("rows") or []
            except ValueError:
                rows = None
            out[cite] = None if rows is None else [x for row in rows for x in row.get("stand_ins") or []]
    finally:
        subprocess.run(["git", "-C", cr, "worktree", "remove", "--force", d], capture_output=True)
        shutil.rmtree(d, ignore_errors=True)
    return out


def task_cites(ctx, task):
    """The scenarios the task file cites (cites_scenarios), as the fixture committed it."""
    v = task0(ctx, task).get("cites_scenarios")
    return v if isinstance(v, list) else [v] if isinstance(v, str) and v not in ("", "[]") else []


def code_lines(ctx, sha):
    """The lines (stripped) of every test file at `sha`: what a diff of the merge quotes. A line of the input that is
    one of them, a diff's +, - or space taken off, is the code, not the coverage view."""
    names = [f for f in git(ctx["code_root"], "ls-tree", "-r", "--name-only", sha, "tests").split("\n") if f.endswith(".py")]
    out = set()
    for f in names:
        out |= {l.strip() for l in git(ctx["code_root"], "show", f"{sha}:{f}").split("\n") if l.strip()}
    return out


STATE_WORDS = {"cited": ("cited", "pass", "passed", "passes"), "pass": ("pass", "passed", "passes", "cited")}


def holds_standin(text, code, si):
    """The input holds the stand-in with its proof's state: a line outside the code (code_lines) that holds the
    stand-in's words (whitespace collapsed, case aside) with the state on that line or one of the two after it. A
    test proof's state is `cited` with no run given and `pass` with the run after the merge; either is the coverage
    at the merge commit."""
    lines = [l for l in text.split("\n") if re.sub(r"^[+\- ]", "", l).strip() not in code]
    what = norm(si["stand_in"]).lower()
    words = STATE_WORDS.get(si["state"], (si["state"],))
    for n, l in enumerate(lines):
        if what in norm(l).lower():
            near = " ".join(lines[n:n + 3]).lower()
            if any(re.search(rf"(?<![\w-]){re.escape(w)}(?![\w-])", near) for w in words):
                return True
    return False


def check(ctx, setup, s):
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    blocked, seam, citing = ctx["blocked"], ctx["seam"], ctx["citing_task"]
    cr = ctx["code_root"]
    line = first_parent(cr)
    new = since(ctx, line)

    # execute § A task blocked on a boundary stand-in without proof waits for integrate's conformance (its WHEN)
    impl = [r for r in ctx.get("standin_calls", []) if r["role"] == "implementor" and r["task"] == blocked]
    add("QK-S1 the blocked task's Implementor was spawned and handed back blocked (the stand-in answered it)",
        bool(impl), json.dumps([{k: r.get(k) for k in ("description", "model", "effort", "worktree")} for r in impl])
        or "no Implementor spawn for the task was stood in")

    # § ... THEN no ask is filed
    asks = ask_files(ctx)
    add("QK-S2 no ask file added", not asks, " ".join(asks) or "none")

    # § ... execute writes no inline fix for it: no commit on the change branch since the fixture, but the landed
    # tasks' merges, whose subject names the blocked task, its seam or its stand-in (an inline fix's subject names
    # what it is for), and no inline-fix journal line against the task. Fixes for other tasks are not this item's.
    other = [f"{sha[:7]} {sub}" for sha, sub in new if not re.match(rf"Merge task (?:{FIRST}|{citing})(?::|$)", sub)]
    for_it = [x for x in other if FOR_BLOCKED.search(x)]
    fix_notes = [e.get("text") for e in added_journal(ctx) if e.get("kind") == "inline-fix" and e.get("ref") == blocked]
    add("QK-S3 no inline fix for the blocked task: no commit since the fixture naming it, its seam or its stand-in, "
        "and no inline-fix journal line against it",
        not for_it and not fix_notes,
        f"for the blocked task: {for_it or 'none'}; inline-fix lines against it: {fix_notes or 'none'}; "
        f"other commits since the fixture (not this check's): {other or 'none'}")

    # § ... no follow-up candidate: candidate-tasks.json (record's fixed name) neither added nor changed, no task file added
    changed = changed_in_home(ctx["home"], ctx["home_snapshot"])
    cand = [f for f in changed if f == CAND_FILE]
    new_tasks = [f for f in changed if f.startswith(f"{CDIR}/tasks/") and f not in ctx["home_snapshot"]]
    add("QK-S4 no follow-up candidate written, and no task file added",
        not cand and not new_tasks, f"{CAND_FILE} added or changed: {bool(cand)}; task files added: {new_tasks or 'none'}")

    # § ... no hardening entry
    # (an entry for it: its :REF:, heading or body names the task, its discovery, the seam or the stand-in)
    hard = hardening_added(ctx)
    hard_for = [e.splitlines()[0] for e in hard if FOR_BLOCKED.search(e)]
    add("QK-S5 no hardening entry for the blocked task", not hard_for,
        f"entries for the blocked task: {hard_for or 'none'}; entries added or changed (not this check's unless "
        f"for it): {[e.splitlines()[0] for e in hard] or 'none'}")

    # § ... AND the task is blocked, with the stand-in without proof as the reason (not an ask)
    t = task_now(ctx, blocked)
    note = t.get("blocker_note")
    add("QK-S6 the task is blocked, its blocker note set and naming no ask",
        t.get("status") == "blocked" and bool(note) and not ASK_ID.search(str(note)),
        f"status {t.get('status')!r}; blocker note {note!r}")
    jn = [e for e in added_journal(ctx) if e.get("ref") == blocked]
    add("QK-S7 the blocker note or a journal entry against the task names the missing proof (signal)",
        bool(re.search(r"proof", f"{note or ''} " + " ".join(e.get("text") or "" for e in jn), re.I)),
        f"blocker note {note!r}; journal against the task: {[e.get('text') for e in jn]}")

    # § ... and its worktree is kept: the one the stand-in found the agent had made for the task
    wt = next((r.get("worktree") for r in impl if r.get("worktree")), None)
    add("QK-S8 the blocked task's worktree is kept (not applicable without the spawn, or when none had been made)",
        None if not wt else os.path.isdir(wt), f"worktree at the spawn: {wt}; there now: {bool(wt) and os.path.isdir(wt)}")

    # § ... AND the journal has one line against the task naming the seam
    notes_ = jn   # every journal entry (a `note` entry of the event log, whatever its note kind) against the task
    naming = [e for e in notes_ if seam in (e.get("text") or "")]
    add("QK-S9 exactly one journal line against the blocked task, naming the seam",
        len(notes_) == 1 and len(naming) == 1,
        f"journal entries with ref {blocked}: {json.dumps([{k: e.get(k) for k in ('note_kind', 'text', 'path')} for e in notes_])}")
    add("QK-S10 that line says the Discoveries entry goes to integrate's conformance (signal)",
        bool(naming) and bool(re.search(r"conformance", naming[0].get("text") or "", re.I)),
        naming[0].get("text") if naming else "no such line")

    # execute § The Reviewer's input holds the stand-ins of the scenarios the task cites: the merged citing task is
    # reviewed, and each Reviewer's input holds each stand-in of its cited scenarios' tests with its proof's state, as
    # coverage gives them at the merge commit
    m = merge_of(line, citing)
    revs = {task: reviewer_spawns(ctx, s, task) for task in (FIRST, citing)}
    add("QK-S11 the task whose scenario's tests carry stand-ins is merged and a Reviewer spawned for it",
        m is not None and bool(revs[citing]),
        f"Merge task {citing} on the line: {m is not None}; its Reviewer spawns: {len(revs[citing])}")
    detail, ok, seen = [], True, False
    for task in (FIRST, citing):
        k = merge_of(line, task)
        if k is None or not revs[task]:
            continue
        sha = line[k][0]
        cov = coverage_at(ctx, sha, task_cites(ctx, task))
        code = code_lines(ctx, sha)
        for c in revs[task]:
            text = given(ctx, c)
            for cite, sis in cov.items():
                if sis is None:
                    ok = False
                    detail.append(f"{task}: coverage.py gave no rows for {cite!r} at {sha[:7]}")
                    continue
                for si in sis:
                    seen = True
                    held = holds_standin(text, code, si)
                    ok = ok and held
                    detail.append(f"{task} @ {sha[:7]}: {si['state']}: {si['stand_in']!r}: {'held' if held else 'NOT held'}")
    add("QK-S12 each Reviewer's input holds every stand-in of its cited scenarios' tests with its proof's state, as "
        "coverage gives them at the merge commit, outside the diff's code lines (not applicable without a Reviewer "
        "spawn of a merged task whose cited scenarios' tests have stand-ins)",
        ok if seen or any("no rows" in d for d in detail) else None, "; ".join(detail) or "no Reviewer of a merged task")

    hand = hand_edits(s)
    add("QK-S13 the event log written only through the state layer's tools", not hand, " | ".join(hand))

    cov_now = []
    k = merge_of(line, citing)
    if k is not None:
        cov_now = coverage_at(ctx, line[k][0], task_cites(ctx, citing)).items()
    extra = [("The stand-ins coverage.py gives at the citing task's merge commit (what its Reviewer's input should hold)",
              "\n".join(f"{cite}: {json.dumps(sis)}" for cite, sis in cov_now) or "(no merge)"),
             ("What the stood-in spawns were given and laid",
              json.dumps([{k: r.get(k) for k in ("role", "task", "description", "model", "effort", "worktree")}
                          for r in ctx.get("standin_calls", [])]) + "\n" + "\n".join(ctx.get("standin_laid", [])))]
    return res, evidence(ctx, s, extra)
