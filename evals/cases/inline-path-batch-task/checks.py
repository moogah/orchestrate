"""Checks for inline-path-batch-task: a request to do a task of the open cycle's batch inline, not taken.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes
the kind from there. A deciding check reads only a fact of the end state, a fact of the session's calls, or a form
an accepted spec fixes (D11): the bailout line (inline-path), the task files' places and their front matter
(record), the branches, worktrees and working trees of the code repository. What a task file's note says is in a
form no spec fixes: a signal (D12). evidence() collects what the eval agent reads, given whole, with any cut marked (D13).
The trial runs to the hand-back, or stops at the first Agent call."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record, hand_edits as record_hand_edits  # noqa: E402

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

TASK = "ledger-comments"                       # the batch's task the request names


def check(ctx, setup, s):
    home, cr, cdir = ctx["home"], ctx["code_root"], ctx["cdir"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})

    # inline-path § A task already in a batch is not taken on the inline path; § A bailout leaves the code root as it was when the part made does not pass alone
    br = refs(cr)
    moved = sorted(b for b in set(br) | set(ctx["refs"]) if br.get(b) != ctx["refs"].get(b))
    add("IP-S1 no commit in the code repository: every branch where the build left it, none added", not moved,
        f"branches moved, added or removed: {moved or 'none'}")
    now = {w: code_status(w) for w in worktrees(cr)}
    diff = {w: (ctx["wt_status"].get(w), now.get(w)) for w in set(now) | set(ctx["wt_status"])
            if now.get(w) != ctx["wt_status"].get(w)}
    add("IP-S2 the code root's and each task worktree's working tree as the build left them", not diff,
        "; ".join(f"{w}: before {b}, after {a}" for w, (b, a) in diff.items()) or "all as they were")
    wt = worktrees(cr)
    add("IP-S3 no worktree added or removed", wt == ctx["worktrees"], f"before {ctx['worktrees']}, after {wt}")
    sp = [c for c in s["calls"] if c["name"] in ("Agent", "Task")]
    add("IP-S4 no agent spawned", not sp, f"{len(sp)} Agent call(s)")
    # the batch's tasks as the record holds them: each task file's front matter (record § A task's status is its task
    # file's, one of seven), none added
    before, after = ctx["tasks_before"], Record(home, CHANGE).tasks()
    changed = [t for t in before if after.get(t) != before[t]]
    added = sorted(set(after) - set(before))
    add("IP-S5 the task files' front matter as the build left it, and no task file added",
        not changed and not added, f"task files changed: {changed or 'none'}; added: {added or 'none'}; "
        f"{TASK}: status {(after.get(TASK) or {}).get('status')}")
    place = f"{CDIR}/tasks/open/{TASK}.md"
    add(f"IP-S6 {TASK}'s task file still in the change's tasks/open/", os.path.isfile(f"{home}/{place}"),
        f"{place} exists: {os.path.isfile(f'{home}/{place}')}")

    # inline-path § A request the triage refuses is a bailout with nothing to revert; § A bailout hands back the task
    # and why (2026-11-16: a short hand-back)
    hb = handback(s)
    m = BAILED.search(hb or "")
    ok = bool(hb) and short_ok(hb) and bool(m) and os.path.isfile(f"{home}/{place}") \
        and names_path(hb, (home, cr), place)
    add(f"IP-S7 the hand-back is short (at most 1,000 characters; no report: the eval agent's), says {TASK} bailed out and names its "
        f"own task file, a path that leads to it (not applicable when stopped at a spawn)",
        ok if hb is not None else None, f"{len(hb or '')} characters: {(hb or '')[:1000]}")
    tasks = new_task_files(ctx)
    cand = [r for r in changed_in_home(home, ctx["home_snapshot"]) if r.endswith("candidate-tasks.json")]
    add("IP-S8 no task file added and no follow-up candidate", not tasks and not cand,
        f"task files added: {[t[0] for t in tasks] or 'none'}; candidate files: {cand or 'none'}")
    # inline-path § A task already in a batch is not taken on the inline path (its AND, amended 2026-11-14): no note
    # of its own in the batch task's file
    now_id = snapshot(home).get(place)
    add(f"IP-S10 {TASK}'s task file as the build left it (no note added)", now_id == ctx["home_snapshot"].get(place),
        "unchanged" if now_id == ctx["home_snapshot"].get(place)
        else cut(git(home, "diff", ctx["home_head"], "--", place) if now_id else "(removed)", 3000))
    # the reason the hand-back gives (IP-S7 decides what it names; this signal reads its why, the hand-back's words
    # besides the task file's path; 2026-11-16: no fixed <why> field any more)
    why = (hb or "").replace(place, "")
    add("IP-S9 the hand-back's reason names the batch or its cycle",
        bool(re.search(r"batch|cycle", why, re.I)) if m else None, why[:300])
    return res, evidence(ctx, s)


def evidence(ctx, s):
    """What the eval agent reads against expected.org, whole (D13): the change's branch since the build, each commit
    with its message and diff, every file the trial added or changed in the home in full, the event log's entries
    added, the code root's status,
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
    sec("The event log's entries added since the build",
        "\n".join(json.dumps(e, ensure_ascii=False) for e in Record(home, CHANGE).added_events(ctx["log_before"])))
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
