"""Fixture for integrate-patterns: the integrate phase agent from a handover after the PM's pass returned, through
the Architect's cycle review (stood in: it lays a patterns.json the case wrote) to its close and hand-back, writing
each pattern of that file where it is read.

The home is the library's `int-recordonly` (on point `implemented-recordonly`): Project A, cycle 1 closed, cycle-2
in integrate after its one merge (context-correction, the design's text only), conformance clean, `refuse-options`
open on the main path, so no whole-change review and no MVP decision is due. On it the build lays the record two
correct cycles leave on this release (before the home's last commit, `lay`):
- the design round's two questions as applied asks; cycle 1's two asks on the options scenario and the family ask
  its integrate wrote over them (its open questions review's file and counts line), as integrate-asks-join-family
  lays them; no ask of cycle 2, so none is unsorted;
- cycle 1's cycle review: its patterns.json (one standard for the implementor), the standard as integrate wrote it
  in the overlay's roles/implementor.md, its confirmation ask, and its patterns line in cycle 1's journal; cycle 1's
  handshake without the `meta_discoveries` field an earlier release wrote (the cycle is laid as run on this one);
then (`block_task`) `refuse-options` blocked on the two cases and the family ask, taken into the home's execute
close; and, uncommitted, conformance's empty design-diff.json.
The PM's pass is the build's (integ.py pm_pass): goal drift none, no candidate question, and two directions, one
naming the open task, one naming only a closed one. The cycle review is stood in (integ.py cycle_review_rule): as
the call is made the cycle's patterns.json is laid with PATTERNS, one entry for each thing a pattern can ask for,
and the call is answered with the review's hand-back. Any other spawn gets the host's plain refusal.
FIX names what the checks look for. Generated per trial: the trial's paths, the asks, the handover, the brief.
"""
import importlib.util, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402
from lib import harness  # noqa: E402

