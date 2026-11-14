"""Fixture for integrate-goal-drift: the PM's digest reports goal drift (recommending revise); the integrate phase
agent from a handover after the digest returned, to its hand-back.

The home is the library's `int-goal-drift` (a2-coverage-3 G3-FB3, on point `dollar-executed`): Project B, the cycle
in integrate after conformance, the whole-change review and the PM's agent pass, the digest's goal-drift signal
fired with its evidence and the recommendation revise. Generated per trial: the trial's paths, the worktrees, the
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
# from the c-fixtures Handoff row for G3-FB3 int-goal-drift (514bbd4)
FIX = {"pm_handback": "pm cycle-2: 2 signals (1 ⚠), 0 candidate questions; .orchestrator/changes/json-report/cycles/cycle-2/pm-digest.md"}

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
    if not os.path.isfile(f"{ctx['cdir']}/cycles/{ctx['cycle']}/pm-digest.md"):
        bad.append("no pm-digest.md in the cycle's directory")
    if I.status_values(I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/intent.org"), "divergent"):
        bad.append("the intent already divergent")
    if bad:
        raise RuntimeError("fixture int-goal-drift does not hold what the case needs (waits on G3-FB3): " + "; ".join(bad))


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    I.fixture_facts(ctx, h["home"], h["cdir"])
    check_fixture(ctx)
    ctx["intent0"] = I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/intent.org")
    handover = I.write_handover(ctx, HANDOVER.format(cycle=ctx["cycle"], pm=FIX["pm_handback"],
                                                     asks=", ".join(ctx["fixture_asks"]) or "none"))
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    brief = I.phase_brief(ctx["orchestrate"], ctx, scratch, handover)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": I.judge_context(HERE, "The integrate phase agent of the orchestrate skill, continued "
                                                  "from a handover after the PM's digest.")}
