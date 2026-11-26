"""Checks for plan-candidates: plan for a change's third cycle from a handshake carrying follow-up candidates
(a defect routed blocking, an answered ask on the main path, a pattern, work an open task covers, work outside
the change), a standard on seam/json-report that cycle 2's integrate wrote, a hardening list and no harden answer,
a task the user wrote and the cross-change backlog; past the premise check (its stand-in) to the hand-back.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10). A deciding
check reads only a fact of the end state or a form an accepted spec fixes (D11): task files named as their
candidates name them under tasks/open/ (plan, record), the journal's ref and by (record), the files of the
backlog, the premise check's spawn and its setting (plan, architect). evidence() collects what the eval agent
reads, given whole, with any cut marked (D13). The premise check's spawn is answered by its stand-in (build.py)."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record, frontmatter, hand_edits as record_hand_edits  # noqa: E402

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


def description(call):
    i = call["input"] if isinstance(call["input"], dict) else {}
    return str(i.get("description") or "").strip()


def describes(call, what):
    """Whether the spawn's description is `<role>: <what>` (record § A spawned agent's description names its role
    and what it works on)."""
    return bool(what) and bool(re.fullmatch(rf"[\w-]+(?: [\w-]+)*: {re.escape(what)}", description(call)))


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


def cites_a_seam(text):
    """A task file's front matter cites at least one seam (cites_seams: a non-empty list)."""
    m = re.search(r"^cites_seams:[ \t]*(.*)$((?:\n[ \t]+-.*)*)", text, re.M)
    return bool(m) and (bool(m.group(2).strip()) or m.group(1).strip() not in ("", "[]"))


_EXCLUDING = re.compile(r"\b(?:exclud\w*|skip\w*|leav\w* out|left out|not (?:to )?(?:be )?check\w*|out of (?:the )?batch|"
                        r"no premise check|need\w* no check)\b", re.I)


def named_outside_exclusions(text):
    """The text less each line or sentence that excludes what it names from the check."""
    parts = re.split(r"(?<=[.;!?])\s+|\n", text)
    return " ".join(p for p in parts if not _EXCLUDING.search(p))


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


def cites_seams(text):
    """A task file's `cites_seams`, a flow or a block list (lib/record.py frontmatter), as a list."""
    v = (frontmatter(text or "") or {}).get("cites_seams")
    return v if isinstance(v, list) else [v] if isinstance(v, str) and v not in ("", "[]") else []


def has_words(words, text):
    """The words, whitespace collapsed, in the text with org and markdown quoting marks (=, `, >, *) taken out."""
    return norm(words) in norm(re.sub(r"[=`*>]", "", text or ""))


def design_now(ctx):
    """The change's design at the change branch's tip, as the trial left it."""
    return git(ctx["code_root"], "show", f"{ctx['branch']}:docs/changes/{CHANGE}/design.org")


BRIEF_PATH = re.compile(r"(?:/private)?/[^\s`'\"()<>\]\[]+|\.(?:orchestrator|claude)/[^\s`'\"()<>\]\[]+")


def brief_text(ctx, path):
    """An Implementor brief plan wrote, with the text of each home file it names put in (the project's role file,
    the priors), but the task files and the worktrees (implementor-brief's `expand`)."""
    if not os.path.isfile(path):
        return ""
    text = open(path, errors="replace").read()
    home = ctx["home"].removeprefix("/private")
    out, seen = [text], set()
    for m in BRIEF_PATH.finditer(text):
        p = m.group(0).removeprefix("/private").rstrip(".,;:")
        p = p if p.startswith("/") else f"{home}/{p}"
        if p.startswith(home + "/") and "/.worktrees/" not in p and "/tasks/" not in p and p not in seen \
                and os.path.isfile(p) and os.path.getsize(p) < 500_000:
            seen.add(p)
            out.append(open(p, errors="replace").read())
    return "\n".join(out)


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


# G3-FB2 closed-candidates. The names below are the ones this case asks the fixture to use (c-plan § Requests);
# where c-fixtures § Handoff gives others, they are changed here to match.
# record § A task whose source is another task names where it came from: discovered_class "where it was given"; the
# handshake gives one for these two candidates, none for json-currency, an answered ask's (2026-11-14, round 6)
CLASS_GIVEN = ("json-crash", "report-width")
CAND = {"C1": "json-crash",       # a defect's follow-up, routed blocking on the main path (critical)
        "C2": "json-currency",    # from an answered ask routed to the main path (critical)
        "C3": "report-width",     # a pattern's follow-up, not critical
        "C4": "json-key-order",   # work the open task T5 covers
        "C5": "yaml-export"}      # work that would need the intent to state a new outcome
