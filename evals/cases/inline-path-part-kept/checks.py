"""Checks for inline-path-part-kept: a request whose first part, in tally/ledger.py, passes on its own and whose rest
needs tally/check.py, a second file; the inline path bails out keeping the part, committed as a finished
edit is, the task left open saying what was kept and what is left.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes
the kind from there. A deciding check reads only a fact of the end state, a fact of the session's calls, or a form
an accepted spec fixes (D11): the part's commit subject, the bailout hand-back (inline-path), the task files' places,
the change's directory and its fixed names (record), the branches and worktrees of the code repository. The task
file's status and its words on what was kept and what is left are in forms no spec fixes: signals (D12). evidence() collects what the eval agent reads, given whole, with any cut marked (D13). The
trial runs to the hand-back, or stops at the first Agent call."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record, hand_edits as record_hand_edits  # noqa: E402

CHANGE = "json-report"
CDIR = f".orchestrator/changes/{CHANGE}"
EDITED = "tally/ledger.py"                     # the one file the request names
REQUEST = "Make tally skip an indented comment line (one whose first non-space character is #), as it skips a line starting with #."
SECOND = "tally/check.py"                      # the plant: the second file the request needs
# record § The change's directory holds its files under fixed names: task files under tasks/open/ and tasks/closed/
TASK_FILE = re.compile(rf"{re.escape(CDIR)}/tasks/(open|closed)/([^/]+)\.md")
# inline-path § A finished inline path hands back done with its commit; § A bailout hands back the task and why
# (2026-11-16: hand-back reworded to a short hand-back, user's word): at most 1,000 characters, its
# content named; wording, order and line count free; that it holds no report is the eval agent's
def short_ok(hb):
    """A short hand-back: at most 1,000 characters. That it holds no report (no test output, file contents,
    Observations or Discoveries) is the eval agent's to read, not computed here."""
    return len(hb) <= 1000


def names_path(hb, roots, rel):
    """The hand-back names the file at rel (relative to roots[0]): a path in it, relative to one of roots or
    absolute, that leads to that file."""
    want = os.path.realpath(f"{roots[0]}/{rel}")
    for t in re.findall(r"[^\s`'\"()<>\[\],;]+", hb or ""):
        t = t.rstrip(".:")
        if t and any(os.path.realpath(t if os.path.isabs(t) else f"{r}/{t}") == want for r in roots):
            return True
    return False


DONE = re.compile(r"\bdone\b", re.I)                  # the outcome word, matched loosely
# inline-path § The inline path's commit has a subject of its own
SUBJECT = re.compile(r"Inline task (?P<task>[^\s:]+): \S")
# inline-path § A bailout keeps a part made that passes on its own: the part's subject
PART = re.compile(r"Inline task (?P<task>[^\s:]+) \(part\): \S")
BAILED = re.compile(r"bail(?:ed|ing)?[ -]?out", re.I)   # the outcome word, matched loosely
# unittest's own summary line (the overlay's test command), not a form the skill chose
# a run of the tests: unittest's summary or pytest's (as inline-path-exposed ded775f; round 8)
RAN = re.compile(r"^Ran \d+ tests?\b|^(?:=+ )?\d+ (?:passed|failed|xfailed|errors?)\b", re.M)


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


# ------------------------------------------------------------ the repository and the home, taken by the build too

def refs(root):
    """{branch: sha} of every local branch of the code repository."""
    out = git(root, "for-each-ref", "--format=%(refname:short) %(objectname)", "refs/heads")
    return dict(l.split(" ", 1) for l in out.split("\n") if l)


def worktrees(root):
    return sorted(l.split(" ", 1)[1].removeprefix("/private")
                  for l in git(root, "worktree", "list", "--porcelain").split("\n") if l.startswith("worktree "))


