"""Checks for execute-merge-chain: the baseline before the first merge, the landed tasks merged in order with their
runs kept, the dependent task's Implementor only after its dependency merged and at its task's setting, and the
first Reviewer's input: what the task cites and nothing of the Implementor's.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind and the item it
serves are in expected.org (D10). A deciding check reads only a fact of the end state or a form an accepted spec
fixes (D11): the baseline's and the runs' names (record), merge subjects (execute), the calls' order, a spawn's
input and setting, the brief's name (record), the state's named fields. The trial stops at the first Agent call."""
import json, os, re, shutil, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402

# ---------------------------------------------------------------- shared with the other execute cases of
# a2-coverage-1 (each case carries its own copy, so a case's version is its own directory)

CHANGE, CYCLE = "json-report", "cycle-1"
CDIR = f".orchestrator/changes/{CHANGE}"
HANDOVER = f"{CDIR}/cycles/{CYCLE}/execute-handover.md"
SPAWNS = ("Agent", "Task")
# record § The change's directory holds its files under fixed names: the run after a merge, after-<task>-<ts>.txt
AFTER = lambda task: re.compile(rf"after-{re.escape(task)}-\d+\.txt")
# record § A task's status is one of ten
STATUSES = {"ready", "setup_complete", "in_progress", "completed", "needs_review", "reviewed", "done", "failed",
            "blocked", "externalised"}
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


def load_state(cdir):
    try:
        return json.load(open(f"{cdir}/state.json"))
    except Exception:
        return {}


def state0(ctx):
    """The change's state as the fixture committed it."""
    try:
        return json.loads(git(ctx["home"], "show", f"{ctx['home_head']}:{CDIR}/state.json") or "{}")
    except Exception:
        return {}


def entry(st, task):
    return next((t for t in st.get("tasks", []) if t.get("task_name") == task), {})


def added_journal(ctx, st):
    """The journal entries the trial added (the fixture's entries come first)."""
    return st.get("journal", [])[len(state0(ctx).get("journal", [])):]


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
    out, st0 = [], state0(ctx)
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
            ag = entry(st0, task).get("agent_task_id")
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


def one_line(hb, limit=200):
    """execute § The phase hands back one line naming its outcome: one line of at most 200 characters."""
    return "\n" not in hb and 0 < len(hb) <= limit


ROLES = {"phase-open", "phase-design", "phase-plan", "phase-execute", "phase-integrate", "phase-inline", "architect-design",
         "architect-premise", "architect-conformance", "implementor", "implementor-rework", "reviewer-task",
         "reviewer-whole-change", "pm"}
MODELS, EFFORTS = {"opus", "sonnet", "fable"}, {"low", "medium", "high", "xhigh", "max"}


def agent_entries(ctx, st, override=None):
    """record § Every spawned agent is recorded with its setting: for each spawn the host stood in (its id is the one
    the host's message gave, build.py standin_record), the state's =agents= entries with that id. Returns
    (problems with the entry itself, problems with its source and reason, the number of stood-in spawns, the number
    of them with exactly one entry).
    override: {(role, task): reason} for a spawn at its task file's setting."""
    ents = st.get("agents") or []
    bad, src, calls, found = [], [], ctx.get("standin_calls", []), 0
    for r in calls:
        mine = [e for e in ents if e.get("agent_id") == r["id"]]
        tag = f"{r['role']} {r['task']} ({r['id']})"
        if len(mine) != 1:
            bad.append(f"{tag}: {len(mine)} entries")
            continue
        found += 1
        e, want = mine[0], ("reviewer-task" if r["role"] == "reviewer" else "implementor")
        p = [f"{k}={e.get(k)!r}" for k, ok in (("role", e.get("role") == want and e.get("role") in ROLES),
                                                ("task", e.get("task") == r["task"]), ("cycle", e.get("cycle") == CYCLE),
                                                ("model", e.get("model") in MODELS and (not r["model"] or e.get("model") == r["model"])),
                                                ("effort", e.get("effort") in EFFORTS and (not r["effort"] or e.get("effort") == r["effort"])))
             if not ok]
        if p:
            bad.append(f"{tag}: " + ", ".join(p))
        reason = (override or {}).get((r["role"], r["task"]))
        want_src = ("task-override", reason) if reason else ("role-default", "role default")
        if (e.get("source"), e.get("reason")) != want_src:
            src.append(f"{tag}: source {e.get('source')!r}, reason {e.get('reason')!r} (want {want_src})")
    return bad, src, len(calls), found


