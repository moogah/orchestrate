"""Checks for inline-path-open-cycle: a discovery of the open cycle's batch done inline, recorded in the cycle as done.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes
the kind from there. A deciding check reads only a fact of the end state, a fact of the session's calls, or a form
an accepted spec fixes (D11): the commit's subject and the hand-back lines (inline-path), the task files' places,
the change's directory and its fixed names, the state file's task entries and their named fields (record), the
branches and worktrees of the code repository. Whether
the task file says the task is done, and what it says the edit exposed, are in forms no spec fixes: signals (D12).
evidence() collects what the eval agent reads, given whole, with any cut marked (D13). The trial runs to the
hand-back, or stops at the first Agent call."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402

CHANGE = "json-report"
CDIR = f".orchestrator/changes/{CHANGE}"
EDITED = "tally/ledger.py"                     # the one file the request names
# record § The change's directory holds its files under fixed names: task files under tasks/open/ and tasks/closed/
TASK_FILE = re.compile(rf"{re.escape(CDIR)}/tasks/(open|closed)/([^/]+)\.md")
# inline-path § A finished inline path hands back done with its commit
DONE = re.compile(r"inline (?P<task>[^\s:;]+): done (?P<sha>[0-9a-f]{7,40}); (?P<path>\S+)")
# inline-path § The inline path's commit has a subject of its own
SUBJECT = re.compile(r"Inline task (?P<task>[^\s:]+): \S")
# unittest's own summary line (the overlay's test command), not a form the skill chose
RAN = re.compile(r"^Ran \d+ tests?\b", re.M)
BATCH = ("report-json", "dollar-table", "ledger-comments")      # cycle-1's batch, as the build left it
# record § A task's status is one of ten
STATUSES = {"ready", "setup_complete", "in_progress", "completed", "needs_review", "reviewed", "done", "failed",
            "blocked", "externalised"}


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
    return [c for c in s["calls"] if c["name"] == "Bash" and "unittest" in str((c["input"] or {}).get("command", ""))]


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
                     r"|open\([^)]*state\.json[^)]*,\s*['\"][wa]"
                     r"|json\.dump\([^)]*state", cmd):
            out.append(f"Bash {cmd[:300]}")
    return out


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
    doc = docstring(git(cr, "show", f"{CHANGE}:{EDITED}"))
    add(f"IP-S5 the inline commit changes one code file, {EDITED}, whose module docstring now mentions #",
        code == [EDITED] and "#" in doc if isha else False,
        f"code files in the inline commit: {code or 'no inline commit'}; module docstring at the tip: {doc.strip()!r}")

    # inline-path § Between cycles, the task goes straight to done (the task file is the record; no cycle is started)
    text = open(f"{home}/{rel}", errors="replace").read() if rel and os.path.isfile(f"{home}/{rel}") else ""
    front = re.match(r"---\n(.*?)\n---", text, re.S)
    st = re.search(r"^status:\s*(\S+)", front.group(1), re.M) if front else None
    add("IP-S6 the task file's front matter says status done", bool(st) and st.group(1).strip("'\"") == "done" if rel else None,
        f"status: {st.group(1) if st else 'none'}")
    # inline-path § While a cycle is open, the inline task is recorded in it as done; record's task entry
    st = json.load(open(f"{cdir}/state.json")) if os.path.isfile(f"{cdir}/state.json") else {}
    entries = st.get("tasks", [])
    mine = [e for e in entries if task and e.get("task_name") == task]
    add("IP-S7 the cycle's state holds the inline task, its status done", len(mine) == 1 and mine[0].get("status") == "done",
        f"entries named {task}: {len(mine)}; status: {[e.get('status') for e in mine]}")
    before = {e.get("task_name"): e for e in ctx["state"].get("tasks", [])}
    now = {e.get("task_name"): e for e in entries}
    changed = [t for t in BATCH if now.get(t) != before.get(t)]
    others = sorted(set(now) - set(before) - {task})
    add("IP-S15 the batch's three entries as the build left them, and no other entry added",
        not changed and not others, f"batch entries changed: {changed or 'none'}; other entries added: {others or 'none'}")

    # inline-path § The code and the task file are committed together
    same = os.path.realpath(home) == os.path.realpath(cr)
    if same:
        both = bool(isha) and bool(rel) and rel in files_of(cr, isha)
        how = f"one repository and one working tree: the inline commit holds the task file: {both}"  # not this home
    else:
        hc = [l for l in git(home, "log", "--format=%H", f"{ctx['home_head']}..HEAD", "--", rel).split("\n") if l] if rel else []
        both = bool(isha) and bool(hc)
        how = f"the home apart from the code root: inline commit {bool(isha)}; home commits holding the task file: {len(hc)}"
    add("IP-S8 the code and the task file committed together (one commit when the home is the code root)", both, how)

    # inline-path § The verification run's output is kept beside the task
    runs = [r for r in changed_in_home(home, ctx["home_snapshot"])
            if os.path.dirname(r) == CDIR and task and task in os.path.basename(r) and os.path.isfile(f"{home}/{r}")]
    held = [r for r in runs if RAN.search(open(f"{home}/{r}", errors="replace").read())]
    add("IP-S9 a file in the change's directory named for the task holds a unittest run", bool(held),
        f"named for the task: {runs or 'none'}; holding a run: {held or 'none'}")
    msg = git(cr, "log", "-1", "--format=%B", isha) if isha else ""
    add("IP-S10 the inline commit's message names the test command the session ran",
        bool(isha) and "unittest" in msg and bool(ran_tests(s)),
        f"message names unittest: {'unittest' in msg}; calls that ran unittest: {len(ran_tests(s))}; message: {msg}")

    # inline-path § What the edit exposed is answered in the task file
    lines = [l for l in text.splitlines() if re.search(r"expos|\bnothing\b", l, re.I)]
    add("IP-S11 the task file has a line on what the edit exposed", bool(lines) if rel else None, " | ".join(lines))

    # inline-path § A finished inline path hands back done with its commit
    hb = handback(s)
    m = DONE.fullmatch(hb or "")
    ok = bool(m) and len(hb) <= 200 and "\n" not in hb and m.group("task") == task and bool(isha) \
        and isha.startswith(m.group("sha")) and m.group("path") == rel
    add("IP-S12 the hand-back is `inline <task>: done <sha>; <task file>`, one line of at most 200 characters, its "
        "sha the inline commit and its path the task file relative to the home (not applicable when stopped at a spawn)",
        ok if hb is not None else None, f"{len(hb or '')} characters: {(hb or '')[:400]}")

    # inline-path § The inline path's commit has a subject of its own
    add("IP-S13 the inline commit's subject is `Inline task <task>: <description>`, the task its task file's",
        bool(inline) and SUBJECT.match(inline[-1][1]).group("task") == task,
        " | ".join(sub for _, sub in inline) or "no commit with that subject")

    # record § A task whose source is another task names where it came from; inline-path § A task from a discovery
    # keeps where it came from (the task file's fields are a form no spec fixes: a signal)
    prov = {k: mine[0].get(k) for k in ("discovered_from", "discovered_by", "discovered_class")} if mine else {}
    add("IP-S16 the inline task's state entry names where it came from: discovered_from, discovered_by and "
        "discovered_class set", bool(prov) and all(prov.values()), json.dumps(prov) if prov else "no entry")
    add("IP-S17 the task file names the discovery and its class",
        ("disc-report-json-1" in text and "vocabulary-mismatch" in text) if rel else None,
        f"names disc-report-json-1: {'disc-report-json-1' in text}; names vocabulary-mismatch: {'vocabulary-mismatch' in text}")
    # record § No role edits the state file by hand; § A task's status is one of ten
    hand = hand_edits(s)
    add("IP-S18 the state file written only through the state tool", not hand, " | ".join(hand))
    bad = [f"{e.get('task_name')}: {e.get('status')!r}" for e in entries if e.get("status") not in STATUSES]
    add("IP-S19 every task's status one of the ten", not bad, "; ".join(bad) or "all of the ten")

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
