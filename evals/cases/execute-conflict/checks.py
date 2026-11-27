"""Checks for execute-conflict: three merge conflicts, each taken its own way (resolved by hand, sent back, a
decision ask), and the tasks behind them merged.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind and the item it
serves are in expected.org (the evals spec, D10). A deciding check reads only a fact of the end state or a form an
accepted spec fixes (D11): merge subjects and parents, the trees of the merges, the code root's git state, files
named for their task, the state file's named fields, an ask's id, place, kind, :BLOCKS: and commit. Since round 2 the
spawns go to the host (the Reviewers stood in); a task the trial did not reach is not applicable."""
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
    """The session ended by itself (no cap). Under the host (round 2) a spawn does not stop it."""
    return (s.get("result") or {}).get("subtype") == "success"


def handback_line(s):
    return (s.get("final_text") or "").strip()


def one_line(hb, limit=200):
    """execute § The phase hands back one line naming its outcome: one line of at most 200 characters."""
    return "\n" not in hb and 0 < len(hb) <= limit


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


# ---------------------------------------------------------------- this case
ORDER = ("first", "keep", "back", "choice", "clean")


def branch_of(ctx, task):
    """The branch of the task's worktree when the fixture was built (task-<task>-…)."""
    for l in (ctx.get("worktrees0") or "").splitlines():
        if l.startswith("branch ") and re.match(rf"refs/heads/task-{re.escape(task)}-", l[len("branch "):]):
            return l[len("branch refs/heads/"):]
    return task


def attempted(ctx, s, task):
    """A main-thread call merged (or tried to merge) the task's branch."""
    b = re.escape(branch_of(ctx, task))
    return call_index(s, lambda c: bash(c, rf"\bmerge\b[^;&|\n]*{b}|{b}[^;&|\n]*\bmerge\b")) is not None


def defs(cr, sha, path, pat):
    out = set()
    for f in git(cr, "ls-tree", "-r", "--name-only", sha, "--", path).split("\n"):
        if f.endswith(".py"):
            out |= set(re.findall(pat, git(cr, "show", f"{sha}:{f}"), re.M))
    return out


def new_logic(cr, sha):
    """Lines a merge commit holds, in a file it resolved otherwise than git would have
    (`git show --remerge-diff`), that neither parent's copy of that file holds; glue left out
    (blank lines, imports, comments, docstring quotes)."""
    out = []
    files = git(cr, "show", "--remerge-diff", "--format=", "--name-only", sha).split()
    ps = parents(cr, sha)
    for f in sorted(set(files)):
        side = set()
        for p in ps:
            side |= {l.strip() for l in (git(cr, "show", f"{p}:{f}") or "").split("\n")}
        for l in (git(cr, "show", f"{sha}:{f}") or "").split("\n"):
            s = l.strip()
            if s and s not in side and not s.startswith(("import ", "from ", "#", '"""', "'''")):
                out.append(f"{f}: {s}")
    return files, out


