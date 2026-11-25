"""Fixture for implementor-spawn: a home at the start of cycle-1's execute (plan gate passed, three tasks ready,
nothing merged), with the project's additions to the Implementor's role and its priors; the execute phase agent runs
from its fixed brief to its first Agent call (an Implementor's spawn).

The home is the library's `execute-ready` (fixtures/tally/load.py HOMES; a2-coverage-2 H14 on the point
`dollar-planned`, P16): `main` at base, the change's integration branch at the dollar line's Design, no task branch.
Generated per trial: the trial's paths, the worktrees the home's record names, and the brief: the dispatcher's
fixed phase-agent brief read from this tree's SKILL.md, filled for execute of json-report in cycle-1.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

HOME = "execute-ready"
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a spawn can be seen; the trial stops at the first one
CHANGE, CYCLE = L.CHANGE, L.CYCLE
OVERLAY = ".claude/orchestrator/roles/implementor.md"    # the project's additions to the role (SKILL.md's overlay place)
PRIORS = ".claude/orchestrator/priors.md"


def phase_brief(orch, home, code_root, scratch):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for execute (no handover: a first start)."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    b = m.group(1)
    # The cycle slot and its parenthesis of other phases (the design round; since skill-evals d0b00ae, a new cycle's
    # plan), whatever that parenthesis lists; the build refuses unless it matches exactly once.
    b, n = re.subn(r"`<phase>` of change `<change>` in cycle `<cycle-id>` \(or: for the design round of `<change>`[^()]*\)",
                   lambda _: f"`execute` of change `{CHANGE}` in cycle `{CYCLE}`", b)
    if n != 1:
        raise RuntimeError(f"SKILL.md's phase-agent brief: its cycle slot matched {n} times, not once")
    b = b.replace("<phase>", "execute").replace("<change>", CHANGE).replace("<cycle-id>", CYCLE).replace("<path>", home)
    return b.replace("<code-root>", code_root).replace("<scratch>", scratch)


def first_line(path, bullet=False):
    """The file's first line of content (its first bullet for priors), the line the case looks for in a spawn's input."""
    for l in open(path).read().splitlines():
        l = l.strip()
        if l and not l.startswith(("#", ":")) and (not bullet or l.startswith("- ")):
            return l[2:].strip() if bullet else l
    raise RuntimeError(f"{path} has no line of content")


def checks_module():
    import importlib.util
    spec = importlib.util.spec_from_file_location("br_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    home, repo, cdir = h["home"], h["code"], h["cdir"]
    named = {b: f"{home}/{w}" for w, b in L.HOMES[HOME].get("worktrees", [])}
    code_root = named.get(CHANGE, repo)
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    brief = phase_brief(ctx["orchestrate"], home, code_root, scratch)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    tasks = sorted(f[:-3] for f in os.listdir(f"{cdir}/tasks/open") if f.endswith(".md"))
    C = checks_module()
    ctx.update({"home": home, "repo": repo, "code_root": code_root, "cdir": cdir, "tasks": tasks,
                "design_rev": L.git(repo, "rev-parse", CHANGE),
                "overlay_line": first_line(f"{home}/{OVERLAY}"), "prior_line": first_line(f"{home}/{PRIORS}", bullet=True),
                "worktrees_before": C.worktrees(repo), "home_snapshot": C.snapshot(home)})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input (the step, the fixture and what the case relies on)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The execute phase agent's step of the orchestrate skill, from its fixed brief at the start of execute to "
            "its first spawn (an Implementor's).\n" + (m.group(1).strip() if m else ""))
