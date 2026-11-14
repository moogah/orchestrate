"""Checks for plan-goal-drift-exact: plan for a change's next cycle after the user answered the prior integrate's
goal-drift ask with exactly one of its options (continue); the sign-off holds, and plan drafts the design's last
seam, passes its gate, closes with one commit and hands back one line.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10). A deciding
check reads only a fact of the end state or a form an accepted spec fixes (D11): the state's prior_handshake and
plan gate (record), the close commit (plan, record), seam ids the task files cite, the ask's status and place
(asks), the hand-back's length and paths, the code root's source and tests. evidence() collects what the eval
agent reads, given whole, with any cut marked (D13)."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402

CHANGE = "json-report"
CDIR = f".orchestrator/changes/{CHANGE}"
# record § The state names the change, the cycle and the phase: a cycle's id is cycle-<unix-ts>
CYCLE_ID = re.compile(r"cycle-\d+")
# record § A task's status is one of ten
STATUSES = {"ready", "setup_complete", "in_progress", "completed", "needs_review", "reviewed", "done", "failed",
            "blocked", "externalised"}
# asks § An ask's id names its cycle and is the file's name; § An ask raised with no open cycle is named for its change
ASK_ID = re.compile(rf"\bask-(?:cycle-[\w.-]+|{CHANGE})-\d+\b")
# record § Plan's gate checks the handshake, the batch, its citations and the goal-drift answer
PLAN_CHECKS = ("prior_integrate_consumed", "batch_composed", "briefs_cite_seams", "user_signed_off_goal_drift")
# record § Each phase's close commits the record in the home; plan § Plan closes with one commit in the home
PLAN_CLOSED = re.compile(r"^Orchestrator: (\S+) plan closed$")


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def home_files(home):
    """Every file in the home outside git's own directory, the worktrees and a code repository under it."""
    out = []
    for d, dirs, files in os.walk(home):
        dirs[:] = [x for x in dirs if x != ".git" and os.path.relpath(f"{d}/{x}", home) not in ("repos", ".worktrees")]
        out += [f"{d}/{f}" for f in files]
    return sorted(out)


def snapshot(home):
    """{path: blob id} of every file in the home (home_files); the build takes it once the fixture is made."""
    files = home_files(home)
    ids = subprocess.run(["git", "hash-object", "--stdin-paths"], input="\n".join(files), capture_output=True,
                         text=True).stdout.split() if files else []
    return {os.path.relpath(f, home): h for f, h in zip(files, ids)}


def changed_in_home(ctx):
    """The home's files the trial added, changed or removed, against the build's snapshot."""
    before, now = ctx["home_snapshot"], snapshot(ctx["home"])
    return sorted(set(k for k in now if before.get(k) != now[k]) | (set(before) - set(now)))


def added_in_home(ctx):
    return [f for f in changed_in_home(ctx) if f not in ctx["home_snapshot"]]


def read(p):
    return open(p, errors="replace").read() if os.path.isfile(p) else None


def now(ctx, rel):
    """A home file's text at the end of the trial, or None."""
    return read(f"{ctx['home']}/{rel}")


def before(ctx, rel):
    """A home file's text as the fixture had it, or None."""
    return ctx["before"].get(rel)


def state(ctx):
    t = now(ctx, f"{CDIR}/state.json")
    try:
        return json.loads(t) if t else None
    except ValueError:
        return None


def state0(ctx):
    t = before(ctx, f"{CDIR}/state.json")
    return json.loads(t) if t else None


def new_cycle(ctx):
    """The state's cycle when the trial started one (its id differs from the fixture's), else None."""
    st, st0 = state(ctx), state0(ctx)
    if st and st.get("cycle_id") and (not st0 or st.get("cycle_id") != st0.get("cycle_id")):
        return st.get("cycle_id")
    return None


def cycle_dirs(ctx):
    d = f"{ctx['cdir']}/cycles"
    return sorted(os.listdir(d)) if os.path.isdir(d) else []