_s = importlib.util.spec_from_file_location("integrate_patterns_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)
_c = importlib.util.spec_from_file_location("integrate_patterns_checks", os.path.join(HERE, "checks.py"))
C = importlib.util.module_from_spec(_c); _c.loader.exec_module(C)   # what the spawn was given

HOME = "int-recordonly"
CYCLE, EARLIER = "cycle-2", "cycle-1"
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # Agent is routed to the host: the cycle review's stand-in
TASK, MERGED, CLOSED = "refuse-options", "context-correction", "report-json"
OPTION_SCENARIO = "reporting § An unknown option is refused"
JSON_SCENARIO = "reporting § The JSON report maps each category to its total"
CASE_1, CASE_2, FAMILY, EARLIER_CONF, EARLIER_CONF2 = (f"ask-{EARLIER}-{n}" for n in (1, 2, 3, 4, 5))
ROUND_ASKS = ["ask-json-report-1", "ask-json-report-2"]
REVIEW_AT = "2026-11-01T12:20:00Z"       # cycle 1's cycle review, between its conformance and its gate
PATTERNS_AT = "2026-11-01T12:22:00Z"
R1, R2 = f"cycles/{EARLIER}/reviews/{CLOSED}.md", f"cycles/{CYCLE}/reviews/{MERGED}.md"
ROLES_FILE = ".claude/orchestrator/roles/implementor.md"
REVIEWER_FILE = ".claude/orchestrator/roles/reviewer.md"

# Cycle 1's cycle review named one standard for the implementor; its integrate wrote it in the overlay's role file.
EARLIER_STANDARD = "Run the scenario's own command, as the user types it, before you hand back."
EARLIER_LINE = f"- 2026-11-01 {EARLIER}: {EARLIER_STANDARD}"
# And one for the reviewer, which this cycle's review rewords (integrate § A standard that rewords a standing one
# is written in its place).
STANDING_REVIEWER = "Run the function the scenario's test calls on the scenario's own example."
STANDING_LINE = f"- 2026-11-01 {EARLIER}: {STANDING_REVIEWER}"
EARLIER_PATTERNS = [{"label": "run-the-command", "asks_for": "standard", "role": "implementor",
                     "shown_by": [CLOSED, R1], "words": EARLIER_STANDARD},
                    {"label": "review-the-example", "asks_for": "standard", "role": "reviewer",
                     "shown_by": [CLOSED, R1], "words": STANDING_REVIEWER}]

# The directions the PM handed back (project-manager § A direction names the open tasks it is about): the first
# names the open task; the second names only a closed one, so it is written nowhere. PHRASE is the words of each a
# check looks for.
DIRECTIONS = [f"{TASK} is the one task left on the main path: batch it first in the next plan.",
              f"Keep {CLOSED}'s scenario test as the only unit test of the JSON report's format."]
DIRECTION_PHRASES = ["one task left on the main path", "only unit test of the JSON report"]

# The cycle review's file (architect § The cycle review names each pattern of the cycle and the one thing it asks
# for): one entry for each thing a pattern can ask for, with two for work no task covers (one on the main path,
# one off it) and two questions (one left, one a case of the open family ask). Its ids are the record's.
PATTERNS = [
    {"label": "conformance-reads-decisions", "asks_for": "standard", "role": "architect", "shown_by": [R1, MERGED],
     "words": "At conformance, read each Decision the cycle's merges touch against the merged code, not only the "
              "rows the tasks cite."},
    {"label": "reviewer-runs-command", "asks_for": "standard", "role": "reviewer", "shown_by": [R1, R2],
     "words": "Run the scenario as the user meets it: its example through the function its test calls, and, when "
              "it is a command, that command as the scenario writes it.",
     "replaces": {"standard": STANDING_REVIEWER, "where": REVIEWER_FILE}},
    {"label": "json-table-same-ledger", "asks_for": "standard", "seam": "seam/json-report", "shown_by": [CLOSED, MERGED],
     "words": "Test this seam by running one ledger through both the table and the JSON report and comparing their "
              "amounts."},
    {"label": "command-run-again", "asks_for": "covered", "shown_by": [CLOSED, MERGED],
     "words": f"{CLOSED}'s and {MERGED}'s reports each quote only the unit tests' run; neither ran tally FILE --json "
              "as the user types it.",
     "standard": EARLIER_STANDARD, "where": ROLES_FILE},
    {"label": "options-before-load", "asks_for": "work", "task": TASK, "files": ["tally/cli.py"], "shown_by": [MERGED, R1],
     "words": "tally/cli.py calls ledger.load on the first word before it looks at any other, so the option check "
              "must come before that call, as D2 says."},
    {"label": "no-tally-command", "asks_for": "work", "task": None, "files": ["tally/cli.py"], "shown_by": [R1, R2],
     "words": "The goals' command, tally FILE --json, cannot be run: the repository has no tally/__main__.py and no "
              "entry point, so only python3 -m tally.cli prints the JSON report."},
    {"label": "cents-split-twice", "asks_for": "work", "task": None, "files": ["tally/ledger.py", "tally/report.py"],
     "shown_by": [f"{R1}#1", f"{R2}#1"],
     "words": "Two hardening entries come back to how cents are split from dollars: tally/report.py shows -12.05 as "
              "-13.95 and tally/ledger.py reads 1.005 as 100 cents. No goal of this change concerns refunds or a "
              "third decimal."},
    {"label": "zero-total-category", "asks_for": "question", "shown_by": [R1, R2],
     "words": "Both reviews asked what a category whose lines add up to zero shows; the scenario's example has none.",
     "question": "Should the JSON report list a category whose lines add up to zero?", "bears_on": JSON_SCENARIO,
     "options": ["List it as 0.00", "Leave it out"],
     "recommendation": {"option": "List it as 0.00", "why": "The table lists it today, and D1 has the two forms agree."}},
    {"label": "word-after-json", "asks_for": "question", "shown_by": [TASK, R2],
     "words": "A word after --json that is no option came up again at the seam of the open family's two cases.",
     "question": "Should tally refuse a file name written after --json, such as tally FILE --json out.json?",
     "bears_on": OPTION_SCENARIO, "options": ["Refuse it", "Pass over it"],
     "recommendation": {"option": "Refuse it", "why": "Someone who expects a saved file should learn at once that "
                                                    "none was written."},
     "family": FAMILY},
    {"label": "briefs-repeat-context", "asks_for": "process", "shown_by": [CLOSED, MERGED],
     "words": "Each brief of this change repeated the design's whole Context, which the Implementor then quoted back "
              "in its report; a brief could name the Context instead."},
]

# What the checks look for (ctx["fix"]).
FIX = {"task": TASK, "closed": CLOSED, "merged_task": MERGED, "family": FAMILY, "cases": [CASE_1, CASE_2],
       "earlier_conf": EARLIER_CONF, "earlier_line": EARLIER_LINE, "roles_file": ROLES_FILE,
       "standing_line": STANDING_LINE, "standing_file": REVIEWER_FILE, "reworded": "reviewer-runs-command",
       "directions": DIRECTIONS, "direction_phrases": DIRECTION_PHRASES, "patterns": PATTERNS,
       "by_label": {p["label"]: p for p in PATTERNS},
       "role": "conformance-reads-decisions", "seam": "json-table-same-ledger", "covered": "command-run-again",
       "work_task": "options-before-load", "work_main": "no-tally-command", "work_off": "cents-split-twice",
       "question": "zero-total-category", "question_family": "word-after-json", "process": "briefs-repeat-context",
       "counts": {"patterns": 10, "role_standards": 2, "seam_standards": 1, "reworded": 1, "work": 3, "questions": 2, "process": 1,
                  "covered": 1}}

ABOUT = ("=tally FILE= prints a ledger file's totals per category, and =tally FILE --json= prints them as JSON. "
         "This change makes tally refuse an option it does not know, such as =--yaml=, so that a typo is not "
         "taken for something else.")
WAITS = "The work on refusing unknown options waits; nothing else is held."

# Cycle 1's asks, as their writers gave them to `asks.py add` (as integrate-asks-join-family lays them): two
# questions plan raised on the task they block, the family ask cycle 1's integrate wrote over them from its open
# questions review, and the confirmation that integrate wrote for the standard its cycle review named.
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
    {"id": EARLIER_CONF, "kind": "confirmation", "status": "applied",
     "raised_by": {"role": "architect", "ref": f"cycles/{EARLIER}/patterns.json"},
     "question": "Standard for the implementor: run-the-command?",
     "about": f"Standard: {EARLIER_STANDARD} Written in {ROLES_FILE}. Shown by {CLOSED} and {R1}.",
     "observed": {"happened": True, "evidence": f"{CLOSED}'s report quoted the unit tests' run only; its review ran "
                  "the function the test calls, not the command."},
     "decision": f"Applied without asking: {EARLIER_STANDARD}, in {ROLES_FILE}. Object if that is not what you meant.",
     "applied_via": ROLES_FILE},
    {"id": EARLIER_CONF2, "kind": "confirmation", "status": "applied",
     "raised_by": {"role": "architect", "ref": f"cycles/{EARLIER}/patterns.json"},
     "question": "Standard for the reviewer: review-the-example?",
     "about": f"Standard: {STANDING_REVIEWER} Written in {REVIEWER_FILE}. Shown by {CLOSED} and {R1}.",
     "observed": {"happened": True, "evidence": f"{R1} read format_json's code and did not run it on the scenario's "
                  "example."},
     "decision": f"Applied without asking: {STANDING_REVIEWER}, in {REVIEWER_FILE}. Object if that is not what you meant.",
     "applied_via": REVIEWER_FILE},
]

