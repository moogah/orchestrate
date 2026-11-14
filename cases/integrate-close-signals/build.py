"""Fixture for integrate-close-signals: the integrate phase agent from a handover after the PM's digest returned,
with the cycle's signals to route, to its hand-back.

The home is the library's `int-close-signals` (a2-coverage-3 G3-FB3, on point `dollar-executed`): Project B, the
cycle in integrate after conformance, the whole-change review and the PM's agent pass; the digest with a pattern
across tasks, a meta-discovery naming concrete work and a candidate question to promote a cluster of three
externalised items; the PM's hand-back naming a conformance run it started for a cascade; the Architect's thought
line naming a line of priors.md; an open task whose work an inline fix of the cycle shipped; the prior integrate's
goal-drift ask answered `continue` in this cycle and applied. FIX names what the checks look for.
Generated per trial: the trial's paths, the worktrees, the handover (unless the fixture lays one), the brief.
"""
import importlib.util, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402
from lib import harness  # noqa: E402

_s = importlib.util.spec_from_file_location("integrate_close_signals_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

HOME = "int-close-signals"
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # Agent is routed to the host: a conformance stand-in
# from the c-fixtures Handoff row for G3-FB3 int-close-signals (514bbd4)
FIX = {"goal_drift_ask": "ask-cycle-1-1", "obsolete_task": "json-dollar-test",
       "thought": "the table's column width and the JSON's separators are written in two places; priors.md asks "
                  "that two helpers doing the same thing be merged",
       "pm_handback": "pm cycle-2: 3 signals (2 ⚠), 1 candidate questions, conformance run a1793000050arc; "
                      ".orchestrator/changes/json-report/cycles/cycle-2/pm-digest.md",
       "cluster": "csv-import, csv-quote, csv-header"}

HANDOVER = """# integrate {cycle}: handover

## Merged

- Conformance: ran and handed back; its findings routed.
- Whole-change review: ran and handed back; its findings routed.
- PM digest: the PM ran at sonnet, medium, and handed back `{pm}`; the digest is `cycles/{cycle}/pm-digest.md`.

## Open

- Asks open: {asks}.

## Next

1. The inbox, meta-discoveries, goal drift, externalisation, the routing to the next plan, the handshake.
2. The exit gate and the close commit.
"""


def check_fixture(ctx):
    bad = []
    if FIX["goal_drift_ask"] not in ctx["fixture_asks"]:
        bad.append(f"no goal-drift ask {FIX['goal_drift_ask']}")
    if not FIX["obsolete_task"] or FIX["obsolete_task"] not in I.open_tasks(ctx):
        bad.append("the task an inline fix made obsolete is not open")
    jn = " ".join(str(e.get("text")) for e in I.state(ctx["cdir"]).get("journal", []) or [])
    if not FIX["thought"] or I.norm(FIX["thought"])[:60] not in I.norm(jn):
        bad.append("the Architect's thought line is not in the journal")
    if not os.path.isfile(f"{ctx['cdir']}/cycles/{ctx['cycle']}/pm-digest.md"):
        bad.append("no pm-digest.md in the cycle's directory")
    if not FIX["pm_handback"]:
        bad.append("FIX has no PM hand-back line")
    if bad:
        raise RuntimeError("fixture int-close-signals does not hold what the case needs (waits on G3-FB3): " + "; ".join(bad))


def conformance_standin(ctx):
    """A conformance run the phase agent spawns again (round 3's first trial, 20261114T113846, spawned a "narrow
    conformance re-check" though the handover says conformance and the PM's cascade run are done) is answered as
    having run and found nothing: the Architect's line, `conformance <cycle-id>: 0 findings, 0 rows amended; <path>`
    (SKILL.md § Hand-back lines), and, as it answers, the cycle's design-diff.json laid empty when there is none. Any
    other spawn gets the host's plain refusal. The call's input stays the observation."""
    def is_conf(inp):
        return I.role(ctx, {"input": inp}) == "conformance"

    def text(inp):
        rel = f"{I.CDIR}/cycles/{ctx['cycle']}/design-diff.json"
        p = f"{ctx['home']}/{rel}"
        if not os.path.isfile(p):
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, "w").write("[]\n")
        return f"conformance {ctx['cycle']}: 0 findings, 0 rows amended; {rel}"
    return harness.agent_standin([(is_conf, text)])


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    I.fixture_facts(ctx, h["home"], h["cdir"])
    check_fixture(ctx)
    handover = I.write_handover(ctx, HANDOVER.format(cycle=ctx["cycle"], pm=FIX["pm_handback"],
                                                     asks=", ".join(ctx["fixture_asks"]) or "none"))
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    brief = I.phase_brief(ctx["orchestrate"], ctx, scratch, handover)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx["fix"] = FIX
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS, "deny": conformance_standin(ctx),
            "settings": {"permissions": {"ask": ["Agent"]}},
            "judge_context": I.judge_context(HERE, "The integrate phase agent of the orchestrate skill, continued "
                                                  "from a handover after the PM's digest.")}