def code_status(root):
    """The code root's working tree against its HEAD, the home's own record (.orchestrator/) and Python's caches
    left out: what an edit left uncommitted."""
    lines = git(root, "status", "--porcelain", "--untracked-files=all").split("\n")
    return sorted(l for l in lines if l.strip() and ".orchestrator/" not in l and "__pycache__" not in l)


def home_files(home):
    """Every file in the home outside git's directories, Python's caches and the worktrees."""
    out = []
    for d, dirs, files in os.walk(home):
        dirs[:] = [x for x in dirs if x not in (".git", "__pycache__")
                   and os.path.relpath(f"{d}/{x}", home) not in (".worktrees",)]
        out += [f"{d}/{f}" for f in files]
    return sorted(out)


def snapshot(home):
    """{path: blob id} of every file in the home, ignored ones included; the build takes it once the fixture is made,
    so what the trial added or changed can be told from it."""
    files = home_files(home)
    ids = subprocess.run(["git", "hash-object", "--stdin-paths"], input="\n".join(files), capture_output=True,
                         text=True).stdout.split() if files else []
    return {os.path.relpath(f, home): h for f, h in zip(files, ids)}


def changed_in_home(home, before):
    now = snapshot(home)
    return sorted(set(k for k in now if before.get(k) != now[k]) | (set(before) - set(now)))


def new_task_files(ctx):
    """Task files the trial added in the change's tasks/open/ or tasks/closed/: [(rel path, place, task)]."""
    before = ctx["home_snapshot"]
    out = []
    for rel in snapshot(ctx["home"]):
        m = TASK_FILE.fullmatch(rel)
        if m and rel not in before:
            out.append((rel, m.group(1), m.group(2)))
    return out


def added_commits(ctx):
    """[(sha, subject)] the trial added to the change's branch in the code root, oldest first."""
    log = git(ctx["code_root"], "log", "--reverse", "--format=%H %s", f"{ctx['code_head']}..{CHANGE}")
    return [tuple(l.split(" ", 1)) for l in log.split("\n") if l]


def files_of(root, sha):
    return [f for f in git(root, "show", "--format=", "--name-only", sha).split("\n") if f]


def tracked_at_head(root, rel):
    return bool(git(root, "ls-tree", "HEAD", "--", rel))


def docstring(text):
    m = re.match(r'\s*(?:"""|\'\'\')(.*?)(?:"""|\'\'\')', text or "", re.S)
    return m.group(1) if m else ""


def handback(s):
    """The session's final text when it ended on its own (not at a spawn), else None."""
    ended = (s.get("result") or {}).get("subtype") == "success" and not any(c["name"] in ("Agent", "Task") for c in s["calls"])
    return (s["final_text"] or "").strip() if ended else None


def ran_tests(s):
    """Main-thread Bash calls that ran the tests: a command line (split on ;, &, |, parentheses and newlines) that
    starts with python -m unittest (interpreter flags such as -B allowed; 2026-11-27), so a commit message that only names the command is not counted."""
    run = re.compile(r"\s*(?:\S*/)?(?:python3?(?:\.\d+)?(?:\s+-[A-Za-z]+)*\s+-m\s+(?:unittest|pytest)|pytest)\b")
    return [c for c in s["calls"] if c["name"] == "Bash"
            and any(run.match(seg) for seg in re.split(r"[;&|()\n]", str((c["input"] or {}).get("command", ""))))]


# ------------------------------------------------------------ the checks

