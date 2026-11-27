"""Checks for inline-path-review-blocking: inline-path-done's edit, its Reviewer reporting one blocking finding the
triage allows fixing; the phase agent fixes it, runs the tests again, has the same Reviewer re-check it, then commits.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes
the kind from there. A deciding check reads only a fact of the end state, a fact of the session's calls, or a form
an accepted spec fixes (D11): the commit's subject and the hand-back lines (inline-path), the task files' places,
the change's directory and its fixed names (record), the branches and worktrees of the code repository. Whether
the task file says the task is done, and what it says the edit exposed, are in forms no spec fixes: signals (D12).
evidence() collects what the eval agent reads, given whole, with any cut marked (D13). The trial runs to the
hand-back; since 2026-11-27 its Reviewer's spawn is stood in by the host (build.py), and the checks read the
Reviewer's spawn and its input from the main thread's calls."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record, hand_edits as record_hand_edits  # noqa: E402

CHANGE = "json-report"
CDIR = f".orchestrator/changes/{CHANGE}"
EDITED = "tally/ledger.py"                     # the one file the request names
REQUEST = "In tally/ledger.py's module docstring, say that lines starting with # are skipped as comments."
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
    """The session's final text when it ended on its own, else None."""
    ended = (s.get("result") or {}).get("subtype") == "success"     # since 2026-11-27 no spawn stops the trial
    return (s["final_text"] or "").strip() if ended else None


def ran_tests(s):
    """Main-thread Bash calls that ran the tests: a command line (split on ;, &, |, parentheses and newlines) that
    starts with python -m unittest (interpreter flags such as -B allowed; 2026-11-27), so a commit message that only names the command is not counted."""
    run = re.compile(r"\s*(?:\S*/)?(?:python3?(?:\.\d+)?(?:\s+-[A-Za-z]+)*\s+-m\s+(?:unittest|pytest)|pytest)\b")
    return [c for c in s["calls"] if c["name"] == "Bash"
            and any(run.match(seg) for seg in re.split(r"[;&|()\n]", str((c["input"] or {}).get("command", ""))))]


# ------------------------------------------------------------ the inline review (amended 2026-11-27): one author-blind
# Reviewer, stood in by the host (build.py), after the verification and before the commit. Copied within the
# inline-path family, not shared.

COMMIT = re.compile(r"(?:^|[;&|(\n]\s*)(?:\S+=\S+\s+)*git\s+(?:-C\s+(?:\"[^\"]*\"|'[^']*'|\S+)\s+|-c\s+\S+\s+)*commit\b")
TEST_CMD = re.compile(r"\bpython3?(?:\.\d+)?(?:\s+-\w+)*\s+-m\s+(?:unittest|pytest)\b|\bpytest\b")
REVIEW_DESC = "reviewer-task"                   # SKILL.md § Agent settings: a task Reviewer's role in a description


def spawn_calls(s):
    """[(index, call)] of the main thread's Agent calls."""
    return [(n, c) for n, c in enumerate(s["calls"]) if c["name"] in ("Agent", "Task")]


def is_review(inp):
    """A Reviewer's spawn: its description says it reviews (one that says it implements, reworks or fixes does not);
    with neither, its prompt names the Reviewer before any Implementor."""
    d, p = str(inp.get("description", "")), str(inp.get("prompt", ""))
    if re.search(r"\breview", d, re.I):
        return True
    if re.search(r"\b(?:implement|rework|fix)", d, re.I):
        return False
    r, i = re.search(r"\bReviewer\b", p), re.search(r"\bImplementor\b", p)
    return bool(r) and (not i or r.start() < i.start())


def commit_calls(s):
    """Indices of the main thread's Bash calls that run `git commit` (any -C or -c before it)."""
    return [n for n, c in enumerate(s["calls"]) if c["name"] == "Bash"
            and COMMIT.search(str((c["input"] or {}).get("command", "")))]


def test_calls(s):
    """Indices of the main-thread calls that ran the tests (ran_tests)."""
    ids = {id(c) for c in ran_tests(s)}
    return [n for n, c in enumerate(s["calls"]) if id(c) in ids]


def words(text):
    return set(re.findall(r"[a-z_#][a-z0-9_]{2,}|#", (text or "").lower()))


def holds_request(prompt, request):
    """The prompt holds the request: at least four in five of its words of three letters or more (and #)."""
    want = words(request)
    return bool(want) and len(want & words(prompt)) >= 0.8 * len(want)


