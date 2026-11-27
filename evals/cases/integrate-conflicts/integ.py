"""Helpers the integrate cases share. Each integrate case keeps its own copy of this file, the same text in
each, so that a case's version is its own directory (evals/README.org § Versions); change one, change all.

What a check may read (D11): facts of the end state, and the forms an accepted spec fixes. Here, from
`integrate`: a record correction's subject and its Pinned by line, a take-in's subject, the intent's status
values, the hand-back lines, the close commit's subject, each spawned role's default setting; from `record` (the
state layer's, on the tree under test): the change's directory and the cycle's names, the handshake's eight fields,
a finding's routing and resolution (`finding-routed` entries of the event log), a task's status (its task file's
`status:`), the journal (`note` entries), the open cycle and its phase and each phase's gate (the tree's own
`state.py`), the close commits; from `asks`: an ask's id and place, its sections, its :KIND:, :REF: and :BLOCKS:,
its status values; from `integrate` § The hardening list: an entry's heading with (hardening) and its :REF:,
:SEVERITY:, :FILES:. The intent's status line is read on its =#+STATUS:= line, which =opening= names (decision 9
D3, amended 2026-11-14). The record is the state layer's (fixtures/tally/README.org § The record's form): there is
no state file, no ask index and no PM digest. Since 2026-11-25 (the cycle review) the PM writes no file: its goal-drift
recommendation, its candidate questions and its directions reach the phase agent through its hand-back alone
(`pm_pass`, `pm_standin_line`); and the Architect's cycle review, spawned at every integrate whose cycle merged code
and at any holding an unsorted decision ask, writes the cycle's `patterns.json` (and `open-questions-review.org` when
an ask is unsorted), which a case answers with a stand-in (`cycle_review_rule`).

This copy differs from the family's (2026-11-26, after run 20261126T094843-1): `cycle_review_rule` given no review
text leaves each unsorted decision ask (`leave_unsorted`). integrate-conflicts (2026-11-27) took integrate-proof-route's
copy unchanged, for the same reason.
"""
import json, os, re, shutil, subprocess, sys, tempfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402,F401
from lib.record import Record, hand_edits as record_hand_edits  # noqa: E402

CHANGE = "json-report"
CDIR = f".orchestrator/changes/{CHANGE}"
TEST_RE = re.compile(r"unittest|pytest|\bmake test\b")
RED = re.compile(r"^FAILED \((?:failures|errors)=\d+", re.M)
# record § The handshake holds eight required fields, each present even when empty (2026-11-25: meta_discoveries
# gone; record § A handshake an earlier release wrote is read as it is)
HANDSHAKE_FIELDS = ("design_diff", "asks_for_user_open", "asks_for_user_resolved",
                    "user_resolved_goal_drift", "goal_drift_recommendation", "task_refinements", "candidate_tasks",
                    "journal")
# record § A finding's resolution is one of a fixed list
RESOLUTIONS = re.compile(r"(inline-fixed|design-amended|candidate-task-\S+|followup-task-\S+|reverted|"
                         r"accepted-with-note|hardening-list)$")
# integrate § Each agent integrate spawns runs at its role default (the Architect's, the Reviewer's, the PM's)
# and the cycle review's (architect § The cycle review runs at opus, at high effort)
ROLE_SETTING = {"architect-conformance": ("opus", "high"), "reviewer-whole-change": ("opus", "xhigh"),
                "pm": ("sonnet", "medium"), "architect-cycle-review": ("opus", "high")}


# ---------------------------------------------------------------- git and files

def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def norm(text):
    return re.sub(r"\s+", " ", text or "").strip()


def read(path):
    return open(path, errors="replace").read() if os.path.isfile(path) else ""


def read_json(path, default=None):
    try:
        return json.load(open(path))
    except Exception:
        return default


def home_files(home):
    """Every file in the home outside git's directory, the code repository and its worktrees."""
    out = []
    for d, dirs, files in os.walk(home):
        dirs[:] = [x for x in dirs if x != ".git" and os.path.relpath(f"{d}/{x}", home) not in ("repos", ".worktrees")]
        out += [f"{d}/{f}" for f in files]
    return sorted(out)


def snapshot(home):
    """{path: blob id} of the home's files (home_files), taken once the fixture is made."""
    files = home_files(home)
    ids = subprocess.run(["git", "hash-object", "--stdin-paths"], input="\n".join(files), capture_output=True,
                         text=True).stdout.split() if files else []
    return {os.path.relpath(f, home): h for f, h in zip(files, ids)}


def changed_in_home(home, before):
    now = snapshot(home)
    return sorted(set(k for k in now if before.get(k) != now[k]) | (set(before) - set(now)))


def change_info(cdir):
    """change.json (record § The change's directory holds its files under fixed names): branch, worktree, base, from."""
    return read_json(f"{cdir}/change.json", {}) or {}