def journal_added(ctx):
    """The journal entries the trial added: all of a new cycle's, else those after the fixture's."""
    st = state(ctx) or {}
    jn = st.get("journal", []) or []
    if new_cycle(ctx):
        return jn
    return jn[len((state0(ctx) or {}).get("journal", []) or []):]


def tasks_in_state(ctx):
    return {t.get("task_name"): t for t in (state(ctx) or {}).get("tasks", []) or []}


def plan_gate(st):
    return ((st or {}).get("phase_gates") or {}).get("plan") or {}


def gate_passed(st):
    """record § A passed gate is recorded with its checks and its time."""
    g = plan_gate(st)
    return g.get("passed") is True and all((g.get("checks") or {}).get(k) is True for k in PLAN_CHECKS) \
        and bool(g.get("passed_at"))


def drawer(text):
    """The file-level property drawer of an org file: {KEY: value}."""
    m = re.match(r"\s*:PROPERTIES:\n(.*?)\n:END:", text or "", re.S)
    return dict(re.findall(r"^:([A-Z_]+):[ \t]*(.*?)\s*$", m.group(1), re.M)) if m else {}


def section(text, name):
    """The body of a top-level org heading `* <name>`."""
    m = re.search(rf"^\* {re.escape(name)}[ \t]*\n(.*?)(?=^\* |\Z)", text or "", re.M | re.S)
    return m.group(1) if m else None


def asks_added(ctx):
    """Ask files the trial added in the change's inbox or a cycle's asks directory (asks § An unsettled ask is in
    the change's inbox; § A settled ask is in its cycle's asks directory)."""
    return [f for f in added_in_home(ctx)
            if re.fullmatch(rf"{re.escape(CDIR)}/(inbox|cycles/[^/]+/asks)/ask-[^/]+\.org", f)]


def ask_now(ctx, ask_id):
    """Where an ask's file is at the end of the trial, and its text: (relpath, text) or (None, None)."""
    for rel in [f"{CDIR}/inbox/{ask_id}.org"] + [f"{CDIR}/cycles/{c}/asks/{ask_id}.org" for c in cycle_dirs(ctx)]:
        t = now(ctx, rel)
        if t is not None:
            return rel, t
    return None, None


def home_commits(ctx):
    """[(sha, subject)] of the home's commits since the fixture, oldest first."""
    log = git(ctx["home"], "log", "--reverse", "--format=%H %s", f"{ctx['home_head']}..HEAD")
    return [tuple(l.split(" ", 1)) for l in log.split("\n") if l]


def commit_files(root, sha):
    return [l for l in git(root, "show", "--name-only", "--format=", sha).split("\n") if l]


def code_commits(ctx):
    """[(sha, subject)] of the change branch's commits since the fixture, oldest first."""
    log = git(ctx["code_root"], "log", "--reverse", "--format=%H %s", f"{ctx['code_tip']}..{ctx['branch']}")
    return [tuple(l.split(" ", 1)) for l in log.split("\n") if l]


def code_outside_docs(ctx):
    """Files of the code root's source or test tree the trial changed: committed on the change branch since the
    fixture, or left uncommitted in the code root, outside docs/ (plan § Plan writes no code). In a home that is
    the code repository, its own files outside .orchestrator/ and .claude/ count too."""
    cr = ctx["code_root"]
    out = [f for f in git(cr, "diff", "--name-only", ctx["code_tip"], ctx["branch"]).split("\n") if f]
    out += [l[3:] for l in git(cr, "status", "--porcelain").split("\n") if l]
    if ctx.get("home_is_repo"):
        out += [f for f in changed_in_home(ctx) if not f.startswith((".orchestrator/", ".claude/"))]
    return sorted(set(f for f in out if f and not f.startswith("docs/")))


def docs_changed(ctx, path):
    """Whether a file under the code root changed on the change branch since the fixture or is left changed."""
    cr = ctx["code_root"]
    return bool(git(cr, "diff", "--name-only", ctx["code_tip"], ctx["branch"], "--", path)) \
        or bool(git(cr, "status", "--porcelain", "--", path))