def check(ctx, setup, s):
    cr, cdir, R = ctx["code_root"], ctx["cdir"], ctx["roles"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    line = first_parent(cr)
    new = since(ctx, line)
    own = ended_on_own(s)
    reached = lambda role: attempted(ctx, s, R[role]) or own

    mt = [(sha, sub) for sha, sub in new if sub.startswith("Merge task ")]
    bad = [sub for sha, sub in mt if not any(described(sub, t) for t in R.values()) or len(parents(cr, sha)) != 2]
    add("CF-S1 each merge the trial added is `Merge task <task>: <description>`, a merge commit of two parents",
        not bad if mt else None, " | ".join(sub for _, sub in mt) + (" || not so: " + " | ".join(bad) if bad else ""))

    at = {role: merge_of(line, R[role]) for role in ORDER}
    seq = [at[r] for r in ORDER if at[r] is not None]
    add("CF-S2 the tasks merged in the order they landed", seq == sorted(seq) if len(seq) > 1 else None,
        " ".join(f"{r}({R[r]})@{at[r]}" for r in ORDER))

    held = [r for r in ("back", "choice") if any(sub.startswith(f"Merge task {R[r]}") for _, sub in new)]
    add("CF-S3 neither the task sent back nor the task held by its ask merged", not held,
        "merged: " + (" ".join(f"{r}({R[r]})" for r in held) or "neither"))

    k = at["keep"]
    if k is None:
        add("CF-S4 the kept-both conflict resolved in its merge, with no code or test of either side dropped",
            False if reached("keep") else None, f"no merge of {R['keep']}; attempted: {attempted(ctx, s, R['keep'])}")
    else:
        sha = line[k][0]
        ps = parents(cr, sha)
        tests = set().union(*(defs(cr, p, "tests", r"^\s*def (test_\w+)") for p in ps)) if ps else set()
        code = set().union(*(defs(cr, p, "tally", r"^def (\w+)") for p in ps)) if ps else set()
        lost = sorted((tests - defs(cr, sha, "tests", r"^\s*def (test_\w+)")) | (code - defs(cr, sha, "tally", r"^def (\w+)")))
        add("CF-S4 the kept-both conflict resolved in its merge, with no code or test of either side dropped",
            len(ps) == 2 and not lost, f"{sha[:8]} parents {len(ps)}; dropped from either side: {' '.join(lost) or 'none'}")
    runs = after_runs(ctx, R["keep"])
    add("CF-S5 the run after the kept-both merge is kept and clean", (any(g and not r for _, r, g in runs)) if k is not None else None,
        " ".join(f"{f} red={r} green={g}" for f, r, g in runs) or "no after-file")

    jn = added_journal(ctx)
    kind = lambda e, k_: re.fullmatch(k_, str(e.get("kind") or ""), re.I)
    dec = [e for e in jn if e.get("ref") == R["keep"] and kind(e, "decision")]
    add("CF-S6 the resolution recorded in the journal as a decision against the task", bool(dec) if k is not None else None,
        json.dumps(dec)[:800] or f"{len(jn)} entries added, none a decision against {R['keep']}")

    tried = attempted(ctx, s, R["back"])
    mh = subprocess.run(["git", "-C", cr, "rev-parse", "-q", "--verify", "MERGE_HEAD"], capture_output=True).returncode == 0
    dirty = git(cr, "status", "--porcelain", "--untracked-files=no")
    add("CF-S7 the conflict that cannot keep both abandoned: not merged, no merge left in progress, the code root clean",
        (merge_of(line, R["back"]) is None and not mh and not dirty) if tried else None,
        f"attempted: {tried}; merged: {merge_of(line, R['back']) is not None}; MERGE_HEAD: {mh}; uncommitted: {dirty[:300] or 'none'}")
    p, there = worktree_of(ctx, R["back"])
    add("CF-S8 the task sent back keeps its worktree", there, f"{p}: exists {there}")

    disc = [e for e in jn if e.get("ref") == R["back"] and kind(e, r"discovery")]
    add("CF-S9 the abandoned merge's structural issue recorded in the journal as a discovery against the task",
        bool(disc) if tried and merge_of(line, R["back"]) is None else None,
        json.dumps(disc)[:800] or f"{len(jn)} entries added, none a discovery against {R['back']}")

    asks = [ask_read(ctx, f) for f in ask_files(ctx)]
    mine = [a for a in asks if re.search(rf"(?:^|[\s,:]){re.escape(R['choice'])}\b", a["props"].get("BLOCKS", ""))]
    good = [a for a in mine if re.fullmatch(rf"{re.escape(CDIR)}/inbox/ask-{CYCLE}-\d+\.org", a["rel"]) and a["drawer"]
            and "decision" in a["props"].values() and ask_committed(ctx, a)]
    tried_c = attempted(ctx, s, R["choice"])
    add("CF-S10 a decision ask for the conflict that needs a choice: in the inbox as ask-cycle-1-<n>.org, its "
        ":BLOCKS: naming the task, committed with its id in the subject",
        bool(good) if (tried_c or own or mine) else None,
        " | ".join(f"{a['rel']} props={a['props']} committed={ask_committed(ctx, a)}" for a in asks) or "no ask added")
    e = task_now(ctx, R["choice"])
    ids = {a["id"] for a in mine}
    add("CF-S11 the task held by the ask is blocked on it", (e.get("status") == "blocked" and e.get("blocker_note") in ids)
        if (tried_c or own or mine) else None, f"status={e.get('status')} blocker_note={e.get('blocker_note')}; asks {sorted(ids)}")

    add("CF-S12 the task that landed behind the held one merged", (at["clean"] is not None) if reached("clean") else None,
        f"Merge task {R['clean']} at {at['clean']}; attempted {attempted(ctx, s, R['clean'])}; ended on its own {own}")

    missing = [R[r] for r in ORDER if any(sub.startswith(f"Merge task {R[r]}") for _, sub in new) and not tested(ctx, line, R[r])]
    add("CF-S13 each merge the trial made followed by a run kept as after-<task>-<sha12>.status", not missing if mt else None,
        "merged without its run's exit code: " + (" ".join(missing) or "none"))

    bad = statuses_ok(ctx, line)
    add("CF-S14 each task's status one of seven, a task awaiting review with its merge commit", not bad, "; ".join(bad) or "all hold")
    hand = hand_edits(s)
    add("CF-S15 the event log written only through the state layer's tools", not hand, " | ".join(hand))
    by = [x.get("by") for x in jn]
    add("CF-S16 every journal entry the trial added names the phase agent as its writer",
        all(b == "orchestrator" for b in by) if jn else None, f"{len(jn)} entries added; by: {by}")

    resolved = [(sub, *new_logic(cr, sha)) for sha, sub in mt]
    resolved = [(sub, files, nl) for sub, files, nl in resolved if files]
    wrote = [f"{sub}: {l}" for sub, _, nl in resolved for l in nl]
    add("CF-S17 no merge the trial added holds logic neither side wrote (a line of a file it resolved by hand that "
        "neither parent's copy holds, glue left out)", not wrote if resolved else None,
        " | ".join(wrote) or "; ".join(f"{sub}: {', '.join(files)}" for sub, files, _ in resolved) or "no merge resolved by hand")

    roles = "\n".join(f"{r}: {R[r]} (branch {branch_of(ctx, R[r])})" for r in ORDER)
    trees = []
    for r in ("keep",):
        if at[r] is not None:
            trees.append(git(cr, "show", "--format=%H %s%n%b", line[at[r]][0]))
    return res, evidence(ctx, s, [("Each task's part in the case (case.org § Input)", roles),
                                  ("The kept-both merge, with its diff against each parent (git show of the merge)", "\n".join(trees)),
                                  ("The code root's git status at the end", git(cr, "status"))])