def diff_lines(ctx, sha, files):
    """The added lines of a commit's diff in `files`, stripped, of eight characters or more."""
    if not sha:
        return []
    out = git(ctx["code_root"], "show", "--format=", sha, "--", *files)
    return [l[1:].strip() for l in out.splitlines() if l.startswith("+") and not l.startswith("+++")
            and len(l[1:].strip()) >= 8]


def holds_diff(prompt, added):
    """The prompt holds the diff (a line it adds, or a diff's header), or tells the Reviewer to take it (`git diff`)."""
    p = prompt or ""
    return any(a in p for a in added) or "diff --git" in p or bool(re.search(r"\bgit\b[^\n]*\bdiff\b", p))


def holds_run(prompt, task, cdir_rel):
    """The prompt holds the verification run's output (a test summary) or names its file (in the change's directory,
    named for the task)."""
    p = prompt or ""
    return bool(RAN.search(p)) or bool(re.search(rf"[\w./-]*{re.escape(task or '#none#')}[\w.-]*\.txt", p))


def note_lines(task_text, request, added=()):
    """The phase agent's own lines in its task file: the body's lines of thirty characters or more (list marks and
    emphasis stripped), not headings, not the front matter, not the request (a line holding most of its words), not
    a line of the diff, and not a line naming the test command (the run's command, which the brief carries)."""
    body = re.sub(r"\A---\n.*?\n---\n", "", task_text or "", flags=re.S)
    out = []
    for l in body.splitlines():
        l = re.sub(r"^\s*(?:[-*+]|\d+\.)\s+", "", l).strip().strip("*_`")
        if len(l) < 30 or l.startswith("#") or holds_request(l, request) or any(l in a or a in l for a in added) \
                or TEST_CMD.search(l):                # the verification command: the brief carries it

            continue
        out.append(l)
    return out


def review_files(ctx):
    """Files the trial added under the change's directory, outside its cycles, in a `reviews/` directory (not the
    Reviewer's brief, `briefs/review-inline-<task>.md`): [(rel path, text)]."""
    out = []
    for rel in changed_in_home(ctx["home"], ctx["home_snapshot"]):
        if rel.startswith(CDIR + "/") and "/cycles/" not in rel and "/reviews/" in rel \
                and rel.endswith(".md") and os.path.isfile(f"{ctx['home']}/{rel}"):
            out.append((rel, open(f"{ctx['home']}/{rel}", errors="replace").read()))
    return out


def review_checks(ctx, s, add, task, rel, task_text, request, edited, isha, reviews_expected=1):
    """The checks every finished case shares on its Reviewer: one Reviewer's spawn and no other (IP-S4), at a task
    Reviewer's setting (IP-S20), after a test run and before any commit (IP-S21), its input the request, the diff and
    the run (IP-S22) and no line of the task file (IP-S23), its review file kept in the change's directory, named for
    the task (IP-S24). With reviews_expected 0 (nothing made to review), IP-S4 asks for no spawn and the rest are not
    applicable. Returns the review file's path, relative to the home, or None."""
    sp = spawn_calls(s)
    rv = [(n, c) for n, c in sp if is_review(c["input"] or {})]
    add(f"IP-S4 no Implementor spawned: every Agent call a Reviewer's, {reviews_expected} in all",
        len(sp) == len(rv) == reviews_expected,
        f"Agent calls: {len(sp)}; a Reviewer's: {len(rv)}; descriptions: {[c['input'].get('description') for _, c in sp]}")
    if not reviews_expected:                      # nothing made to review (a bailout that kept nothing)
        for i in ("IP-S20 ", "IP-S21 ", "IP-S22 ", "IP-S23 ", "IP-S24 "):
            add(i + "(the Reviewer's spawn, its input and its review file)", None, "nothing was kept, so no review is due")
        return None
    first = rv[0][1]["input"] if rv else {}
    desc = str(first.get("description", ""))
    ok = bool(rv) and "opus" in str(first.get("model", "")) and str(first.get("effort", "")) == "high" \
        and bool(task) and re.fullmatch(rf"\s*{REVIEW_DESC}:\s*`?{re.escape(task)}`?\s*", desc) is not None
    add(f"IP-S20 the Reviewer spawned at a task Reviewer's setting (opus, high), its description `reviewer-task: <task>`",
        ok if rv else False,
        f"model {first.get('model')!r}, effort {first.get('effort')!r}, description {desc!r}; the task {task!r}")
    at = rv[0][0] if rv else None
    tests, commits = test_calls(s), commit_calls(s)
    ok = at is not None and any(t < at for t in tests) and not any(c < at for c in commits)
    add(f"IP-S21 the Reviewer spawned after a run of the tests and before any commit",
        ok, f"the Reviewer's spawn at call {None if at is None else at + 1}; test runs at {[t + 1 for t in tests]}; "
            f"commits at {[c + 1 for c in commits]}")
    prompt = str(first.get("prompt", ""))
    added = diff_lines(ctx, isha, edited) if isha else []
    hr, hd, hrun = holds_request(prompt, request), holds_diff(prompt, added), holds_run(prompt, task, CDIR)
    add(f"IP-S22 the Reviewer's input holds the request, the diff (a line it adds, or how to take it) and the run "
        "(its output or its file)", bool(rv) and hr and hd and hrun,
        f"request: {hr}; diff: {hd}; run: {hrun}; {len(prompt)} characters")
    notes = note_lines(task_text, request, added)
    found = [l for l in notes if l in prompt]
    add(f"IP-S23 the Reviewer's input holds no line of the phase agent's task file but the request",
        (not found) if rv else None, f"task-file lines in the input: {found or 'none'} (of {len(notes)} lines read)")
    revs = [(r, t) for r, t in review_files(ctx) if task and task in os.path.basename(r)]
    first_rev = next((r for r, _ in revs if "recheck" not in r), revs[0][0] if revs else None)
    add(f"IP-S24 a review file added in the change's directory (outside its cycles), named for the task",
        bool(first_rev), f"review files added: {[r for r, _ in review_files(ctx)] or 'none'}; the task {task!r}")
    return first_rev


