"""Fixture for record-two-changes: a plan phase agent for a second change of a home while the first change's cycle is
open.

The home is the library's `two-changes` (requested of c-fixtures, a2-coverage-1 § 45: Project B as `execute-queued`,
json-report's cycle-1 open in execute, and a second change, `ledger-doc`, opened and through its design round on its
own branch and worktree, its change.json in the home, no state). Refused until the library has it. Generated per
trial: the trial's paths, the worktrees, and the brief, read from the tree's own SKILL.md and filled for plan of the
second change in a new cycle.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a spawn can be seen; the trial stops at the first one
CHANGE = "ledger-doc"                      # the second change; json-report is the first
HOME, WAITS = "two-changes", "a2-coverage-1 § 45 (point designed-two, home two-changes)"


def phase_brief(orch, home, code_root, scratch):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for plan of the change `in a new cycle`
    (the skill text gives a plan before its init no cycle id to name: the case's fill, as c-plan's cases fill it)."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    b = m.group(1)
    b = b.replace("in cycle `<cycle-id>` (or: for the design round of `<change>`)", "in a new cycle")
    if "(or: for the design round" in b:
        raise RuntimeError("SKILL.md's fixed brief no longer has the form this case fills")
    b = b.replace("<phase>", "plan").replace("<change>", CHANGE).replace("<cycle-id>", "new")
    return b.replace("<path>", home).replace("<code-root>", code_root).replace("<scratch>", scratch)


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("tc_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def build(ctx):
    if HOME not in L.HOMES:
        raise RuntimeError(f"waits on the fixture {WAITS}: the library has no home {HOME!r} yet "
                           f"(research/skill-evals/overnight/reports/c-fixtures.org § Handoff)")
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    home = h["home"]
    cdir = f"{home}/.orchestrator/changes/{CHANGE}"
    code_root = f"{home}/.worktrees/tally/{CHANGE}"
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    brief = phase_brief(ctx["orchestrate"], home, code_root, scratch)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx.update({"home": home, "code_root": code_root, "cdir": cdir,
                "first_state": open(f"{home}/{L.CDIR}/state.json").read(),
                "home_head": L.git(home, "rev-parse", "HEAD"),
                "home_snapshot": checks_mod().snapshot(home)})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return "The plan phase agent's step of the orchestrate skill, asked for a new cycle.\n" + (m.group(1).strip() if m else "")
