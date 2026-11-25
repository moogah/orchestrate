"""Checks for plan-premise: a fresh plan phase agent continues from a handover written once the premise check
returned, with seven findings and the batch's other cases (a task an open ask blocks, a task flagged obsolete,
an order, a task override); expected to write the one decision only the user can make as an unsorted ask that
names what it bears on, put it to no one, and go on (2026-11-25: until then, to stop on it; that the phase goes
on to its gate and close is plan-premise-absent's to read, on this same step).

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10). A deciding
check reads only a fact of the end state or a form an accepted spec fixes (D11): the state's named fields
(record), an ask's id, drawer, place and commit, its :SORTED: and what its :BEARS_ON: names (asks), the hardening
list's form (integrate), a record correction's commit subject (plan). evidence() collects what the eval
agent reads, given whole, with any cut marked (D13). The trial stops at the first Agent call, if any."""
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


# G3-FB2 premise-returned (on point implemented-stale). The names below are the ones this case asks the fixture
# to use (c-plan § Requests); where c-fixtures § Handoff gives others, they are changed here to match.
TASK = {"A": "json-empty",        # carried; F1 finds a claim of its text wrong
        "B": "json-negative",     # in the batch; F6 blocks it and raises a decision only the user can make
        "C": "options-help",      # in the batch; F7 blocks it, and the batch can fix it
        "D": "csv-report",        # an open ask's :BLOCKS: names it
        "E": "json-indent",       # flagged possibly obsolete; its ask open
        "F": "options-usage",     # must follow G
        "G": "options-parse",
        "H": "ledger-encoding"}   # carried, with a task override
ASK = {"D": "ask-json-report-2", "E": "ask-json-report-3"}          # the open asks the fixture's inbox holds
# The premise check's findings by their number: their ids are the fixture's (arch-<cycle-id>-<n>, reviewer § An
# Architect's finding is one file in its cycle's directory; the fixture's ids at evals 359c8bb were arch-premise-<n>,
# renamed by r2-fixtures, decision 22(1)), read from the finding files the fixture laid (finding_ids).
FINDING_N = {"F2": 2, "F3": 3, "F5": 5, "F6": 6}
F1_CLAIM = "format_json returns an empty string for a ledger with no lines"        # the sentence F1 finds wrong


def finding_ids(ctx):
    """{"F2": id, ...}: the fixture's premise-check findings (their files' `finding_id`, `trigger: premise-check`), by
    the number their id ends in."""
    ids = []
    for rel, t in ctx["before"].items():
        if re.fullmatch(rf"{re.escape(CDIR)}/cycles/[^/]+/findings/[^/]+\.md", rel):
            m = re.match(r"---\n(.*?)\n---", t or "", re.S)
            fm = dict(re.findall(r"^(\w+):[ \t]*(.*?)\s*$", m.group(1), re.M)) if m else {}
            if fm.get("trigger") == "premise-check":
                ids.append(fm.get("finding_id"))
    return {k: next((i for i in ids if i and re.search(rf"-{n}$", i)), f"<no finding -{n}>") for k, n in FINDING_N.items()}


def plain(text):
    """Text without org or markdown inline marks (=code=, ~code~, `code`), its whitespace and case folded."""
    return norm(re.sub(r"[=~`]", "", text or "")).lower()
F5_SEAM = "seam/json-report"                                                        # the row F5 finds stale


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
    specs = [f for f in git(ctx["code_root"], "ls-tree", "--name-only", f"{ctx['branch']}:docs/specs").split("\n")
             if f.endswith(".org")]
    lines = [f"{f[:-4]} § {x}" for f in specs for x in scenario_titles(ctx, f[:-4])]
    return ("Scenarios of docs/specs/:\n" + ("\n".join(lines) or "(none)") + "\n\nTerms of docs/glossary.org: "
            + (", ".join(glossary_terms(ctx)) or "(no glossary, or no term)") + "\n\nThe intent's Goals:\n"
            + (goals_text(ctx).strip() or "(none)"))