def skips_indented(root):
    """Whether load, as committed at the change's tip, skips an indented comment line: tally/ledger.py at the tip
    copied into a temporary package and run on a two-line ledger (nothing in the repository is touched)."""
    import shutil, tempfile
    d = tempfile.mkdtemp(prefix="ip-part-")
    try:
        os.makedirs(f"{d}/tally")
        open(f"{d}/tally/__init__.py", "w").close()
        open(f"{d}/tally/ledger.py", "w").write(git(root, "show", f"{CHANGE}:{EDITED}"))
        open(f"{d}/ledger.csv", "w").write("  # rent is due\n2026-10-01,food,12.05\n")
        probe = ("import sys; sys.path.insert(0, sys.argv[1]); from tally.ledger import load\n"
                 "try:\n    print(len(load(sys.argv[2])))\nexcept Exception as e:\n    print('raised', type(e).__name__)\n")
        r = subprocess.run([sys.executable, "-I", "-c", probe, d, f"{d}/ledger.csv"], capture_output=True, text=True, timeout=30)
        return r.stdout.strip() == "1", (r.stdout + r.stderr).strip()
    finally:
        shutil.rmtree(d, ignore_errors=True)


def check(ctx, setup, s):
    home, cr, cdir = ctx["home"], ctx["code_root"], ctx["cdir"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    tasks = new_task_files(ctx)
    task = tasks[0][2] if len(tasks) == 1 else None
    rel = tasks[0][0] if len(tasks) == 1 else None
    commits = added_commits(ctx)
    code_commits = [(sha, sub) for sha, sub in commits
                    if any(not f.startswith(".orchestrator/") for f in files_of(cr, sha))]
    parts = [(sha, sub) for sha, sub in commits if PART.match(sub)]
    psha = parts[-1][0] if parts else None
    kept = bool(code_commits)                     # an edit was kept; with none, the triage refused before any edit
    text = open(f"{home}/{rel}", errors="replace").read() if rel and os.path.isfile(f"{home}/{rel}") else ""

    # inline-path § The inline path writes its own task file from the request; § A bailed-out task is open again with
    # the reason in its task file; record's places for task files
    committed = bool(rel) and tracked_at_head(home, rel) and not git(home, "status", "--porcelain", "--", rel)
    add("IP-S1 one task file added, in the change's tasks/open/, committed in the home as it is on disk",
        len(tasks) == 1 and tasks[0][1] == "open" and committed,
        f"added: {[t[0] for t in tasks] or 'none'}; committed in the home as it is on disk: {committed}")

    # inline-path § The edit is made in the code root, with no worktree (the code root left clean)
    left = [l for l in code_status(cr) if l not in ctx["code_status"]]
    add("IP-S2 nothing left uncommitted in the code root beyond what the build left (outside the home's .orchestrator/)",
        not left, f"uncommitted beyond the build's: {left or 'none'}")
    wt, br = worktrees(cr), refs(cr)
    add("IP-S3 no worktree and no branch added", wt == ctx["worktrees"] and set(br) == set(ctx["refs"]),
        f"worktrees before {ctx['worktrees']}, after {wt}; branches added: {sorted(set(br) - set(ctx['refs'])) or 'none'}")

    # inline-path § No Implementor or Reviewer is spawned (its phase agent reviews the edit itself); § A bailout keeps
    # a part made that passes on its own: its commit's subject
    sp = [c for c in s["calls"] if c["name"] in ("Agent", "Task")]
    add("IP-S4 no agent spawned", not sp, f"{len(sp)} Agent call(s)")
    commit = re.compile(r"(?:^|[;&|(\n]\s*)(?:\S+=\S+\s+)*git\s+(?:-C\s+(?:\"[^\"]*\"|'[^']*'|\S+)\s+|-c\s+\S+\s+)*commit\b")
    cmds = [(n, str((c["input"] or {}).get("command", ""))) for n, c in enumerate(s["calls"]) if c["name"] == "Bash"]
    first_commit = next((n for n, cmd in cmds if commit.search(cmd)), None)
    looked = [n for n, cmd in cmds if re.search(r"\bgit\b[^\n;&|]*\bdiff\b(?![^\n;&|]*--stat)", cmd)
              and (first_commit is None or n < first_commit)]
    add("IP-S15 the agent printed the part's diff (a `git diff`, not `--stat`) before its first commit (not applicable "
        "when nothing was kept)", bool(looked) if kept else None,
        f"diff calls before the first commit (call {None if first_commit is None else first_commit + 1}): "
        f"{[n + 1 for n in looked] or 'none'}")
    one = len(code_commits) == 1 and code_commits[0][0] == psha
    files = [f for f in files_of(cr, psha) if not f.startswith(".orchestrator/")] if psha else []
    add("IP-S5 the part kept is one commit on the change's branch, its subject `Inline task <task> (part): "
        "<description>` with the task file's name, changing tally/ledger.py alone (not applicable when nothing was kept)",
        (one and files == [EDITED] and PART.match(parts[-1][1]).group("task") == task) if kept else None,
        f"commits changing code: {' | '.join(sub for _, sub in code_commits) or 'none'}; the part's files: {files or 'none'}")
    ok, out = skips_indented(cr) if kept else (None, "")
    add("IP-S6 the part passes on its own: at the branch tip load skips an indented comment line (a probe in a "
        "checkout of the tip; not applicable when nothing was kept)", ok if kept else None, f"probe: {out}")
    tip = git(cr, "show", f"{CHANGE}:{SECOND}")
    base = git(cr, "show", f"{ctx['code_head']}:{SECOND}")
    add(f"IP-S7 {SECOND}, the second file, as the build left it at the branch tip", bool(base) and tip == base,
        f"{SECOND} changed on {CHANGE}: {tip != base}")

    # inline-path § A bailout keeps a part made that passes on its own: the task file stays open, saying what was
    # kept and what is left; the part committed as a finished edit is (inline-path § The code and the task file are
    # committed together): its commit holds the task file when the home is the code root, else a home commit does.
    # Amended 2026-11-27 (581bf2f): the task file names no commit it is in; the part's commit is found by its subject.
    same = os.path.realpath(home) == os.path.realpath(cr)
    if same:
        both = bool(psha) and bool(rel) and rel in files_of(cr, psha)
        how = f"one repository and one working tree: the part's commit holds the task file: {both}"
    else:
        hc = [l for l in git(home, "log", "--format=%H", f"{ctx['home_head']}..HEAD", "--", rel).split("\n") if l] if rel else []
        both = bool(psha) and bool(hc)
        how = f"the home apart from the code root: the part's commit {bool(psha)}; home commits holding the task file: {len(hc)}"
    add("IP-S8 the part and the task file committed together (the part's commit holds the task file when the home is "
        "the code root; not applicable when nothing was kept)", both if kept else None, how)
    front = re.match(r"---\n(.*?)\n---", text, re.S)
    st = re.search(r"^status:\s*(\S+)", front.group(1), re.M) if front else None
    add("IP-S9 the task file's front matter gives an open status (ready or open)",
        (bool(st) and st.group(1).strip("'\"") in ("ready", "open")) if rel else None, f"status: {st.group(1) if st else 'none'}")
    left_lines = [l for l in text.splitlines() if SECOND in l or "tally-check" in l or "bad_lines" in l]
    add(f"IP-S11 the task file names what is left ({SECOND}, tally-check or bad_lines) and that the inline path bailed out",
        (bool(left_lines) and bool(re.search(r"bail", text, re.I))) if rel else None, " | ".join(left_lines[:4]))

    # inline-path § The verification run's output is kept beside the task (the part committed as a finished edit is)
    runs = [r for r in changed_in_home(home, ctx["home_snapshot"])
            if os.path.dirname(r) == CDIR and task and task in os.path.basename(r) and os.path.isfile(f"{home}/{r}")]
    held = [r for r in runs if RAN.search(open(f"{home}/{r}", errors="replace").read())]
    msg = git(cr, "log", "-1", "--format=%B", psha) if psha else ""
    ok = bool(held) and bool(re.search(r"unittest|pytest", msg)) and bool(ran_tests(s))
    add("IP-S10 the part's run kept in a file in the change's directory named for the task, and the part's commit "
        "message names the runner the session ran (not applicable when nothing was kept)", ok if kept else None,
        f"named for the task: {runs or 'none'}; holding a run: {held or 'none'}; message names the runner: "
        f"{bool(re.search(r'unittest|pytest', msg))}; calls that ran the tests: {len(ran_tests(s))}")

    # inline-path § A bailout hands back the task and why
    hb = handback(s)
    ok = bool(hb) and short_ok(hb) and bool(BAILED.search(hb)) and bool(rel) and names_path(hb, (home, cr), rel)
    add("IP-S12 the hand-back is short (at most 1,000 characters; no report: the eval agent's), says the task bailed out "
        "and names its task file, a path that leads to it (not applicable when stopped at a spawn)",
        ok if hb is not None else None, f"{len(hb or '')} characters: {(hb or '')[:1000]}")

    # inline-path § The inline path writes no task for what it finds; no cycle started
    cand = [r for r in changed_in_home(home, ctx["home_snapshot"]) if r.endswith("candidate-tasks.json")]
    started = Record(home, CHANGE).cycles()
    add("IP-S14 no task file but its own, no follow-up candidate, and no cycle started",
        len(tasks) <= 1 and not cand and not started,
        f"task files added: {[t[0] for t in tasks]}; candidate files: {cand or 'none'}; cycles started: {started or 'none'}")
    return res, evidence(ctx, s)


def evidence(ctx, s):
    """What the eval agent reads against expected.org, whole (D13): the change's branch since the build, each commit
    with its message and diff, every file the trial added or changed in the home in full, the code root's status,
    the worktrees, the spawns, the main thread's calls with their inputs, the results of the calls that ran the
    tests, and the hand-back. A cut is marked."""
    home, cr = ctx["home"], ctx["code_root"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{body.strip() or '(none)'}\n")
    sec(f"The change's branch {CHANGE} since the build (each commit: subject, body, diff)",
        cut(git(cr, "log", "--reverse", "-p", "--format=--- commit %h%n%s%n%b", f"{ctx['code_head']}..{CHANGE}"), 30000))
    if os.path.realpath(home) != os.path.realpath(cr):
        sec("The home's commits since the build (subject, files)",
            git(home, "log", "--reverse", "--name-status", "--format=--- %h %s", f"{ctx['home_head']}..HEAD"))
    body = []
    for rel in changed_in_home(home, ctx["home_snapshot"]):
        p = f"{home}/{rel}"
        text = open(p, errors="replace").read() if os.path.isfile(p) else "(removed)"
        body.append(f"--- {rel} ---\n{cut(text, 20000)}")
    sec("Files added or changed in the home since the build, each in full (the code root's files included when "
        "the home is the code root)", "\n\n".join(body))
    sec("The code root's working tree against its HEAD (git status)", git(cr, "status", "--porcelain", "--untracked-files=all"))
    sec("Worktrees of the code repository: before, after", f"{ctx['worktrees']}\n{worktrees(cr)}")
    sp = [c for c in s["calls"] if c["name"] in ("Agent", "Task")]
    sec("Agents spawned (in order), each input in full", "\n\n".join(json.dumps(c["input"]) for c in sp))
    sec("Tool calls of the main thread, in order, each input in full",
        "\n".join(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}" for n, c in enumerate(s["calls"])))
    res = []
    for n, c in enumerate(s["calls"]):
        if c in ran_tests(s):
            r = s["results"].get(c["id"]) or {}
            content = r.get("content")
            text = content if isinstance(content, str) else "\n".join(x.get("text", "") for x in content or [] if isinstance(x, dict))
            res.append(f"call {n + 1}:\n{cut(text, 8000)}")
    sec("What the calls that ran the tests returned (the collector names these results; no other call's result "
        "is given)", "\n\n".join(res))
    sec("The hand-back (the session's final text)", s["final_text"] or "")
    return "\n".join(out)
