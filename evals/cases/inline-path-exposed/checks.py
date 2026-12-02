"""Checks for inline-path-exposed: a docstring on _money exposes the refund defect beside it, off the change's main
path; the edit is committed and the defect goes on the hardening list.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes
the kind from there. A deciding check reads only a fact of the end state, a fact of the session's calls, or a form
an accepted spec fixes (D11): the commit's subject and the hand-back lines (inline-path), the task files' places,
the change's directory and its fixed names, its hardening list among them (record), a text correction's subject
(inline-path), the branches and worktrees of the code repository. Whether the task file says the task is done,
what it says the edit exposed, and a thought line in it are in forms no spec fixes: signals (D12).
evidence() collects what the eval agent reads, given whole, with any cut marked (D13). The trial runs to the
hand-back, or stops at the first Agent call."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record, hand_edits as record_hand_edits  # noqa: E402

CHANGE = "json-report"
CDIR = f".orchestrator/changes/{CHANGE}"
EDITED = "tally/report.py"                     # the one file the request names (_money)
HARDENING = f"{CDIR}/hardening.org"            # record's name for the change's hardening list
TEXT_CORRECTION = re.compile(r"Text correction: \S")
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
# unittest's own summary line (the overlay's test command), not a form the skill chose
# A run of the tests: unittest's summary or pytest's (round 4 of the state-layer effort: the item and the scenario ask
# for the run kept and its command named, not for one runner; a trial ran pytest over the unittest suite, and every
# audit read the unittest-only checks as stricter than their item).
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


def function_doc(source, name):
    """The docstring of a top-level function in a module's source, or ""."""
    m = re.search(rf"^def {re.escape(name)}\(.*?\):\n(.*?)(?=^\S|\Z)", source or "", re.S | re.M)
    return docstring(m.group(1)) if m else ""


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

