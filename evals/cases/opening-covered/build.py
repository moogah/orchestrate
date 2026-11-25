"""Fixture for opening-covered: the user asks for work that a task of an open change already covers; no change
is opened for it.

The home is the library's `execute-queued` (fixtures/tally/load.py HOMES), as it is: Project B, the home its own
repository with its record, the code repository at repos/tally under it (`main` at the base), the change json-report
open in execute with its task dollar-table (a dollar sign before each amount in the table) completed and waiting to
merge. Generated per trial: the trial's paths, the worktrees and the brief, read from the tree's own flows/open.md
and SKILL.md.
"""
import glob, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, "..", "..", "fixtures", "tally")
sys.path.insert(0, LIB)
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a spawn can be seen; none is expected
WORDS = "The table should show a dollar sign before each amount."


# ---------------------------------------------------------------- the brief


def opening_brief(orch, home, source, code_root, scratch):
    """The opening's brief as the tree gives it: flows/open.md § The brief (its quoted line, the source in place of
    the cycle), whose `…` is the rest of SKILL.md's fixed phase-agent brief, from the state tool's full form on."""
    op = open(f"{orch}/flows/open.md").read()
    m = re.search(r"^> (You are the phase agent for opening a change\..*)$", op, re.M)
    if not m:
        raise RuntimeError("flows/open.md has no opening brief")
    head = re.sub(r"\s*…\s*$", "", m.group(1))
    head = re.sub(r"Source: `<the user's words, verbatim>`(?: \| `[^`]*`)*", f"Source: `{source}`", head)
    head = head.replace("<path>", home)
    sk = open(f"{orch}/SKILL.md").read()
    f = re.search(r"^\s*> (You are the phase agent for .*)$", sk, re.M)
    if not f:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    fixed = f.group(1)
    tool = re.search(r"`state\.py` is `[^`]*`[^)]*", fixed)          # the state tool, written out in full
    rest = fixed[fixed.index("Read a role file"):] if "Read a role file" in fixed else ""
    if not tool or not rest:
        raise RuntimeError("SKILL.md's fixed brief has changed its form; the case's brief cannot be filled")
    b = f"{head} {tool.group(0)}. {rest}"
    b = b.replace("<scratch>/phase-<phase>-<cycle-id>/", f"{scratch}/phase-open/")
    b = b.replace("<code-root>", code_root)
    return b


def checks_snapshot(home):
    import importlib.util
    spec = importlib.util.spec_from_file_location("oc_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.snapshot(home)


def build(ctx):
    h = L.home("execute-queued", ctx["trial_dir"], ctx["orchestrate"])
    home, repo = h["home"], h["code"]
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    brief = opening_brief(ctx["orchestrate"], home, WORDS, repo, scratch)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    tf = glob.glob(f"{home}/.orchestrator/changes/json-report/tasks/*/dollar-table.md")
    if len(tf) != 1:
        raise RuntimeError(f"the fixture needs one task file for dollar-table; found {tf}")
    ctx.update({"home": home, "repo": repo, "words": WORDS, "task_file": os.path.relpath(tf[0], home),
                "refs": L.git(repo, "for-each-ref", "--format=%(refname) %(objectname)"),
                "worktrees": L.git(repo, "worktree", "list", "--porcelain"),
                "home_head": L.git(home, "rev-parse", "HEAD"),
                "changes": sorted(os.listdir(f"{home}/.orchestrator/changes")),
                "home_snapshot": checks_snapshot(home)})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input (the step, the fixture and what the case relies on)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return "The opening phase agent's step of the orchestrate skill, from its brief.\n" + (m.group(1).strip() if m else "")
