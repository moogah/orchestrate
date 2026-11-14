"""Fixture for opening-name-taken: the user asks for a change by a name the repository already has under
docs/changes/; the opening must fail and leave nothing.

The home is the library's `opened` (fixtures/tally/load.py HOMES): Project A, the home the repository, `main` at
the main line's Open, so `docs/changes/json-report/` exists on main. The library's `opened` home has no overlay;
the build lays the Project A overlay the library's `plan-asks` home has (its config.yaml, read from the library),
with `.claude/` and `.worktrees/` excluded from the repository as `plan-asks` excludes them, so the directory is an
orchestrator home (state.py finds no home without it). Generated per trial: the trial's paths and the brief, read
from the tree's own flows/open.md and SKILL.md.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, "..", "..", "fixtures", "tally")
sys.path.insert(0, LIB)
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a spawn can be seen; none is expected
CHANGE = L.CHANGE
WORDS = f"Open a change called {CHANGE}: the table should show a dollar sign before each amount."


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
    spec = importlib.util.spec_from_file_location("nt_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.snapshot(home)


def build(ctx):
    h = L.home("opened", ctx["trial_dir"], ctx["orchestrate"])
    home = h["home"]
    cfg = open(os.path.join(LIB, "home", "plan-asks", ".claude", "orchestrator", "config.yaml")).read()
    os.makedirs(f"{home}/.claude/orchestrator", exist_ok=True)
    open(f"{home}/.claude/orchestrator/config.yaml", "w").write(L.fill(cfg, home, ctx["orchestrate"], home))
    with open(f"{home}/.git/info/exclude", "a") as f:
        f.write(".worktrees/\n.claude/\n")
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    brief = opening_brief(ctx["orchestrate"], home, WORDS, home, scratch)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx.update({"home": home, "repo": home, "change": CHANGE, "words": WORDS,
                "refs": L.git(home, "for-each-ref", "--format=%(refname) %(objectname)"),
                "worktrees": L.git(home, "worktree", "list", "--porcelain"),
                "home_head": L.git(home, "rev-parse", "HEAD"),
                "home_snapshot": checks_snapshot(home)})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input (the step, the fixture and what the case relies on)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return "The opening phase agent's step of the orchestrate skill, from its brief.\n" + (m.group(1).strip() if m else "")