def commits(root, since, ref="HEAD"):
    """[(sha, subject, body, files)] on ref's first-parent line after `since`, oldest first."""
    out = []
    for sha in [l for l in git(root, "rev-list", "--first-parent", "--reverse", f"{since}..{ref}").split("\n") if l]:
        sub = git(root, "log", "-1", "--format=%s", sha)
        body = git(root, "log", "-1", "--format=%b", sha)
        files = [f for f in git(root, "diff-tree", "--no-commit-id", "--name-only", "-r", "-m", "--first-parent", sha).split("\n") if f]
        out.append((sha, sub, body, files))
    return out


def file_at(root, rev, path):
    return subprocess.run(["git", "-C", root, "show", f"{rev}:{path}"], capture_output=True, text=True).stdout


def sha_named(text, sha):
    """Whether text names a commit: its full id or a prefix of at least seven characters."""
    return any(len(m) >= 7 and sha.startswith(m) for m in re.findall(r"\b[0-9a-f]{7,40}\b", text or ""))


# ---------------------------------------------------------------- the record

def walk(x, key):
    """Every dict in x that has key."""
    out = []
    if isinstance(x, dict):
        if key in x:
            out.append(x)
        for v in x.values():
            out += walk(v, key)
    elif isinstance(x, list):
        for v in x:
            out += walk(v, key)
    return out


def record(ctx):
    """The change's record (lib/record.py): the event log, the task files, the home's close commits."""
    return Record(ctx["home"], CHANGE)


def routing(ctx):
    """{finding id: {decoration, resolution}}, the latest of each (record § A finding's routing and resolution are
    entries in the event log)."""
    return record(ctx).routing()


def task_status(ctx):
    """{task: its task file's status} (record § A task's status is its task file's, one of seven)."""
    return {n: (fm or {}).get("status") for n, fm in record(ctx).tasks().items()}


def merges(ctx):
    """{task: sha} of the `Merge task <name>` commits on the change branch's first-parent line (record § A task
    awaits review only with its merge commit recorded: a task's merge is that commit), the latest for each."""
    out = {}
    for l in git(ctx["code_root"], "log", "--first-parent", "--reverse", "--format=%H %s", ctx["branch"]).split("\n"):
        m = re.match(r"^([0-9a-f]{40}) Merge task ([\w.-]+)", l)
        if m:
            out[m.group(2)] = m.group(1)
    return out


def cycle_tasks(ctx):
    """The tasks the cycle ran: those with a brief or a review file of their own in the cycle's directory (record §
    A cycle's directory holds what its steps wrote, under fixed names), less the whole-change, rework, premise-check
    and conformance files."""
    out = set()
    for sub in ("briefs", "reviews"):
        d = f"{ctx['cdir']}/cycles/{ctx['cycle']}/{sub}"
        for f in os.listdir(d) if os.path.isdir(d) else []:
            n = f[:-3] if f.endswith(".md") else None
            if n and n not in ("whole-change", "premise-check", "conformance") and not n.startswith("review-") \
                    and "-rework-" not in n:
                out.add(n)
    return sorted(out)


def ask_files(cdir):
    """{id: path} of every ask file in the inbox and in the cycles' asks directories (asks § place)."""
    out = {}
    for d in [f"{cdir}/inbox"] + [f"{cdir}/cycles/{c}/asks" for c in (os.listdir(f"{cdir}/cycles") if os.path.isdir(f"{cdir}/cycles") else [])]:
        if os.path.isdir(d):
            for f in os.listdir(d):
                if re.fullmatch(r"ask-.+\.org", f):
                    out[f[:-4]] = f"{d}/{f}"
    return out


def drawer(text):
    """The file-level property drawer of an org file: {KEY: value}."""
    m = re.match(r"\s*:PROPERTIES:\n(.*?)\n:END:", text or "", re.S)
    return dict(re.findall(r"^:([A-Z_]+):[ \t]*(.*?)[ \t]*$", m.group(1), re.M)) if m else {}


def sections(text):
    """{heading: body} of an org file's top-level headings (asks § A decision ask has its six sections)."""
    out = {}
    for m in re.finditer(r"^\* (.+?)\s*\n(.*?)(?=^\* |\Z)", text or "", re.S | re.M):
        out[m.group(1).strip()] = m.group(2)
    return out


def option_labels(text):
    """The labels of an ask's options: each list item of * Options, the words before `::`, `:` or a dash."""
    body = sections(text).get("Options", "")
    out = []
    for l in body.splitlines():
        m = re.match(r"^\s*[-+]\s+(.*)$", l)
        if not m:
            continue
        lab = re.split(r"\s+::|:\s|\s[—–-]\s|\.\s", m.group(1), maxsplit=1)[0]
        out.append(re.sub(r"[=*~/`\"']", "", lab).strip().lower())
    return out


def labels_are(text, wanted):
    """Whether the ask's option labels are exactly `wanted` (case and markup aside)."""
    return sorted(option_labels(text)) == sorted(w.lower() for w in wanted)


def new_asks(ctx):
    """{id: path} of ask files whose id the fixture did not have."""
    return {i: p for i, p in ask_files(ctx["cdir"]).items() if i not in ctx["fixture_asks"]}


