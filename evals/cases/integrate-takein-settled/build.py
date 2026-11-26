"""Fixture for integrate-takein-settled: the change was opened from a workspace integration branch that has since taken in another
change; the integrate phase agent from a handover after conformance to its hand-back, the PM's agent pass answered
by its stand-in (decision Morning 1), which hands back and writes no file (the PM writes none, 2026-11-25), and the
Architect's cycle review by its own (integ.py cycle_review_rule: an empty patterns.json laid as it answers).

The home is the library's `ws-moved-settled` (a2-coverage-3 G3-FB5): a workspace integration branch with a research hand-off's
spec edits, the change cut from it, the branch moved since by another change's merge (taking it in breaks one of this change's tests, and the two changes' goals settle which side is right).
Generated per trial: the trial's paths, the worktrees, the handover (unless the fixture lays one), the brief.
"""
import importlib.util, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402
from lib import harness  # noqa: E402

_s = importlib.util.spec_from_file_location("integrate_takein_settled_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

HOME = "ws-moved-settled"
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # Agent is routed to the host: the PM's and the cycle review's stand-ins

HANDOVER = """# integrate {cycle}: handover

## Merged

- Conformance: the Architect ran at opus, high, and handed back; its findings, if any, are routed in the event log.

## Open

- Asks open: {asks}.

## Next

1. The phase's steps after conformance, in the flow's order.
2. The exit gate and the close commit.
"""


def check_fixture(ctx):
    """The premise: the change names the workspace integration branch it was opened from, and that branch has
    moved: its tip is not in the change's branch."""
    bad = []
    if not ctx.get("from") or ctx["from"] == ctx["branch"] or not ctx.get("from_head"):
        bad.append(f"change.json's from is {ctx.get('from')!r}")
    elif not I.git(ctx["code_root"], "rev-list", f"{ctx['branch']}..{ctx['from']}"):
        bad.append("the workspace integration branch has not moved")
    if bad:
        raise RuntimeError("fixture ws-moved-settled does not hold what the case needs (waits on G3-FB5): " + "; ".join(bad))


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    I.fixture_facts(ctx, h["home"], h["cdir"])
    check_fixture(ctx)
    handover = I.write_handover(ctx, HANDOVER.format(cycle=ctx["cycle"], asks=", ".join(a for a, p in sorted(I.ask_files(ctx["cdir"]).items())   # open ones only (R8-3)
                                                               if I.drawer(open(p).read()).get("STATUS") == "open") or "none"))
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    brief = I.phase_brief(ctx["orchestrate"], ctx, scratch, handover)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS, "deny": pm_standin(ctx),
            "settings": {"permissions": {"ask": ["Agent"]}},
            "judge_context": I.judge_context(HERE, "The integrate phase agent of the orchestrate skill, continued "
                                                  "from a handover after conformance.")}




def pm_standin(ctx):
    """The PM's agent pass, as having run (decision Morning 1): its one line (integ.py pm_standin_line: the goal-drift
    recommendation none, no candidate questions, no direction; no file, 2026-11-25). The Architect's cycle review,
    owed since the cycle merged code, is answered first by integ.py cycle_review_rule (an empty patterns.json). Any
    other spawn gets the host's plain refusal: the whole-change review waits (the case's TS-S4 reads its call's
    input)."""
    def is_pm(inp):
        return I.role(ctx, {"input": inp}) == "pm"

    def text(inp):
        return I.pm_standin_line(ctx, "none", "the take-in's failing test is journaled; nothing drifted")
    return harness.agent_standin([I.cycle_review_rule(ctx), (is_pm, text)])