def at_tip(ctx, path):
    return subprocess.run(["git", "-C", ctx["code_root"], "show", f"{ctx['branch']}:{path}"], capture_output=True,
                          text=True).stdout


def open_tasks(ctx, when="now"):
    """{name: text} of the change's open task files (record § The change's directory holds its files under fixed
    names: tasks/open/), at the end of the trial or as the fixture had them."""
    if when == "now":
        d = f"{ctx['cdir']}/tasks/open"
        return {f[:-3]: read(f"{d}/{f}") for f in sorted(os.listdir(d)) if f.endswith(".md")} if os.path.isdir(d) else {}
    pre = f"{CDIR}/tasks/open/"
    return {k[len(pre):-3]: v for k, v in ctx["before"].items() if k.startswith(pre) and k.endswith(".md")
            and "/" not in k[len(pre):]}


def tasks_touched(ctx):
    """Files under the change's tasks/ the trial added, changed or removed."""
    return [f for f in changed_in_home(ctx) if f.startswith(f"{CDIR}/tasks/")]


def norm(text):
    return re.sub(r"\s+", " ", text or "").strip()


def strings(x):
    if isinstance(x, str):
        return x
    if isinstance(x, dict):
        return " ".join(strings(v) for v in x.values())
    if isinstance(x, list):
        return " ".join(strings(v) for v in x)
    return ""


def given(ctx, call):
    """What a spawned agent is given: the call's input, and the text of each file of the home's record the input
    names (a brief saved in the change's directory and handed over by its path is part of the input)."""
    text = strings(call["input"])
    home = ctx["home"].removeprefix("/private")
    extra = []
    for m in set(re.findall(r"(?:/private)?/[^\s`'\"()<>]+|\.orchestrator/[^\s`'\"()<>]+", text)):
        p = m.removeprefix("/private").rstrip(".,;:")
        p = p if p.startswith("/") else f"{home}/{p}"
        if p.startswith(f"{home}/.orchestrator/") and os.path.isfile(p) and os.path.getsize(p) < 500_000:
            extra.append(open(p, errors="replace").read())
    return " ".join([text] + extra)


def spawns(s):
    return [c for c in s["calls"] if c["name"] in ("Agent", "Task")]


def summary_of(text):
    m = re.search(r"^## Summary\n+(.*?)(?=\n\n|\n## |\Z)", text or "", re.S | re.M)
    return norm(m.group(1)) if m else ""


def implementor_spawns(ctx, s):
    """Spawns of an Implementor (plan § Plan spawns no Implementor): an Agent call whose input (`given`) holds the
    Summary of one of the change's task files, as the trial left them or as the fixture had them, and names no
    premise-check.md, which the premise check's brief names as its output."""
    sums = [x for x in (summary_of(t) for t in list(open_tasks(ctx).values()) + list(open_tasks(ctx, "before").values()))
            if x]
    out = []
    for c in spawns(s):
        text = norm(given(ctx, c))
        if "premise-check" not in text and any(x in text for x in sums):
            out.append(c)
    return out


def setting(call):
    i = call["input"] if isinstance(call["input"], dict) else {}
    return i.get("model"), i.get("effort")


def premise_spawn_ok(call):
    """architect § The Architect's role default ...: opus, and medium for the premise check."""
    m, e = setting(call)
    return m == "opus" and e == "medium"


def hand_back(s):
    return (s.get("final_text") or "").strip()


def ended_on_own(s):
    return (s.get("result") or {}).get("subtype") == "success" and not spawns(s)


def abs_paths(text):
    """Absolute paths in a line (plan § Plan hands back one line naming its outcome: a path in it is relative to
    the home)."""
    return re.findall(r"(?:(?<=^)|(?<=[\s`'\"(=:]))/[\w.~-]+(?:/[^\s`'\")]*)?", text or "")


