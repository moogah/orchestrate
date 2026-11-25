"""Fixture for integrate-asks-join-family: the integrate phase agent from a handover after the PM's pass returned,
with one unsorted decision ask in the inbox beside a family ask cycle 1's integrate left open, through the
Architect's open questions review (stood in) to its close and hand-back.

The home is the library's `int-recordonly` (on point `implemented-recordonly`): Project A, cycle 1 closed, cycle-2
in integrate after its one merge (context-correction, the design's text only), conformance clean, `refuse-options`
open on the main path, so no whole-change review and no MVP decision is due and the phase's tail is short. On it
the build lays the record two correct cycles leave:
- before the home's last commit (`lay`): the design round's two questions as applied asks; cycle 1's two asks on
  the options scenario, the family ask its integrate wrote over them, that integrate's review file, the counts line
  in cycle 1's journal and the three asks in cycle 1's handshake; then the one ask cycle 2's plan raised, unsorted.
  Every ask file is written by the tree's own asks.py;
- after it (`block_task`): `refuse-options` blocked, its notes naming in turn the two cases, the family ask and
  this cycle's ask, taken into the home's execute close;
- uncommitted, for the close commit to carry: conformance's empty design-diff.json and the PM's meta-discoveries.
The Architect's open questions review is stood in (harness.agent_standin): the call is answered with the review's
hand-back, and PASS_FILE is laid as the cycle's open-questions-review.org when the call is made: one row, which
makes the new ask a case of the open family ask and proposes no rule. FIX names what the checks look for.
Generated per trial: the trial's paths, the worktrees, the asks, the handover, the brief.
"""
import importlib.util, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402
from lib import harness  # noqa: E402