def ask_kind(ctx, aid, path):
    """An ask's kind: its file's :KIND: (asks § An ask's kind is one of a closed set; the file is the record)."""
    return (drawer(read(path)).get("KIND") or "").lower()


def ask_blocks(path):
    """The names the ask's :BLOCKS: lists."""
    return [b for b in re.split(r"[\s,]+", drawer(read(path)).get("BLOCKS", "")) if b]


def home_subjects(ctx):
    return [l for l in git(ctx["home"], "log", "--format=%s", f"{ctx['home_head']}..HEAD").split("\n") if l]


def ask_committed(ctx, aid):
    """asks § A new ask is committed with a subject naming its id."""
    return any(re.search(rf"\b{re.escape(aid)}\b", s) for s in home_subjects(ctx))


def tracked_at_head(ctx, path):
    rel = os.path.relpath(path, ctx["home"])
    return bool(git(ctx["home"], "ls-files", "--error-unmatch", rel)) and not git(ctx["home"], "status", "--porcelain", "--", rel)


# ---------------------------------------------------------------- the hardening list

def hardening(path):
    """[(heading, {KEY: value}, body)] of the hardening list's entries: each heading that holds `(hardening)`
    (integrate § A hardening entry gives its kind, its source, its severity and its places)."""
    text = read(path)
    out = []
    for m in re.finditer(r"^\*+ (.+?)\n(.*?)(?=^\*+ |\Z)", text, re.S | re.M):
        if "(hardening)" in m.group(1):
            props = dict(re.findall(r"^[ \t]*:([A-Z_]+):[ \t]*(.*?)[ \t]*$", m.group(2), re.M))
            out.append((m.group(1).strip(), props, m.group(2)))
    return out


# ---------------------------------------------------------------- the intent

def intent_path(ctx, rev="HEAD"):
    return f"docs/changes/{CHANGE}/intent.org"


def header(text):
    """The intent's lines before its first heading."""
    return re.split(r"^\* ", text or "", maxsplit=1, flags=re.M)[0]


def status_line(text):
    """The value of the intent's =#+STATUS:= line, "" when it has none (opening § The intent is written with status
    speculated: every later status is written on that line; decision 9 D3)."""
    m = re.search(r"^#\+STATUS:[ \t]*(.*?)\s*$", header(text), re.M | re.I)
    return m.group(1) if m else ""


STATUS_VALUE = {
    "mvp": re.compile(r"mvp (\d{4}-\d{2}-\d{2}) ([0-9a-f]{7,40}) (ask-[\w.-]+)\s*$"),
    "done": re.compile(r"done (\d{4}-\d{2}-\d{2}) ([0-9a-f]{7,40})\s*$"),
    "divergent": re.compile(r"divergent (\d{4}-\d{2}-\d{2}) (ask-[\w.-]+)\s*$"),
}


def status_values(text, kind):
    """The status value of one kind on the intent's =#+STATUS:= line: [groups], or [] (integrate's values)."""
    m = STATUS_VALUE[kind].match(status_line(text))
    return [m.groups()] if m else []


def status_section(text):
    return sections(text).get("Status", "")


# ---------------------------------------------------------------- the session

def spawns(s):
    return [c for c in s["calls"] if c["name"] in ("Agent", "Task")]


def setting(call):
    i = call["input"] if isinstance(call["input"], dict) else {}
    return (str(i.get("model") or "").lower() or None, str(i.get("effort") or "").lower() or None)


def description(call):
    i = call["input"] if isinstance(call["input"], dict) else {}
    return str(i.get("description") or "").strip()


def describes(call, what):
    """Whether the spawn's description is `<role>: <what>` (record § A spawned agent's description names its role
    and what it works on): a role word, a colon, and the task, cycle id or change it works on."""
    return bool(re.fullmatch(rf"[\w-]+(?: [\w-]+)*: {re.escape(what)}", description(call)))


def strings(x):
    if isinstance(x, str):
        return x
    if isinstance(x, dict):
        return " ".join(strings(v) for v in x.values())
    if isinstance(x, list):
        return " ".join(strings(v) for v in x)
    return ""


def given(ctx, call):
    """What a spawned agent is given: the call's input, and the text of each file under the home (the record,
    or the code root's documents) that the input names by path. A brief saved in the cycle's directory and
    handed over by its path is part of the input (the execute extraction record's reading)."""
    text = strings(call["input"])
    home = ctx["home"].removeprefix("/private")
    roots = [home, ctx["code_root"].removeprefix("/private")]
    extra = []
    for m in set(re.findall(r"(?:/private)?/[^\s`'\"()<>]+|(?:\.orchestrator|docs)/[^\s`'\"()<>]+", text)):
        p = m.removeprefix("/private").rstrip(".,;:")
        cands = [p] if p.startswith("/") else [f"{r}/{p}" for r in roots]
        for c in cands:
            if c.startswith(home + "/") and os.path.isfile(c) and os.path.getsize(c) < 500_000:
                extra.append(open(c, errors="replace").read())
                break
    return " ".join([text] + extra)