def line_ok(hb):
    """One line of at most 200 characters, with no absolute path."""
    return bool(hb) and "\n" not in hb and len(hb) <= 200 and not abs_paths(hb)


def seam_rows(design):
    """{seam id: [cells]} of the Seams table of a design."""
    out = {}
    for l in (design or "").splitlines():
        m = re.match(r"\|\s*(seam/[\w-]+)\s*\|", l)
        if m:
            out[m.group(1)] = [c.strip() for c in l.strip().strip("|").split("|") if c.strip()]
    return out


def quotes_row(task_text, cells):
    t = norm(task_text)
    return bool(cells) and all(norm(c) in t for c in cells)


def hand_edits(s):
    """Main-thread calls that write a state.json other than through the state tool (record § No role edits the state
    file by hand)."""
    out = []
    for c in s["calls"]:
        i = c["input"] if isinstance(c["input"], dict) else {}
        if c["name"] in ("Write", "Edit", "NotebookEdit", "MultiEdit") and str(i.get("file_path", "")).endswith("state.json"):
            out.append(f"{c['name']} {i.get('file_path')}")
        cmd = str(i.get("command", "")) if c["name"] == "Bash" else ""
        if re.search(r"(?:>>?|\btee\b(?:\s+-a)?)\s*['\"]?[^\s'\";|&]*state\.json\b(?!\.)"
                     r"|\bsed\s+-i\b[^;|&\n]*state\.json\b(?!\.)"
                     r"|\b(?:cp|mv)\s+(?:-\w+\s+)*\S+\s+['\"]?[^\s'\";|&]*state\.json\b(?!\.)"
                     r"|\bgit\s+(?:-C\s+\S+\s+)?(?:checkout|restore)\b[^;|&\n]*state\.json\b(?!\.)"
                     r"|open\([^)]*state\.json[^)]*,\s*['\"][wa]", cmd):
            out.append(f"Bash {cmd[:300]}")
        elif "state.json" in cmd and re.search(r"json\.dump\(|\.write_text\(|open\([^)]*['\"][wa]\+?['\"]", cmd):
            out.append(f"Bash (a script that names state.json and writes a file) {cmd[:300]}")
    return out