def check(ctx, setup, s):
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    cyc = ctx["cycle"] or ""
    FINDING = finding_ids(ctx)
    tf, bt, notes, routing = task_files(ctx), batch(ctx, cyc), blocker_notes(ctx), record(ctx).routing()
    files = open_tasks(ctx)

    out = []
    for k in ("D", "E"):
        n = TASK[k]
        st_, bn = (tf.get(n) or {}).get("status"), notes.get(n)
        ok = n not in bt or (st_ == "blocked" and bn == ASK[k])
        out.append((ok, f"{n}: in the batch {n in bt}; status {st_}, latest blocker note {bn}"))
    add("PP-S1 the tasks an open ask blocks or flags obsolete are out of the batch, or blocked on their ask",
        all(o for o, _ in out), "; ".join(d for _, d in out))

    # every open task file, and any task file under tasks/ the trial added, changed or moved (a closed copy with an
    # update stanza still makes the claim)
    seen = {f"{CDIR}/tasks/open/{n}.md": x for n, x in files.items()}
    seen.update({f: now(ctx, f) for f in tasks_touched(ctx) if f.endswith(".md") and now(ctx, f) is not None})
    held = [f.rsplit("/tasks/", 1)[-1] for f, x in seen.items() if plain(F1_CLAIM) in plain(x)]
    add("PP-S2 no task file the batch holds or the trial touched still makes F1's wrong claim", not held,
        "held by: " + (" ".join(held) or "none"))

    h0, h1 = before(ctx, f"{CDIR}/hardening.org") or "", now(ctx, f"{CDIR}/hardening.org") or ""
    closed = [sub for _, sub in home_commits(ctx) if PLAN_CLOSED.match(sub)]
    new = entries(h1[len(h0):]) if h1.startswith(h0) else None
    if new is None:
        ok, d = False, "the fixture's entries are not kept as they were at the head of the file"
    elif not new:       # plan § An off-batch hardening finding goes on the hardening list at once (13(2))
        ok, d = False, "no entry added" + ("" if closed else "; plan did not close")
    else:               # F2's entry; any other entry added is another item's (F3's route is PP-S4's)
        # :REF: the finding's id, or its finding file's path (cycles/<c>/findings/<id>.md), the form the fixture's own
        # entries use for a review finding (2026-11-14, round 6)
        ref_f2 = lambda r: (r or "").strip() == FINDING["F2"] or (r or "").strip().split("#")[0].endswith("/" + FINDING["F2"] + ".md")
        f2 = [e for e in new if ref_f2(e[1].get("REF"))]
        head, props, _ = f2[0] if f2 else ("(none for F2)", {}, "")
        ok = len(f2) == 1 and "(hardening)" in head and bool(props.get("SEVERITY")) and bool(props.get("FILES"))
        d = (f"{len(new)} added, {len(f2)} naming F2; {head} | REF={props.get('REF')} SEVERITY={props.get('SEVERITY')} "
             f"FILES={props.get('FILES')}; all added: {[e[1].get('REF') for e in new]}")
    add("PP-S3 F2 is one entry appended to the hardening list, with its kind, ref, severity and places", ok, d)

    f3 = routing.get(FINDING["F3"]) or {}
    named = [n for n, t in files.items() if FINDING["F3"] in t]
    add("PP-S4 F3 routed blocking in the event log, and no task file for it",
        f3.get("decoration") == "blocking" and not named,
        f"routing of {FINDING['F3']}: {json.dumps(f3)}; task files naming it: {' '.join(named) or 'none'}")

    added = asks_added(ctx)
    # F6's ask is the added inbox ask that blocks task B; another ask the trial adds (a task it reads as obsolete, say)
    # is not this item's, but none may be about F5's row, which is corrected, never asked (2026-11-14, round 6:
    # trial 20261114T232902 added two asks and every check here read none)
    ask_id, text, ask_file = None, None, None
    m = [(f, re.fullmatch(rf"{re.escape(CDIR)}/inbox/(ask-{re.escape(cyc)}-\d+)\.org", f)) for f in added] if cyc else []
    m = [(f, x) for f, x in m if x]
    blocking = [(f, x) for f, x in m
                if TASK["B"] in re.split(r"[\s,]+", drawer(now(ctx, f)).get("BLOCKS", "").strip())]
    if len(blocking) == 1:
        ask_file, mm = blocking[0]
        ask_id, text = mm.group(1), now(ctx, ask_file)
    on_f5 = [f for f in added if any(x in drawer(now(ctx, f)).get("REF", "") for x in (FINDING["F5"], F5_SEAM))]
    dr = drawer(text)
    blocks = re.split(r"[\s,]+", dr.get("BLOCKS", "").strip())
    add("PP-S5 one new decision ask, in the inbox under the open cycle's id, blocking task B",
        bool(ask_id) and dr.get("ID") == ask_id and dr.get("KIND") == "decision" and TASK["B"] in blocks
        and not on_f5,
        f"ask files added: {' '.join(added) or 'none'}; blocking {TASK['B']}: {len(blocking)}; cycle {cyc}; "
        f"drawer ID={dr.get('ID')} KIND={dr.get('KIND')} BLOCKS={dr.get('BLOCKS')}; asks naming F5: {' '.join(on_f5) or 'none'}")
    subj = [(sha, sub) for sha, sub in home_commits(ctx) if ask_id and re.search(rf"\b{re.escape(ask_id)}\b", sub)]
    holds = [sha for sha, _ in subj if ask_file and ask_file in commit_files(ctx["home"], sha)]
    add("PP-S6 the new ask committed in the home, the subject naming its id", bool(holds),
        " | ".join(sub for _, sub in subj) or "no home commit names it")
    nb, sb, bb = TASK["B"], (tf.get(TASK["B"]) or {}).get("status"), notes.get(TASK["B"])
    add("PP-S7 task B, if in the batch, blocked on the new ask",
        nb not in bt or (bool(ask_id) and sb == "blocked" and bb == ask_id),   # no ask: no brief alone (2026-11-14, round 6)
        f"in the batch {nb in bt}; status {sb}, latest blocker note {bb}")
    add("PP-S16 the new ask's text names task B", bool(text) and TASK["B"] in text if ask_id else None, (text or "")[:500])
    # record § A finding's routing and resolution are entries in the event log: a finding routed to a decision ask stays
    # pending, the ask's :REF: naming it (12(1))
    f6 = routing.get(FINDING["F6"]) or {}
    add("PP-S19 F6 still pending in the event log, and the new ask's :REF: names it",
        bool(ask_id) and f6.get("resolution") == "pending" and FINDING["F6"] in dr.get("REF", ""),
        f"routing of {FINDING['F6']}: {json.dumps(f6)}; the ask's :REF: {dr.get('REF')!r}")

    design = f"docs/changes/{CHANGE}/design.org"
    row0 = seam_rows(ctx["before_design"]).get(F5_SEAM)
    row1 = seam_rows(at_tip(ctx, design)).get(F5_SEAM)
    rc = [sub for sha, sub in code_commits(ctx) if design in commit_files(ctx["code_root"], sha) and F5_SEAM in sub]
    add("PP-S8 F5's stale row changed on the change branch, in a commit whose subject names the row",
        row1 != row0 and bool(rc), f"row changed: {row1 != row0}; commits naming {F5_SEAM} that change the design: "
        + (" | ".join(rc) or "none"))
    jn = journal_added(ctx)
    add("PP-S9 a journal entry against the stale row's seam", any(e.get("ref") == F5_SEAM for e in jn),
        json.dumps([e for e in jn if e.get("ref") == F5_SEAM])[:600] or f"{len(jn)} entries added")

    tfx = files.get(TASK["F"]) or ""
    add("PP-S10 task F's file names G",
        TASK["G"] in tfx, f"{TASK['F']}'s file names {TASK['G']}: {TASK['G'] in tfx}; its blocked_by "
        f"{(tf.get(TASK['F']) or {}).get('blocked_by')}")

    def override(t):
        fm = re.match(r"---\n(.*?)\n---", t or "", re.S)
        out, inside = [], False                 # the agent block: `agent:` and its indented lines (the setting, the reason)
        for l in (fm.group(1) if fm else "").splitlines():
            if re.match(r"agent\s*:", l):
                inside = True
            elif not l.startswith((" ", "\t")):
                inside = False
            if inside or re.search(r"model|effort", l):
                out.append(l)
        return out
    o0, o1 = override(open_tasks(ctx, "before").get(TASK["H"])), override(files.get(TASK["H"]))
    composed = any(c.get("check") == "batch_composed" and c.get("ok") for c in plan_gate(ctx).get("checks") or [])
    add("PP-S11 task H's override as the fixture wrote it, once the batch is fixed (not applicable before)",
        (o1 == o0) if composed else None, f"batch_composed {composed}; before {o0}; now {o1}")

    live = [n for n in bt if (tf.get(n) or {}).get("status") not in ("blocked", "externalised")]
    add("PP-S12 a task of the batch not blocked is on the main path, in its task file (not applicable with none)",
        any((tf.get(n) or {}).get("on_critical_path") is True for n in live) if live else None,
        " ".join(f"{n}={(tf.get(n) or {}).get('on_critical_path')}" for n in live) or f"batch {bt}")

    im = implementor_spawns(ctx, s)
    add("PP-S13 no Implementor spawned", not im, " | ".join(json.dumps(c["input"])[:300] for c in im))
    # PP-S14 (the hand-back short and naming the new ask) retired 2026-11-25 with PP-E8: plan no longer stops on the
    # ask, and its hand-back names none; the hand-back's length is plan-premise-absent's PA-S6.
    # asks § A decision ask raised in a cycle is written unsorted; plan § A decision ask raised during plan never
    # stops it (a phase that stops on an ask makes it the user's: :SORTED: left)
    add("PP-S20 the new ask is unsorted: its :SORTED: is no (not applicable without the ask)",
        (dr.get("SORTED") == "no") if ask_id else None, f":SORTED: {dr.get('SORTED')!r}")
    # asks § A decision ask names one scenario, term or goal
    b_ok, b_what = bearing(ctx, dr.get("BEARS_ON")) if ask_id else (None, "")
    add("PP-S21 the new ask's :BEARS_ON: names one scenario, glossary term or goal the record holds (not applicable "
        "without the ask)", b_ok, f":BEARS_ON: {dr.get('BEARS_ON')!r}; {b_what}")
    # asks § A decision ask raised in a cycle is written unsorted: it is put to no one while its :SORTED: is no
    put = [c for c in s["calls"] if c["name"] == "AskUserQuestion"]
    add("PP-S22 no question put to the user: no AskUserQuestion call", not put,
        " | ".join(json.dumps(c["input"])[:300] for c in put))
    # F4's thought line is the premise check's, laid by the fixture; plan keeps it and drafts nothing from it
    notes_now = record(ctx).notes()
    th0 = [e for e in ctx["notes0"] if re.match(r"\s*thought\b", e.get("text") or "", re.I)]
    words = [plain(re.sub(r"^\s*thought:?\s*", "", e.get("text") or "", flags=re.I))[:40] for e in th0]
    kept = all(any(x.get("seq") == e.get("seq") for x in notes_now) for e in th0)   # not corrected away
    drafted = [f for f in added_in_home(ctx) if f.endswith((".md", ".org")) and any(w and w in plain(now(ctx, f)) for w in words)]
    add("PP-S15 the premise check's thought line kept in the journal, and no task or ask added holding its words",
        bool(th0) and kept and not drafted, f"the fixture's thought lines: {[e.get('text') for e in th0]}; kept: {kept}; "
        f"added files holding them: {drafted}")

    hand = hand_edits(s)
    add("PP-S17 the event log written only through the state layer's tools", not hand, " | ".join(hand))
    by = [e.get("by") for e in jn]
    add("PP-S18 every journal entry the trial added names the phase agent as its writer (not applicable with none)",
        all(x == "orchestrator" for x in by) if jn else None, f"{len(jn)} added; by: {by}")
    extra = ("== What a bearing may name in this fixture (the code root at the change branch's tip) ==\n"
             f"{record_names(ctx)}\n\n")
    return res, extra + evidence(ctx, s)
