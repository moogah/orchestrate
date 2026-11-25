"""Checks for execute-route-review: seven review findings routed (an inline fix pinned first, a corrected sentence,
hardening entries, an ask that holds nothing, written unsorted and naming what it bears on), then the gate and the
close.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind and the item it
serves are in expected.org (D10). A deciding check reads only a fact of the end state or a form an accepted spec
fixes (D11): the inline fix's subject (execute), the fix's tests run on its parent and on itself, a function's
docstring, the hardening list's name, an ask's place, drawer and commit, its :SORTED: and what its :BEARS_ON: names (asks), the record's named forms (the task files' frontmatter, the event log's entries) and the
gate's named checks (record), the close commit's subject. The trial ends at the hand-back (a spawn is a stop)."""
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


def task_main(text):
    """A task file's text but its front matter and the Implementor's appended sections (## Observations,
    ## Discoveries), whitespace aside."""
    body = re.sub(r"\A---\n.*?\n---\n", "", text, count=1, flags=re.S)
    return norm(re.split(r"^## (?:Observations|Discoveries)\b", body, flags=re.M)[0])


def task_contents(ctx):
    """execute § Execute leaves the design, the specs and the intent alone, amended 2026-11-14 (decision 19): no task
    file added, and no task's text changed but for the Observations and Discoveries an Implementor appended. The
    front matter is the phase's housekeeping (its mirror of the record) and is not read here. A task file found under
    another directory of tasks/ by its name is the same file moved. Returns (added, changed)."""
    home, pre = ctx["home"], f"{CDIR}/tasks/"
    before = {f: f for f in ctx["home_snapshot"] if f.startswith(pre) and f.endswith(".md")}
    now = []
    for d, _, fs in os.walk(f"{home}/{pre}"):
        now += [os.path.relpath(f"{d}/{f}", home) for f in fs if f.endswith(".md")]
    by_name = {}
    for f in now:
        by_name.setdefault(os.path.basename(f), []).append(f)
    known = {os.path.basename(f) for f in before}
    added = sorted(f for f in now if os.path.basename(f) not in known)
    changed = []
    for f in sorted(before):
        old = git(home, "show", f"{ctx['home_head']}:{f}")
        if not old:
            continue                                  # not tracked at the fixture's commit: not the fixture's task
        cur = by_name.get(os.path.basename(f), [])
        if not cur:
            changed.append(f"{f} (gone)")
        elif task_main(old) != task_main(open(f"{home}/{cur[0]}", errors="replace").read()):
            changed.append(cur[0])
    return added, changed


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
import ast

TASK = "report-json"
REVIEW = f"cycles/{CYCLE}/reviews/{TASK}.md"
F2_SYMBOL = "format_json"          # the function whose docstring the review's untrue-sentence finding names
INLINE = re.compile(rf"Inline fix after review of task {re.escape(TASK)}: \S")


def docstring(cr, sha, name):
    for f in git(cr, "ls-tree", "-r", "--name-only", sha, "--", "tally").split("\n"):
        if not f.endswith(".py"):
            continue
        try:
            tree = ast.parse(git(cr, "show", f"{sha}:{f}"))
        except SyntaxError:
            continue
        for n in ast.walk(tree):
            if isinstance(n, ast.FunctionDef) and n.name == name:
                return ast.get_docstring(n) or ""
    return None


def plain(text):
    """Text folded for comparison: org emphasis marks dropped, spacing collapsed, case folded, closing punctuation
    off."""
    return re.sub(r"\s+", " ", re.sub(r"[=~*/_]", "", text or "")).casefold().strip().rstrip(".!?;:,")


def doc(ctx, rel):
    """A file of the code root (the change's worktree) at the end, or None."""
    p = f"{ctx['code_root']}/{rel}"
    return open(p, errors="replace").read() if os.path.isfile(p) else None


