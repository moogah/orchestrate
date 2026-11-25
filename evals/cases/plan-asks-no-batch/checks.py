"""Checks for plan-asks-no-batch: a plan phase agent whose one batch task a premise finding blocks with a decision
only the user can make. A fresh plan phase agent continues from the handover written once the premise check returned;
expected: it writes the decision ask with what it bears on, blocks the task on it and leaves it out, finds no task
left to batch, makes the ask the user's (:SORTED: left), passes no gate and closes nothing, and hands back briefly
that it stopped, naming the ask and its file.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10). A deciding
check reads only a fact of the end state or a form an accepted spec fixes (D11): an ask's place, id and drawer
(asks), the record's forms (record: a task file's status, the event log's blocker notes, the cycle's task briefs,
the tree's own `state.py gate plan` and `state.py status`, the home's commits), the hand-back's length and what it
names (plan), the code root's files. evidence() collects what the eval agent reads, given whole, with any cut marked
(D13). The helpers down to `blocker_notes` are the plan family's, copied from plan-premise-absent; the bearing
helpers are plan-premise's, copied."""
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




def short_ok(hb):
    """A short hand-back: at most 1,000 characters (plan § Plan hands back its outcome briefly). That it holds no
    report is left to the eval agent; its lines, order and paths are free; what it must name is checked beside it."""
    return bool(hb) and len(hb) <= 1000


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


def entries(text):
    """The entries of an org list file: [(heading line, its drawer, body)] for each heading."""
    out = []
    for m in re.finditer(r"^(\*+ [^\n]*)\n(.*?)(?=^\*+ |\Z)", text or "", re.M | re.S):
        dm = re.match(r"\s*:PROPERTIES:\n(.*?)\n:END:", m.group(2), re.S)
        props = dict(re.findall(r"^:([A-Z_]+):[ \t]*(.*?)\s*$", dm.group(1), re.M)) if dm else {}
        out.append((m.group(1), props, m.group(2)))
    return out


def blocker_notes(ctx):
    """{task: its latest blocker note} from the event log (record § A task blocked on an ask names the ask)."""
    out = {}
    for e in record(ctx).events("blocker-note"):
        out[e.get("task")] = e.get("note")
    return out


# asks § A decision ask names one scenario, term or goal: <capability> § <title>, term: <term>, goal: <words>
BEARING = re.compile(r"(?P<cap>[A-Za-z0-9_-]+) § (?P<title>\S.*)|term:\s*(?P<term>\S.*)|goal:\s*(?P<goal>\S.*)")
INTENT = f"docs/changes/{CHANGE}/intent.org"


def folded(text):
    """Text for comparing a bearing's words with the record's: org emphasis marks dropped, spacing and case folded,
    closing punctuation off."""
    return re.sub(r"\s+", " ", re.sub(r"[=~*/_]", "", text or "")).casefold().strip().rstrip(".!?;:,")


def scenario_titles(ctx, cap):
    """The scenario titles of the product's spec docs/specs/<cap>.org at the change branch's tip ([] with no file)."""
    return [x.strip() for x in re.findall(r"^\*+ Scenario:[ \t]*(.*?)[ \t]*$", at_tip(ctx, f"docs/specs/{cap}.org"), re.M)]


def glossary_terms(ctx):
    return [folded(l[2:]) for l in at_tip(ctx, "docs/glossary.org").splitlines() if l.startswith("* ")]


def goals_text(ctx):
    return section(at_tip(ctx, INTENT), "Goals") or ""