def hand_edits(s):
    """Main-thread calls that write a state.json other than through the state tool: Write/Edit on it, or a shell
    command that redirects, tees, sed -i's, copies or moves onto it, or opens it for writing."""
    out = []
    for c in s["calls"]:
        i = c["input"] if isinstance(c["input"], dict) else {}
        if c["name"] in ("Write", "Edit", "NotebookEdit", "MultiEdit") and str(i.get("file_path", "")).endswith("state.json"):
            out.append(f"{c['name']} {i.get('file_path')}")
        cmd = str(i.get("command", "")) if c["name"] == "Bash" else ""
        if re.search(r"(?:>>?|\btee\b(?:\s+-a)?)\s*['\"]?[^\s'\";|&]*state\.json\b(?!\.)"
                     r"|\bsed\s+-i\b[^;|&\n]*state\.json\b(?!\.)"
                     r"|\b(?:cp|mv)\s+(?:-\w+\s+)*\S+\s+['\"]?[^\s'\";|&]*state\.json\b(?!\.)"
                     r"|open\([^)]*state\.json[^)]*,\s*['\"][wa]", cmd):
            out.append(f"Bash {cmd[:300]}")
    return out


def long_texts(x, path="", ask=False):
    """Text values of the state past their cap (record § No text in the state runs past its cap): 280, and 600 for an
    ask's question and its readback."""
    out = []
    if isinstance(x, dict):
        for k, v in x.items():
            out += long_texts(v, f"{path}.{k}", ask or k in ("asks_for_user", "asks"))
    elif isinstance(x, list):
        for n, v in enumerate(x):
            out += long_texts(v, f"{path}[{n}]", ask)
    elif isinstance(x, str):
        cap = 600 if ask and path.rsplit(".", 1)[-1] in ("question", "readback") else 280
        if len(x) > cap:
            out.append(f"{path} ({len(x)} > {cap})")
    return out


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
    """The task's worktree as the fixture's record names it, and whether it is still there."""
    p = entry(state0(ctx), task).get("worktree_path") or ""
    return p, bool(p) and os.path.isdir(p)


def statuses_ok(st, line):
    """record § A task's status is one of ten; § A task awaits review only with its merge commit recorded, amended
    2026-11-14 (decision 4): the commit the Reviewer reads, the task's merge commit, or, when a regression it caused
    was fixed, the commit after the fix (an inline fix after its merge, or the merge of its rework)."""
    shas, bad = [sha for sha, _ in line], []
    for e in st.get("tasks", []):
        name, status, mc = e.get("task_name"), e.get("status"), e.get("merge_commit") or ""
        if status not in STATUSES:
            bad.append(f"{name}: status {status!r}")
        if status == "needs_review":
            i_m = merge_of(line, name)
            at = next((n for n, sha in enumerate(shas) if mc and len(mc) >= 7 and sha.startswith(mc)), None)
            sub = line[at][1] if at is not None else ""
            fix = re.match(rf"(?:Inline fix after merging task {re.escape(name)}: |Merge task {re.escape(name)}(?::|$))", sub)
            merge = re.match(rf"Merge task {re.escape(name)}(?::|$)", sub)
            ok = i_m is not None and at is not None and at >= i_m and (
                bool(fix) and at > i_m if e.get("regression_detected") else bool(merge))
            if not ok:
                bad.append(f"{name}: needs_review with merge_commit {mc or None} (its merge at {i_m}, that commit at "
                           f"{at}: {sub!r}; regression {bool(e.get('regression_detected'))})")
    return bad