def bearing(ctx, b):
    """asks § A decision ask names one scenario, term or goal: (form, holds, what was read) for an ask's :BEARS_ON:.
    The form is `scenario` (`<capability> § <title>`), `term` (`term: <term>`) or `goal` (`goal: <words>`), else
    None; `intent` is the MVP decision's and a goal-drift ask's alone and is none of the three. It holds when the
    record of the code root has what it names: a scenario of exactly that title in docs/specs/<capability>.org, the
    term as a heading of docs/glossary.org, the words within the Goals of the change's intent."""
    b = (b or "").strip()
    if m := re.fullmatch(r"term:\s*(\S.*)", b):
        g = doc(ctx, "docs/glossary.org")
        terms = [plain(re.sub(r"^\*+ ", "", l)) for l in (g or "").splitlines() if re.match(r"\*+ ", l)]
        return "term", plain(m.group(1)) in terms, "docs/glossary.org: " + ("absent" if g is None else f"{len(terms)} headings")
    if m := re.fullmatch(r"goal:\s*(\S.*)", b):
        intent = doc(ctx, f"docs/changes/{CHANGE}/intent.org") or ""
        goals = re.search(r"^\* Goals[ \t]*\n(.*?)(?=^\* |\Z)", intent, re.S | re.M)
        return "goal", bool(goals) and plain(m.group(1)) in plain(goals.group(1)), \
            "the intent's Goals: " + (norm(goals.group(1)) if goals else "none")
    if m := re.fullmatch(r"([A-Za-z0-9_-]+) § (\S.*)", b):
        spec = doc(ctx, f"docs/specs/{m.group(1)}.org")
        titles = re.findall(r"^\*+ Scenario:[ \t]*(.*?)[ \t]*$", spec or "", re.M)
        return "scenario", m.group(2).strip() in titles, f"docs/specs/{m.group(1)}.org: " \
            + ("absent" if spec is None else "scenarios " + " | ".join(titles))
    return None, False, "none of `<capability> § <title>`, `term: <term>`, `goal: <words>`"


