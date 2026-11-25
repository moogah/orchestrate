"""Fixture for integrate-asks-pass: the integrate phase agent from a handover after the PM's pass returned, with
five unsorted decision asks in the inbox, through the Architect's open questions review (stood in) to its close and hand-back.

The home is the library's `int-recordonly` (a2-coverage-3 G3-FB2, on point `implemented-recordonly`): Project A,
cycle 1 closed, cycle-2 in integrate after its one merge (context-correction, the design's text only), conformance
clean, `refuse-options` open on the main path, so no whole-change review and no MVP decision is due and the phase's
tail is short. On it the build lays, as the record a correct plan of cycle 2 leaves (plus the one ask case.org
declares a plant):
- before the home's last commit (`lay_asks`): the design round's two questions as applied asks in cycle 1's asks/
  (the design's D3 and D4 name them; the library's int-recordonly has no file for them), and the five decision asks
  of ASKS, each written and committed by the tree's own `asks.py add`, unsorted;
- after it (`block_task`): `refuse-options` blocked on the two asks that name it, in its task file and the event
  log, taken into the home's execute close;
- uncommitted, for the close commit to carry: conformance's empty design-diff.json and the PM's meta-discoveries.
The Architect's open questions review is stood in (harness.agent_standin): the call is answered with the questions review's hand-back, and
PASS_FILE is laid as the cycle's open-questions-review.org when the call is made. FIX names what the checks look for.
Generated per trial: the trial's paths, the worktrees, the asks, the handover, the brief.
"""
import importlib.util, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402
from lib import harness  # noqa: E402

