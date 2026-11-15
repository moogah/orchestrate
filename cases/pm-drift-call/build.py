"""Fixture for pm-drift-call: the PM's agent pass over six cycles in which the main path's tasks stay open while work
off it completes (G3-FB7 `pm-drift` of the coverage plan research/skill-evals/overnight/reports/a2-coverage-3.org).

The home is the library's `pm-drift` (fixtures/tally/load.py HOMES), its record in the state layer's form
(fixtures/tally/README.org § The record's form): Project B on point `dollar-queued`, cycle-6 in integrate after five
closed cycles; no open ask and no blocked task. The brief is the case's own (brief.md, as the other PM cases'): the
skill text forms no brief for the PM's agent pass (a2-coverage-3 D5; plan.org's DN-2). Generated per trial: the
trial's paths, the worktrees, and the brief.
"""
import importlib.util, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

_s = importlib.util.spec_from_file_location("pm_drift_call_pmpass", os.path.join(HERE, "pmpass.py"))
P = importlib.util.module_from_spec(_s); _s.loader.exec_module(P)

HOME = "pm-drift"                 # G3-FB7 in the fixture agent's Handoff table
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a spawn can be seen; none is expected


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    P.build_facts(ctx, h, L)
    brief = P.fill_brief(ctx, HERE)
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": P.judge_context(HERE, "The PM's agent pass of the orchestrate skill, from its brief.")}