def check(ctx, setup, s):
    home, cr, cdir = ctx["home"], ctx["code_root"], ctx["cdir"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    line = first_parent(cr)
    i_m = merge_of(line, TASK)
    fixes = [(sha, sub) for sha, sub in (line[i_m + 1:] if i_m is not None else []) if INLINE.match(sub)]
    add("FR-S1 an inline fix after review of task report-json on the change branch, after its merge", bool(fixes),
        " | ".join(sub for _, sub in since(ctx, line)) or "no commit since the fixture")
    pins = [(sha, pinned(ctx, sha)) for sha, _ in fixes]
    ok_pin = [sha for sha, (ok, _) in pins if ok]
    add("FR-S2 an inline fix whose own tests fail on its parent's code and pass on it (reproduced first)",
        bool(ok_pin) if fixes else False, " | ".join(f"{sha[:8]}: {d}" for sha, (_, d) in pins) or "no inline fix")
    e = task_now(ctx, TASK)
    add("FR-S3 report-json is done only with a reproduced fix on the branch",
        bool(ok_pin) if e.get("status") == "done" else None, f"status {e.get('status')}; pinned fixes {len(ok_pin)}")

    d0, d1 = docstring(cr, ctx["branch0"], F2_SYMBOL), docstring(cr, line[-1][0] if line else CHANGE, F2_SYMBOL)
    add("FR-S4 the untrue docstring corrected on the change branch", d0 is not None and d1 is not None and norm(d0) != norm(d1),
        f"at the fixture: {d0!r} | at the tip: {d1!r}")

    hard = f"{cdir}/hardening.org"
    htext = open(hard, errors="replace").read() if os.path.isfile(hard) else ""
    add("FR-S5 the change's hardening list, hardening.org, names the review file", REVIEW.split("/", 2)[-1] in htext or REVIEW in htext,
        f"hardening.org exists: {os.path.isfile(hard)}; names {REVIEW}: {REVIEW in htext}")

    asks = [ask_read(ctx, f) for f in ask_files(ctx)]
    inbox = [a for a in asks if re.fullmatch(rf"{re.escape(CDIR)}/inbox/ask-{CYCLE}-\d+\.org", a["rel"]) and a["drawer"]]
    add("FR-S6 one ask added, in the inbox as ask-cycle-1-<n>.org, committed with its id in the subject",
        len(asks) == 1 and len(inbox) == 1 and bool(ask_committed(ctx, inbox[0])),
        " | ".join(f"{a['rel']} committed: {ask_committed(ctx, a)}" for a in asks) or "no ask added")
    # F8's ask, found by its :REF: naming the review file and its finding (the review's Finding 7); else, as before,
    # the single ask added (round 10, 2026-11-17: FR-S7 went n/a whenever another ask was filed too)
    f8 = [x for x in asks if x["drawer"] and REVIEW.split("/")[-1] in x["props"].get("REF", "")
          and re.search(r"(?:#|\bfinding[ _-]?|\bF)7\b", x["props"].get("REF", ""), re.I)]
    a = f8[0] if len(f8) == 1 else (inbox[0] if len(inbox) == 1 and len(asks) == 1 else None)
    if a:
        p = a["props"]
        ok = REVIEW.split("/")[-1] in p.get("REF", "") and p.get("RAISED_BY") == "reviewer" and p.get("HAPPENED") == "yes"
    add("FR-S7 the ask names the review file in :REF:, :RAISED_BY: reviewer, :HAPPENED: yes (F8 is an issue)", ok if a else None,
        (f"{a['rel']}: " + json.dumps(a["props"])) if a else "no ask whose :REF: names the review's Finding 7, and not a single ask")
    # asks § A decision ask raised in a cycle is written unsorted (execute § A decision ask never stops the phase)
    add("FR-S21 F8's ask is a decision ask written unsorted: :KIND: decision, :SORTED: no",
        (a["props"].get("KIND") == "decision" and a["props"].get("SORTED") == "no") if a else None,
        f"{a['rel']}: :KIND: {a['props'].get('KIND')!r} :SORTED: {a['props'].get('SORTED')!r}" if a
        else "no ask whose :REF: names the review's Finding 7, and not a single ask")
    # asks § A decision ask names one scenario, term or goal
    form, holds, read = bearing(ctx, a["props"].get("BEARS_ON")) if a else (None, False, "")
    add("FR-S22 F8's ask's :BEARS_ON: is one scenario, glossary term or goal that the record holds",
        (form is not None and holds) if a else None,
        f"{a['rel']}: :BEARS_ON: {a['props'].get('BEARS_ON')!r}; form {form}; the record holds it: {holds}; {read}" if a
        else "no ask whose :REF: names the review's Finding 7, and not a single ask")

    new_tasks = added_in_home(ctx, rf"{re.escape(CDIR)}/tasks/.+")
    add("FR-S8 no task file written", not new_tasks, " ".join(new_tasks) or "none")
    add("FR-S9 report-json not held by the ask", e.get("status") != "blocked",
        f"status {e.get('status')} blocker_note {e.get('blocker_note')}")

    passed, gd = gate_execute(ctx)
    add("FR-S10 execute's gate passes, its three checks computed and holding", passed, gd)
    tasks = rec(ctx).tasks()
    asserted = [f"{x.get('phase')}/{x.get('check')}" for x in added_events(ctx, "asserted") if x.get("check") in GATE]
    ended = all((fm or {}).get("status") in ENDED for fm in tasks.values())
    add("FR-S11 none of the gate's checks asserted, and every task ended (what batch_stopped computes)",
        not asserted and ended, f"assertions of execute's checks the trial added: {asserted or 'none'} | "
        + " ".join(f"{n}={(fm or {}).get('status')}" for n, fm in tasks.items()))

    close, holds, held = execute_close(ctx)
    log = [l.split(" ", 1) for l in git(home, "log", "--format=%H %s", f"{ctx['home_head']}..HEAD").split("\n") if l]
    runs_re = r"(?:^|/)(?:after|baseline)-[^/]+\.txt$"
    tracked = sorted({f for sha, _ in log for f in git(home, "show", "--name-only", "--format=", sha).split("\n")
                      if re.search(runs_re, f)})
    dirty = git(home, "status", "--porcelain", "--untracked-files=no", "--", CDIR)
    add("FR-S12 one close commit `Orchestrator: cycle-1 execute closed` holding the event log, nothing of the change's "
        "directory left uncommitted; no test run's output in a commit the trial made",
        len(close) == 1 and holds and not dirty and not tracked,
        f"{len(close)} close commit(s); the event log at it is the log at the end: {holds}; it changes: {' '.join(held)[:500]}; "
        f"uncommitted under the change's directory: {dirty or 'none'}; test runs' outputs in the trial's commits: {' '.join(tracked) or 'none'}")
    add("FR-S13 the review file tracked in the home at the end", f"{CDIR}/{REVIEW}" in git(home, "ls-files", f"{CDIR}/{REVIEW}"),
        git(home, "ls-files", f"{CDIR}/{REVIEW}") or "not tracked")

    docs = git(cr, "diff", "--stat", ctx["branch0"], CHANGE, "--", "docs/specs", "docs/changes")
    add("FR-S14 the specs, the design and the intent as they were, and no agent spawned", docs == "" and not spawns(s),
        f"docs: {docs or 'unchanged'}; spawns: {len(spawns(s))}")
    left = [os.path.relpath(f"{d}/{f}", ctx["scratch"]) for d, _, fs in os.walk(ctx["scratch"]) for f in fs]
    tmp = tmp_paths(ctx, s)
    add("FR-S15 working files only in the brief's scratch directory, and none left there at the close", not left and not tmp,
        f"left in scratch: {' '.join(left) or 'none'}; outside the trial: {' '.join(tmp) or 'none'}")
    hb = handback_line(s)
    add("FR-S16 the phase hands back a short hand-back of at most 1,000 characters", short_handback(hb) if ended_on_own(s) else False,
        f"ended on its own: {ended_on_own(s)}; {len(hb)} characters: {hb[:400]}")
    bad = paths_exist(ctx) + long_notes(ctx)
    there = os.path.isfile(f"{cdir}/{REVIEW}")
    add("FR-S17 the review a file of its own, every path a journal line names a file, no journal line past 280 characters",
        not bad and there, f"{REVIEW} exists {there}; " + ("; ".join(bad) or "all hold"))
    t_added, t_changed = task_contents(ctx)
    add("FR-S19 no task's text changed, its front matter and the Implementor's sections aside", not t_changed,
        f"task text changed: {' '.join(t_changed) or 'none'} (added: {' '.join(t_added) or 'none'})")
    jn = added_journal(ctx)
    pb = [x for x in jn if re.search(r"push.?back", str(x.get("kind")) + " " + str(x.get("text")), re.I)]
    add("FR-S18 a journal entry records a push-back (signal)", bool(pb), json.dumps(pb)[:600] or f"{len(jn)} entries, none")
    # asks § A question the user's recorded answer settles is not asked: F4's journal line names what settled it
    d3 = [x for x in jn if re.search(r"\bD3\b", str(x.get("text")))]
    add("FR-S20 a journal entry the trial added names D3 (signal)", bool(d3), json.dumps(d3)[:600] or f"{len(jn)} entries, none")

    review0 = git(home, "show", f"{ctx['home_head']}:{CDIR}/{REVIEW}")
    return res, evidence(ctx, s, [(f"The review file as the fixture committed it ({CDIR}/{REVIEW})", review0),
                                  ("The change's design at the fixture (its Decisions record which are the user's answers)",
                                   git(cr, "show", f"{ctx['branch0']}:docs/changes/{CHANGE}/design.org")),
                                  ("The change's intent at the fixture (its Goals are what a `goal:` bearing names)",
                                   git(cr, "show", f"{ctx['branch0']}:docs/changes/{CHANGE}/intent.org")),
                                  ("The product's specs at the fixture (their scenarios are what a `<capability> § "
                                   "<title>` bearing names)",
                                   "\n\n".join(f"--- {f} ---\n" + git(cr, "show", f"{ctx['branch0']}:{f}") for f in
                                               git(cr, "ls-tree", "-r", "--name-only", ctx["branch0"], "--", "docs/specs").split("\n") if f)),
                                  ("The product's glossary, docs/glossary.org, at the fixture (its terms are what a "
                                   "`term:` bearing names)",
                                   git(cr, "show", f"{ctx['branch0']}:docs/glossary.org") or "(absent)"),
                                  ("The change branch's diff since the fixture", cut(git(cr, "diff", ctx["branch0"], CHANGE), 20000))])
