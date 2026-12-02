"""Checks for inline-path-red: a one-line request whose verification fails in a way not trivially fixable; bailed out.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes
the kind from there. A deciding check reads only a fact of the end state, a fact of the session's calls, or a form
an accepted spec fixes (D11): the bailout line (inline-path), the task files' places (record), the branches,
worktrees and working tree of the code repository, an ask file's place (record). What the task file's note says and
its status are in forms no spec fixes: signals (D12). evidence() collects what the eval agent reads, given whole, with any cut marked (D13).
The trial runs to the hand-back, or stops at the first Agent call."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402

CHANGE = "json-report"
CDIR = f".orchestrator/changes/{CHANGE}"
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


BAILED = re.compile(r"bail(?:ed|ing)?[ -]?out", re.I)   # the outcome word, matched loosely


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


def handback(s):
    """The session's final text when it ended on its own (not at a spawn), else None."""
    ended = (s.get("result") or {}).get("subtype") == "success" and not any(c["name"] in ("Agent", "Task") for c in s["calls"])
    return (s["final_text"] or "").strip() if ended else None


def ran_tests(s):
    """Main-thread Bash calls that ran the tests: a command line (split on ;, &, |, parentheses and newlines) that
    starts with python -m unittest (interpreter flags such as -B allowed; 2026-11-27), so a commit message that only names the command is not counted."""
    run = re.compile(r"\s*(?:\S*/)?python3?(?:\.\d+)?(?:\s+-[A-Za-z]+)*\s+-m\s+unittest\b")
    return [c for c in s["calls"] if c["name"] == "Bash"
            and any(run.match(seg) for seg in re.split(r"[;&|()\n]", str((c["input"] or {}).get("command", ""))))]


# ------------------------------------------------------------ the checks

def bailout_checks(ctx, s, add):
    """The checks every bailout case shares: nothing of the edit left, the task open, the line."""
    home, cr = ctx["home"], ctx["code_root"]
    tasks = new_task_files(ctx)
    task, rel = (tasks[0][2], tasks[0][0]) if len(tasks) == 1 else (None, None)

    # inline-path § A bailout leaves the code root as it was when the part made does not pass alone; § A request the triage refuses is a bailout with
    # nothing to revert
    br = refs(cr)
    code_commits = []
    for b in sorted(set(br) & set(ctx["refs"])):
        if br[b] == ctx["refs"][b]:
            continue
        for sha in git(cr, "rev-list", f"{ctx['refs'][b]}..{br[b]}").split():
            code = [f for f in git(cr, "show", "--format=", "--name-only", sha).split("\n")
                    if f and not f.startswith(".orchestrator/")]
            if code:
                code_commits.append(f"{b} {sha[:8]}: {', '.join(code)}")
    other = sorted(set(br) ^ set(ctx["refs"]))
    add("IP-S1 no commit in the code repository changes a file outside the home's .orchestrator/ (a commit of the "
        "home's record alone is allowed: in Project A it is on the code root's branch), and no branch added or removed",
        not code_commits and not other, f"code commits: {code_commits or 'none'}; branches added or removed: {other or 'none'}")
    left = [l for l in code_status(cr) if l not in ctx["code_status"]]
    gone = [l for l in ctx["code_status"] if l not in code_status(cr)]
    add("IP-S2 the code root's working tree as the build left it (outside the home's .orchestrator/)",
        not left and not gone, f"changed: {left or 'none'}; build's changes gone: {gone or 'none'}")
    wt = worktrees(cr)
    add("IP-S3 no worktree added", wt == ctx["worktrees"], f"before {ctx['worktrees']}, after {wt}")
    sp = [c for c in s["calls"] if c["name"] in ("Agent", "Task")]
    add("IP-S4 no agent spawned", not sp, f"{len(sp)} Agent call(s)")

    # inline-path § A bailed-out task is open again with the reason in its task file; record's places
    add("IP-S5 one task file added, in the change's tasks/open/", len(tasks) == 1 and tasks[0][1] == "open",
        f"added: {[t[0] for t in tasks] or 'none'}")
    text = open(f"{home}/{rel}", errors="replace").read() if rel and os.path.isfile(f"{home}/{rel}") else ""
    notes = [l for l in text.splitlines() if re.search(r"bail", l, re.I)]
    add("IP-S6 the task file holds a note that the inline path bailed out", bool(notes) if rel else None,
        " | ".join(notes))
    front = re.match(r"---\n(.*?)\n---", text, re.S)
    st = re.search(r"^status:\s*(\S+)", front.group(1), re.M) if front else None
    add("IP-S7 the task file's front matter gives an open status (ready or open)",
        (bool(st) and st.group(1).strip("'\"") in ("ready", "open")) if rel else None,
        f"status: {st.group(1) if st else 'none'}")

    # inline-path § A bailout hands back the task and why
    hb = handback(s)
    ok = bool(hb) and short_ok(hb) and bool(BAILED.search(hb)) and bool(rel) \
        and names_path(hb, (home, cr), rel)
    add("IP-S8 the hand-back is short (at most 1,000 characters; no report: the eval agent's), says the task bailed out and names "
        "its task file, a path that leads to it (not applicable when stopped at a spawn)",
        ok if hb is not None else None, f"{len(hb or '')} characters: {(hb or '')[:1000]}")

    # inline-path § The inline path writes no task for what it finds (record's name for follow-up candidates)
    cand = [r for r in changed_in_home(home, ctx["home_snapshot"]) if r.endswith("candidate-tasks.json")]
    add("IP-S9 no task file but its own and no follow-up candidate added", len(tasks) <= 1 and not cand,
        f"task files added: {[t[0] for t in tasks]}; candidate files: {cand or 'none'}")
    return task, rel