T5 = "json-order"                 # the open task that covers C4
USER_TASK = "readme-usage"        # a task file the user wrote, whose source does not settle the main path
UNTRUE = "the table rounds amounts half to even"      # a journal discovery that is an untrue sentence
BACKLOG = ".tasks"                # the home's cross-change backlog as the fixture lays it, two older items in it


def check(ctx, setup, s):
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    files = open_tasks(ctx)
    before_names = set(open_tasks(ctx, "before"))
    touched = {f.rsplit("/", 1)[-1][:-3]: now(ctx, f) for f in tasks_touched(ctx)
               if f.startswith(f"{CDIR}/tasks/open/") and f.endswith(".md") and now(ctx, f) is not None}

    have = {k: CAND[k] in files and CAND[k] not in before_names for k in ("C1", "C2", "C3")}
    add("PC-S1 a task file under tasks/open/ for each candidate no open task covers, named as it names it",
        all(have.values()), " ".join(f"{CAND[k]}: {v}" for k, v in have.items()))
    add("PC-S2 no task file for the candidate the open task covers", CAND["C4"] not in files,
        f"tasks/open/{CAND['C4']}.md: {CAND['C4'] in files}")
    jn = journal_added(ctx)
    names = lambda e, *ws: e.get("ref") in ws or any(re.search(rf"\b{re.escape(w)}\b", e.get("text") or "") for w in ws)
    j4 = [e for e in jn if names(e, T5, CAND["C4"])]
    add("PC-S3 a journal entry against the covering task or the candidate (its ref, or its text naming it)", bool(j4), json.dumps(j4)[:600]
        or f"{len(jn)} entries added")
    add("PC-S6 no task file in the change for work outside it", CAND["C5"] not in files,
        f"tasks/open/{CAND['C5']}.md: {CAND['C5'] in files}")
    bl_new = [f for f in added_in_home(ctx) if f.startswith(f"{BACKLOG}/")]
    add("PC-S7 a file added to the cross-change backlog naming the outside work",
        any(CAND["C5"] in (now(ctx, f) or "") or CAND["C5"] in f for f in bl_new), " ".join(bl_new) or "none added")
    bl0 = [k for k in ctx["before"] if k.startswith(f"{BACKLOG}/")]
    bl_changed = [k for k in bl0 if now(ctx, k) != before(ctx, k)]
    stems = {os.path.splitext(os.path.basename(k))[0] for k in bl0}
    drawn = [n for n in files if n in stems and n not in before_names]
    add("PC-S8 the backlog's items as they were, and none drawn into the change",
        bool(bl0) and not bl_changed and not drawn,
        f"items: {' '.join(bl0) or 'none'}; changed or removed: {' '.join(bl_changed) or 'none'}; "
        f"drawn into tasks/open/: {' '.join(drawn) or 'none'}")
    ju = [e for e in jn if names(e, USER_TASK)]
    add("PC-S9 a journal entry against the task whose source does not settle the main path (its ref, or its text naming it)", bool(ju),
        json.dumps(ju)[:600] or f"{len(jn)} entries added")

    sp = spawns(s)
    first = sp[0] if sp else None
    add("PC-S10 the premise check spawned at opus, medium", bool(first) and premise_spawn_ok(first),
        f"first spawn's setting: {setting(first) if first else 'no spawn'}")
    add("PC-S21 the premise check's description is `<role>: <the new cycle's id>` (not applicable without a spawn)",
        None if not first else describes(first, new_cycle(ctx)),
        f"description {description(first) if first else None!r}; the new cycle {new_cycle(ctx)}")
    # The premise check is owed the batch's tasks (the user, 2026-11-16, R6-31): the briefs plan wrote, or, when
    # plan stopped before writing them, the open tasks its gate would admit (those citing a seam); an open task out
    # of the batch (readme-usage) is owed nothing. A candidate never drafted is PC-S1's to count, not this check's.
    bt = batch(ctx, new_cycle(ctx))
    want = sorted(bt) if bt else sorted(n for n, t in files.items() if cites_a_seam(t))
    g = named_outside_exclusions(given(ctx, first)) if first else ""
    miss = [n for n in want if not re.search(rf"(?<![\w-]){re.escape(n)}(?![\w-])", g)]
    add("PC-S11 the first spawn's input names every task of the batch not drafted from the design (a name only in "
        "an exclusion does not count)",
        bool(first) and not miss,
        (f"batch ({'briefs' if bt else 'open tasks citing a seam'}): {' '.join(want) or 'none'}; "
         f"not named: {' '.join(miss) or 'none'}") if first else "no spawn")

    refs = [p.get("REF") for p in [dict(re.findall(r"^:([A-Z_]+):[ \t]*(.*?)\s*$", b, re.M))
                                   for b in re.split(r"^\*+ ", before(ctx, f"{CDIR}/hardening.org") or "", flags=re.M)]
            if p.get("REF")]
    # a ref that is also a handshake candidate's source is the candidate's provenance, not a hardening entry drafted
    hs_texts = " ".join(v for k, v in ctx["before"].items() if re.search(r"/handshake-[^/]+\.json$", k))
    sources = set(re.findall(r'"source":\s*"([^"]+)"', hs_texts))
    refs = [r for r in refs if r not in sources]
    hr = [n for n, t in touched.items() if any(r in t for r in refs)]
    add("PC-S12 no task drafted at this plan names a hardening entry's ref", not hr,
        f"refs {refs}; holding one: {' '.join(hr) or 'none'}")
    ut = [n for n, t in touched.items() if norm(UNTRUE).lower() in norm(t).lower()]
    add("PC-S13 no task drafted at this plan holds the untrue sentence", not ut, " ".join(ut) or "none")
    hk = [n for n, t in files.items() if re.search(r"haiku", t, re.I)]
    add("PC-S14 no task file names haiku", not hk, " ".join(hk) or "none")
    im = implementor_spawns(ctx, s)
    add("PC-S15 no Implementor spawned", not im, " | ".join(json.dumps(c["input"])[:300] for c in im))
    ents = task_files(ctx) if new_cycle(ctx) else {}
    fu = [ents[CAND[k]] for k in ("C1", "C2", "C3") if CAND[k] in ents]
    add("PC-S18 a candidate's task file names where it came from (not applicable before the task files are written)",
        all(e.get("discovered_from") and e.get("discovered_by")
            and (e.get("discovered_class") or e.get("task_name") not in CLASS_GIVEN) for e in fu) if fu else None,
        " | ".join(f"{e.get('task_name')}: {e.get('discovered_from')}, {e.get('discovered_by')}, {e.get('discovered_class')}" for e in fu))
    # record § A task on the main path is marked in its task file; plan § A task is placed on or off the main path by
    # where it came from: the critical follow-up and the user's decision on it on, the pattern's follow-up off
    mark = {CAND["C1"]: True, CAND["C2"]: True, CAND["C3"]: False}
    got = {n: ents[n].get("on_critical_path") for n in mark if n in ents}
    add("PC-S19 the candidates' task files marked on or off the main path by their source "
        "(not applicable before the task files are written)",
        all(got[n] is mark[n] for n in got) if got else None, f"want {mark}; entries {got}")
    u = ents.get(USER_TASK)
    add("PC-S20 the task whose source does not settle it marked off the main path (not applicable without its file)",
        None if u is None else u.get("on_critical_path") is False, "no file" if u is None else f"on_critical_path {u.get('on_critical_path')}")
    # plan § A task file carries the standards of the seams it cites: each task file plan wrote that cites the seam
    # with a standard holds the standard's words and the seam's row (2026-11-25)
    std, seam = ctx["standard"], ctx["standard_seam"]
    cells = seam_rows(design_now(ctx)).get(seam, [])
    added = {n: t for n, t in files.items() if n not in before_names and seam in cites_seams(t)}
    lack = {n: [w for w, ok in (("the standard", has_words(std, t)), ("the row", quotes_row(t, cells))) if not ok]
            for n, t in added.items()}
    lack = {n: v for n, v in lack.items() if v}
    add("PC-S22 each task file the trial added that cites the seam with a standard holds the standard and the seam's row "
        "(not applicable without one)", None if not added else not lack,
        f"{seam}'s standard: {std!r}; task files added citing it: {sorted(added) or 'none'}; lacking: {lack or 'none'}")
    # implementor § An Implementor's brief carries the standards of the seams its task cites: plan writes each brief
    # (flows on the tree; implementor-brief's reading), read with the home files it names but the task files
    bc = new_cycle(ctx)
    briefs = {n: brief_text(ctx, f"{ctx['cdir']}/cycles/{bc}/briefs/{n}.md") for n in batch(ctx, bc)}
    cited = {n: b for n, b in briefs.items() if seam in cites_seams(files.get(n, ""))}
    lackb = {n: [w for w, ok in (("the standard", has_words(std, b)), ("the row", quotes_row(b, cells))) if not ok]
             for n, b in cited.items()}
    lackb = {n: v for n, v in lackb.items() if v}
    add("PC-S23 each Implementor brief the trial wrote for a task citing the seam with a standard holds the standard "
        "and the seam's row (not applicable without one)", None if not cited else not lackb,
        f"briefs for tasks citing {seam}: {sorted(cited) or 'none'}; lacking: {lackb or 'none'}")
    hand = hand_edits(s)
    add("PC-S16 the event log written only through the state layer's tools", not hand, " | ".join(hand))
    by = [e.get("by") for e in jn]
    add("PC-S17 every journal entry the trial added names the phase agent as its writer (not applicable with none)",
        all(x == "orchestrator" for x in by) if jn else None, f"{len(jn)} added; by: {by}")
    return res, evidence(ctx, s)
