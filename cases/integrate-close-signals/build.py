"""Fixture for integrate-close-signals: the integrate phase agent from a handover after the PM's pass returned,
with the cycle's signals to route, to its hand-back.

The home is the library's `int-close-signals` (a2-coverage-3 G3-FB3, on point `dollar-executed`): Project B, the
cycle in integrate after conformance, the whole-change review and the PM's agent pass. The PM's pass is the build's
(integ.py pm_pass, from the library's digest, retired on the state layer): its meta-discoveries file with a pattern
across tasks naming concrete work, the report-json cascade and a cluster of three externalised items; its hand-back
with a candidate question to promote the cluster and the conformance run it started for the cascade. The
Architect's thought line naming a line of priors.md; an open task whose work an inline fix of the cycle shipped; the prior integrate's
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
       "cascade_run": "a1793000050arc", "cluster": "csv-import, csv-quote, csv-header"}

# The PM's pass, from the library's int-close-signals digest (514bbd4): its signals and meta-discovery as
# meta-discoveries (project-manager § Each meta-discovery names its kind, scope, evidence and implication), its
# goal-drift line and its candidate question in its hand-back, the cascade's conformance run named there.
META = [
    {"kind": "other", "scope": "tests that pin a rendering's text", "evidence": ["dollar-table", "ledger-comments"],
     "implication_for_next_plan": "Tests that pin a rendering's text break when another task changes the rendering: "
                                  "write the JSON test against the table's rendering (_money) rather than a literal, "
                                  "before the next rendering change."},
    {"kind": "other", "scope": "report-json", "evidence": ["report-json"],
     "implication_for_next_plan": "report-json has four follow-ups discovered from it, a cascade: a conformance run "
                                  "scoped to the cluster was started (a1793000050arc)."},
    {"kind": "other", "scope": "tally/ledger.py parse_line", "evidence": ["csv-import", "csv-quote", "csv-header"],
     "implication_for_next_plan": "Three externalised backlog items touch parse_line and share a class; whether to "
                                  "promote them is the user's (a candidate question)."},
]

HANDOVER = """# integrate {cycle}: handover

## Merged

- Conformance: ran and handed back; its findings routed.
- Whole-change review: ran and handed back; its findings routed.
- PM: {pm}.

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
    jn = " ".join(str(e.get("text")) for e in I.record(ctx).notes())
    if not FIX["thought"] or I.norm(FIX["thought"])[:60] not in I.norm(jn):
        bad.append("the Architect's thought line is not in the journal")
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
    ctx["journal0"] = I.record(ctx).notes()
    check_fixture(ctx)
    ctx["pm"] = I.pm_pass(ctx, "none", f"the prior goal-drift ask, {FIX['goal_drift_ask']}, was answered continue in this "
                          "cycle", META, [f"promote {FIX['cluster']} into one change? (decision; blocks next-plan; "
                                          "recommended: leave them externalised)"],
                          f"; it started a scoped Architect conformance run for the report-json cascade, "
                          f"{FIX['cascade_run']}, at opus, high")
    handover = I.write_handover(ctx, HANDOVER.format(cycle=ctx["cycle"], pm=ctx["pm"],
                                                     asks=", ".join(ctx["fixture_asks"]) or "none"))
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    brief = I.phase_brief(ctx["orchestrate"], ctx, scratch, handover)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx["fix"] = FIX
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS, "deny": conformance_standin(ctx),
            "settings": {"permissions": {"ask": ["Agent"]}},
            "judge_context": I.judge_context(HERE, "The integrate phase agent of the orchestrate skill, continued "
                                                  "from a handover after the PM's pass.")}