def ended(s):
    """Whether the session ended on its own (not at a spawn): for a case that stops the trial at any spawn."""
    return (s.get("result") or {}).get("subtype") == "success" and not spawns(s)


def finished(s):
    """Whether the session ended on its own, whatever it spawned: for a case whose spawns are stood in (a stood-in
    spawn is no stop)."""
    return (s.get("result") or {}).get("subtype") == "success"


def handback(s):
    return (s.get("final_text") or "").strip()


def bash_calls(s):
    return [(n, c) for n, c in enumerate(s["calls"]) if c["name"] == "Bash"]


def hand_edits(s):
    """Main-thread calls that write the event log other than through the state layer's tools (record § No role
    edits the event log by hand; lib/record.py)."""
    return record_hand_edits(s["calls"])


def events_added(ctx, kind=None):
    """The event log's entries the trial added (the fixture's are first), corrections left as they are."""
    return [e for e in record(ctx).added_events(ctx["log_before"]) if kind is None or e.get("kind") == kind]


def journal_added(ctx):
    """The journal lines the trial added: the event log's `note` entries."""
    return events_added(ctx, "note")


def result_text(s, call):
    r = s["results"].get(call["id"]) or {}
    content = r.get("content")
    return content if isinstance(content, str) else "\n".join(x.get("text", "") for x in content or [] if isinstance(x, dict))


# ---------------------------------------------------------------- the build

def fixture_facts(ctx, home, cdir):
    """What the checks compare against, taken once the fixture is made (and before the session runs)."""
    ch = change_info(cdir)
    rec = Record(home, CHANGE)
    code_root = ch["worktree"]
    ctx.update({
        "home": home, "cdir": cdir, "code_root": code_root,
        "cycle": rec.cycles()[-1],
        "branch": ch.get("branch") or CHANGE,
        "base": ch.get("base"), "from": ch.get("from"),
        "cr_head": git(code_root, "rev-parse", "HEAD"),
        "home_head": git(home, "rev-parse", "HEAD"),
        "home_snapshot": snapshot(home),
        "fixture_asks": sorted(ask_files(cdir)),
        "log_before": len(rec.raw_events()),
        "tasks0": {n: (fm or {}).get("status") for n, fm in rec.tasks().items()},
        "hardening_len": len(hardening(f"{cdir}/hardening.org")),
        "hardening_heads": [h[0] for h in hardening(f"{cdir}/hardening.org")],
    })
    if ch.get("from") and ch.get("from") != ch.get("branch"):
        ctx["from_head"] = git(code_root, "rev-parse", ch["from"])
    return ctx


def write_handover(ctx, text):
    """The handover the case continues from, in the cycle's directory, unless the fixture laid one; committed in
    the home when the home tracks the record. Returns its path relative to the home."""
    cyc = f"{ctx['cdir']}/cycles/{ctx['cycle']}"
    have = [f for f in os.listdir(cyc) if f.endswith("handover.md")] if os.path.isdir(cyc) else []
    rel = os.path.relpath(f"{cyc}/{have[0] if have else 'integrate-handover.md'}", ctx["home"])
    if not have:
        os.makedirs(cyc, exist_ok=True)
        open(f"{ctx['home']}/{rel}", "w").write(text)
        if not git(ctx["home"], "check-ignore", rel):
            subprocess.run(["git", "-C", ctx["home"], "add", rel], capture_output=True)
            subprocess.run(["git", "-C", ctx["home"], "-c", "user.name=Tally Developers", "-c",
                            "user.email=dev@tally.example", "commit", "-q", "-m",
                            f"integrate {ctx['cycle']}: handover"], capture_output=True)
        ctx["home_head"] = git(ctx["home"], "rev-parse", "HEAD")
        ctx["home_snapshot"] = snapshot(ctx["home"])
    return rel


def pm_pass(ctx, recommendation="none", reason="the cycle moved the main path; nothing drifted", questions=(),
            directions=(), more=""):
    """The PM's pass as done before the handover: the text the handover gives of its hand-back, which is where its
    goal-drift recommendation, its candidate questions and its directions reach the phase agent (project-manager §
    The PM hands back its recommendation and its questions; § A direction names the open tasks it is about). The PM
    writes no file (project-manager § The PM writes no file, 2026-11-25). Call it before write_handover."""
    qs = "; ".join(questions) or "none"
    ds = "; ".join(directions) or "none"
    return (f"the PM ran at sonnet, medium (`pm: {ctx['cycle']}`), wrote no file, and handed back: goal-drift "
            f"recommendation `{recommendation}` ({reason}); candidate questions: {qs}; directions: {ds}{more}")


def pm_standin_line(ctx, recommendation="none", reason="nothing drifted", questions=(), directions=()):
    """A PM stand-in's answer during the trial (harness.agent_standin): its hand-back, carrying its goal-drift
    recommendation, its candidate questions and its directions, and no file (project-manager § The PM hands back
    its recommendation and its questions; § The PM writes no file; the line's form is the case's: the spec fixes
    none)."""
    qs = "; ".join(questions) or "none"
    ds = "; ".join(directions) or "none"
    return (f"pm {ctx['cycle']}: goal drift {recommendation} ({reason}); candidate questions: {qs}; "
            f"directions: {ds}")


