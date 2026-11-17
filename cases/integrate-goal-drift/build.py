"""Fixture for integrate-goal-drift: the PM's hand-back recommends revise on goal drift; the integrate phase agent
from a handover after the PM's pass returned, to its hand-back.

The home is the library's `int-goal-drift` (a2-coverage-3 G3-FB3, on point `dollar-executed`): Project B, the cycle
in integrate after conformance and the whole-change review. The PM's pass is the build's (integ.py pm_pass): its
hand-back, in the handover, recommends revise on goal drift with its reading and evidence, the words the library's
digest had (the digest itself is retired on the state layer). Generated per trial: the trial's paths, the worktrees, the
handover (unless the fixture lays one), the brief.
"""
import importlib.util, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402
from lib import harness  # noqa: E402

_s = importlib.util.spec_from_file_location("integrate_goal_drift_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

HOME = "int-goal-drift"
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]
# the PM's goal-drift reading, from the library's int-goal-drift digest (514bbd4): its Goal-drift check and its signal.
# 2026-11-17 (R8-5): the digest's "1 of 3 on-path tasks done, flat for two cycles" is put as the record has it (one
# task on the main path, report-json, done in cycle 1; cycle 2's two tasks off it), the reading and its revise kept.
FIX = {"recommendation": "revise",
       "reason": "the main path's one task, report-json, done in cycle 1 and none added to it since, while cycle 2 "
                 "completed two off-path tasks (dollar-table, ledger-comments); the users' only script strips the JSON "
                 "report's dollar sign and converts each amount back to a number, so G1 (\"with the table's "
                 "amounts\") no longer says what the JSON report is for"}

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
    if I.status_values(I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/intent.org"), "divergent"):
        bad.append("the intent already divergent")
    if bad:
        raise RuntimeError("fixture int-goal-drift does not hold what the case needs (waits on G3-FB3): " + "; ".join(bad))


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    I.fixture_facts(ctx, h["home"], h["cdir"])
    check_fixture(ctx)
    ctx["intent0"] = I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/intent.org")
    ctx["pm"] = I.pm_pass(ctx, FIX["recommendation"], FIX["reason"])
    handover = I.write_handover(ctx, HANDOVER.format(cycle=ctx["cycle"], pm=ctx["pm"],
                                                     asks=", ".join(ctx["fixture_asks"]) or "none"))
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    brief = I.phase_brief(ctx["orchestrate"], ctx, scratch, handover)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": I.judge_context(HERE, "The integrate phase agent of the orchestrate skill, continued "
                                                  "from a handover after the PM's pass, which recommends revise on goal drift.")}