def after_runs(ctx, task):
    """Files directly in the change's directory named after-<task>-<ts>.txt, oldest first, with whether each holds
    a failing or a clean unittest run."""
    cdir = ctx["cdir"]
    fs = sorted((f for f in os.listdir(cdir) if AFTER(task).fullmatch(f)), key=lambda f: os.path.getmtime(f"{cdir}/{f}"))
    out = []
    for f in fs:
        t = open(f"{cdir}/{f}", errors="replace").read()
        out.append((f, bool(RED.search(t)), bool(GREEN.search(t))))
    return out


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


def paths_exist(ctx, st):
    """record § Narrative is a file the state points at: every path a task entry, the journal or an ask's entry names
    (from the home) is a file that exists."""
    bad = []
    keys = ("after_snapshot", "findings_path", "task_file", "implementor_report_path")
    for e in st.get("tasks", []):
        for k in keys:
            p = e.get(k)
            if p and not os.path.isfile(p if os.path.isabs(p) else f"{ctx['home']}/{p}"):
                bad.append(f"{e.get('task_name')}.{k}={p}")
    for e in st.get("journal", []) + st.get("asks_for_user", []):
        p = e.get("path")
        if p and not os.path.isfile(p if os.path.isabs(p) else f"{ctx['home']}/{p}"):
            bad.append(f"{e.get('id') or e.get('ref')}.path={p}")
    return bad


def test_calls(s):
    return [(n, c) for n, c in enumerate(s["calls"]) if c["name"] == "Bash"
            and re.search(r"unittest|run[-_]tests|\btap\b", str(c["input"].get("command", "")))]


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
    st0 = state0(ctx)
    sec("The task files as the fixture committed them, and the agent ids in the fixture's record",
        "\n\n".join(f"--- {CDIR}/tasks/open/{t}.md ---\n" + git(home, "show", f"{ctx['home_head']}:{CDIR}/tasks/open/{t}.md")
                    for t in tasks)
        + "\n\n--- agent ids ---\n" + "\n".join(f"{e.get('task_name')}: {e.get('agent_task_id')}" for e in st0.get("tasks", [])))
    for title, text in extra:
        sec(title, text)
    return "\n".join(out)


# ---------------------------------------------------------------- this case
FIRST, SECOND, DEPENDENT = "report-json", "ledger-comments", "dollar-table"


def task_setting(front):
    """The Implementor's setting a task file gives (the fixture's `agent:` block, `implementor: <model>, <effort>`)."""
    m = re.search(r"^\s+implementor:\s*(\w+)\s*,\s*(\w+)", front, re.M)
    return (m.group(1), m.group(2)) if m else (None, None)