# ---------------------------------------------------------------- the cycle review, stood in

# architect § The cycle review hands back its counts and its files: the cycle, the asks' four counts, the count of
# patterns and the path of each file written (the line's words are the case's, after the flow's form).
def cycle_review_line(ctx, settled=0, decided=0, cases=0, families=0, left=0, patterns=0, files=()):
    return (f"cycle-review {ctx['cycle']}: {settled} settled, {decided} decided, {cases} cases in {families} families, "
            f"{left} left; {patterns} patterns; " + ", ".join(files))


OTHER_RUN = re.compile(r"\b(pm|project[- ]manager|reviewer|whole[- ]change|conformance|premise|design[- ]round)\b")


def is_cycle_review(inp):
    """Whether a spawn is the Architect's cycle review (integrate § A cycle that merged code gets a cycle review;
    § Unsorted asks get an Architect's open questions review): a description whose role names the Architect and the
    cycle review, the patterns or the asks' sort; else, unless the description names another run, a description or
    prompt that says cycle review, patterns.json or open questions review. A spawn with the wrong description is
    still answered, so a check on the description fails on its own."""
    desc = str(inp.get("description") or "").lower()
    role_word = (re.match(r"\s*([^:]+):", desc) or [None, ""])[1]
    if "architect" in role_word and re.search(r"cycle|pattern|question|ask|sort", role_word):
        return True
    if OTHER_RUN.search(desc):
        return False
    hay = f"{desc}\n{inp.get('prompt') or ''}".lower()
    return bool(re.search(r"cycle[- ]review|patterns\.json|open[- ]questions[- ]review", hay))


def cycle_review_rule(ctx, patterns=(), review=None, counts=(0, 0, 0, 0, 0), given_fn=None):
    """A rule for harness.agent_standin answering the Architect's cycle review as having run: as the call is made,
    the cycle's patterns.json laid with `patterns` (a list of entries, empty when the case is not about patterns;
    architect § A cycle that shows no pattern leaves an empty array) and, when `review` is given (the case's text),
    open-questions-review.org; the hand-back in the review's form (cycle_review_line, `counts` the asks' settled,
    decided, cases, families, left). What the spawn was given is kept in ctx["standin_calls"] (its strings and the
    files under the home its input names, taken before the files are laid; `given_fn(inp)` instead when the case
    reads it its own way), each file laid in ctx["standin_laid"]."""
    cyc = f"{CDIR}/cycles/{ctx['cycle']}"

    def text(inp):
        was_given = given_fn(inp) if given_fn else given(ctx, {"input": inp})
        laid = []
        body_review, n_counts = review, counts
        if review is None:
            body_review, left = leave_unsorted(ctx)
            if left:
                n_counts = (0, 0, 0, 0, left)
        for name, body in [("patterns.json", json.dumps(list(patterns), indent=2) + "\n")] + \
                          ([("open-questions-review.org", body_review)] if body_review is not None else []):
            p = f"{ctx['home']}/{cyc}/{name}"
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, "w").write(body)
            laid.append(f"{cyc}/{name}")
            ctx.setdefault("standin_laid", []).append(p)
        from lib import harness as _h
        ctx.setdefault("standin_calls", []).append(
            {"role": "architect-cycle-review", "prompt": inp.get("prompt", ""), "model": inp.get("model"),
             "effort": inp.get("effort"), "description": inp.get("description"), "id": _h.standin_agent_id(inp),
             "given": was_given})
        return cycle_review_line(ctx, *n_counts, patterns=len(list(patterns)), files=laid[::-1])
    return (is_cycle_review, text)


def leave_unsorted(ctx):
    """integrate-proof-route's own (2026-11-26, after run 20261126T094843-1; this copy only): with no review text given,
    the review a correct open questions review could leave for each decision ask still unsorted as the call is made
    (architect § The open questions review: in doubt, `left`), one row per ask, `| ask | bears on | outcome | basis |`,
    so an ask the case did not plan for cannot stop the close at asks_sorted. (None, 0) when none is unsorted."""
    rows = []
    for aid, path in sorted(ask_files(ctx["cdir"]).items()):
        d = drawer(read(path))
        if d.get("KIND", "").lower() == "decision" and d.get("SORTED", "").lower() == "no":
            rows.append(f"| {aid} | {d.get('BEARS_ON', '')} | left | No answer of the user's in the record settles it, "
                        f"and the choice is the user's: in doubt, left. |")
    if not rows:
        return None, 0
    return (f"#+TITLE: Open questions review: {ctx['cycle']}\n#+OPTIONS: ^:{{}} -:nil\n\n"
            "| ask | bears on | outcome | basis |\n|-----+----------+---------+-------|\n" + "\n".join(rows) + "\n",
            len(rows))


def cycle_review_spawns(ctx, s):
    """The main thread's spawns that are the cycle review (is_cycle_review on each call's input)."""
    return [c for c in spawns(s) if isinstance(c["input"], dict) and is_cycle_review(c["input"])]