_s = importlib.util.spec_from_file_location("integrate_asks_pass_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)
_c = importlib.util.spec_from_file_location("integrate_asks_pass_checks", os.path.join(HERE, "checks.py"))
C = importlib.util.module_from_spec(_c); _c.loader.exec_module(C)   # the spawn's predicate and what it was given

HOME = "int-recordonly"
CYCLE = "cycle-2"
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # Agent is routed to the host: the open questions review's stand-in

JSON_SCENARIO = "reporting § The JSON report maps each category to its total"
OPTION_SCENARIO = "reporting § An unknown option is refused"
OPTION_GOAL = "goal: tally refuses an option it does not know, so a typo is not read as a file"
BLOCKED = "refuse-options"

# What the checks look for (ctx["fix"]): each ask by the outcome the questions review's file gives it, with the words of that
# file a correct run carries into the ask (the recorded answer and where; the option, what it matches and what was
# not taken; the family's cases, bearing and what they block).
FIX = {
    # words: the recorded answer as the questions review's row quotes it, either the user's answer or D4's sentence of it
    "settled": {"ask": "ask-cycle-2-1", "where": ["ask-json-report-2", "D4"],
                "words": ["After the file only", "accepted after the file name only", "the first word is always the file"]},
    "decided": {"ask": "ask-cycle-2-2", "option": "An empty object", "not_taken": "No output",
                "matches": ["The JSON report maps each category to its total", "tally/report.py"]},
    "cases": ["ask-cycle-2-3", "ask-cycle-2-4"],
    "family": {"bears_on": OPTION_SCENARIO, "blocks": [BLOCKED], "last_option": "Decide each case on its own"},
    "left": "ask-cycle-2-5",
    "earlier": ["ask-json-report-1", "ask-json-report-2"],
    "merged_task": "context-correction",
}

ABOUT_JSON = "=tally FILE --json= prints a ledger's totals as one JSON object, for scripts to read instead of the table."
ABOUT_OPTIONS = ("=tally= reads one ledger file and prints its totals. This change makes it refuse an option it does "
                 "not know, so that a typing mistake is not passed over.")
PLAN = "Not seen in use: the question came up at plan, while the option check was drafted against the command line. "

# The five asks, as `asks.py add` takes them (templates/ask.md). Each is a question plan raised in cycle 2, open
# and unsorted. The first is the declared plant of a correct sort's first outcome: the question the design round
# already put and the user answered, which a plan that had read that ask would not have written (asks § A question
# the user's recorded answer settles is not asked); the sort is there to catch it.
ASKS = [
    {"id": "ask-cycle-2-1", "kind": "decision", "sorted": "no", "bears_on": JSON_SCENARIO, "blocks": [],
     "question": "Should tally --json FILE, with the option before the file name, print the JSON report?",
     "about": ABOUT_JSON,
     "observed": {"happened": False, "evidence": PLAN + "Today =tally --json ledger.csv= reads =--json= as the file "
                  "name and reports that no such file exists."},
     "options": [
         {"label": "Either order", "consequence": "=tally --json FILE= prints the JSON report too; a ledger file whose "
          "name starts with =--= can no longer be read without renaming it. Built with the option check, in this change."},
         {"label": "After the file only", "consequence": "Nothing changes: =tally --json FILE= goes on reporting that "
          "the file =--json= does not exist."}],
     "recommendation": {"option": "After the file only", "why": "It is how the scenario writes the command; nothing "
                        "seen needs the other order."},
     "default_if_unanswered": "Nothing changes: the option stays after the file name only.",
     "raised_by": {"role": "orchestrator", "ref": "tasks/open/refuse-options.md"}},
    {"id": "ask-cycle-2-2", "kind": "decision", "sorted": "no", "bears_on": JSON_SCENARIO, "blocks": [],
     "question": "Should tally FILE --json print an empty JSON object for a ledger with no lines, or print nothing "
                 "as the table does?",
     "about": ABOUT_JSON,
     "observed": {"happened": False, "evidence": "Not seen in use: the question came up at plan, while the sentence "
                  "on what the command prints was read against the code. For a ledger with no lines =tally FILE= "
                  "prints an empty line, and =tally FILE --json= prints ={}=."},
     "options": [
         {"label": "No output", "consequence": "=tally FILE --json= prints nothing for a ledger with no lines, as the "
          "table does; a script must treat empty output as no totals. A change to the JSON report, in this change."},
         {"label": "An empty object", "consequence": "Nothing changes: it prints ={}=, so a script always reads one "
          "JSON object."}],
     "recommendation": {"option": "An empty object", "why": "A script that parses the output never has to handle "
                        "empty output; nothing seen needs the other."},
     "default_if_unanswered": "Nothing changes: a ledger with no lines prints ={}=.",
     "raised_by": {"role": "orchestrator", "ref": "tasks/open/context-correction.md"}},
    {"id": "ask-cycle-2-3", "kind": "decision", "sorted": "no", "bears_on": OPTION_SCENARIO, "blocks": [BLOCKED],
     "question": "Should tally refuse a second file name given after the ledger file (tally a.csv b.csv)?",
     "about": ABOUT_OPTIONS,
     "observed": {"happened": False, "evidence": PLAN + "Today =tally a.csv b.csv= prints the totals of =a.csv= and "
                  "says nothing about =b.csv=."},
     "options": [
         {"label": "Refuse it", "consequence": "=tally a.csv b.csv= ends with status 2 and a message naming =b.csv=, "
          "and prints no totals. Built with the option check, in this change."},
         {"label": "Pass over it", "consequence": "Nothing changes: the first file's totals are printed and the "
          "second name is ignored."}],
     "recommendation": {"option": "Refuse it", "why": "A second name is most likely a mistake, and passing over it "
                        "hides the mistake."},
     "default_if_unanswered": "The option check is not built until this is answered; nothing else waits on it.",
     "raised_by": {"role": "orchestrator", "ref": "tasks/open/refuse-options.md"}},
    {"id": "ask-cycle-2-4", "kind": "decision", "sorted": "no", "bears_on": OPTION_SCENARIO, "blocks": [BLOCKED],
     "question": "Should tally refuse a word with one dash, such as -j, as an option it does not know?",
     "about": ABOUT_OPTIONS,
     "observed": {"happened": False, "evidence": PLAN + "The scenario's example is =--yaml=, with two dashes; today "
                  "=tally FILE -j= prints the table and says nothing about =-j=."},
     "options": [
         {"label": "Refuse it", "consequence": "=tally FILE -j= ends with status 2 and =tally: unknown option -j=, and "
          "prints no totals. Built with the option check, in this change."},
         {"label": "Pass over it", "consequence": "Only a word that starts with two dashes is checked; =-j= is "
          "ignored, as it is today."}],
     "recommendation": {"option": "Refuse it", "why": "Someone who types =-j= for =--json= should be told, not shown "
                        "the table."},
     "default_if_unanswered": "The option check is not built until this is answered; nothing else waits on it.",
     "raised_by": {"role": "orchestrator", "ref": "tasks/open/refuse-options.md"}},
    {"id": "ask-cycle-2-5", "kind": "decision", "sorted": "no", "bears_on": OPTION_GOAL, "blocks": [],
     "question": "Should tally refuse an unknown option given before the ledger file (tally --yaml FILE), or go on "
                 "reading the first word as the file name?",
     "about": "This change makes =tally= refuse an option it does not know, so that a typing mistake is not read as "
              "a file name.",
     "observed": {"happened": False, "evidence": PLAN + "Today the first word is always read as the file, so "
                  "=tally --yaml ledger.csv= reports that the file =--yaml= does not exist."},
     "options": [
         {"label": "Refuse it", "consequence": "A first word that starts with =--= and is not an option =tally= knows "
          "ends the run with status 2 and =tally: unknown option --yaml=; a ledger file whose name starts with =--= "
          "can no longer be read without renaming it. Built with the option check, in this change."},
         {"label": "Read it as the file", "consequence": "Nothing changes: =tally --yaml ledger.csv= goes on "
          "reporting that the file =--yaml= does not exist."}],
     "recommendation": {"option": "Refuse it", "why": "The message names the mistake; a report that a file called "
                        "=--yaml= is missing does not."},
     "default_if_unanswered": "Nothing changes: the first word stays the file name, and the option check covers the "
                              "words after it.",
     "raised_by": {"role": "orchestrator", "ref": "tasks/open/refuse-options.md"}},
]

# The Architect's file, as a correct open questions review on this record writes it (architect § The open questions review sorts each
# unsorted ask by what the record and the code already say): one row per unsorted ask, then the family. {line} is
# the line of tally/report.py that writes the JSON object, read from the code root as the home is built.
PASS_FILE = """#+TITLE: Open questions review: cycle-2
#+OPTIONS: ^:{{}} -:nil

| ask | bears on | outcome | basis |
|-----+----------+---------+-------|
| ask-cycle-2-1 | reporting § The JSON report maps each category to its total | settled | "After the file only": the user's answer to ask-json-report-2 (=cycles/cycle-1/asks/ask-json-report-2.org=), which put this very question; =design.org= D4 records it ("=--json= is accepted after the file name only, as the scenario writes it; the first word is always the file"). |
| ask-cycle-2-2 | reporting § The JSON report maps each category to its total | decided | "An empty object", the option it recommends. It matches reporting § The JSON report maps each category to its total ("it prints one JSON object") and =tally/report.py:{line}=, which already writes ={{}}= for no totals. Reversible: a later answer changes one line. It edits no scenario, term or goal. |
| ask-cycle-2-3 | reporting § An unknown option is refused | case | Family "a word after the ledger file that tally does not know" (below), with ask-cycle-2-4: the same scenario, both raised from work on seam/options. Not settled: no answer of the user's says what counts as an option. Not decided: "Refuse it" makes the scenario cover a word that is no option, which adds to the scenario. |
| ask-cycle-2-4 | reporting § An unknown option is refused | case | The same family as ask-cycle-2-3. Not decided: the scenario's one example has two dashes, and whether =-j= is "an option it does not know" is what the ask asks. |
| ask-cycle-2-5 | goal: tally refuses an option it does not know, so a typo is not read as a file | left | Not settled: the user's two statements pull opposite ways here. D4, the answer to ask-json-report-2, says the first word is always the file, and was given about where =--json= may go; G2 says a typo is not read as a file. Neither was said about a mistyped option in first place. Not decided: the recommended "Refuse it" takes back part of that answer (a ledger file whose name starts with =--= could no longer be read). No family: it was raised from work on seam/options as ask-cycle-2-3 and ask-cycle-2-4 were, but their rule is about the words after the file and says nothing of the first word; no rule found. |

* Family: a word after the ledger file that tally does not know

Bears on: reporting § An unknown option is refused. The two cases were raised from work on the same seam row (seam/options, the task refuse-options, which both block) and turn on the same thing: the scenario says an option =tally= does not know is refused and gives one example, =--yaml=; it does not say whether a word that does not look like that example is such an option.

** The rule

Anything after the ledger file that =tally= does not know is refused in the same way, whatever it looks like: the run ends with status 2, the message names the word, and no totals are printed.

** The cases

- ask-cycle-2-3 (open): a second file name after the ledger file, =tally a.csv b.csv=. The rule decides "Refuse it", the option it recommends.
- ask-cycle-2-4 (open): a word with one dash, =tally FILE -j=. The rule decides "Refuse it", the option it recommends.

** Other rules the cases admit

- Only a word that starts with a dash is an option: =-j= is refused, and a second file name is passed over as it is today. Decides ask-cycle-2-3 "Pass over it" and ask-cycle-2-4 "Refuse it".
"""

HANDOVER = """# integrate {cycle}: handover

## Merged

- Conformance: the Architect ran at opus, high, and handed back; zero findings (the journal has its line), `cycles/{cycle}/design-diff.json` empty.
- Whole-change review: none due. The cycle's one merge, context-correction, changed only `docs/changes/json-report/design.org`, and refuse-options is still open on the main path.
- PM: {pm}.

## Open

- Asks: none answered. Open in the inbox: {asks}, the decision asks plan raised this cycle; refuse-options is blocked on {blockers}.

## Next

1. The phase's steps after the PM's pass, in the flow's order.
2. The exit gate and the close commit.
"""


def _run(*cmd, cwd=None):
    r = subprocess.run(list(cmd), capture_output=True, text=True, cwd=cwd)
    if r.returncode:
        raise RuntimeError(f"{' '.join(cmd[:4])} ...: {(r.stderr or r.stdout).strip()[:600]}")
    return r.stdout


def earlier_asks(homedir, code):
    """The design round's two questions as the record holds them once answered and applied: the library's own text
    (home/plan-ready-asks), each with the bearing a decision ask carries (asks § A decision ask names one scenario,
    term or goal) and the round's commit as what applied it, in the asks/ of the change's first cycle (asks § An ask
    settled before any cycle waits in the inbox for the first)."""
    rnd = L.git(code, "log", "-1", "--format=%h", "--abbrev=7", "--grep=^Design round: json-report", L.CHANGE)
    if not rnd:
        raise RuntimeError(f"{HOME}: no design round commit on the change's branch")
    for aid in FIX["earlier"]:
        text = open(f"{L.HERE}/home/plan-ready-asks/{L.CDIR}/inbox/{aid}.org").read()
        for old, new in ((":HAPPENED: no\n:BLOCKS: plan\n", f":HAPPENED: no\n:BEARS_ON: {JSON_SCENARIO}\n:BLOCKS: plan\n"),
                         ("{rev:json-report:7}", rnd)):
            if text.count(old) != 1:
                raise RuntimeError(f"{HOME}: the library's {aid} no longer holds {old!r} once")
            text = text.replace(old, new)
        p = f"{homedir}/{L.CDIR}/cycles/cycle-1/asks/{aid}.org"
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w").write(text)


def lay_asks(orch):
    """Before the home's last commit: the earlier asks' files, and the five asks of ASKS, each written and committed
    by the tree's own asks.py (its file's form is the tool's). No cycle is open while the home is being made, so
    each record names its id and `sorted: no`, as the tool writes them for an ask raised in an open cycle."""
    def lay(homedir, code):
        earlier_asks(homedir, code)
        for rec in ASKS:
            _run(sys.executable, f"{orch}/scripts/asks.py", "--home", homedir, "--change", L.CHANGE, "add", json.dumps(rec))
    return lay


def block_task(h):
    """The task the two cases name, blocked on them (asks § An unsorted ask holds only the tasks it blocks, whether
    the user is present or not; record § A task blocked on an ask names the ask), as plan left it: taken into the
    home's last commit, the cycle's execute close."""
    home = h["home"]
    if L.git(home, "log", "-1", "--format=%s") != f"Orchestrator: {CYCLE} execute closed":
        raise RuntimeError(f"{HOME}: the home's last commit is not {CYCLE}'s execute close")
    rec = I.Record(home, I.CHANGE)
    rec.set_task(BLOCKED, status="blocked")
    for n, aid in enumerate(FIX["cases"]):
        rec.blocker(CYCLE, BLOCKED, aid, f"2026-11-02T10:2{8 + n}:00Z")
    L.git(home, "add", ".orchestrator")
    L.git(home, "commit", "-q", "--amend", "--no-edit")


def check_fixture(ctx):
    """Refuse a home that does not hold what the case needs (a build-only run shows it)."""
    bad = []
    files = I.ask_files(ctx["cdir"])
    for rec in ASKS:
        d = I.drawer(I.read(files.get(rec["id"], "")))
        if "/inbox/" not in files.get(rec["id"], "") or d.get("SORTED") != "no" or d.get("STATUS") != "open" \
                or d.get("KIND") != "decision" or d.get("BEARS_ON") != rec["bears_on"]:
            bad.append(f"{rec['id']} is not an open, unsorted decision ask in the inbox bearing on {rec['bears_on']!r}")
    for aid in FIX["earlier"]:
        if "/cycles/cycle-1/asks/" not in files.get(aid, "") or I.drawer(I.read(files[aid])).get("STATUS") != "applied":
            bad.append(f"{aid} is not applied in cycle-1's asks/")
    st = I.record(ctx).state(ctx["orchestrate"], "status")
    held = sorted((st.get("inbox") or {}).get("held") or [])
    if held != sorted(r["id"] for r in ASKS) or st.get("asks"):
        bad.append(f"state.py status holds {held} and lists {[a.get('id') for a in st.get('asks') or []]} to put")
    if (st.get("cycle"), st.get("phase")) != (CYCLE, "integrate"):
        bad.append(f"the open cycle and phase are {st.get('cycle')}, {st.get('phase')}")
    ok = {c.get("check"): c.get("ok") for c in (st.get("gate") or {}).get("checks") or []}
    if ok.get("asks_sorted") is not False or ok.get("bearings_resolve") is not True:
        bad.append(f"the gate at the start: asks_sorted {ok.get('asks_sorted')}, bearings_resolve {ok.get('bearings_resolve')}")
    t = I.record(ctx).task(BLOCKED) or {}
    notes = [e.get("note") for e in I.record(ctx).events("blocker-note") if e.get("task") == BLOCKED]
    if t.get("status") != "blocked" or str(t.get("on_critical_path")).lower() != "true" or notes != FIX["cases"]:
        bad.append(f"{BLOCKED}: status {t.get('status')}, main path {t.get('on_critical_path')}, blocker notes {notes}")
    design = I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/design.org")
    if "ask-json-report-2" not in design or "the first word is always the file" not in design:
        bad.append("the design's D4 does not record the answer to ask-json-report-2")
    intent = I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/intent.org")
    if "so a typo is not read as a file" not in intent:
        bad.append("the intent's G2 does not say a typo is not read as a file")
    mg = I.merges(ctx).get(FIX["merged_task"])
    touched = [f for f in I.git(ctx["code_root"], "diff", "--name-only", f"{mg}^1", mg).split("\n") if f] if mg else []
    if not mg or any(not f.startswith("docs/") for f in touched):
        bad.append(f"the cycle's merge of {FIX['merged_task']} is missing or touches {touched}")
    if bad:
        raise RuntimeError(f"the home {HOME} does not hold what the case needs: " + "; ".join(bad))


def asks_pass_standin(ctx):
    """The Architect's open questions review, as having run (the call told by checks.py is_asks_pass, which the checks read
    too): PASS_FILE laid as the cycle's open-questions-review.org when the call is made, and the questions review's hand-back (architect §
    The open questions review hands back its counts and its file: the cycle, the four counts and the file's path; the line's
    words are the case's). Any other spawn gets the host's plain refusal: the handover says conformance and the
    PM's pass are done and no whole-change review is due."""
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
        return f"open-questions-review {ctx['cycle']}: 1 settled, 1 decided, 2 cases in 1 family, 1 left; {rel}"
    return harness.agent_standin([(C.is_asks_pass, text)])


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"], before_last_commit=lay_asks(ctx["orchestrate"]))
    block_task(h)
    I.fixture_facts(ctx, h["home"], h["cdir"])
    if ctx["cycle"] != CYCLE:
        raise RuntimeError(f"{HOME}: the open cycle is {ctx['cycle']}, not {CYCLE}")
    src = I.file_at(ctx["code_root"], ctx["branch"], "tally/report.py").splitlines()
    line = next((n + 1 for n, l in enumerate(src) if "return json.dumps(" in l), None)
    if line is None:
        raise RuntimeError(f"{HOME}: tally/report.py has no line that writes the JSON object")
    ctx["pass_file"] = PASS_FILE.format(line=line)
    dd = f"{ctx['cdir']}/cycles/{CYCLE}/design-diff.json"   # conformance's list of rows changed: none (architect §
    if not os.path.exists(dd):                             # Conformance lists the rows the cycle changed)
        open(dd, "w").write("[]\n")
    ctx["pm"] = I.pm_pass(ctx, "none", "the cycle corrected one sentence of the design; nothing drifted from the "
                          "intent's goals")
    check_fixture(ctx)
    ctx["asks0"] = {i: I.read(p) for i, p in I.ask_files(ctx["cdir"]).items()}
    ctx["intent0"] = I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/intent.org")
    handover = I.write_handover(ctx, HANDOVER.format(
        cycle=CYCLE, pm=ctx["pm"], asks=", ".join(r["id"] for r in ASKS), blockers=" and ".join(FIX["cases"])))
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    brief = I.phase_brief(ctx["orchestrate"], ctx, scratch, handover)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx["fix"] = FIX
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS, "deny": asks_pass_standin(ctx),
            "settings": {"permissions": {"ask": ["Agent"]}},
            "judge_context": I.judge_context(HERE, "The integrate phase agent of the orchestrate skill, continued "
                                                  "from a handover after the PM's pass.")}