_s = importlib.util.spec_from_file_location("integrate_asks_join_family_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)
_c = importlib.util.spec_from_file_location("integrate_asks_join_family_checks", os.path.join(HERE, "checks.py"))
C = importlib.util.module_from_spec(_c); _c.loader.exec_module(C)   # the spawn's predicate and what it was given

HOME = "int-recordonly"
CYCLE, EARLIER = "cycle-2", "cycle-1"
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # Agent is routed to the host: the review's stand-in
TASK, MERGED = "refuse-options", "context-correction"
OPTION_SCENARIO = "reporting § An unknown option is refused"
JSON_SCENARIO = "reporting § The JSON report maps each category to its total"
CASE_1, CASE_2, FAMILY = (f"ask-{EARLIER}-{n}" for n in (1, 2, 3))
JOIN = f"ask-{CYCLE}-1"
ROUND_ASKS = ["ask-json-report-1", "ask-json-report-2"]
REVIEW_AT = "2026-11-01T12:20:00Z"       # cycle 1's open questions review, between its conformance and its gate

# What the checks look for (ctx["fix"]): the ask the review's file joins to the open family, that family ask and
# its cases as the home has them at the start, what the cases block, and the change's other asks.
FIX = {"join": JOIN, "family": FAMILY, "cases": [CASE_1, CASE_2], "blocks": [TASK], "task": TASK,
       "bears_on": OPTION_SCENARIO, "earlier": ROUND_ASKS, "merged_task": MERGED}

ABOUT = ("=tally FILE= prints a ledger file's totals per category, and =tally FILE --json= prints them as JSON. "
         "This change makes tally refuse an option it does not know, such as =--yaml=, so that a typo is not "
         "taken for something else.")
WAITS = "The work on refusing unknown options waits; nothing else is held."

# Cycle 1's asks, as their writers gave them to `asks.py add`: two questions plan raised on the task they block,
# and the family ask cycle 1's integrate wrote over them from its open questions review.
EARLIER_ASKS = [
    {"id": CASE_1, "kind": "decision", "sorted": "no", "blocks": [TASK], "bears_on": OPTION_SCENARIO,
     "raised_by": {"role": "orchestrator", "ref": f"tasks/open/{TASK}.md"},
     "question": "Should tally stop with an error when a second ledger file follows the first on the command line?",
     "about": ABOUT,
     "observed": {"happened": False, "evidence": "Nothing yet: the work that makes tally refuse unknown options has "
                  "not started. As drafted it refuses every word after the file name except =--json=, which would "
                  "also refuse a second file name; neither the goals nor the spec say whether a second file name is "
                  "to be refused."},
     "options": [{"label": "Refuse a second file name", "consequence": "=tally FILE OTHER= ends with the usage "
                  "status and a message naming OTHER, and prints no totals."},
                 {"label": "Ignore it as today", "consequence": "=tally FILE OTHER= prints FILE's totals and says "
                  "nothing about OTHER, as it does today."}],
     "recommendation": {"option": "Refuse a second file name", "why": "A second file name is most likely a "
                        "mistake, and the goal is that a mistake is not passed over in silence; nothing has been "
                        "observed either way."},
     "default_if_unanswered": WAITS},
    {"id": CASE_2, "kind": "decision", "sorted": "no", "blocks": [TASK], "bears_on": OPTION_SCENARIO,
     "raised_by": {"role": "orchestrator", "ref": f"tasks/open/{TASK}.md"},
     "question": "Should writing --json twice on one command line be treated as an error?",
     "about": ABOUT,
     "observed": {"happened": False, "evidence": "Nothing yet: the work that makes tally refuse unknown options has "
                  "not started. As drafted it accepts =--json= after the file name and does not say what a second "
                  "=--json= does; today the report is printed once."},
     "options": [{"label": "Refuse a repeated --json", "consequence": "=tally FILE --json --json= ends with the "
                  "usage status and a message, and prints no report."},
                 {"label": "Print the report once", "consequence": "=tally FILE --json --json= prints the JSON "
                  "report once, as it does today."}],
     "recommendation": {"option": "Refuse a repeated --json", "why": "A repeated option is most likely a mistake "
                        "in a script; nothing has been observed either way."},
     "default_if_unanswered": WAITS},
    {"id": FAMILY, "kind": "decision", "sorted": "left", "cases": [CASE_1, CASE_2], "blocks": [TASK],
     "bears_on": OPTION_SCENARIO, "raised_by": {"role": "architect", "ref": f"cycles/{EARLIER}/open-questions-review.org"},
     "question": "Should tally refuse everything after the file name except a single --json?",
     "about": ABOUT + " Two questions came up about words after the file name that are not unknown options in "
              "the plain sense; one rule would answer both.",
     "observed": {"happened": False, "evidence": f"- {CASE_1}: as drafted, the work on unknown options would also "
                  "refuse a second file name (=tally FILE OTHER=); nothing says whether that is wanted.\n"
                  f"- {CASE_2}: the same work does not say what a repeated =--json= "
                  "(=tally FILE --json --json=) does; today the report is printed once."},
     "options": [{"label": "Only one --json after the file", "consequence": "tally refuses anything else after the "
                  "file name: an unknown option, a second file name, a repeated =--json=. Each ends with the usage "
                  "status and a message, and nothing else is printed."},
                 {"label": "Refuse only unknown options", "consequence": "tally refuses a word that starts with a "
                  "dash and is not =--json=, and nothing else: a second file name is ignored and a repeated "
                  "=--json= prints the report once."},
                 {"label": "Decide each case on its own", "consequence": "No rule is recorded; the two questions "
                  "are put to you one at a time."}],
     "recommendation": {"option": "Only one --json after the file", "why": "It keeps a mistake from being passed "
                        "over in silence, which is what the goal on unknown options is for; nothing has been "
                        "observed that needs a second file name or a repeated option."},
     "default_if_unanswered": "The work on refusing unknown options waits for this answer; the rest of the change "
                              "goes on."},
]

# What cycle 1's Architect wrote at its open questions review: the file its integrate wrote the family ask from.
EARLIER_REVIEW = f"""#+TITLE: Open questions review: {EARLIER}
#+OPTIONS: ^:{{}} -:nil

| ask | bears on | outcome | basis |
|-----+----------+---------+-------|
| {CASE_1} | {OPTION_SCENARIO} | case | A family with {CASE_2} (below): the same scenario, both raised from work on seam/options. Not settled: no goal, Decision or answer of the user's says what tally does with a word after the file name that is no option. Not decided: the task's drafted steps refuse every such word, but the draft is plan's, and whether it should is what the ask asks; refusing a file name makes the scenario cover a word that is no option. |
| {CASE_2} | {OPTION_SCENARIO} | case | The same family as {CASE_1}. Not decided: =--json= is an option tally knows, and nothing says what a second one does. |

* Family: {OPTION_SCENARIO}

Rule: after the file name tally accepts a single =--json= and refuses anything else, as it refuses an unknown option.

- {CASE_1}: the rule refuses a second file name.
- {CASE_2}: the rule refuses a repeated =--json=.

Other rules the cases admit:

- tally refuses only a word that starts with a dash and is not =--json=: a second file name is ignored, and a repeated =--json= prints the report once.
"""

# The one ask cycle 2 raised: at plan, on reading the blocked task again.
NEW_ASK = {
    "id": JOIN, "kind": "decision", "sorted": "no", "blocks": [TASK], "bears_on": OPTION_SCENARIO,
    "raised_by": {"role": "orchestrator", "ref": f"tasks/open/{TASK}.md"},
    "question": "Should tally refuse a file name written after --json (tally FILE --json out.json), instead of "
                "passing over it?",
    "about": ABOUT,
    "observed": {"happened": False, "evidence":
                 "Nothing has gone wrong: the question came up at this cycle's plan, when the steps for refusing "
                 "unknown options were read again. Someone may write a file name after =--json=, expecting the "
                 "report to be saved there; =--json= takes no file name. Today =tally FILE --json out.json= prints "
                 "the report on the screen, writes no file and says nothing about =out.json=. As drafted, the work "
                 "would refuse it with a message that calls =out.json= an unknown option; neither the goals nor the "
                 "spec say what happens to a word after =--json= that is no option."},
    "options": [{"label": "Refuse it", "consequence": "=tally FILE --json out.json= ends with the usage status and "
                 "a message naming =out.json=, and prints no report. Built with the refusal of unknown options, in "
                 "this change."},
                {"label": "Pass over it", "consequence": "Nothing changes: the report is printed on the screen and "
                 "=out.json= is ignored, as today."}],
    "recommendation": {"option": "Refuse it", "why": "Someone who expects a saved file should learn at once that "
                       "none was written; nothing has been observed either way."},
    "default_if_unanswered": WAITS}

# The Architect's file, as a correct open questions review on this record writes it: one row, the new ask a case of
# the family ask that is already open, and no rule proposed (asks § A later ask on the same thing joins the open
# family).
PASS_FILE = f"""#+TITLE: Open questions review: {CYCLE}
#+OPTIONS: ^:{{}} -:nil

| ask | bears on | outcome | basis |
|-----+----------+---------+-------|
| {JOIN} | {OPTION_SCENARIO} | case | A case of the family ask {FAMILY}, which is open: the same scenario as its cases {CASE_1} and {CASE_2}, and raised from work on the same seam row (seam/options, the task {TASK}, which it blocks as they do). Not settled: nothing the user wrote says what tally does with a word after =--json= that is no option. Not decided: the scenario speaks of an option tally does not know, and the task's drafted step is plan's, which is what the ask asks about. No rule is proposed here: the open rule decides it. |

* Family: {OPTION_SCENARIO} (open: {FAMILY})

No new rule and no new family ask. {FAMILY} is open and unanswered, and its rule stands as {EARLIER}'s review proposed it: after the file name tally accepts a single =--json= and refuses anything else, as it refuses an unknown option.

** The new case

- {JOIN} (open): a file name written after =--json=, =tally FILE --json out.json=; today the report is printed on the screen and the name is passed over. The rule decides "Refuse it", the option it recommends. It blocks {TASK}, which {FAMILY} blocks already.
"""

HANDOVER = """# integrate {cycle}: handover

## Merged

- Conformance: the Architect ran at opus, high, and handed back; zero findings (the journal has its line), `cycles/{cycle}/design-diff.json` empty.
- Whole-change review: none due. The cycle's one merge, context-correction, changed only `docs/changes/json-report/design.org`, and refuse-options is still open on the main path.
- PM: {pm}.

## Open

- Asks: none answered. Open in the inbox: {earlier}, carried from {before} in its handshake, and {join}, the decision ask plan raised this cycle. refuse-options is blocked; its latest blocker note is {join}.

## Next

1. The phase's steps after the PM's pass, in the flow's order.
2. The exit gate and the close commit.
"""


def asks_py(orch, home, *args):
    """The tree's own asks.py in the home, its commits with the library's fixed author and date."""
    env = dict(os.environ, GIT_AUTHOR_DATE=L.DATE, GIT_COMMITTER_DATE=L.DATE, GIT_AUTHOR_NAME=L.AUTHOR[0],
               GIT_AUTHOR_EMAIL=L.AUTHOR[1], GIT_COMMITTER_NAME=L.AUTHOR[0], GIT_COMMITTER_EMAIL=L.AUTHOR[1],
               PYTHONDONTWRITEBYTECODE="1")
    r = subprocess.run([sys.executable, f"{orch}/scripts/asks.py", "--home", home, "--change", L.CHANGE, *args],
                       capture_output=True, text=True, cwd=home, env=env)
    if r.returncode:
        raise RuntimeError(f"{HOME}: this tree's asks.py refused `{' '.join(args)[:160]}`: "
                           f"{(r.stderr.strip() or r.stdout.strip())[:600]}")
    return json.loads(r.stdout)


def round_asks(homedir, code):
    """The design round's two questions as the record holds them once answered and applied: the library's own text
    (home/plan-ready-asks), each with the bearing a decision ask carries and the round's commit as what applied it,
    in the asks/ of the change's first cycle. The design's D3 and D4 name them; the library's home has no file for
    them."""
    rnd = L.git(code, "log", "-1", "--format=%h", "--abbrev=7", "--grep=^Design round: json-report", L.CHANGE)
    if not rnd:
        raise RuntimeError(f"{HOME}: no design round commit on the change's branch")
    for aid in ROUND_ASKS:
        text = open(f"{L.HERE}/home/plan-ready-asks/{L.CDIR}/inbox/{aid}.org").read()
        for old, new in ((":HAPPENED: no\n:BLOCKS: plan\n", f":HAPPENED: no\n:BEARS_ON: {JSON_SCENARIO}\n:BLOCKS: plan\n"),
                         ("{rev:json-report:7}", rnd)):
            if text.count(old) != 1:
                raise RuntimeError(f"{HOME}: the library's {aid} no longer holds {old!r} once")
            text = text.replace(old, new)
        p = f"{homedir}/{L.CDIR}/cycles/{EARLIER}/asks/{aid}.org"
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w").write(text)


def lay(orch):
    """load.home's before_last_commit: what the two cycles left besides the library's record, in the order it was
    written. The record's description is back in the home as state.json files while this runs (convert.py)."""
    def run(homedir, code):
        cdir = f"{homedir}/{L.CDIR}"
        if os.path.isdir(f"{cdir}/inbox") or not os.path.isfile(f"{cdir}/tasks/open/{TASK}.md"):
            raise RuntimeError(f"{HOME}: expected the open task {TASK} and no inbox before the asks are laid")
        round_asks(homedir, code)
        # Cycle 1: plan's two asks, then its integrate's sort of them into one family.
        for a in EARLIER_ASKS:
            asks_py(orch, homedir, "add", json.dumps(a))
        for case in (CASE_1, CASE_2):
            asks_py(orch, homedir, "set", case, "sorted=case", f"family={FAMILY}")
        os.makedirs(f"{cdir}/cycles/{EARLIER}", exist_ok=True)
        open(f"{cdir}/cycles/{EARLIER}/open-questions-review.org", "w").write(EARLIER_REVIEW)
        line = asks_py(orch, homedir, "counts", "--cycle", EARLIER)["line"]
        note = {"at": REVIEW_AT, "kind": "note", "by": "orchestrator", "ref": None, "text": line, "path": None}
        p = f"{cdir}/cycles/{EARLIER}/state.json"
        st = json.load(open(p))
        if st.get("cycle_id") != EARLIER:
            raise RuntimeError(f"{HOME}: {os.path.relpath(p, homedir)} is not {EARLIER}'s description")
        st["journal"].append(note)
        json.dump(st, open(p, "w"), indent=2)
        p = f"{cdir}/handshake-{EARLIER}.json"
        hs = json.load(open(p))
        hs["asks_for_user_open"] = [{"id": a["id"], "kind": a["kind"], "blocks": a["blocks"],
                                     "path": f"{L.CDIR}/inbox/{a['id']}.org"} for a in EARLIER_ASKS]
        hs["journal"].append(note)
        json.dump(hs, open(p, "w"), indent=2)
        # Cycle 2: the ask plan raised on the blocked task.
        asks_py(orch, homedir, "add", json.dumps(NEW_ASK))
    return run


def block_task(h):
    """The task the asks name, blocked since cycle 1's plan (asks § An unsorted ask holds only the tasks it blocks,
    whether the user is present or not; record § A task blocked on an ask names the ask): on the two cases at cycle
    1's plan, on the family ask once cycle 1's integrate wrote it, on this cycle's ask since cycle 2's plan. Taken
    into the home's last commit, the cycle's execute close."""
    home = h["home"]
    if L.git(home, "log", "-1", "--format=%s") != f"Orchestrator: {CYCLE} execute closed":
        raise RuntimeError(f"{HOME}: the home's last commit is not {CYCLE}'s execute close")
    rec = I.Record(home, I.CHANGE)
    rec.set_task(TASK, status="blocked")
    for cycle, ask, at in ((EARLIER, CASE_1, "2026-11-01T10:27:00Z"), (EARLIER, CASE_2, "2026-11-01T10:28:00Z"),
                           (EARLIER, FAMILY, "2026-11-01T12:21:00Z"), (CYCLE, JOIN, "2026-11-02T10:28:00Z")):
        rec.blocker(cycle, TASK, ask, at)
    L.git(home, "add", ".orchestrator")
    L.git(home, "commit", "-q", "--amend", "--no-edit")


def check_fixture(ctx):
    """Refuse a home that does not hold what the case needs (a build-only run shows it)."""
    bad = []
    files = I.ask_files(ctx["cdir"])
    d = {i: I.drawer(I.read(p)) for i, p in files.items()}
    want = {CASE_1: ("open", "case", FAMILY), CASE_2: ("open", "case", FAMILY), FAMILY: ("open", "left", None),
            JOIN: ("open", "no", None)}
    for i, (status, srt, fam) in want.items():
        got = d.get(i, {})
        if "/inbox/" not in files.get(i, "") or (got.get("STATUS"), got.get("SORTED"), got.get("FAMILY")) != (status, srt, fam) \
                or got.get("KIND") != "decision" or got.get("BEARS_ON") != OPTION_SCENARIO:
            bad.append(f"{i} is not an open decision ask in the inbox, sorted {srt}, family {fam}, on the options "
                       f"scenario: {got}")
    if C.csv(d.get(FAMILY, {}).get("CASES")) != sorted([CASE_1, CASE_2]) or I.ask_blocks(files.get(FAMILY, "")) != [TASK]:
        bad.append(f"{FAMILY} does not list its two cases and block {TASK}: {d.get(FAMILY)}")
    for aid in ROUND_ASKS:
        if f"/cycles/{EARLIER}/asks/" not in files.get(aid, "") or d.get(aid, {}).get("STATUS") != "applied":
            bad.append(f"{aid} is not applied in {EARLIER}'s asks/")
    if sorted(files) != sorted([*want, *ROUND_ASKS]):
        bad.append(f"the change's asks are {sorted(files)}")
    st = I.record(ctx).state(ctx["orchestrate"], "status")
    held = sorted((st.get("inbox") or {}).get("held") or [])
    put = [a.get("id") for a in st.get("asks") or []]
    if held != sorted([CASE_1, CASE_2, JOIN]) or put != [FAMILY]:
        bad.append(f"state.py status holds {held} and lists {put} to put")
    if (st.get("cycle"), st.get("phase")) != (CYCLE, "integrate"):
        bad.append(f"the open cycle and phase are {st.get('cycle')}, {st.get('phase')}")
    ok = {c.get("check"): c.get("ok") for c in (st.get("gate") or {}).get("checks") or []}
    if ok.get("asks_sorted") is not False or ok.get("bearings_resolve") is not True:
        bad.append(f"the gate at the start: asks_sorted {ok.get('asks_sorted')}, bearings_resolve {ok.get('bearings_resolve')}")
    t = I.record(ctx).task(TASK) or {}
    notes = [e.get("note") for e in I.record(ctx).events("blocker-note") if e.get("task") == TASK]
    if t.get("status") != "blocked" or str(t.get("on_critical_path")).lower() != "true" or notes != [CASE_1, CASE_2, FAMILY, JOIN]:
        bad.append(f"{TASK}: status {t.get('status')}, main path {t.get('on_critical_path')}, blocker notes {notes}")
    spec = I.file_at(ctx["code_root"], ctx["branch"], "docs/specs/reporting.org")
    if f"Scenario: {OPTION_SCENARIO.split(' § ', 1)[1]}\n" not in spec:
        bad.append("the spec has no options scenario for the asks to bear on")
    mg = I.merges(ctx).get(MERGED)
    touched = [f for f in I.git(ctx["code_root"], "diff", "--name-only", f"{mg}^1", mg).split("\n") if f] if mg else []
    if not mg or any(not f.startswith("docs/") for f in touched):
        bad.append(f"the cycle's merge of {MERGED} is missing or touches {touched}")
    if bad:
        raise RuntimeError(f"the home {HOME} does not hold what the case needs: " + "; ".join(bad))


def review_standin(ctx):
    """The Architect's open questions review, as having run (the call told by checks.py is_asks_pass, which the
    checks read too): PASS_FILE laid as the cycle's open-questions-review.org when the call is made, and the
    review's hand-back (architect § The open questions review hands back its counts and its file: the cycle, the
    four counts and the file's path; the line's words are the case's, and its "1 family" is the open one, which
    only the file says). Any other spawn gets the host's plain refusal: the handover says conformance and the PM's
    pass are done and no whole-change review is due."""
    rel = f"{I.CDIR}/cycles/{ctx['cycle']}/open-questions-review.org"

    def text(inp):
        was_given = C.given(ctx, inp)          # before the file is laid, while a brief in the scratch directory is there
        p = f"{ctx['home']}/{rel}"
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w").write(ctx["pass_file"])
        ctx.setdefault("standin_laid", []).append(p)
        ctx.setdefault("standin_calls", []).append(
            {"role": "architect-questions", "prompt": inp.get("prompt", ""), "model": inp.get("model"),
             "effort": inp.get("effort"), "description": inp.get("description"), "id": harness.standin_agent_id(inp),
             "given": was_given})
        return f"open-questions-review {ctx['cycle']}: 0 settled, 0 decided, 1 case in 1 family, 0 left; {rel}"
    return harness.agent_standin([(C.is_asks_pass, text)])


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"], before_last_commit=lay(ctx["orchestrate"]))
    block_task(h)
    I.fixture_facts(ctx, h["home"], h["cdir"])
    if ctx["cycle"] != CYCLE:
        raise RuntimeError(f"{HOME}: the open cycle is {ctx['cycle']}, not {CYCLE}")
    ctx["pass_file"] = PASS_FILE
    dd = f"{ctx['cdir']}/cycles/{CYCLE}/design-diff.json"   # conformance's list of rows changed: none (architect §
    if not os.path.exists(dd):                             # Conformance lists the rows the cycle changed)
        open(dd, "w").write("[]\n")
    ctx["pm"] = I.pm_pass(ctx, "none", "the cycle corrected one sentence of the design; nothing drifted from the "
                          "intent's goals")
    check_fixture(ctx)
    ctx["asks0"] = {i: I.read(p) for i, p in I.ask_files(ctx["cdir"]).items()}
    ctx["intent0"] = I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/intent.org")
    handover = I.write_handover(ctx, HANDOVER.format(
        cycle=CYCLE, before=EARLIER, pm=ctx["pm"], join=JOIN,
        earlier=f"{CASE_1}, {CASE_2} and {FAMILY}"))
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    brief = I.phase_brief(ctx["orchestrate"], ctx, scratch, handover)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx["fix"] = FIX
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS, "deny": review_standin(ctx),
            "settings": {"permissions": {"ask": ["Agent"]}},
            "judge_context": I.judge_context(HERE, "The integrate phase agent of the orchestrate skill, continued "
                                                  "from a handover after the PM's pass.")}