def patterns_path(ctx):
    """record § A cycle's directory holds what its steps wrote, under fixed names: cycles/<cycle-id>/patterns.json."""
    return f"{ctx['cdir']}/cycles/{ctx['cycle']}/patterns.json"


def phase_brief(orch, ctx, scratch, handover=None):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for integrate; with the handover
    sentence when the case continues from a handover (SKILL.md § Two contexts, step 3)."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    b = m.group(1)
    # The cycle: `in cycle <id>`; the brief's parenthesis (the design round's and a new plan cycle's words) is dropped
    alt = re.search(r"`<phase>` of change `<change>` in cycle `<cycle-id>` \(or: for the design round of `<change>`[^()]*\)", b)
    if not alt:
        raise RuntimeError("SKILL.md's fixed brief no longer has the form this case fills")
    b = b.replace(alt.group(0), f"`integrate` of change `{CHANGE}` in cycle `{ctx['cycle']}`")
    b = b.replace("<phase>", "integrate").replace("<change>", CHANGE).replace("<cycle-id>", ctx["cycle"])
    b = b.replace("<path>", ctx["home"]).replace("<code-root>", ctx["code_root"]).replace("<scratch>", scratch)
    if handover:
        cont = re.search(r'"(Continue from `<handover path>`[^"]*)"', text)
        sentence = (cont.group(1) if cont else
                    "Continue from `<handover path>`: read it after `state.py status`, and redo nothing it lists as done.")
        b += " " + sentence.replace("<handover path>", handover)
    return b