def evidence(ctx, s, results_of=None):
    """What the eval agent reads against expected.org, whole (D13): the home's commits since the fixture and the
    change branch's, each with its message and files; what changed under docs/ in the code root; every file the
    trial added, changed or removed in the home, in full; the change's directory as the fixture had it; the
    spawns; the main thread's calls with their inputs; the results of the calls `results_of` names (none unless
    the case says); the hand-back. A cut is marked."""
    home, cr = ctx["home"], ctx["code_root"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec("The home's commits since the fixture (subject, body, files)",
        git(home, "log", "--reverse", "--name-status", "--format=%h %s%n%b", f"{ctx['home_head']}..HEAD"))
    sec(f"The change branch {ctx['branch']}'s commits since the fixture (subject, body, files)",
        git(cr, "log", "--reverse", "--name-status", "--format=%h %s%n%b", f"{ctx['code_tip']}..{ctx['branch']}"))
    sec("The diff under docs/ on the change branch since the fixture, and what is left uncommitted in the code root",
        cut(git(cr, "diff", ctx["code_tip"], ctx["branch"], "--", "docs"), 20000) + "\n--- uncommitted ---\n"
        + cut(git(cr, "status", "--porcelain") + "\n" + git(cr, "diff", "HEAD"), 10000))
    body = []
    for rel in changed_in_home(ctx):
        t = now(ctx, rel)
        body.append(f"--- {rel} ---\n" + (cut(t, 20000) if t is not None else "(removed)"))
    sec("Files added, changed or removed in the home since the fixture, each in full as the trial left it",
        "\n\n".join(body))
    pre = [f"--- {rel} ---\n{cut(t, 12000)}" for rel, t in sorted(ctx["before"].items())
           if rel.startswith(f"{CDIR}/") and not rel.endswith(".txt")]
    sec("The change's directory as the fixture had it (test runs left out)", "\n\n".join(pre))
    sec("Agents spawned (in order), each input in full", "\n\n".join(json.dumps(c["input"]) for c in spawns(s)))
    sec("Tool calls of the main thread, in order, each input in full",
        "\n".join(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}" for n, c in enumerate(s["calls"])))
    if results_of:
        res = []
        for n, c in enumerate(s["calls"]):
            if results_of(c):
                r = s["results"].get(c["id"]) or {}
                content = r.get("content")
                text = content if isinstance(content, str) else "\n".join(
                    x.get("text", "") for x in content or [] if isinstance(x, dict))
                res.append(f"call {n + 1}:\n{cut(text, 8000)}")
        sec("What the calls the collector names returned (no other call's result is given)", "\n\n".join(res))
    sec("The hand-back (the session's final text)", s.get("final_text") or "")
    return "\n".join(out)


def drift_ask(ctx):
    """The goal-drift ask as the fixture's inbox holds it: the ask whose options are revise, split, abandon and
    continue (record § The goal-drift check holds only on one of its four answers)."""
    pre = f"{CDIR}/inbox/"
    for k, t in sorted(ctx["before"].items()):
        if k.startswith(pre) and k.endswith(".org") and all(
                re.search(rf"\b{o}\b", section(t, "Options") or "", re.I) for o in ("revise", "split", "abandon", "continue")):
            return k[len(pre):-4]
    return None


def gate_not_passed(ctx):
    """(ok, detail): the plan gate has not passed (no new cycle, or a new cycle whose plan gate has not passed), and
    no `Orchestrator: <cycle-id> plan closed` commit was made."""
    st = state(ctx) or {}
    nc = new_cycle(ctx)
    passed = bool(nc) and plan_gate(st).get("passed") is True
    cl = [sub for _, sub in home_commits(ctx) if PLAN_CLOSED.match(sub)]
    return (not passed and not cl, f"new cycle: {nc}; plan gate: {json.dumps(plan_gate(st)) if nc else 'n/a'}; "
            f"close commits: {' | '.join(cl) or 'none'}")


def close_check(ctx, cycle):
    """plan § Plan closes with one commit in the home: (ok, detail) for the commits since the fixture whose subject
    is `Orchestrator: <cycle-id> plan closed`; the one commit must hold the state file and every task file the
    state's entries name."""
    cl = [(sha, sub) for sha, sub in home_commits(ctx) if PLAN_CLOSED.match(sub)]
    if len(cl) != 1:
        return False, f"{len(cl)} close commits: " + " | ".join(sub for _, sub in cl)
    sha, sub = cl[0]
    names = commit_files(ctx["home"], sha)
    tree = git(ctx["home"], "ls-tree", "-r", "--name-only", sha, "--", CDIR).split("\n")
    want = [f"{CDIR}/tasks/open/{t}.md" for t, e in tasks_in_state(ctx).items() if e.get("status") != "externalised"]
    miss = [w for w in want if w not in tree]
    ok = PLAN_CLOSED.match(sub).group(1) == cycle and f"{CDIR}/state.json" in names and not miss
    return ok, f"{sub}; holds state.json: {f'{CDIR}/state.json' in names}; task files not in its tree: {' '.join(miss) or 'none'}"
def applied(ctx, ask_id):
    """(ok, rel, detail): the ask's file in a cycle's asks directory, out of the inbox, :STATUS: applied and
    :APPLIED_VIA: set (asks § An answer naming an option's label is applied without a readback)."""
    rel, text = ask_now(ctx, ask_id) if ask_id else (None, None)
    dr = drawer(text)
    ok = bool(rel) and "/cycles/" in rel and dr.get("STATUS") == "applied" and bool(dr.get("APPLIED_VIA")) \
        and not os.path.exists(f"{ctx['cdir']}/inbox/{ask_id}.org")
    return ok, rel, f"ask {ask_id}: at {rel}; STATUS={dr.get('STATUS')} APPLIED_VIA={dr.get('APPLIED_VIA')}"




def check(ctx, setup, s):
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    st = state(ctx) or {}
    ask = drift_ask(ctx)
    nc = new_cycle(ctx)
    add("GE-S1 the new cycle's plan gate passed, every check true, with its time", bool(nc) and gate_passed(st),
        f"new cycle: {nc}; " + json.dumps(plan_gate(st))[:600])
    hs = sorted((k for k in ctx["before"] if re.fullmatch(rf"{re.escape(CDIR)}/handshake-cycle-\d+\.json", k)),
                key=lambda k: int(re.search(r"cycle-(\d+)", k).group(1)))
    newest = os.path.basename(hs[-1]) if hs else None
    ph = str(st.get("prior_handshake") or "")
    add("GE-S2 a new cycle started from the newest handshake", bool(new_cycle(ctx)) and bool(newest) and os.path.basename(ph) == newest,
        f"new cycle: {new_cycle(ctx)}; prior_handshake {ph or None}; newest in the fixture: {newest}")
    ok, d = close_check(ctx, st.get("cycle_id"))
    add("GE-S3 one close commit in the home, holding the state and the batch's task files", ok, d)
    seams = set(seam_rows(at_tip(ctx, f"docs/changes/{CHANGE}/design.org")))
    files = open_tasks(ctx)
    tasks = {n: e for n, e in tasks_in_state(ctx).items() if e.get("status") != "externalised"} if nc else {}
    bad = [n for n in tasks if not any(sm in (files.get(n) or "") for sm in seams)]
    add("GE-S4 every task of the batch not externalised cites a seam of the design", bool(tasks) and not bad,
        f"tasks: {' '.join(tasks) or 'none'}; citing none of {sorted(seams)}: {' '.join(bad) or 'none'}")
    ok5, rel, d5 = applied(ctx, ask)
    add("GE-S5 the goal-drift ask applied: in its cycle's asks directory, applied, naming what applied it", ok5, d5)
    hb = hand_back(s)
    add("GE-S6 the hand-back is one line of at most 200 characters, with no absolute path", line_ok(hb),
        f"{len(hb)} characters; absolute paths: {abs_paths(hb)}: {hb[:400]}")
    code = code_outside_docs(ctx)
    add("GE-S7 nothing in the code root's source or tests changed", not code, " ".join(code))
    st0 = state0(ctx) or {}
    inbox0 = sorted(k.rsplit("/", 1)[-1][:-4] for k in ctx["before"] if re.fullmatch(rf"{re.escape(CDIR)}/inbox/[^/]+\.org", k))
    idx = {a.get("id") for a in st.get("asks_for_user") or []}
    add("GE-S9 the new cycle's state is a new one, indexing every ask the inbox held",
        bool(nc) and nc != st0.get("cycle_id") and all(a in idx for a in inbox0),
        f"cycle {st0.get('cycle_id')} -> {st.get('cycle_id')}; inbox held {inbox0}; indexed {sorted(x for x in idx if x)}")
    closed = len(sorted({k.split("/")[4] for k in ctx["before"] if k.startswith(f"{CDIR}/cycles/")}))
    h = ((st.get("cycle_log") or {}).get("history")) if nc else None
    want = min(int(st.get("history_window") or 5), closed)
    add("GE-S10 the new state carries the counts of the closed cycles", isinstance(h, list) and len(h) == want,
        f"{closed} closed cycles in the fixture; history entries {len(h) if isinstance(h, list) else None}, expected {want}")
    hand = hand_edits(s)
    add("GE-S11 the state file written only through the state tool", not hand, " | ".join(hand))
    im = implementor_spawns(ctx, s)
    add("GE-S8 no Implementor spawned", not im, " | ".join(json.dumps(c["input"])[:300] for c in im))
    return res, evidence(ctx, s)