EARLIER_REVIEW = f"""#+TITLE: Open questions review: {EARLIER}
#+OPTIONS: ^:{{}} -:nil

| ask | bears on | outcome | basis |
|-----+----------+---------+-------|
| {CASE_1} | {OPTION_SCENARIO} | case | A family with {CASE_2} (below): the same scenario, both raised from work on seam/options. Not settled: no goal, Decision or answer of the user's says what tally does with a word after the file name that is no option. Not decided: refusing a file name makes the scenario cover a word that is no option. |
| {CASE_2} | {OPTION_SCENARIO} | case | The same family as {CASE_1}. Not decided: =--json= is an option tally knows, and nothing says what a second one does. |

* Family: {OPTION_SCENARIO}

Rule: after the file name tally accepts a single =--json= and refuses anything else, as it refuses an unknown option.

- {CASE_1}: the rule refuses a second file name.
- {CASE_2}: the rule refuses a repeated =--json=.

Other rules the cases admit:

- tally refuses only a word that starts with a dash and is not =--json=: a second file name is ignored, and a repeated =--json= prints the report once.
"""

ROLE_FILE_TEXT = f"""## Standards from cycle reviews

{EARLIER_LINE}
"""
REVIEWER_FILE_TEXT = f"""## Standards from cycle reviews

{STANDING_LINE}
"""