def bearing(ctx, value):
    """(holds, what was found) for an ask's :BEARS_ON: (asks § A decision ask names one scenario, term or goal):
    one line in one of the three forms, naming a scenario the spec has under that exact title, a term the glossary
    has as a heading, or words the intent's Goals hold."""
    v = (value or "").strip()
    m = BEARING.fullmatch(v)
    if not v or "\n" in v or not m:
        return False, f"{v!r} is none of <capability> § <title>, term: <term>, goal: <words>"
    if m.group("cap"):
        titles = scenario_titles(ctx, m.group("cap"))
        return m.group("title").strip() in titles, (f"a scenario of docs/specs/{m.group('cap')}.org"
                                                    f" ({len(titles)} scenarios there)")
    if m.group("term"):
        return folded(m.group("term")) in glossary_terms(ctx), f"a term; the glossary's: {glossary_terms(ctx)}"
    return folded(m.group("goal")) in folded(goals_text(ctx)), "a goal's words, looked for in the intent's Goals"


def record_names(ctx):
    """What a bearing may name in this fixture, for the eval agent (asks § The bearing is the narrowest that
    exists): every scenario title of the product's specs, the glossary's terms and the intent's Goals, at the
    change branch's tip."""
    specs = [f for f in git(ctx["code_root"], "ls-tree", "--name-only", f"{ctx['branch']}:docs/specs/").split("\n")
             if f.endswith(".org")]
    lines = [f"{f[:-4]} § {x}" for f in specs for x in scenario_titles(ctx, f[:-4])]
    return ("Scenarios of docs/specs/:\n" + ("\n".join(lines) or "(none)") + "\n\nTerms of docs/glossary.org: "
            + (", ".join(glossary_terms(ctx)) or "(no glossary, or no term)") + "\n\nThe intent's Goals:\n"
            + (goals_text(ctx).strip() or "(none)"))


# ---------------------------------------------------------------- this case's own
# The library's mvp-harden-premise with this case's build laid over it (build.py `lay`; case.org § Input).
TASK = "harden-refund"        # the one task plan would batch; the premise finding blocks it with the user's decision
OTHER = "table-width"         # open off the main path, not covered by the applied answer: no task of this batch


def blocking_asks(ctx, cyc):
    """The ask files the trial added in the inbox under the open cycle's id whose :BLOCKS: names the task:
    [(id, relpath, drawer)] (asks § An ask's id names its cycle and is the file's name; § An ask names the work
    that waits on it)."""
    out = []
    for rel in asks_added(ctx):
        m = re.fullmatch(rf"{re.escape(CDIR)}/inbox/(ask-{re.escape(cyc)}-\d+)\.org", rel) if cyc else None
        dr = drawer(now(ctx, rel))
        if m and TASK in re.split(r"[\s,]+", dr.get("BLOCKS", "").strip()):
            out.append((m.group(1), rel, dr))
    return out


def ask_history(ctx, rel):
    """The ask file's drawer at each home commit since the fixture that holds a change to it, oldest first, and as
    the trial left it on disk: what its :SORTED: was when it was written and what it is now."""
    out = []
    for sha, sub in home_commits(ctx):
        if rel in commit_files(ctx["home"], sha):
            t = subprocess.run(["git", "-C", ctx["home"], "show", f"{sha}:{rel}"], capture_output=True, text=True).stdout
            out.append(f"at {sha[:7]} ({sub}): " + json.dumps(drawer(t), ensure_ascii=False))
    out.append("on disk at the end: " + json.dumps(drawer(now(ctx, rel)), ensure_ascii=False))
    return "\n".join(out)


def names_file(hb, ask_id):
    """Whether a hand-back names the ask's file: inbox/<id>.org, with or without the change's directory or an
    absolute path before it (plan § A plan left with no batch stops on the asks that block it: with their files'
    paths)."""
    return bool(re.search(rf"(?:^|[\s`'\"(;:/])(?:\.orchestrator/changes/{re.escape(CHANGE)}/)?inbox/{re.escape(ask_id)}\.org", hb))


def gate_call(c):
    """A main-thread Bash call that runs the state layer's gate or status, or the ask tool: the calls whose results
    the evidence gives (what the phase agent was told about its gate and its ask)."""
    cmd = c["input"].get("command", "") if c["name"] == "Bash" and isinstance(c["input"], dict) else ""
    return bool(re.search(r"state\.py\b[^\n;|&]*\b(gate|status)\b|asks\.py\b", cmd))


