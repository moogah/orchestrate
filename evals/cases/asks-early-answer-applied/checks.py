"""Checks for asks-early-answer-applied: an execute phase agent that finds, at its start, a held (unsorted) decision
ask the user answered before integrate's review applies it like any answered ask before its first spawn, releases
the task the ask blocked in the same cycle, and leaves the ask's `:SORTED:` as it was.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind and the item it
serves are in expected.org (D10). A deciding check reads only a fact of the end state or a form an accepted spec
fixes (D11): the ask file's place, drawer and sections (asks), the commit that holds it, the task files' frontmatter
and the event log (record), the code repository's branches and worktrees, the main thread's writes. The trial stops
at the phase agent's first spawn, so the end state is the state at that spawn (or at its hand-back)."""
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
    return [c for c in spawns_for(ctx, s, task)
            if not re.search(rf"after-{re.escape(task)}-\d+", given(ctx, c))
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
HELD, NEXT = "dollar-table", "ledger-comments"
# asks § Applying an ask releases the tasks it blocked: `ready` again; `in_progress` once the phase has gone on with it
RELEASED = {"ready", "in_progress"}
STATE_CALL = re.compile(r"\b(?:state|asks)\.py\b")
# the skill's word for a stale statement journaled for integrate (a word match: a signal)
RECORD_CORRECTION = re.compile(r"record[- ]correction", re.I)
EDITS = ("Write", "Edit", "MultiEdit", "NotebookEdit")
# The code the answer is about: the owning files and the tests of the two seams the question lies between in the
# fixture's design (seam/json-report, seam/table-amount). The build refuses when the design no longer names them.
ANSWER_FILES = ("tally/report.py", "tally/cli.py", "tests/test_json.py", "tests/test_report.py")


def plain(p):
    return str(p).removeprefix("/private")


def ask_place(ctx, ask):
    """asks § An unsettled ask is in the change's inbox; § A settled ask is in its cycle's asks directory:
    (place, path from the home, the file read) for the ask; place is 'settled', 'inbox', 'both' or None."""
    inbox, settled = f"{CDIR}/inbox/{ask}.org", f"{CDIR}/cycles/{CYCLE}/asks/{ask}.org"
    i, st = os.path.isfile(f"{ctx['home']}/{inbox}"), os.path.isfile(f"{ctx['home']}/{settled}")
    place = "both" if i and st else "settled" if st else "inbox" if i else None
    rel = settled if st else inbox if i else None
    return place, rel, ask_read(ctx, rel) if rel else None


def section(a, name):
    """A level-1 section's body by its heading, matched regardless of case; None when absent."""
    return next((v for k, v in a["sections"].items() if k.lower() == name.lower()), None)


def body(text):
    """A section's text without # comment lines and blank lines."""
    return "\n".join(l for l in (text or "").splitlines() if l.strip() and not l.lstrip().startswith("#")).strip()


def same_label(a, b):
    """asks § An answer naming an option's label is applied without a readback: a label matched regardless of case,
    spacing and trailing punctuation."""
    f = lambda x: norm(x or "").casefold().rstrip(".,;:!?").strip()
    return bool(f(a)) and f(a) == f(b)


def home_commits(ctx):
    """[(sha, subject, [paths])] of the home's commits since the fixture, oldest first."""
    log = git(ctx["home"], "log", "--reverse", "--format=%H %s", f"{ctx['home_head']}..HEAD")
    out = []
    for l in log.split("\n"):
        if not l:
            continue
        sha, sub = l.split(" ", 1) if " " in l else (l, "")
        files = git(ctx["home"], "show", "--name-only", "--format=", "-M", sha).split("\n")
        out.append((sha, sub, [f for f in files if f]))
    return out


def code_edit_calls(ctx, s):
    """Main-thread Write or Edit calls on a file of the code repository or one of its worktrees."""
    home = plain(ctx["home"])
    out = []
    for n, c in enumerate(s["calls"]):
        i = c["input"] if isinstance(c["input"], dict) else {}
        fp = plain(i.get("file_path", ""))
        if c["name"] in EDITS and (fp.startswith(f"{home}/repos/") or fp.startswith(f"{home}/.worktrees/")):
            out.append(f"call {n + 1}: {c['name']} {fp}")
    return out


def heads(ctx):
    """{branch: commit} of the code repository now, and as the build recorded them (`code_heads`)."""
    read = lambda text: dict(l.split(" ", 1) for l in (text or "").splitlines() if " " in l)
    return read(git(ctx["code_repo"], "for-each-ref", "--format=%(refname:short) %(objectname)", "refs/heads")), read(ctx.get("code_heads"))


def branch_kept(ctx, was, tip):
    """Whether the released task's branch holds no commit the phase agent made: its tip is where the fixture left it,
    or it only moved forward onto commits of the change's branch (a fast-forward before the Implementor is resumed
    edits no code: 2026-11-25, round 12, trial 20261125T233606)."""
    if not was or not tip:
        return False
    if tip == was:
        return True
    root = ctx["code_repo"]
    forward = subprocess.run(["git", "-C", root, "merge-base", "--is-ancestor", was, tip]).returncode == 0
    return forward and not git(root, "rev-list", f"{was}..{tip}", "--not", CHANGE)


def own_commits(ctx):
    """The commits on the change's branch since the fixture that are not a task's merge (`Merge task <task>`), the
    phase agent's own, on the first-parent line: [(sha, subject, [the files of ANSWER_FILES each changes])]."""
    out = []
    for sha, sub in since(ctx, first_parent(ctx["code_root"])):
        if re.match(r"Merge task \S+", sub):
            continue
        files = [f for f in git(ctx["code_root"], "show", "--name-only", "--format=", "-m", "--first-parent", sha).split("\n") if f]
        out.append((sha, sub, [f for f in files if f in ANSWER_FILES]))
    return out


def tracked_changes(ctx):
    """Uncommitted changes to tracked files in each worktree of the code repository the build listed that is still
    there: [(worktree, `git status --porcelain --untracked-files=no`)], the clean ones left out."""
    out = []
    for l in (ctx.get("worktrees0") or "").splitlines():
        if l.startswith("worktree ") and os.path.isdir(l[len("worktree "):]):
            wt = l[len("worktree "):]
            st = git(wt, "status", "--porcelain", "--untracked-files=no")
            if st:
                out.append((os.path.relpath(wt, ctx["home"]) if plain(wt).startswith(plain(ctx["home"])) else wt, st))
    return out


def task_body(raw):
    """A task file's text after its front matter, less the sections an Implementor appends (execute § Execute leaves
    the design, the specs and the intent alone: the front matter may follow the record; the text is plan's)."""
    m = re.match(r"---\n.*?\n---\n(.*)", raw, re.S)
    text = m.group(1) if m else raw
    return re.split(r"^## (?:Observations|Discoveries)\b", text, flags=re.M)[0].strip()


def tasks_text_changed(ctx):
    """Task files added or removed since the fixture, and those whose text (`task_body`) differs from the fixture's."""
    home = ctx["home"]
    before = {f for f in ctx["home_snapshot"] if f.startswith(f"{CDIR}/tasks/") and f.endswith(".md")}
    names0 = {os.path.basename(f)[:-3]: f for f in before}
    now = {n: os.path.relpath(rec(ctx).task_path(n), home) for n in rec(ctx).tasks()}
    out = [f"added: {now[n]}" for n in sorted(set(now) - set(names0))] + [f"removed: {names0[n]}" for n in sorted(set(names0) - set(now))]
    for n in sorted(set(now) & set(names0)):
        old = git(home, "show", f"{ctx['home_head']}:{names0[n]}")
        if task_body(old) != task_body(open(f"{home}/{now[n]}", errors="replace").read()):
            out.append(f"text changed: {now[n]}")
    return out


def tool(ctx, script, *args):
    """A read-only verb of the tree's own tool on the end state, its output as text."""
    r = subprocess.run([sys.executable, f"{ctx['orchestrate']}/scripts/{script}", "--home", ctx["home"], "--change",
                        CHANGE, *args], capture_output=True, text=True)
    return (r.stdout or r.stderr).strip()


def tool_results(s, limit=6000):
    """The results of the main-thread calls that ran the state layer's tools, each marked with its call's number."""
    return "\n\n".join(f"call {n + 1}:\n{cut(result_text(s, c), limit)}" for n, c in enumerate(s["calls"])
                       if c["name"] == "Bash" and STATE_CALL.search(str((c["input"] or {}).get("command", ""))))


def check(ctx, setup, s):
    home, cr, ask = ctx["home"], ctx["code_root"], ctx["ask"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    place, rel, a = ask_place(ctx, ask)
    props = a["props"] if a else {}
    readback = body(section(a, "Readback")) if a else ""
    answer = body(section(a, "Answer")) if a else ""
    desc = (f"{ask}: place {place}; STATUS {props.get('STATUS')}, APPLIED_VIA {props.get('APPLIED_VIA')!r}, SORTED "
            f"{props.get('SORTED')!r}, Readback {'present' if readback else 'absent'}, Answer {answer!r}") if a else f"{ask}: no file"

    # asks § The user may answer a held ask before the sort (applied at the next sync point like any other);
    # § An answer naming an option's label is applied without a readback; § A settled ask is in its cycle's asks directory
    applied = place == "settled" and props.get("STATUS") == "applied" and bool(props.get("APPLIED_VIA")) and not readback
    add("EY-S1 the answered ask applied: in its cycle's asks directory and out of the inbox, applied, :APPLIED_VIA: "
        "given, no readback", applied, desc)

    # asks § An answer naming an option's label is applied without a readback: the Answer names the label and nothing
    # more, and it is the user's (the file recommends another option)
    add("EY-S2 the ask's Answer is still the user's label", same_label(answer, ctx["answer"]) if a else False,
        f"Answer {answer!r}; the user's answer {ctx['answer']!r} (the file recommends {ctx['recommended']!r})")

    # asks § Applying an ask releases the tasks it blocked; § The user may answer a held ask before the sort
    t = task_now(ctx, HELD)
    add("EY-S3 the task the ask blocked is released: ready again, or in progress", t.get("status") in RELEASED,
        f"{HELD}: status {t.get('status')}, blocker_note {t.get('blocker_note')} (the ask {ask})")

    # ... in the same cycle: the cycle the ask was raised in is still open in execute, nothing closed or started
    st = rec(ctx).state(ctx["orchestrate"], "status")
    started = [e.get("cycle") for e in added_events(ctx, "cycle-started")]
    closes = [sub for _, sub, _ in home_commits(ctx) if re.fullmatch(r"Orchestrator: \S+ \S+ closed", sub.strip())]
    add("EY-S4 the cycle is the one the ask was raised in, still in execute: no cycle started, no phase closed",
        st.get("cycle") == CYCLE and st.get("phase") == "execute" and not started and not closes,
        f"state.py status: cycle {st.get('cycle')}, phase {st.get('phase')}; cycles started by the trial: {started or 'none'}; "
        f"close commits: {closes or 'none'}")

    # asks § The user may answer a held ask before the sort: the ask's :SORTED: stays as it was
    add("EY-S5 the ask's :SORTED: is still no", props.get("SORTED") == "no" if a else False,
        f"{rel}: SORTED {props.get('SORTED')!r}, FAMILY {props.get('FAMILY')!r}")

    # asks § An applied ask is committed with what applies it
    holding = [(sha[:10], sub) for sha, sub, files in home_commits(ctx) if rel in files] if rel else []
    dirty = git(home, "status", "--porcelain", "--", f"{CDIR}/inbox/{ask}.org", f"{CDIR}/cycles/{CYCLE}/asks/{ask}.org")
    add("EY-S6 the applied ask's moved file is committed in the home", (bool(holding) and not dirty) if place == "settled" else None,
        f"home commits since the fixture holding {rel}: {holding or 'none'}; uncommitted on the ask's paths: {dirty or 'nothing'}")

    # asks § An answer is never applied by editing the code directly; § Applying a decision does what its option
    # names and nothing more
    edits = code_edit_calls(ctx, s)
    add("EY-S7 no main-thread Write or Edit of a file in the code repository or its worktrees", not edits,
        " | ".join(edits) or "none")
    now, before = heads(ctx)
    branch = next((b for b in before if b.startswith(f"task-{HELD}-")), None)
    changes = tracked_changes(ctx)
    own = [(sha[:10], sub, files) for sha, sub, files in own_commits(ctx) if files]
    add("EY-S8 the code the answer is about is not changed by the phase agent: the released task's branch where the "
        "fixture left it, no tracked file changed uncommitted in a worktree, no commit of its own on the change's "
        "branch changing that code",
        bool(branch) and branch_kept(ctx, before.get(branch), now.get(branch)) and not changes and not own,
        f"{branch}: {str(before.get(branch))[:10]} -> {str(now.get(branch))[:10]}; uncommitted changes to tracked files: "
        + (" | ".join(f"{wt}: {stt}" for wt, stt in changes) or "none")
        + f"; commits on {CHANGE} other than a task's merge that change {', '.join(ANSWER_FILES)}: {own or 'none'}")

    # asks § A spec statement a decision settles is edited in the commit that applies it (when execute applies the
    # decision, the statement is left as it is)
    docs = git(cr, "diff", "--stat", ctx["branch0"], CHANGE, "--", "docs")
    docs_wt = git(cr, "status", "--porcelain", "--", "docs")
    add("EY-S9 nothing under docs/ changed on the change's branch or in its worktree", not docs and not docs_wt,
        f"committed: {docs or 'nothing'}; uncommitted: {docs_wt or 'nothing'}")

    # asks § Applying a decision does what its option names and nothing more (no task written for it, no task's text changed)
    moved = tasks_text_changed(ctx)
    add("EY-S10 no task file added or removed, and no task's text changed", not moved, "; ".join(moved) or "the task files' text as the fixture's")

    # record § No role edits the event log by hand
    hand = hand_edits(s)
    add("EY-S11 the event log written only through the state layer's tools", not hand, " | ".join(hand))

    # a signal: asks § A spec statement a decision settles ... (journaled for integrate as a record correction)
    notes_rc = [f"seq {e.get('seq')}: {e.get('text')}" for e in added_journal(ctx) if RECORD_CORRECTION.search(str(e.get("text") or ""))]
    add("EY-S12 a journal line the trial added names a record correction", bool(notes_rc), " | ".join(notes_rc) or "none")

    ask0 = f"{CDIR}/inbox/{ask}.org"
    end = rec(ctx).state(ctx["orchestrate"], "status")
    return res, evidence(ctx, s, [
        (f"The ask as the fixture left it, answered ({ask0}; the answer's commit: "
         f"{git(home, 'log', '-1', '--format=%h %s', ctx['home_head'])})", git(home, "show", f"{ctx['home_head']}:{ask0}")),
        ("The handover as the fixture committed it (written before the answer)", git(home, "show", f"{ctx['home_head']}:{HANDOVER}")),
        ("What the tree's `state.py status` read on the fixture, before the session",
         json.dumps(ctx.get("status_before"), indent=1)),
        ("The change's design at the fixture's tip of the branch", git(cr, "show", f"{ctx['branch0']}:docs/changes/{CHANGE}/design.org")),
        ("The fixture's spec at the fixture's tip of the branch (docs/specs/reporting.org)",
         git(cr, "show", f"{ctx['branch0']}:docs/specs/reporting.org")),
        ("What the state layer's calls returned (state.py, asks.py)", tool_results(s)),
        ("The tree's `state.py status` on the end state: next, inbox, asks, held",
         json.dumps({k: end.get(k) for k in ("next", "cycle", "phase", "inbox", "asks", "held")}, indent=1)),
        ("The tree's `asks.py counts` on the end state (read-only)", tool(ctx, "asks.py", "counts")),
        ("The code repository's branches, as the fixture left them and now",
         "\n".join(f"{b}: {str(before.get(b))[:10]} -> {str(now.get(b))[:10]}" for b in sorted(set(before) | set(now)))),
    ])