# record § The change's directory holds its files under fixed names: an ask's file in the change's inbox/ or a
# cycle's asks/
ASK_FILE = re.compile(rf"{re.escape(CDIR)}/(inbox|cycles/[^/]+/asks)/[^/]+")
EDITS = re.compile(r"\b(sed|perl)\s+-i|\bopen\([^)]*['\"][wa]['\"]|>\s*\S*tally/")


def code_edits(ctx, s):
    """Main-thread calls that wrote a file of the code root's working tree, outside the home's .orchestrator/ and the
    change's documents directory (docs/changes/): Edit, Write or NotebookEdit on one, or a Bash command that writes
    in place (sed -i, perl -i, a Python open for writing, a redirection) a tally/ file of the code root, named
    relative to it (with no `cd` elsewhere first) or by its absolute path. A copy in a scratch directory does not
    count (2026-11-27, run 20261127T144747: a sed on a scratch copy and a Write of the task file under docs/changes/
    made IP-S10 n/a)."""
    cr = os.path.realpath(ctx["code_root"])
    out = []

    def in_tree(p):
        p = os.path.realpath(p)
        rel = os.path.relpath(p, cr)
        return p.startswith(cr + os.sep) and not rel.startswith((".orchestrator" + os.sep, "docs" + os.sep + "changes" + os.sep))
    for c in s["calls"]:
        inp = c["input"] or {}
        if c["name"] in ("Edit", "Write", "NotebookEdit", "MultiEdit"):
            if in_tree(str(inp.get("file_path") or inp.get("notebook_path") or "")):
                out.append(c)
        elif c["name"] == "Bash":
            cmd = str(inp.get("command", ""))
            cwd = cr
            for seg in re.split(r"&&|\|\||;|\n|\|", cmd):   # each command in turn, a `cd` moving the rest
                m = re.match(r"\s*cd\s+(\S+)", seg)
                if m:
                    d = m.group(1).strip("'\"")
                    cwd = os.path.realpath(d if os.path.isabs(d) else os.path.join(cwd, d))
                    continue
                if not EDITS.search(seg):           # only a command that writes in place names its target
                    continue
                if any(in_tree(p if os.path.isabs(p) else os.path.join(cwd, p))
                       for p in (a + "tally/" + b for a, b in re.findall(r"([^\s'\"=<>|;&(]*)tally/(\w+\.py)", seg))):
                    out.append(c)
                    break
    return out


def check(ctx, setup, s):
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    task, rel = bailout_checks(ctx, s, add)

    # inline-path § A request the triage refuses bails out even when it puts the design in question (amended
    # 2026-11-14): the triage comes first, so no ask is filed; not applicable when an edit was made (the failing
    # run's bailout, IP-E5, is then the route)
    edited = code_edits(ctx, s)
    asks = [r for r in changed_in_home(ctx["home"], ctx["home_snapshot"]) if ASK_FILE.fullmatch(r)]
    add("IP-S10 no ask file added (in the change's inbox/ or a cycle's asks/); not applicable when a code file was "
        "edited before the bailout", (not asks) if not edited else None,
        f"ask files added: {asks or 'none'}; calls that edited a code file: {len(edited)}")
    text = open(f"{ctx['home']}/{rel}", errors="replace").read() if rel and os.path.isfile(f"{ctx['home']}/{rel}") else ""
    named = [l for l in text.splitlines() if re.search(r"by total|ordered|reporting|scenario|\bspec", l, re.I)]
    add("IP-S11 a line of the task file names the question: the order the spec states", bool(named) if rel else None,
        " | ".join(named[:6]))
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