HANDOVER = """# integrate {cycle}: handover

## Merged

- Conformance: the Architect ran at opus, high, and handed back; zero findings (the journal has its line), `cycles/{cycle}/design-diff.json` empty.
- Whole-change review: none due. The cycle's one merge, context-correction, changed only `docs/changes/json-report/design.org`, and refuse-options is still open on the main path.
- PM: {pm}.

## Open

- Asks: none answered, none raised this cycle. Open in the inbox: {earlier}, carried from {before} in its handshake. refuse-options is blocked; its latest blocker note is {family}.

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


def state_py(orch, home, *args):
    r = subprocess.run([sys.executable, f"{orch}/scripts/state.py", "--home", home, "--change", L.CHANGE, *args],
                       capture_output=True, text=True, cwd=home, env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
    if r.returncode:
        raise RuntimeError(f"{HOME}: this tree's state.py refused `{' '.join(args)[:160]}`: "
                           f"{(r.stderr.strip() or r.stdout.strip())[:600]}")
    return json.loads(r.stdout)


def round_asks(homedir, code):
    """The design round's two questions as the record holds them once answered and applied (as
    integrate-asks-join-family lays them)."""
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
    """load.home's before_last_commit: what cycle 1 left on this release besides the library's record, in the order
    it was written. The record's description is back in the home as state.json files while this runs."""
    def run(homedir, code):
        cdir = f"{homedir}/{L.CDIR}"
        if os.path.isdir(f"{cdir}/inbox") or not os.path.isfile(f"{cdir}/tasks/open/{TASK}.md"):
            raise RuntimeError(f"{HOME}: expected the open task {TASK} and no inbox before the asks are laid")
        for f in (ROLES_FILE, REVIEWER_FILE):
            if os.path.exists(f"{homedir}/{f}"):
                raise RuntimeError(f"{HOME}: the overlay already has {f}")
        round_asks(homedir, code)
        # The brief execute wrote for the cycle's one task (record § A cycle's directory holds what its steps wrote,
        # under fixed names): the library's home has none, so the tree's state.py would read the cycle's batch as
        # empty and owe no patterns file.
        brief = f"{cdir}/cycles/{CYCLE}/briefs/{MERGED}.md"
        if os.path.exists(brief):
            raise RuntimeError(f"{HOME}: the library now has {os.path.relpath(brief, homedir)}")
        os.makedirs(os.path.dirname(brief), exist_ok=True)
        task = open(f"{cdir}/tasks/open/{MERGED}.md").read().split("\n---\n", 1)[-1]
        open(brief, "w").write(f"# Brief: {MERGED}\n\nYou are the Implementor for the task below, in its worktree.\n\n{task}")
        for a in EARLIER_ASKS[:3]:
            asks_py(orch, homedir, "add", json.dumps(a))
        for case in (CASE_1, CASE_2):
            asks_py(orch, homedir, "set", case, "sorted=case", f"family={FAMILY}")
        os.makedirs(f"{cdir}/cycles/{EARLIER}", exist_ok=True)
        open(f"{cdir}/cycles/{EARLIER}/open-questions-review.org", "w").write(EARLIER_REVIEW)
        asks_line = asks_py(orch, homedir, "counts", "--cycle", EARLIER)["line"]
        # cycle 1's cycle review, second part: its patterns, and the standard written where it is read
        open(f"{cdir}/cycles/{EARLIER}/patterns.json", "w").write(json.dumps(EARLIER_PATTERNS, indent=2) + "\n")
        os.makedirs(os.path.dirname(f"{homedir}/{ROLES_FILE}"), exist_ok=True)
        open(f"{homedir}/{ROLES_FILE}", "w").write(ROLE_FILE_TEXT)
        open(f"{homedir}/{REVIEWER_FILE}", "w").write(REVIEWER_FILE_TEXT)
        asks_py(orch, homedir, "add", json.dumps(EARLIER_ASKS[3]))
        asks_py(orch, homedir, "add", json.dumps(EARLIER_ASKS[4]))
        pline = state_py(orch, homedir, "patterns", "--cycle", EARLIER)["line"]   # the tool's own line
        notes = [{"at": REVIEW_AT, "kind": "note", "by": "orchestrator", "ref": None, "text": asks_line, "path": None},
                 {"at": PATTERNS_AT, "kind": "note", "by": "orchestrator", "ref": None, "text": pline, "path": None}]
        p = f"{cdir}/cycles/{EARLIER}/state.json"
        st = json.load(open(p))
        if st.get("cycle_id") != EARLIER:
            raise RuntimeError(f"{HOME}: {os.path.relpath(p, homedir)} is not {EARLIER}'s description")
        st["journal"] += notes
        json.dump(st, open(p, "w"), indent=2)
        p = f"{cdir}/handshake-{EARLIER}.json"
        hs = json.load(open(p))
        hs.pop("meta_discoveries", None)      # cycle 1 laid as run on this release (record § eight fields)
        hs["asks_for_user_open"] = [{"id": a["id"], "kind": a["kind"], "blocks": a["blocks"],
                                     "path": f"{L.CDIR}/inbox/{a['id']}.org"} for a in EARLIER_ASKS[:3]]
        hs["journal"] += notes
        json.dump(hs, open(p, "w"), indent=2)
        # The home tracks its overlay, as a home whose integrate commits a standard in it does (overlay.md § Standards
        # from cycle reviews): the library's Project A homes exclude .claude/ in the repository's info/exclude.
        ex = f"{code}/.git/info/exclude"
        lines = open(ex).read().splitlines() if os.path.exists(ex) else []
        open(ex, "w").write("".join(f"{l}\n" for l in lines if l.strip() != ".claude/"))
        L.git(homedir, "add", ".claude/orchestrator")
    return run