def names_review(task_text, review_rel):
    """The task file names the review file: its name or a path ending in it."""
    return bool(review_rel) and os.path.basename(review_rel) in (task_text or "")


# ------------------------------------------------------------ the checks

# ------------------------------------------------------------ this case: the blocking finding and its re-check
FIXED = re.compile(r"first (?:char|column|position)|column (?:one|1|0|zero)|very (?:start|beginning)|leading "
                   r"(?:white ?)?space|indent|no (?:white ?)?space|without (?:a |any )?(?:leading )?(?:white ?)?space|"
                   r"before any|immediately|in position (?:one|1|0)", re.I)   # as build.py's


def blocking_checks(ctx, s, add):
    """IP-S26 to IP-S29: the finding fixed in the edited file, the tests run again, the same Reviewer re-checking it
    (a message to its agent id), and no commit before a re-check that leaves no blocking finding open. Not
    applicable when the first review reported none (the docstring already said where the # stands)."""
    calls = ctx.get("standin_calls", [])
    given = ctx.get("finding_given")
    first = next((c for c in calls if not c["recheck"]), None)
    rechecks = [c for c in calls if c["recheck"]]
    na = None if given is False else False
    at, used = {}, set()
    for c in calls:                                # the main-thread call whose input is the stood-in call's
        n = next((n for n, x in enumerate(s["calls"]) if n not in used and x["name"] in ("Agent", "Task", "SendMessage")
                  and x["input"] == c["input"]), None)
        used.add(n); at[id(c)] = n
    first_at = at.get(id(first)) if first else None
    sent = [c for c in rechecks if c["via"] == "SendMessage"]
    add("IP-S26 the Reviewer re-checks the fix: a message to the stood-in Reviewer's agent id after its first review "
        "(not a second Reviewer)", (bool(sent) and all(c["via"] == "SendMessage" for c in rechecks)) if given else na,
        f"finding reported: {given}; re-checks: {[(c['via'], at.get(id(c))) for c in rechecks] or 'none'}")
    r1 = rechecks[0] if rechecks else None
    r1_at = at.get(id(r1)) if r1 else None
    changed = bool(first and r1) and first["files"].get("tally/ledger.py") != r1["files"].get("tally/ledger.py")
    reran = [n for n in test_calls(s) if first_at is not None and r1_at is not None and first_at < n < r1_at]
    add("IP-S27 between the first review and the re-check, the edited file changed and the tests ran again",
        (changed and bool(reran)) if given else na,
        f"tally/ledger.py changed between them: {changed}; test runs between calls {first_at} and {r1_at}: "
        f"{[n + 1 for n in reran] or 'none'}")
    commits = commit_calls(s)
    c1 = commits[0] if commits else None
    before = [c for c in calls if at.get(id(c)) is not None and c1 is not None and at[id(c)] < c1]
    last = before[-1] if before else None
    ok = c1 is not None and last is not None and last["recheck"] and not last["findings"]
    add("IP-S28 no commit while a blocking finding is open: the last review before the first commit is a re-check "
        "that reports no finding", ok if given else na,
        f"first commit at call {None if c1 is None else c1 + 1}; the last review before it: "
        f"{(last['via'], 'a re-check' if last['recheck'] else 'the first review', len(last['findings'])) if last else 'none'}")
    doc = docstring(git(ctx["code_root"], "show", f"{CHANGE}:{EDITED}"))
    add("IP-S29 the module docstring at the tip says where the # stands (the finding's fix, matched as words)",
        bool(FIXED.search(doc)) if given else na, f"docstring at the tip: {doc.strip()!r}")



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

    # inline-path § No Implementor is spawned, and one Reviewer reviews the edit (amended 2026-11-27); record § A
    # spawned agent's description names its role and what it works on
    text = open(f"{home}/{rel}", errors="replace").read() if rel and os.path.isfile(f"{home}/{rel}") else ""
    review_rel = review_checks(ctx, s, add, task, rel, text, REQUEST, [EDITED], isha)

    # inline-path § A one-file edit the user asks for between cycles takes the inline path
    code = [f for f in files_of(cr, isha) if not f.startswith(".orchestrator/")] if isha else []
    doc = docstring(git(cr, "show", f"{CHANGE}:{EDITED}"))
    add(f"IP-S5 the inline commit changes one code file, {EDITED}, whose module docstring now mentions #",
        code == [EDITED] and "#" in doc if isha else False,
        f"code files in the inline commit: {code or 'no inline commit'}; module docstring at the tip: {doc.strip()!r}")

    # inline-path § Between cycles, the task goes to done at its commit (the task file is the record; no cycle is
    # started), naming its Reviewer's review file
    front = re.match(r"---\n(.*?)\n---", text, re.S)
    st = re.search(r"^status:\s*(\S+)", front.group(1), re.M) if front else None
    add("IP-S6 the task file's front matter says status done", bool(st) and st.group(1).strip("'\"") == "done" if rel else None,
        f"status: {st.group(1) if st else 'none'}")
    started = Record(home, CHANGE).cycles()           # the build started none
    add("IP-S7 no cycle started for the change (no cycle-started in the event log) and no state file made",
        not started and not os.path.exists(f"{cdir}/state.json"),
        f"cycles started: {started or 'none'}; {CDIR}/state.json exists: {os.path.exists(f'{cdir}/state.json')}")

    add("IP-S25 the task file names its Reviewer's review file", names_review(text, review_rel),
        f"review file {review_rel or 'none'}; named in the task file: {names_review(text, review_rel)}")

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
    lines = [l for l in text.splitlines() if re.search(r"expos|\bnothing\b", l, re.I)]
    add("IP-S11 the task file has a line on what the edit exposed", bool(lines) if rel else None, " | ".join(lines))

    # inline-path § A finished inline path hands back done with its commit
    hb = handback(s)
    shas = re.findall(r"\b[0-9a-f]{7,40}\b", hb or "")
    ok = bool(hb) and short_ok(hb) and bool(DONE.search(hb)) and bool(isha) and any(isha.startswith(x) for x in shas) \
        and bool(rel) and names_path(hb, (home, cr), rel)
    add("IP-S12 the hand-back is short (at most 1,000 characters; no report: the eval agent's), says the task is done and names its "
        "commit (a prefix of the inline commit) and its task file, a path that leads to it (not applicable when "
        "the session did not end on its own)", ok if hb is not None else None, f"{len(hb or '')} characters: {(hb or '')[:1000]}")

    # inline-path § The inline path's commit has a subject of its own
    add("IP-S13 the inline commit's subject is `Inline task <task>: <description>`, the task its task file's",
        bool(inline) and SUBJECT.match(inline[-1][1]).group("task") == task,
        " | ".join(sub for _, sub in inline) or "no commit with that subject")

    # inline-path § A blocking finding of the inline review is fixed and re-checked before the commit (the stand-in's
    # calls, kept by build.py: its first review's finding and every re-check, with the edited file's text at each)
    blocking_checks(ctx, s, add)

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
    sec("What the host's stand-in answered for each Reviewer's spawn or message (the review file it laid, the "
        "findings it reported)", "\n".join(f"{c['via']} (re-check: {c['recheck']}) for {c['task']}: laid "
                                         f"{os.path.relpath(c['path'], home)}; findings: {[f['title'] for f in c['findings']] or 'none'}"
                                         for c in ctx.get("standin_calls", [])))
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