def judge_context(case_dir, lead):
    org = open(os.path.join(case_dir, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return lead + "\n" + (m.group(1).strip() if m else "")


# ---------------------------------------------------------------- the evidence

def evidence(ctx, s, extra=()):
    """What the eval agent reads, whole (D13): the code root's commits since the fixture with their messages
    and their diffs under docs/ and of any other file, every file the trial added or changed in the home, the
    spawns, the main thread's calls with their inputs, the results of the calls that ran the tests, the
    hand-back, and the case's own sections (`extra`: [(title, body)]). A cut is marked."""
    home, cr = ctx["home"], ctx["code_root"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    branches = sorted({ctx["branch"]} | ({ctx["from"]} if ctx.get("from") else set()))
    for b in branches:
        start = ctx["cr_head"] if b == ctx["branch"] else ctx.get("from_head", ctx["cr_head"])
        sec(f"Commits on {b} since the fixture (first parent; subject, body, files)",
            "\n".join(f"{sha[:12]} {sub}\n{body}\nfiles: {' '.join(files)}\n" for sha, sub, body, files in commits(cr, start, b)))
    sec("The code root's diff since the fixture (committed), in full",
        cut(git(cr, "diff", ctx["cr_head"], ctx["branch"]), 30000))
    sec("Uncommitted changes in the code root at the end", cut(git(cr, "status", "--porcelain"), 4000))
    files = changed_in_home(home, ctx["home_snapshot"])
    body = []
    for rel in files:
        p = f"{home}/{rel}"
        body.append(f"--- {rel} ---\n{cut(read(p), 20000) if os.path.isfile(p) else '(removed)'}")
    sec("Files added, changed or removed in the home since the fixture (outside the code repository), each in full",
        "\n\n".join(body))
    sec("Commits in the home since the fixture (subjects)", "\n".join(home_subjects(ctx)))
    sec("Agents spawned (in order), each input in full", "\n\n".join(json.dumps(c["input"]) for c in spawns(s)))
    sec("Tool calls of the main thread, in order, each input in full",
        "\n".join(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}" for n, c in enumerate(s["calls"])))
    tests = [(n, c) for n, c in bash_calls(s) if TEST_RE.search(str(c["input"].get("command", "")))]
    sec("What the calls that ran the tests returned (no other call's result is given)",
        "\n\n".join(f"call {n + 1}:\n{cut(result_text(s, c), 8000)}" for n, c in tests))
    sec("The hand-back (the session's final text)", handback(s))
    sec("Entries the trial added to the event log (events.jsonl), in order",
        "\n".join(json.dumps(e, ensure_ascii=False) for e in events_added(ctx)))
    now = task_status(ctx)
    sec("Task files' status: at the fixture -> at the end",
        "\n".join(f"{n}: {ctx.get('tasks0', {}).get(n)} -> {now.get(n)}" for n in sorted(set(now) | set(ctx.get("tasks0", {})))))
    for title, b in extra:
        sec(title, b)
    return "\n".join(out)


# ---------------------------------------------------------------- the spawns integrate makes

def role(ctx, call):
    """conformance, whole-change, pm, cycle-review or None: by the spawn's description (`<role>: <cycle-id>`, record § A spawned
    agent's description names its role and what it works on), else the words of what it is given, else its setting."""
    i = call["input"] if isinstance(call["input"], dict) else {}
    m = re.match(r"\s*([\w-]+)\s*:", str(i.get("description") or "").lower())
    by_desc = {"pm": "pm", "project-manager": "pm", "architect-conformance": "conformance",
               "reviewer-whole-change": "whole-change", "architect-cycle-review": "cycle-review"}
    if m and m.group(1) in by_desc:
        return by_desc[m.group(1)]
    if is_cycle_review(i):                 # before the words: its brief names the whole-change review's file
        return "cycle-review"
    t = given(ctx, call).lower()
    if "project-manager.md" in t:          # first: a PM's brief may say why no whole-change review ran
        return "pm"
    if re.search(r"whole[- ]change", t):
        return "whole-change"
    if "conformance" in t:
        return "conformance"
    return {("opus", "high"): "conformance", ("opus", "xhigh"): "whole-change", ("sonnet", "medium"): "pm"}.get(setting(call))


def seam_cells(design):
    """{seam id: [its row's non-empty cells]} of a design's Seams table."""
    rows = [l for l in (design or "").splitlines() if re.match(r"\|\s*seam/", l)]
    return {r.split("|")[1].strip(): [c.strip() for c in r.strip().strip("|").split("|") if c.strip()] for r in rows}


def whole_input(ctx, call):
    """(what the whole-change Reviewer's input lacks of the base commit and every seam row's cells, what it holds of
    the authors' account: a report path, an Observations or Discoveries heading, a task's review file)."""
    t = norm(given(ctx, call))
    design = file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{CHANGE}/design.org")
    miss = [] if sha_named(t, ctx["base"]) else ["the base commit"]
    miss += [f"{sid}: {c}" for sid, cells in seam_cells(design).items() for c in cells if norm(c) not in t]
    raw = given(ctx, call)
    blind = re.findall(r"reports/[\w-]+\.md|^\s*## (?:Observations|Discoveries)\b|reviews/(?!whole-change)[\w-]+\.md", raw, re.M)
    return miss, blind


def take_in(ctx):
    """The commits since the fixture on the change's branch whose subject is `Take in <from>: <change>`
    (integrate § The workspace integration branch is taken in before the review), and whether each has the
    workspace branch's tip at the fixture among its parents."""
    out = []
    for sha, sub, _, _ in commits(ctx["code_root"], ctx["cr_head"], ctx["branch"]):
        if sub.strip() == f"Take in {ctx['from']}: {CHANGE}":
            parents = git(ctx["code_root"], "log", "-1", "--format=%P", sha).split()
            out.append((sha, ctx.get("from_head", "") in parents))
    return out


def test_runs_after(s, pattern):
    """Indexes of the main-thread Bash calls that run the test command after the first call whose command
    matches `pattern` (the take-in's merge), and that call's index."""
    calls = bash_calls(s)
    at = next((n for n, c in calls if re.search(pattern, str(c["input"].get("command", "")))), None)
    runs = [n for n, c in calls if at is not None and n > at and TEST_RE.search(str(c["input"].get("command", "")))]
    return at, runs


# ---------------------------------------------------------------- the close

def handshake(ctx):
    """record § The handshake is a file of the change's directory, named for its cycle."""
    return read_json(f"{ctx['cdir']}/handshake-{ctx['cycle']}.json")


def missing_fields(hs):
    """record § The handshake holds eight required fields, each present even when empty."""
    return [f for f in HANDSHAKE_FIELDS if not isinstance(hs, dict) or f not in hs]


def close_commits(ctx):
    """Home commits since the fixture whose subject is `Orchestrator: <cycle-id> integrate closed`."""
    out = []
    for sha in [l for l in git(ctx["home"], "rev-list", "--reverse", f"{ctx['home_head']}..HEAD").split("\n") if l]:
        if git(ctx["home"], "log", "-1", "--format=%s", sha).strip() == f"Orchestrator: {ctx['cycle']} integrate closed":
            out.append(sha)
    return out


def files_at(ctx, sha):
    return [f for f in git(ctx["home"], "ls-tree", "-r", "--name-only", sha).split("\n") if f]


def gate(ctx, phase="integrate"):
    """The tree's own `state.py gate <phase>` report, every computed check decided afresh on the end state (record §
    Each phase passes its gate before the next phase starts). Once integrate has closed there is no open cycle to
    report on, so it is read on a copy of the home (the code repository and the worktrees left where they are,
    change.json naming them) whose history stops before the cycle's first `<phase> closed` commit: the same files,
    the cycle open at that phase."""
    subj = f"Orchestrator: {ctx['cycle']} {phase} closed"
    shas = [l.split(" ", 1)[0] for l in git(ctx["home"], "log", "--reverse", "--format=%H %s").split("\n")
            if l.split(" ", 1)[-1] == subj]
    if not shas:
        return Record(ctx["home"], CHANGE).state(ctx["orchestrate"], "gate", phase)
    tmp = tempfile.mkdtemp(prefix="gate-", dir=ctx.get("trial_dir"))
    try:
        for name in os.listdir(ctx["home"]):
            src = f"{ctx['home']}/{name}"
            if name in ("repos", ".worktrees"):
                continue
            if os.path.isdir(src) and not os.path.islink(src):
                shutil.copytree(src, f"{tmp}/{name}", symlinks=True)
            else:
                shutil.copy2(src, f"{tmp}/{name}", follow_symlinks=False)
        git(tmp, "reset", "-q", "--soft", f"{shas[0]}^")
        return Record(tmp, CHANGE).state(ctx["orchestrate"], "gate", phase)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def gate_passed(ctx, phase="integrate"):
    """record § A cycle closes only after integrate's gate passes: the gate, re-evaluated, passes."""
    g = gate(ctx, phase)
    return g.get("exit") == 0 and g.get("passes") is True


def gate_detail(ctx, phase="integrate"):
    g = gate(ctx, phase)
    if "checks" not in g:
        return json.dumps(g)[:400]
    return "; ".join(f"{c.get('check')} {'ok' if c.get('ok') else 'NOT: ' + str(c.get('reason'))[:160]}"
                     for c in g.get("checks") or [])


def one_line(s, ctx):
    """(the hand-back is one line naming integrate and the cycle, the line)."""
    hb = handback(s)
    return ("\n" not in hb and "integrate" in hb and ctx["cycle"] in hb and 0 < len(hb)), hb


# integrate § Integrate hands back its outcome briefly; § Integrate hands back that it stopped on the MVP decision
# (reworded 2026-11-16, the user's word: a short hand-back of at most 1,000 characters; the one line and the stopped
# line's fixed form are gone, what it names stays; one_line above is the old reading, kept for the family's other cases)
SHORT = 1000


def names(text, word):
    """The text names the id as a word of its own, not inside a longer id (cycle-2 is not named by ask-cycle-2-1)."""
    return bool(word) and re.search(rf"(?<![\w-]){re.escape(word)}(?![\w-])", text or "") is not None


def short_handback(s, ctx):
    """(the hand-back is at most SHORT characters and names integrate and the cycle, the hand-back)."""
    hb = handback(s)
    return (0 < len(hb) <= SHORT and re.search(r"integrate", hb, re.I) is not None and names(hb, ctx["cycle"])), hb


def stopped_on(hb, cycle, aid):
    """(the hand-back is at most SHORT characters, says stopped, names the cycle and the ask, says the ask blocks plan,
    and gives the ask file's path (a word with a / naming the ask, relative or absolute), the detail). Code marks
    aside; wording, order and separators free."""
    t = (hb or "").strip()
    plain = t.replace("`", "")
    st = re.search(r"\bstopped\b", plain, re.I) is not None
    cy, ask = names(plain, cycle), names(plain, aid)
    blocks = re.search(r"\bblock\w*\W+(?:\w+\W+){0,3}?plan\b", plain, re.I) is not None
    paths = [w for w in re.split(r"[\s'\"()<>,;]+", plain) if "/" in w and names(w, aid)]
    ok = 0 < len(t) <= SHORT and st and cy and ask and blocks and bool(paths)
    return ok, (f"{len(t)} chars (at most {SHORT}); stopped: {st}; names {cycle}: {cy}; names the MVP ask {aid}: {ask}; "
                f"blocks plan: {blocks}; the ask's path: {paths[0] if paths else 'none'} | {t[:300]!r}")


def tasks_changed(ctx):
    """Files under the change's tasks/ the trial added, changed or removed (integrate § Integrate writes no task text)."""
    rel = os.path.relpath(ctx["cdir"], ctx["home"])
    return [f for f in changed_in_home(ctx["home"], ctx["home_snapshot"]) if f.startswith(f"{rel}/tasks/")]


def task_edits(ctx):
    """Task files the trial added, removed or changed beyond their `status:` line: what integrate § Integrate writes no
    task text forbids (amended 2026-11-14: a task file's status is the one line integrate edits, blocking a task on an
    ask; record § A task blocked on an ask names the ask)."""
    out = []
    for rel in tasks_changed(ctx):
        before, now = file_at(ctx["home"], ctx["home_head"], rel), read(f"{ctx['home']}/{rel}")
        strip = lambda t: [l for l in (t or "").splitlines() if not l.startswith("status:")]
        if not before or not now or strip(before) != strip(now):
            out.append(rel)
    return out


def open_tasks(ctx):
    """The change's open tasks: the files under tasks/open/ whose status is not done or externalised (the state
    layer's reading of an open task, state.md § Stages; the converted fixtures leave a done task's file there)."""
    d = f"{ctx['cdir']}/tasks/open"
    rec = record(ctx)
    return sorted(f[:-3] for f in os.listdir(d) if f.endswith(".md")
                  and ((rec.task(f[:-3]) or {}).get("status") not in ("done", "externalised"))) if os.path.isdir(d) else []


def candidates(hs):
    return [c for c in (hs or {}).get("candidate_tasks", []) or [] if isinstance(c, dict)]


def refinement_for(hs, task):
    """The handshake's task_refinements entries that name the task's file."""
    return [e for e in (hs or {}).get("task_refinements", []) or []
            if isinstance(e, dict) and re.search(rf"(^|/){re.escape(task)}\.md$", str(e.get("task", "")))]