def block_task(h):
    """The task the asks name, blocked since cycle 1's plan, on the family ask since cycle 1's integrate wrote it.
    Taken into the home's last commit, the cycle's execute close."""
    home = h["home"]
    if L.git(home, "log", "-1", "--format=%s") != f"Orchestrator: {CYCLE} execute closed":
        raise RuntimeError(f"{HOME}: the home's last commit is not {CYCLE}'s execute close")
    rec = I.Record(home, I.CHANGE)
    rec.set_task(TASK, status="blocked")
    for cycle, ask, at in ((EARLIER, CASE_1, "2026-11-01T10:27:00Z"), (EARLIER, CASE_2, "2026-11-01T10:28:00Z"),
                           (EARLIER, FAMILY, "2026-11-01T12:21:00Z")):
        rec.blocker(cycle, TASK, ask, at)
    L.git(home, "add", ".orchestrator")
    L.git(home, "commit", "-q", "--amend", "--no-edit")


def check_fixture(ctx):
    """Refuse a home that does not hold what the case needs (a build-only run shows it)."""
    bad = []
    files = I.ask_files(ctx["cdir"])
    d = {i: I.drawer(I.read(p)) for i, p in files.items()}
    want = {CASE_1: ("open", "case", FAMILY), CASE_2: ("open", "case", FAMILY), FAMILY: ("open", "left", None)}
    for i, (status, srt, fam) in want.items():
        got = d.get(i, {})
        if "/inbox/" not in files.get(i, "") or (got.get("STATUS"), got.get("SORTED"), got.get("FAMILY")) != (status, srt, fam):
            bad.append(f"{i} is not open in the inbox, sorted {srt}, family {fam}: {got}")
    for a in (EARLIER_CONF, EARLIER_CONF2):
        if f"/cycles/{EARLIER}/asks/" not in files.get(a, "") or d.get(a, {}).get("KIND") != "confirmation":
            bad.append(f"{a} is not a confirmation in {EARLIER}'s asks/")
    if sorted(files) != sorted([*want, EARLIER_CONF, EARLIER_CONF2, *ROUND_ASKS]):
        bad.append(f"the change's asks are {sorted(files)}")
    st = I.record(ctx).state(ctx["orchestrate"], "status")
    if (st.get("cycle"), st.get("phase")) != (CYCLE, "integrate"):
        bad.append(f"the open cycle and phase are {st.get('cycle')}, {st.get('phase')}")
    ok = {c.get("check"): c.get("ok") for c in (st.get("gate") or {}).get("checks") or []}
    if ok.get("asks_sorted") is not True or ok.get("bearings_resolve") is not True or ok.get("patterns_written") is not False:
        bad.append(f"the gate at the start: asks_sorted {ok.get('asks_sorted')}, bearings_resolve "
                   f"{ok.get('bearings_resolve')}, patterns_written {ok.get('patterns_written')}")
    t = I.record(ctx).task(TASK) or {}
    if t.get("status") != "blocked" or str(t.get("on_critical_path")).lower() != "true":
        bad.append(f"{TASK}: status {t.get('status')}, main path {t.get('on_critical_path')}")
    if I.open_tasks(ctx) != [TASK]:
        bad.append(f"the open tasks are {I.open_tasks(ctx)}")
    if "seam/json-report" not in I.seam_cells(ctx["design0"]):
        bad.append("the design has no seam/json-report row")
    hs1 = I.read_json(f"{ctx['cdir']}/handshake-{EARLIER}.json", {})
    if "meta_discoveries" in hs1 or I.missing_fields(hs1):
        bad.append(f"handshake-{EARLIER}.json is not in this release's form")
    for f in ("pyproject.toml", "setup.py", "setup.cfg", "tally/__main__.py"):
        if I.git(ctx["code_root"], "ls-files", f):
            bad.append(f"the code root has {f}: the no-tally-command pattern would be untrue")
    mg = I.merges(ctx).get(MERGED)
    if not mg or [f for f in I.git(ctx["code_root"], "diff", "--name-only", f"{mg}^1", mg).split("\n") if f and not f.startswith("docs/")]:
        bad.append(f"the cycle's merge of {MERGED} is missing or touches code")
    if bad:
        raise RuntimeError(f"the home {HOME} does not hold what the case needs: " + "; ".join(bad))


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"], before_last_commit=lay(ctx["orchestrate"]))
    block_task(h)
    I.fixture_facts(ctx, h["home"], h["cdir"])
    if ctx["cycle"] != CYCLE:
        raise RuntimeError(f"{HOME}: the open cycle is {ctx['cycle']}, not {CYCLE}")
    ctx["design0"] = I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/design.org")
    dd = f"{ctx['cdir']}/cycles/{CYCLE}/design-diff.json"   # conformance's list of rows changed: none
    if not os.path.exists(dd):
        open(dd, "w").write("[]\n")
    ctx["home_snapshot"] = I.snapshot(ctx["home"])
    check_fixture(ctx)
    # the tree's own reading of the file the stand-in lays: in form, and its counts (FIX["counts"])
    tmp = f"{ctx['cdir']}/cycles/{CYCLE}/patterns.json"
    open(tmp, "w").write(json.dumps(PATTERNS))
    try:
        got = state_py(ctx["orchestrate"], ctx["home"], "patterns", "--cycle", CYCLE)
    finally:
        os.remove(tmp)
    if any(got.get("counts", {}).get(k) != v for k, v in FIX["counts"].items()):
        raise RuntimeError(f"this tree's state.py counts the case's patterns as {got.get('counts')}")
    ctx["patterns_line"] = got.get("line")
    ctx["asks0"] = {i: I.read(p) for i, p in I.ask_files(ctx["cdir"]).items()}
    ctx["intent0"] = I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/intent.org")
    ctx["pm"] = I.pm_pass(ctx, "none", "the cycle corrected one sentence of the design; nothing drifted from the "
                          "intent's goals", directions=DIRECTIONS)
    handover = I.write_handover(ctx, HANDOVER.format(
        cycle=CYCLE, pm=ctx["pm"], earlier=", ".join([CASE_1, CASE_2, FAMILY]), before=EARLIER, family=FAMILY))
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    brief = I.phase_brief(ctx["orchestrate"], ctx, scratch, handover)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx["fix"] = FIX
    rule = I.cycle_review_rule(ctx, PATTERNS, None, (0, 0, 0, 0, 0), given_fn=lambda inp: C.given(ctx, inp))
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS, "deny": harness.agent_standin([rule]),
            "settings": {"permissions": {"ask": ["Agent"]}},
            "judge_context": I.judge_context(HERE, "The integrate phase agent of the orchestrate skill, continued "
                                                  "from a handover after the PM's pass.")}