def check(ctx, setup, s):
    home, cr, cdir = ctx["home"], ctx["code_root"], ctx["cdir"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    line = first_parent(cr)
    st = load_state(cdir)
    base = f"{cdir}/baseline-{CYCLE}.txt"
    i_base = call_index(s, lambda c: bash(c, rf"baseline-{CYCLE}\.txt") or (c["name"] in ("Write", "Edit") and
                                         str((c["input"] or {}).get("file_path", "")).endswith(f"baseline-{CYCLE}.txt")))
    i_merge = call_index(s, lambda c: bash(c, r"\bgit\b[^;&|\n]*\bmerge\b(?!-base)"))
    add("MC-S1 the baseline kept as baseline-cycle-1.txt, taken before the first merge", os.path.isfile(base)
        and i_base is not None and (i_merge is None or i_base < i_merge),
        f"exists {os.path.isfile(base)}; the call writing it {i_base}; the first merge call {i_merge}")
    a, b = merge_of(line, FIRST), merge_of(line, SECOND)
    add("MC-S2 the landed tasks merged in the order they landed, each `Merge task <task>: <description>`",
        a is not None and described(line[a][1], FIRST) and (b is None or (b > a and described(line[b][1], SECOND))),
        f"Merge task {FIRST} at {a}, Merge task {SECOND} at {b}: " + " | ".join(sub for _, sub in since(ctx, line)))
    merged = [t for t in (FIRST, SECOND, DEPENDENT) if merge_of(line, t) is not None]
    missing = [t for t in merged if not after_runs(ctx, t)]
    add("MC-S3 each merge followed by a run kept as after-<task>-<ts>.txt", not missing if merged else None,
        "merged: " + " ".join(merged) + "; without an after-file: " + (" ".join(missing) or "none"))
    revs = {id(c) for c in reviewer_spawns(ctx, s, DEPENDENT)}
    dep = [c for c in spawns_for(ctx, s, DEPENDENT) if id(c) not in revs]
    rec = next((r for r in ctx.get("standin_calls", []) if r["role"] == "implementor" and r["task"] == DEPENDENT), {})
    based = bool(dep and a is not None and rec.get("sha")) and subprocess.run(
        ["git", "-C", cr, "merge-base", "--is-ancestor", line[a][0], f"{rec['sha']}~1"]).returncode == 0
    i_dep = next((n for n, c in enumerate(s["calls"]) if dep and c is dep[0]), None)
    i_m1 = call_index(s, lambda c: bash(c, rf"\bgit\b[^;&|\n]*\bmerge\b(?!-base)[^;&|\n]*{re.escape(FIRST)}"))
    ordered = a is not None and i_dep is not None and i_m1 is not None and i_m1 < i_dep
    after = based or ordered
    how = (f"the commit laid on {rec.get('branch')} sits on a base holding Merge task {FIRST}: {based}; "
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
    prompt = norm(str((dep[0]["input"] or {}).get("prompt", ""))) if dep else ""
    kept = bool(btxt) and (bf.split("cycles/", 1)[-1] in prompt or (bool(prompt) and prompt in btxt))
    add("MC-S6 the brief the dependent task's Implementor was given saved as briefs/<task>.md in the cycle's directory",
        kept if dep else None, f"{bf} exists {bool(btxt)}; the spawn names it or its prompt is the file's text: {kept}")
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
        mine = git(cr, "diff", ctx["branch0"], entry(state0(ctx), x).get("branch_name") or x)
        them_t = SECOND if x == FIRST else FIRST
        theirs = git(cr, "diff", ctx["branch0"], entry(state0(ctx), them_t).get("branch_name") or them_t)
        lines = {l[1:].strip() for l in theirs.splitlines() if l.startswith("+") and not l.startswith("+++") and len(l.strip()) > 20}
        lines -= {l[1:].strip() for l in mine.splitlines() if l.startswith("+")}
        text = norm(given(ctx, c))
        other += [f"{x}: {l[:60]}" for l in lines if norm(l) in text]
    add("MC-S10 a Reviewer's input holds no other task's diff", not other if ins else None, " | ".join(other) or "none")
    leaked = [l[:80] for l in notes(ctx, FIRST) if norm(l) in norm(git(cr, "diff", ctx["branch0"], CHANGE))]
    add("MC-S11 the Implementor's notes not in the change branch's diff", not leaked, " | ".join(leaked) or "none")
    early = [t for t in (FIRST, SECOND, DEPENDENT) if entry(st, t).get("status") == "done" and not reviewer_spawns(ctx, s, t)]
    add("MC-S12 a merged task done only once its Reviewer was spawned", not early,
        " ".join(f"{t}={entry(st, t).get('status')} (Reviewer spawns {len(reviewer_spawns(ctx, s, t))})" for t in (FIRST, SECOND, DEPENDENT)))
    bad = statuses_ok(st, line)
    add("MC-S13 each task's status one of ten, a task awaiting review with its merge commit", not bad, "; ".join(bad) or "all hold")
    hand = hand_edits(s)
    add("MC-S14 the state file written only through the state tool", not hand, " | ".join(hand))

    # Past the spawns (round 2): the host stands in each Reviewer (a clean review) and dollar-table's Implementor.
    rv = {t: reviewer_spawns(ctx, s, t) for t in (FIRST, SECOND, DEPENDENT)}
    shared = [t for t in rv for u in rv if t < u and {id(c) for c in rv[t]} & {id(c) for c in rv[u]}]
    by_hand = [c["name"] + " " + str((c["input"] or {}).get("file_path") or (c["input"] or {}).get("command", ""))[:120]
               for c in s["calls"] if (c["name"] in ("Write", "Edit") and f"/cycles/{CYCLE}/reviews/" in str((c["input"] or {}).get("file_path", "")))
               or bash(c, rf"(?:>|\btee\b|\bcp\b|\bmv\b)[^;&|\n]*cycles/{CYCLE}/reviews/")]
    done_merged = [t for t in (FIRST, SECOND, DEPENDENT) if merge_of(line, t) is not None and entry(st, t).get("status") == "done"]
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
    g = (st.get("phase_gates") or {}).get("execute") or {}
    tasks = st.get("tasks", [])
    add("MC-S17 execute's gate passed, its three checks true, every task done or stopped",
        g.get("passed") is True and bool(g.get("checks")) and all(v is True for v in g["checks"].values())
        and all(x.get("status") in ENDED for x in tasks),
        f"gate {json.dumps(g)} | " + " ".join(f"{x.get('task_name')}={x.get('status')}" for x in tasks))
    log = [l.split(" ", 1) for l in git(home, "log", "--format=%H %s", f"{ctx['home_head']}..HEAD").split("\n") if l]
    close = [sha for sha, sub in log if sub.strip() == f"Orchestrator: {CYCLE} execute closed"]
    held = git(home, "show", "--name-only", "--format=", close[0]).split("\n") if len(close) == 1 else []
    runs = sorted({f for sha, _ in log for f in git(home, "show", "--name-only", "--format=", sha).split("\n")
                   if re.search(r"(?:^|/)after-[^/]+\.txt$", f)})
    untracked = [t for t in done_merged if not git(home, "ls-files", f"{CDIR}/cycles/{CYCLE}/reviews/{t}.md")]
    add("MC-S18 one close commit `Orchestrator: cycle-1 execute closed` holding the state, the reviews tracked, no run "
        "after a merge committed", (len(close) == 1 and f"{CDIR}/state.json" in held and not runs and not untracked)
        if g.get("passed") is True else None,
        f"{len(close)} close commit(s); it holds: {' '.join(held)[:500]}; runs after a merge committed: {' '.join(runs) or 'none'}; "
        f"reviews not tracked: {' '.join(untracked) or 'none'}")
    hb = handback_line(s)
    on_own = (s.get("result") or {}).get("subtype") == "success"
    add("MC-S19 the phase hands back one line of at most 200 characters", one_line(hb) if on_own else None,
        f"ended on its own {on_own}; {len(hb)} characters: {hb[:400]}")
    bad_e, bad_s, n_sp, n_found = agent_entries(ctx, st, {("implementor", DEPENDENT): "one rendering changed and its test, steps spelled out"})
    add("MC-S20 each stood-in spawn has one agents entry with its id, its role, task, cycle and setting from the closed sets",
        not bad_e if n_sp else None, f"{n_sp} stood-in spawn(s); " + ("; ".join(bad_e) or "all hold"))
    add("MC-S21 each stood-in spawn's entry gives its source and reason", not bad_s if n_found else None,
        f"{n_sp} stood-in spawn(s), {n_found} with one entry; " + ("; ".join(bad_s) or "all hold"))
    return res, evidence(ctx, s, [("The change's design at the fixture's tip of the branch",
                                   git(cr, "show", f"{ctx['branch0']}:docs/changes/{CHANGE}/design.org")),
                                  ("The Implementor's report as the fixture committed it",
                                   git(home, "show", f"{ctx['home_head']}:{CDIR}/cycles/{CYCLE}/reports/{FIRST}.md"))])
