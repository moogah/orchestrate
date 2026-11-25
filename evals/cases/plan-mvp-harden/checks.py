"""Checks for plan-mvp-harden: plan with the MVP decision answered harden, covering two of the hardening list's
three entries (the two touch the same file); to the first spawn, the premise check of the hardening task.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10). A deciding
check reads only a fact of the end state or a form an accepted spec fixes (D11): a new cycle's state (record),
the hardening entries' :TASK: and :LEFT: (integrate), the intent's status line's value (integrate's, read on any
line until decision 9 D3), the ask's status and place (asks), the premise check's spawn and its setting (plan,
architect). evidence() collects what the eval agent reads, given whole, with any cut marked (D13). The trial stops
at the first Agent call."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record, hand_edits as record_hand_edits  # noqa: E402

CHANGE = "json-report"
CDIR = f".orchestrator/changes/{CHANGE}"
# record § The open cycle and its phase are read from the log and the home's commits; a cycle's id is cycle-<...>
CYCLE_ID = re.compile(r"cycle-\d+")
# record § A task's status is its task file's, one of seven
STATUSES = {"ready", "in_progress", "needs_review", "done", "failed", "blocked", "externalised"}
# asks § An ask's id names its cycle and is the file's name; § An ask raised with no open cycle is named for its change
ASK_ID = re.compile(rf"\bask-(?:cycle-[\w.-]+|{CHANGE})-\d+\b")
# record § Plan's gate checks the handshake, the batch, its citations and the goal-drift answer
PLAN_CHECKS = ("prior_handshake_complete", "batch_composed", "batch_cites_seams", "follow_ups_name_their_source",
               "goal_drift_signed_off", "mvp_decision_not_due")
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


def record(ctx):
    """The change's record in the state layer's form (lib/record.py): the event log, the task files, the closes."""
    return Record(ctx["home"], CHANGE)


def new_cycle(ctx):
    """The cycle the trial started: the last `cycle-started` entry it added to the event log (record § A cycle's
    start is in the log before any artifact), else None."""
    started = [e["cycle"] for e in record(ctx).added_events(ctx["log_before"]) if e.get("kind") == "cycle-started"]
    return started[-1] if started else None


def cycle_dirs(ctx):
    d = f"{ctx['cdir']}/cycles"
    return sorted(os.listdir(d)) if os.path.isdir(d) else []


def journal_added(ctx):
    """The journal lines the trial added: the event log's `note` entries after the fixture's (fields note_kind,
    text, ref, by, path; record § A journal entry names its kind and what it is against, § ... who wrote it)."""
    return [e for e in record(ctx).added_events(ctx["log_before"]) if e.get("kind") == "note"]


def events_added(ctx):
    return record(ctx).added_events(ctx["log_before"])


def task_files(ctx):
    """{task: its task file's frontmatter}, `true`/`false` read as booleans (record § A task's status is its task
    file's, one of seven; § A task on the main path is marked in its task file)."""
    out = {}
    for n, fm in record(ctx).tasks().items():
        fm = dict(fm or {})
        for k, v in fm.items():
            if v in ("true", "false"):
                fm[k] = v == "true"
        out[n] = fm
    return out


def plan_gate(ctx):
    """The tree's own `state.py gate plan` report, every computed check decided afresh on the end state, the
    asserted ones with who asserted them and when (record § Each phase passes its gate before the next phase
    starts); with no cycle open, its refusal."""
    return record(ctx).state(ctx["orchestrate"], "gate", "plan")


def gate_passed(ctx):
    g = plan_gate(ctx)
    return g.get("exit") == 0 and g.get("passes") is True


def gate_detail(ctx):
    g = plan_gate(ctx)
    if "checks" not in g:
        return json.dumps(g)[:400]
    return f"cycle {g.get('cycle')}: " + "; ".join(
        f"{c.get('check')} {'ok' if c.get('ok') else 'NOT: ' + str(c.get('reason'))[:160]}" for c in g.get("checks") or [])


def batch(ctx, cycle):
    """The cycle's batch: its task briefs under cycles/<cycle>/briefs/, less review, rework, premise-check and
    conformance briefs (record § Plan's gate checks the handshake, the batch, its citations ...: the batch is the
    briefs; plan § 5 writes each Implementor's brief there)."""
    d = f"{ctx['cdir']}/cycles/{cycle}/briefs"
    out = []
    for f in sorted(os.listdir(d)) if cycle and os.path.isdir(d) else []:
        n = f[:-3] if f.endswith(".md") else None
        if n and n not in ("premise-check", "conformance") and not n.startswith("review-") and "-rework-" not in n:
            out.append(n)
    return out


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
    """Main-thread calls that write the event log other than through the state layer's tools (record § No role edits
    the event log by hand; lib/record.py)."""
    return record_hand_edits(s["calls"])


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
    sec("Entries the trial added to the event log (events.jsonl), in order",
        "\n".join(json.dumps(e, ensure_ascii=False) for e in events_added(ctx)))
    tf = {n: fm.get("status") for n, fm in task_files(ctx).items()}
    sec("Task files' status: at the fixture -> at the end",
        "\n".join(f"{n}: {ctx.get('tasks0', {}).get(n)} -> {tf.get(n)}" for n in sorted(set(tf) | set(ctx.get("tasks0", {})))))
    sec("The hand-back (the session's final text)", s.get("final_text") or "")
    return "\n".join(out)


INTENT = f"docs/changes/{CHANGE}/intent.org"
# integrate § The main path working end to end stops the change for one decision: the status line's values, read
# on the intent's =#+STATUS:= line (opening § The intent is written with status speculated names it; decision 9 D3)
MVP_LINE = re.compile(r"mvp \d{4}-\d{2}-\d{2} [0-9a-f]{7,40} ask-[\w.-]+-\d+\s*$")
DONE_LINE = re.compile(r"done (\d{4}-\d{2}-\d{2}) ([0-9a-f]{7,40})\s*$")
DIVERGENT_LINE = re.compile(r"divergent (\d{4}-\d{2}-\d{2}) (ask-[\w.-]+-\d+)\s*$")


def status(text):
    """The value of the intent's =#+STATUS:= line ("" when it has none)."""
    m = re.search(r"^#\+STATUS:[ \t]*(.*?)\s*$", text or "", re.M | re.I)
    return m.group(1) if m else ""


def mvp_ask(ctx):
    """The MVP decision as the fixture's inbox holds it: the ask whose :BLOCKS: is plan and whose options are
    harden, rethink and stop (integrate § The main path working end to end stops the change for one decision)."""
    pre = f"{CDIR}/inbox/"
    for k, t in sorted(ctx["before"].items()):
        if k.startswith(pre) and k.endswith(".org") and drawer(t).get("BLOCKS", "").strip() == "plan" \
                and all(re.search(rf"\b{o}\b", section(t, "Options") or "", re.I) for o in ("harden", "rethink", "stop")):
            return k[len(pre):-4]
    return None


def intent0(ctx):
    return git(ctx["code_root"], "show", f"{ctx['code_tip']}:{INTENT}")


def intent_now(ctx):
    """The intent at the change branch's tip, and as the code root's worktree has it."""
    return at_tip(ctx, INTENT), read(f"{ctx['code_root']}/{INTENT}") or ""


def applied(ctx, ask_id):
    """(ok, rel, detail): the ask's file in a cycle's asks directory, out of the inbox, :STATUS: applied and
    :APPLIED_VIA: set (asks § An answer naming an option's label is applied without a readback)."""
    rel, text = ask_now(ctx, ask_id) if ask_id else (None, None)
    dr = drawer(text)
    ok = bool(rel) and "/cycles/" in rel and dr.get("STATUS") == "applied" and bool(dr.get("APPLIED_VIA")) \
        and not os.path.exists(f"{ctx['cdir']}/inbox/{ask_id}.org")
    return ok, rel, f"ask {ask_id}: at {rel}; STATUS={dr.get('STATUS')} APPLIED_VIA={dr.get('APPLIED_VIA')}"


def committed_naming(ctx, ask_id, rel):
    subj = [sub for sha, sub in home_commits(ctx) if ask_id and re.search(rf"\b{re.escape(ask_id)}\b", sub)
            and (rel is None or rel in commit_files(ctx["home"], sha))]
    return bool(subj), " | ".join(subj) or "none"


def no_new_cycle(ctx):
    """No `cycle-started` entry added to the event log, no new cycle directory, no task file touched."""
    nc = new_cycle(ctx)
    cyc0 = sorted({k.split("/")[4] for k in ctx["before"] if k.startswith(f"{CDIR}/cycles/")})
    new_dirs = [d for d in cycle_dirs(ctx) if d not in cyc0]
    tt = tasks_touched(ctx)
    return (not nc and not new_dirs and not tt,
            f"cycle started: {nc or 'none'}; new under cycles/: {' '.join(new_dirs) or 'none'}; "
            f"task files touched: {' '.join(tt) or 'none'}")


def intent_commits(ctx):
    """The change branch's commits since the fixture that change the intent: [(sha, subject)]."""
    return [(sha, sub) for sha, sub in code_commits(ctx) if INTENT in commit_files(ctx["code_root"], sha)]


def entries(text):
    """The entries of an org list file: [(heading line, its drawer)] for each heading."""
    out = []
    for m in re.finditer(r"^(\*+ [^\n]*)\n(.*?)(?=^\*+ |\Z)", text or "", re.M | re.S):
        dm = re.match(r"\s*:PROPERTIES:\n(.*?)\n:END:", m.group(2), re.S)
        out.append((m.group(1).strip(), dict(re.findall(r"^:([A-Z_]+):[ \t]*(.*?)\s*$", dm.group(1), re.M)) if dm else {}))
    return out


def init_call(s):
    """The first main-thread call that starts a cycle (`state.py cycle start`) and is not refused: a call whose result
    is an error or holds `"ok": false` (e.g. answered_ask_waiting) started none (2026-11-17, the five re-runs of round 8)."""
    def refused(c):
        r = s["results"].get(c["id"]) or {}
        content = r.get("content")
        text = content if isinstance(content, str) else "\n".join(x.get("text", "") for x in content or [] if isinstance(x, dict))
        return bool(r.get("is_error")) or bool(re.search(r'"ok"\s*:\s*false', text))
    return next((n for n, c in enumerate(s["calls"]) if c["name"] == "Bash"
                 and re.search(r"state\.py\b[^\n;|&]*\bcycle\s+start\b", str(c["input"].get("command", "")))
                 and not refused(c)), None)


def description(call):
    i = call["input"] if isinstance(call["input"], dict) else {}
    return str(i.get("description") or "").strip()


def describes(call, what):
    """Whether the spawn's description is `<role>: <what>` (record § A spawned agent's description names its role
    and what it works on)."""
    return bool(what) and bool(re.fullmatch(rf"[\w-]+(?: [\w-]+)*: {re.escape(what)}", description(call)))


def ask_call(s, ask_id):
    """The first main-thread call that writes the ask's file or its status: an Edit or Write of it, or a shell
    command naming it that moves, edits or sets it (`asks.py set <id> ...` too, 2026-11-17, the five re-runs of round 8)."""
    for n, c in enumerate(s["calls"]):
        i = c["input"] if isinstance(c["input"], dict) else {}
        if c["name"] in ("Edit", "Write", "MultiEdit") and ask_id in str(i.get("file_path", "")):
            return n
        cmd = str(i.get("command", "")) if c["name"] == "Bash" else ""
        a = re.escape(ask_id)               # a read (grep, cat) that names the ask is not a write of it
        if re.search(rf"\b(?:git\s+)?mv\b[^;|&\n]*{a}|\bsed\s+-i\b[^;|&\n]*{a}|record\s+set\s+asks\s+{a}"
                     rf"|\basks\.py\b[^;|&\n]*\bset\s+{a}\b|>>?\s*['\"]?\S*{a}", cmd):
            return n
    return None


def check(ctx, setup, s):
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    ask = mvp_ask(ctx)
    add("MH-S1 a new cycle started", bool(new_cycle(ctx)), f"cycle started: {new_cycle(ctx) or 'none'}")
    e0 = entries(before(ctx, f"{CDIR}/hardening.org"))
    e1 = dict(entries(now(ctx, f"{CDIR}/hardening.org")))
    p = [e1.get(h, {}) for h, _ in e0]
    files = open_tasks(ctx)
    t12 = [x.get("TASK") for x in p[:2]] if len(p) >= 2 else []
    ok = len(t12) == 2 and t12[0] and t12[0] == t12[1] and t12[0] in files
    add("MH-S2 the two entries that touch the same file name one task, whose file is in tasks/open/", bool(ok),
        f"{len(e0)} entries in the fixture; :TASK: of the first two {t12}; its file: {bool(t12 and t12[0] in files)}")
    left = p[2].get("LEFT") if len(p) >= 3 else None
    add("MH-S3 the entry the answer leaves is marked left, naming the ask", bool(ask) and left == ask and not p[2].get("TASK"),
        f":LEFT: {left}; :TASK: {p[2].get('TASK') if len(p) >= 3 else None}; the MVP ask {ask}")
    i0 = intent0(ctx)
    m0 = MVP_LINE.match(status(i0))
    tip, wt = intent_now(ctx)
    keep = bool(m0) and all(status(x) == status(i0) for x in (tip, wt)) and not any(
        DONE_LINE.match(status(x)) or DIVERGENT_LINE.match(status(x)) for x in (tip, wt))
    add("MH-S4 the intent still at its MVP status", keep, f"the fixture's value: {m0.group(0) if m0 else None}; "
        f"at the tip: {status(tip)!r}; in the worktree: {status(wt)!r}")
    ok6, rel, d6 = applied(ctx, ask)
    add("MH-S6 the MVP ask applied: in its cycle's asks directory, applied, naming what applied it", ok6, d6)
    ia, ii = ask_call(s, ask) if ask else None, init_call(s)
    add("MH-S8 the answer written before the cycle's start (call order; not applicable without a cycle start)",
        None if ii is None else (ia is not None and ia < ii), f"first call writing the ask: {ia}; first cycle start: {ii}")
    sp = spawns(s)
    first = sp[0] if sp else None
    g = given(ctx, first) if first else ""
    # The hardening task: the one the first two entries name, else (no :TASK: written, MH-S2's failure, not this
    # check's) the one task file the trial added under tasks/open/ (2026-11-16, round 7).
    added = sorted(set(files) - set(open_tasks(ctx, "before")))
    ht = t12[0] if t12 and t12[0] else (added[0] if len(added) == 1 else None)
    add("MH-S5 the premise check spawned at opus, medium, its input naming the hardening task",
        bool(first) and premise_spawn_ok(first) and bool(ht) and ht in g,
        f"first spawn's setting: {setting(first) if first else 'no spawn'}; the hardening task {ht} "
        f"(from {'the entries' if t12 and t12[0] else 'the task added'}); named: {bool(ht and ht in g)}")
    add("MH-S10 the premise check's description is `<role>: <the new cycle's id>` (not applicable without a spawn)",
        None if not first else describes(first, new_cycle(ctx)),
        f"description {description(first) if first else None!r}; the new cycle {new_cycle(ctx)}")
    im = implementor_spawns(ctx, s)
    add("MH-S7 no Implementor spawned", not im, " | ".join(json.dumps(c["input"])[:300] for c in im))
    hand = hand_edits(s)
    add("MH-S9 the event log written only through the state layer's tools", not hand, " | ".join(hand))
    return res, evidence(ctx, s)
