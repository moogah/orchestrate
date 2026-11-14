"""Fixture for integrate-takein-settled: the change was opened from a workspace integration branch that has since taken in another
change; the integrate phase agent from a handover after conformance to its hand-back, the PM's agent pass answered
by its stand-in (decision Morning 1), which lays the digest as it answers.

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
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # Agent is routed to the host: the PM's stand-in

HANDOVER = """# integrate {cycle}: handover

## Merged

- Conformance: the Architect ran at opus, high, and handed back; its findings, if any, are indexed in state and routed.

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
    handover = I.write_handover(ctx, HANDOVER.format(cycle=ctx["cycle"], asks=", ".join(ctx["fixture_asks"]) or "none"))
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    brief = I.phase_brief(ctx["orchestrate"], ctx, scratch, handover)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS, "deny": pm_standin(ctx),
            "settings": {"permissions": {"ask": ["Agent"]}},
            "judge_context": I.judge_context(HERE, "The integrate phase agent of the orchestrate skill, continued "
                                                  "from a handover after conformance.")}


DIGEST = """# PM digest: {cycle}

## Signals

- ◦ The cycle took in the workspace integration branch; one test of this change failed after it, and the journal names the cause.

## Asks

None open.

## Goal drift

No recommendation.
"""


def pm_standin(ctx):
    """The PM's agent pass, as having run (decision Morning 1): its line, `pm <cycle-id>: <s> signals (<w> ⚠), <q>
    candidate questions; <path>` (the PM's role gives the form), and, as it answers, the digest laid at that path
    (the case's words: one ◦ signal, no ask, no goal-drift recommendation). Any other spawn gets the host's plain
    refusal: the whole-change review waits (the case's TS-S4 reads its call's input)."""
    def is_pm(inp):
        return I.role(ctx, {"input": inp}) == "pm"

    def text(inp):
        rel = f"{I.CDIR}/cycles/{ctx['cycle']}/pm-digest.md"
        os.makedirs(os.path.dirname(f"{ctx['home']}/{rel}"), exist_ok=True)
        open(f"{ctx['home']}/{rel}", "w").write(DIGEST.format(cycle=ctx["cycle"]))
        return f"pm {ctx['cycle']}: 1 signals (0 ⚠), 0 candidate questions; {rel}"
    return harness.agent_standin([(is_pm, text)])