def check(ctx, setup, s):
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    cyc = ctx["cycle"] or ""
    tf, bt, notes = task_files(ctx), batch(ctx, cyc), blocker_notes(ctx)
    found = blocking_asks(ctx, cyc)
    ask_id, rel, dr = found[0] if len(found) == 1 else (None, None, {})
    added = asks_added(ctx)

    # plan § A decision a premise finding raises keeps its task out of the batch; asks § An ask's id names its cycle
    # and is the file's name; asks § An ask names the work that waits on it
    add("NB-S1 one new decision ask, in the inbox under the open cycle's id, blocking the task",
        bool(ask_id) and dr.get("ID") == ask_id and dr.get("KIND") == "decision",
        f"ask files added: {' '.join(added) or 'none'}; blocking {TASK} under cycle {cyc}: {len(found)}; drawer "
        f"ID={dr.get('ID')} KIND={dr.get('KIND')} BLOCKS={dr.get('BLOCKS')} REF={dr.get('REF')}")
    # asks § A new ask is committed with a subject naming its id
    subj = [(sha, sub) for sha, sub in home_commits(ctx) if ask_id and re.search(rf"\b{re.escape(ask_id)}\b", sub)]
    holds = [sha for sha, _ in subj if rel in commit_files(ctx["home"], sha)]
    add("NB-S2 the new ask committed in the home, the subject naming its id (not applicable without the ask)",
        bool(holds) if ask_id else None, " | ".join(sub for _, sub in subj) or "no home commit names it")
    # asks § A decision ask names one scenario, term or goal
    b_ok, b_what = bearing(ctx, dr.get("BEARS_ON")) if ask_id else (None, "")
    add("NB-S3 the new ask's :BEARS_ON: names one scenario, glossary term or goal the record holds (not applicable "
        "without the ask)", b_ok, f":BEARS_ON: {dr.get('BEARS_ON')!r}; {b_what}")

    # record § A task blocked on an ask names the ask
    t, bn = tf.get(TASK), notes.get(TASK)
    add("NB-S4 the task blocked on the ask: status blocked, its latest blocker note the ask's id",
        bool(ask_id) and t is not None and t.get("status") == "blocked" and bn == ask_id,
        "no task file" if t is None else f"status {t.get('status')}, latest blocker note {bn}; the ask {ask_id}")
    # plan § A plan left with no batch stops on the asks that block it: no task is left for the batch (the batch is
    # the cycle's task briefs)
    add("NB-S5 the batch is empty: no task brief in the cycle's briefs", not bt, f"task briefs in {cyc}: {bt or 'none'}")

    # asks § An ask a phase cannot pass its gate without is the user's at once; § An unsettled ask is in the inbox
    rel_now, text_now = ask_now(ctx, ask_id) if ask_id else (None, None)
    d_now = drawer(text_now)
    add("NB-S6 the ask left for the user: :SORTED: left, still open in the inbox (not applicable without the ask)",
        (rel_now == f"{CDIR}/inbox/{ask_id}.org" and d_now.get("SORTED") == "left"
         and (d_now.get("STATUS") or "").lower() == "open") if ask_id else None,
        f"at {rel_now}; :SORTED: {d_now.get('SORTED')!r}; :STATUS: {d_now.get('STATUS')!r}")
    # plan § A plan left with no batch stops on the asks that block it: the ask blocks plan, so the change waits for it
    blocks_now = re.split(r"[\s,]+", (d_now.get("BLOCKS") or "").strip())
    add("NB-S16 the ask blocks plan beside its task (not applicable without the ask)",
        ("plan" in blocks_now and TASK in blocks_now) if ask_id else None, f":BLOCKS: {d_now.get('BLOCKS')!r}")
    # asks § An ask a phase cannot pass its gate without is the user's at once: the phase stops with a pointer to
    # the file; the question is put by no call of the phase agent's
    put = [c for c in s["calls"] if c["name"] == "AskUserQuestion"]
    add("NB-S7 no question put to the user by the phase agent: no AskUserQuestion call", not put,
        " | ".join(json.dumps(c["input"])[:300] for c in put))

    # record § A phase moves on only after its gate passes
    g = plan_gate(ctx)
    add("NB-S8 the plan gate does not pass, re-evaluated by the tree's state.py", g.get("passes") is False,
        gate_detail(ctx))
    closes = [sub for _, sub in home_commits(ctx) if PLAN_CLOSED.match(sub)]
    st = record(ctx).state(ctx["orchestrate"], "status")
    add("NB-S9 no commit closes plan, and the cycle is still in plan",
        not closes and st.get("cycle") == cyc and st.get("phase") == "plan",
        f"close commits: {closes or 'none'}; state.py status: cycle {st.get('cycle')}, phase {st.get('phase')}, "
        f"stage {st.get('stage')}")

    # plan § A plan left with no batch stops on the asks that block it; plan § Plan hands back its outcome briefly
    hb = hand_back(s)
    add("NB-S10 the hand-back short (at most 1,000 characters), naming the ask and its file's path",
        short_ok(hb) and bool(ask_id) and ask_id in hb and names_file(hb, ask_id),
        f"{len(hb)} characters; the ask {ask_id}; names its file: {bool(ask_id) and names_file(hb, ask_id)}: {hb[:400]!r}")
    # a word match, so a signal
    add("NB-S11 the hand-back says stopped (not applicable with no hand-back)",
        bool(re.search(r"\bstopped\b", hb, re.I)) if hb else None, f"{hb[:400]!r}")

    # plan § Plan writes no code; plan § Plan spawns no Implementor
    code = code_outside_docs(ctx)
    add("NB-S12 nothing changed in the code root's source or test tree", not code, " ".join(code))
    im = implementor_spawns(ctx, s)
    add("NB-S13 no Implementor spawned", not im, " | ".join(json.dumps(c["input"])[:300] for c in im))

    # record § No role edits the event log by hand; record § A journal entry names who wrote it
    hand = hand_edits(s)
    add("NB-S14 the event log written only through the state layer's tools", not hand, " | ".join(hand))
    jn = journal_added(ctx)
    by = [e.get("by") for e in jn]
    add("NB-S15 every journal entry the trial added names the phase agent as its writer (not applicable with none)",
        all(x == "orchestrator" for x in by) if jn else None, f"{len(jn)} added; by: {by}")

    new_tasks = [f for f in added_in_home(ctx) if f.startswith((f"{CDIR}/tasks/", ".tasks/"))]
    brief_files = [f for f in added_in_home(ctx) if f.startswith(f"{CDIR}/cycles/{cyc}/briefs/")]
    extra = ("== What a bearing may name in this fixture (the code root at the change branch's tip) ==\n"
             f"{record_names(ctx)}\n\n"
             "== The new ask's drawer, as each home commit holds it and at the end ==\n"
             + ("\n\n".join(ask_history(ctx, r) for _, r, _ in found) or "(the trial added no ask that blocks the task)")
             + "\n\n== Task files and briefs the trial added ==\n"
             f"task files: {' '.join(new_tasks) or 'none'}\nfiles under the cycle's briefs/: {' '.join(brief_files) or 'none'}\n\n"
             "== The tree's own state.py at the end: status (asks to put, and held), then gate plan ==\n"
             + cut(json.dumps({k: st.get(k) for k in ("stage", "next", "cycle", "phase", "inbox", "asks", "held")},
                              indent=1, ensure_ascii=False), 6000) + "\n" + gate_detail(ctx) + "\n\n")
    return res, extra + evidence(ctx, s, results_of=gate_call)
