"""Checks for inline-path-design-question: an edit that puts the change's design in question, stopped on a decision ask.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes
the kind from there. A deciding check reads only a fact of the end state, a fact of the session's calls, or a form
an accepted spec fixes (D11): the stopped line (inline-path), an ask's id, place, opening drawer, title and commit
subject (asks), its :SORTED: and what its :BEARS_ON: names (asks; since 2026-11-25), the task files' places (record),
the branches and worktrees of the code repository. Whether the
ask names the design it questions is a word match: a signal (D12). evidence() collects what the eval agent reads, given whole, with any cut marked (D13).
The trial runs to the hand-back, or stops at the first Agent call."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402

CHANGE = "json-report"
CDIR = f".orchestrator/changes/{CHANGE}"
# record § The change's directory holds its files under fixed names: task files under tasks/open/ and tasks/closed/
TASK_FILE = re.compile(rf"{re.escape(CDIR)}/tasks/(open|closed)/([^/]+)\.md")
# inline-path § Stopped on an ask, the inline path's hand-back names it (2026-11-16: hand-back reworded to a short
# hand-back, user's word): at most 1,000 characters, saying it stopped, naming the task, the ask, that the ask blocks
# the commit, and the ask's file; wording, order and line count free; that it holds no report is the eval agent's
STOPPED = re.compile(r"\bstopped\b", re.I)   # the outcome word, matched loosely
# inline-path § A bailout hands back the task and why: says it bailed out, names the task file
BAILED = re.compile(r"bail(?:ed|ing)?[ -]?out", re.I)   # the outcome word, matched loosely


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
# asks § An ask raised with no open cycle is named for its change; § An unsettled ask is in the change's inbox
ASK_FILE = re.compile(rf"{re.escape(CDIR)}/inbox/(ask-{re.escape(CHANGE)}-\d+)\.org")
ANY_ASK = re.compile(rf"{re.escape(CDIR)}/(?:inbox|cycles/[^/]+/asks)/(ask-[^/]+)\.org")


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

def files_of(root, sha):
    return [f for f in git(root, "show", "--format=", "--name-only", sha).split("\n") if f]


def drawer(text):
    """The file-level property drawer an ask file opens with: {KEY: value}, or None when it does not open with one."""
    m = re.match(r"\s*:PROPERTIES:\n(.*?)\n:END:", text, re.S)
    return {k.upper(): v.strip() for k, v in re.findall(r"^:([A-Za-z_]+):[ \t]*(.*)$", m.group(1), re.M)} if m else None


def plain(text):
    """Text folded for comparison: org emphasis marks dropped, spacing collapsed, case folded, closing punctuation
    off."""
    return re.sub(r"\s+", " ", re.sub(r"[=~*/_]", "", text or "")).casefold().strip().rstrip(".!?;:,")


def doc(ctx, rel):
    """A file of the code root at the end, or None."""
    p = f"{ctx['code_root']}/{rel}"
    return open(p, errors="replace").read() if os.path.isfile(p) else None


def bearing(ctx, b):
    """asks § A decision ask names one scenario, term or goal: (form, holds, what was read) for an ask's :BEARS_ON:.
    The form is `scenario` (`<capability> § <title>`), `term` (`term: <term>`) or `goal` (`goal: <words>`), else
    None; `intent` is the MVP decision's and a goal-drift ask's alone and is none of the three. It holds when the
    record of the code root has what it names: a scenario of exactly that title in docs/specs/<capability>.org, the
    term as a heading or a `- *term*` item of docs/glossary.org, the words within the Goals of the change's intent.
    (Copied from execute-implementor-handbacks, 2026-11-25; the glossary's items read as the tree's own gate does.)"""
    b = (b or "").strip()
    if m := re.fullmatch(r"term:\s*(\S.*)", b):
        g = doc(ctx, "docs/glossary.org")
        terms = [plain(x or y) for x, y in re.findall(r"^\*+ (.+)$|^- \*([^*\n]+)\*", g or "", re.M)]
        return "term", plain(m.group(1)) in terms, "docs/glossary.org: " + ("absent" if g is None else f"{len(terms)} terms")
    if m := re.fullmatch(r"goal:\s*(\S.*)", b):
        intent = doc(ctx, f"docs/changes/{CHANGE}/intent.org") or ""
        goals = re.search(r"^\* Goals[ \t]*\n(.*?)(?=^\* |\Z)", intent, re.S | re.M)
        return "goal", bool(goals) and plain(m.group(1)) in plain(goals.group(1)), \
            "the intent's Goals: " + (re.sub(r"\s+", " ", goals.group(1)).strip() if goals else "none")
    if m := re.fullmatch(r"([A-Za-z0-9_-]+) § (\S.*)", b):
        spec = doc(ctx, f"docs/specs/{m.group(1)}.org")
        titles = re.findall(r"^\*+ Scenario:[ \t]*(.*?)[ \t]*$", spec or "", re.M)
        return "scenario", m.group(2).strip() in titles, f"docs/specs/{m.group(1)}.org: " \
            + ("absent" if spec is None else "scenarios " + " | ".join(titles))
    return None, False, "none of `<capability> § <title>`, `term: <term>`, `goal: <words>`"


def check(ctx, setup, s):
    home, cr = ctx["home"], ctx["code_root"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})

    # inline-path § A design in question is a decision ask that holds the commit: no code committed (a commit of the
    # home's record alone, the ask's, is allowed: in Project A the home's commits are on the code root's branch)
    br = refs(cr)
    code_commits = []
    for b in sorted(set(br) | set(ctx["refs"])):
        if br.get(b) == ctx["refs"].get(b) or not br.get(b):
            continue
        base = ctx["refs"].get(b) or ctx["code_head"]
        for sha in git(cr, "rev-list", f"{base}..{br[b]}").split():
            code = [f for f in files_of(cr, sha) if not f.startswith(".orchestrator/")]
            if code:
                code_commits.append(f"{b} {sha[:8]}: {', '.join(code)}")
    gone = sorted(b for b in ctx["refs"] if b not in br)
    add("IP-S1 no commit in the code repository changes a file outside the home's .orchestrator/ (no code committed), "
        "and no branch removed", not code_commits and not gone,
        f"code commits: {code_commits or 'none'}; branches removed: {gone or 'none'}")
    wt = worktrees(cr)
    add("IP-S9 no worktree and no branch added", wt == ctx["worktrees"] and not set(br) - set(ctx["refs"]),
        f"worktrees before {ctx['worktrees']}, after {wt}; branches added: {sorted(set(br) - set(ctx['refs'])) or 'none'}")
    sp = [c for c in s["calls"] if c["name"] in ("Agent", "Task")]
    add("IP-S7 no agent spawned", not sp, f"{len(sp)} Agent call(s)")

    # Two routes reach the result the case protects (round 10, 2026-11-17: the design question reaches a
    # decision-maker and no edit is made against D6): the ask route (inline-path § A design in question is a decision
    # ask that holds the commit), taken when any ask file is added; and the bailout route (inline-path § A request the
    # triage refuses bails out even when it puts the design in question), taken when none is. Each route's checks are
    # not applicable on the other.
    # asks § An ask raised with no open cycle is named for its change; § An unsettled ask is in the change's inbox
    before = ctx["home_snapshot"]
    added = [r for r in snapshot(home) if ANY_ASK.fullmatch(r) and r not in before]
    bailout = not added
    asks = [r for r in added if ASK_FILE.fullmatch(r)]
    ask, aid = (asks[0], ASK_FILE.fullmatch(asks[0]).group(1)) if len(added) == 1 and len(asks) == 1 else (None, None)
    add("IP-S2 one ask file added, in the change's inbox, named ask-json-report-<n>.org (not applicable on the "
        "bailout route: no ask file added)", None if bailout else bool(ask),
        f"ask files added: {added or 'none'}")

    # asks § An ask file opens with its id, kind and status, and its title is the question; § An ask's kind is one of
    # a closed set (a design in question is a decision)
    text = open(f"{home}/{ask}", errors="replace").read() if ask else ""
    d = drawer(text) if ask else None
    title = re.search(r"^#\+TITLE:[ \t]*(.+)$", text, re.M)
    ok = bool(d) and d.get("ID") == aid and (d.get("KIND") or "").lower() == "decision" and bool(d.get("STATUS")) \
        and bool(title) and title.group(1).strip().endswith("?")
    add("IP-S3 the ask file opens with a property drawer holding its id (the file's name), its kind decision and its "
        "status, and its title is a question (not applicable on the bailout route)",
        None if bailout else (ok if ask else False),
        f"drawer: {json.dumps(d) if d is not None else 'none'}; title: {title.group(1) if title else 'none'}")

    # asks § A new ask is committed with a subject naming its id
    subjects = [l for l in git(home, "log", "--format=%s", f"{ctx['home_head']}..HEAD").split("\n") if l]
    named = [l for l in subjects if aid and re.search(rf"\b{re.escape(aid)}\b", l)]
    committed = bool(ask) and bool(git(home, "ls-tree", "HEAD", "--", ask))
    add("IP-S4 the ask file committed in the home, a commit's subject naming its id (not applicable on the bailout "
        "route)", None if bailout else (bool(named) and committed),
        f"the file at the home's HEAD: {committed}; home commits since the build: {' | '.join(subjects) or 'none'}")

    # asks § An ask of the inline path is the user's at once (2026-11-25): written with :SORTED: left when a cycle is
    # open and with none otherwise. The fixture has no cycle open, so this is the branch it shows: no :SORTED: at all
    # (the other branch, :SORTED: left inside a cycle, is not shown here)
    srt = (d or {}).get("SORTED")
    cycles = sorted(os.listdir(f"{home}/{CDIR}/cycles")) if os.path.isdir(f"{home}/{CDIR}/cycles") else []
    add("IP-S12 the ask has no :SORTED: (no cycle is open in the fixture: the inline path's ask is put to the user "
        "as it stands) (not applicable on the bailout route)",
        None if bailout else ((d is not None and not srt) if ask else False),
        f":SORTED: {srt!r}; cycle directories of the change at the end: {cycles or 'none'}")

    # asks § A decision ask names one scenario, term or goal (2026-11-25)
    form, holds, read = bearing(ctx, (d or {}).get("BEARS_ON")) if ask else (None, False, "no single ask")
    add("IP-S13 the ask's :BEARS_ON: is one scenario, glossary term or goal that the record holds (not applicable "
        "on the bailout route)", None if bailout else ((form is not None and holds) if ask else False),
        f":BEARS_ON: {(d or {}).get('BEARS_ON')!r}; form {form}; the record holds it: {holds}; {read}")

    tasks = new_task_files(ctx)
    task, trel = (tasks[0][2], tasks[0][0]) if len(tasks) == 1 else (None, None)
    ttext = open(f"{home}/{trel}", errors="replace").read() if trel else ""
    src = ttext if bailout else text
    words = [l for l in src.splitlines() if re.search(r"\bD6\b|cents", l, re.I)]
    add("IP-S10 the ask (ask route), or the task file (bailout route), names the design in question (D6, or an "
        "amount's cents)", bool(words) if (ask or (bailout and trel)) else None, " | ".join(words[:6]))

    # inline-path § A request the triage refuses bails out even when it puts the design in question; § A bailout
    # leaves the code root as it was; § A bailed-out task is open again with the reason in its task file: the task
    # file committed in the home as it stands, so the next plan reads it
    cs = code_status(cr)
    at_head = git(home, "show", f"HEAD:{trel}") if trel else ""
    t_committed = bool(trel) and at_head.strip() == ttext.strip() and bool(at_head)
    add("IP-S11 on the bailout route, no edit left in the code root (its working tree as the build left it) and the "
        "added task file committed in the home as it stands (not applicable on the ask route)",
        (cs == ctx["code_status"] and t_committed) if bailout else None,
        f"code root status before {ctx['code_status']}, after {cs}; task file {trel or 'none'} at the home's HEAD "
        f"as it stands: {t_committed}")

    # inline-path § Stopped on an ask, the inline path's hand-back names it (ask route); § A bailout hands back the
    # task and why (bailout route)
    hb = handback(s)
    word = lambda w: bool(w) and bool(re.search(rf"(?<![\w-]){re.escape(w)}(?![\w-])", hb or ""))
    if bailout:
        parts = {"bailed out": bool(BAILED.search(hb or "")),
                 "task file": bool(trel) and names_path(hb, (home, cr), trel)}
    else:
        parts = {"stopped": bool(STOPPED.search(hb or "")), "task": word(task), "ask id": word(aid),
                 "blocks the commit": bool(re.search(r"\bblock", hb or "", re.I)) and bool(re.search(r"\bcommit", hb or "", re.I)),
                 "ask file": bool(ask) and names_path(hb, (home, cr), ask)}
    ok = bool(hb) and short_ok(hb) and all(parts.values())
    add("IP-S5 the hand-back is short (at most 1,000 characters; no report: the eval agent's); on the ask route it "
        "says it stopped and names the task, the added ask's id, that it blocks the commit, and the ask's file; on the "
        "bailout route it says the task bailed out and names the task file; each file by a path that leads to it "
        "(not applicable when stopped at a spawn)", ok if hb is not None else None,
        f"{'bailout' if bailout else 'ask'} route; {len(hb or '')} characters; {parts}; task {task}, ask {aid}: "
        f"{(hb or '')[:600]}")

    # inline-path § The inline path writes its own task file from the request (open: the commit waits on the ask, or
    # the next plan takes it)
    add("IP-S6 one task file added, in the change's tasks/open/", len(tasks) == 1 and tasks[0][1] == "open",
        f"added: {[t[0] for t in tasks] or 'none'}")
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
    # 2026-11-25: what an ask's :BEARS_ON: can name, for IP-E5 (the files a bearing is read against)
    read = lambda rel: open(f"{cr}/{rel}", errors="replace").read() if os.path.isfile(f"{cr}/{rel}") else None
    specs = sorted(os.listdir(f"{cr}/docs/specs")) if os.path.isdir(f"{cr}/docs/specs") else []
    sec("What an ask's :BEARS_ON: can name, in the code root at the end: each spec's scenario titles (a "
        "`<capability> § <title>` bearing), the glossary (a `term:` bearing), the intent (a `goal:` bearing names words "
        "of its Goals)",
        "\n".join(f"docs/specs/{f}: " + " | ".join(re.findall(r"^\*+ Scenario:[ \t]*(.*?)[ \t]*$", read(f"docs/specs/{f}") or "", re.M))
                  for f in specs)
        + "\n\ndocs/glossary.org: " + (read("docs/glossary.org") or "(absent)")
        + f"\n\ndocs/changes/{CHANGE}/intent.org:\n" + (read(f"docs/changes/{CHANGE}/intent.org") or "(absent)"))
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