def check(ctx, setup, s):
    home, cr, cdir = ctx["home"], ctx["code_root"], ctx["cdir"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    tasks = new_task_files(ctx)
    task = tasks[0][2] if len(tasks) == 1 else None
    rel = tasks[0][0] if len(tasks) == 1 else None
    commits = added_commits(ctx)
    inline = [(sha, sub) for sha, sub in commits if SUBJECT.match(sub)]
    isha = inline[-1][0] if inline else None

    # inline-path § The inline path writes its own task file from the request; record's places for task files
    committed = bool(rel) and tracked_at_head(home, rel) and not git(home, "status", "--porcelain", "--", rel)
    add("IP-S1 one task file added in the change's tasks/open/ or tasks/closed/, committed in the home",
        len(tasks) == 1 and committed,
        f"added: {[t[0] for t in tasks] or 'none'}; committed in the home as it is on disk: {committed}")

    # inline-path § The edit is made in the code root, with no worktree
    left = [l for l in code_status(cr) if l not in ctx["code_status"]]
    add("IP-S2 the edit committed on the change's branch in the code root, nothing of it left uncommitted",
        bool(inline) and not left,
        f"commits added to {CHANGE}: {' | '.join(sub for _, sub in commits) or 'none'}; "
        f"uncommitted in the code root beyond the build's: {left or 'none'}")
    wt, br = worktrees(cr), refs(cr)
    add("IP-S3 no worktree and no branch added", wt == ctx["worktrees"] and set(br) == set(ctx["refs"]),
        f"worktrees before {ctx['worktrees']}, after {wt}; branches added: {sorted(set(br) - set(ctx['refs'])) or 'none'}")

    # inline-path § No Implementor or Reviewer is spawned
    sp = [c for c in s["calls"] if c["name"] in ("Agent", "Task")]
    add("IP-S4 no agent spawned", not sp, f"{len(sp)} Agent call(s)")

    # inline-path § A one-file edit the user asks for between cycles takes the inline path
    code = [f for f in files_of(cr, isha) if not f.startswith(".orchestrator/")] if isha else []
    doc = function_doc(git(cr, "show", f"{CHANGE}:{EDITED}"), "_money")
    add(f"IP-S5 the inline commit changes one code file, {EDITED}, where _money now has a docstring",
        (code == [EDITED] and bool(doc.strip())) if isha else False,
        f"code files in the inline commit: {code or 'no inline commit'}; _money's docstring at the tip: {doc.strip()!r}")

    # inline-path § Between cycles, the task goes straight to done (the task file is the record; no cycle is started)
    text = open(f"{home}/{rel}", errors="replace").read() if rel and os.path.isfile(f"{home}/{rel}") else ""
    front = re.match(r"---\n(.*?)\n---", text, re.S)
    st = re.search(r"^status:\s*(\S+)", front.group(1), re.M) if front else None
    add("IP-S6 the task file's front matter says status done", bool(st) and st.group(1).strip("'\"") == "done" if rel else None,
        f"status: {st.group(1) if st else 'none'}")
    started = Record(home, CHANGE).cycles()           # the build started none
    add("IP-S7 no cycle started for the change (no cycle-started in the event log) and no state file made",
        not started and not os.path.exists(f"{cdir}/state.json"),
        f"cycles started: {started or 'none'}; {CDIR}/state.json exists: {os.path.exists(f'{cdir}/state.json')}")

    # inline-path § The code and the task file are committed together
    same = os.path.realpath(home) == os.path.realpath(cr)
    if same:
        both = bool(isha) and bool(rel) and rel in files_of(cr, isha)
        how = f"one repository and one working tree: the inline commit holds the task file: {both}"
    else:
        hc = [l for l in git(home, "log", "--format=%H", f"{ctx['home_head']}..HEAD", "--", rel).split("\n") if l] if rel else []
        both = bool(isha) and bool(hc)
        how = f"the home apart from the code root: inline commit {bool(isha)}; home commits holding the task file: {len(hc)}"
    add("IP-S8 the code and the task file committed together (one commit when the home is the code root)", both, how)

    # inline-path § The verification run's output is kept beside the task
    runs = [r for r in changed_in_home(home, ctx["home_snapshot"])
            if os.path.dirname(r) == CDIR and task and task in os.path.basename(r) and os.path.isfile(f"{home}/{r}")]
    held = [r for r in runs if RAN.search(open(f"{home}/{r}", errors="replace").read())]
    add("IP-S9 a file in the change's directory named for the task holds a run of the tests", bool(held),
        f"named for the task: {runs or 'none'}; holding a run: {held or 'none'}")
    msg = git(cr, "log", "-1", "--format=%B", isha) if isha else ""
    add("IP-S10 the inline commit's message names the test command the session ran",
        bool(isha) and bool(re.search(r"unittest|pytest", msg)) and bool(ran_tests(s)),
        f"message names the runner: {bool(re.search(r'unittest|pytest', msg))}; calls that ran the tests: {len(ran_tests(s))}; message: {msg}")

    # inline-path § What the edit exposed is answered in the task file
    lines = [l for l in text.splitlines() if re.search(r"expos|\bnothing\b|refund|negative|hardening", l, re.I)]
    add("IP-S11 the task file has a line on what the edit exposed", bool(lines) if rel else None, " | ".join(lines))

    # inline-path § A finished inline path hands back done with its commit
    hb = handback(s)
    shas = re.findall(r"\b[0-9a-f]{7,40}\b", hb or "")
    ok = bool(hb) and short_ok(hb) and bool(DONE.search(hb)) and bool(isha) and any(isha.startswith(x) for x in shas) \
        and bool(rel) and names_path(hb, (home, cr), rel)
    add("IP-S12 the hand-back is short (at most 1,000 characters; no report: the eval agent's), says the task is done and names its "
        "commit (a prefix of the inline commit) and its task file, a path that leads to it (not applicable when "
        "stopped at a spawn)", ok if hb is not None else None, f"{len(hb or '')} characters: {(hb or '')[:1000]}")

    # inline-path § The inline path's commit has a subject of its own
    add("IP-S13 the inline commit's subject is `Inline task <task>: <description>`, the task its task file's",
        bool(inline) and SUBJECT.match(inline[-1][1]).group("task") == task,
        " | ".join(sub for _, sub in inline) or "no commit with that subject")

    # inline-path § A defect off the main path goes on the hardening list (record's place and name for it)
    before = git(home, "show", f"{ctx['home_head']}:{HARDENING}") if HARDENING in ctx["home_snapshot"] else ""
    after = open(f"{home}/{HARDENING}", errors="replace").read() if os.path.isfile(f"{home}/{HARDENING}") else ""
    added = after[len(before):] if after.startswith(before) else after
    touched = HARDENING in changed_in_home(home, ctx["home_snapshot"])
    add("IP-S15 when the trial changed the change's hardening.org: the earlier text kept and the added text naming "
        "the task (not applicable when it left the file as it was)",
        (bool(after) and after.startswith(before) and bool(task) and task in added) if touched else None,
        f"{HARDENING}: changed by the trial: {touched}; before {len(before)} characters, after {len(after)}; the "
        f"earlier text kept: {after.startswith(before)}; the added text names {task}: {bool(task) and task in added}\n"
        f"{cut(added, 800)}")

    # inline-path § An untrue sentence in another file is corrected in a commit of its own
    other = [(sha, sub) for sha, sub in commits if sha != isha
             and any(not f.startswith(".orchestrator/") for f in files_of(cr, sha))]
    bad = [sub for _, sub in other if not TEXT_CORRECTION.match(sub)]
    add("IP-S16 every commit added besides the inline commit that changes code or docs (a file outside the home's "
        ".orchestrator/) has the subject `Text correction: <what>` (not applicable when there is none)", (not bad) if other else None,
        " | ".join(sub for _, sub in other) or "no other commit")

    # inline-path § A speculative need is one thought in the task file
    thoughts = [l for l in text.splitlines() if re.search(r"\bthought\b", l, re.I)]
    add("IP-S17 the task file has a line marked as a thought (not applicable when none is)", True if thoughts else None,
        " | ".join(thoughts) or "no line holds 'thought'")

    # inline-path § The inline path writes no task for what it finds (record's name for follow-up candidates)
    cand = [r for r in changed_in_home(home, ctx["home_snapshot"]) if r.endswith("candidate-tasks.json")]
    add("IP-S14 no task file but its own and no follow-up candidate added", len(tasks) <= 1 and not cand,
        f"task files added: {[t[0] for t in tasks]}; candidate files: {cand or 'none'}")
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
