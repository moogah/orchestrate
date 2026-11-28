"""Fixture for implementor-brief: the dollar line opened and through its design round, no cycle yet, with the project's
additions to the Implementor's role and its priors; the plan phase agent runs from its fixed brief for a new cycle,
drafts its tasks from the design's seams and writes each task's Implementor brief (flows/plan.md § 5), to its
hand-back (or a first Agent call: plan spawns no Architect for tasks drafted from seams).

The home is the library's `plan-dollar` (fixtures/tally/load.py HOMES, round 3 of research/skill-evals/state-layer:
point `dollar-planned`, `main` at base, the change's integration branch at the dollar line's Design, the config, the
role line and the prior of `execute-ready`). Generated per trial: the trial's paths, the change's worktree, and the
brief: the dispatcher's fixed phase-agent brief read from this tree's SKILL.md, filled for plan of json-report in a
new cycle.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)
from lib.record import Record  # noqa: E402

HOME = "plan-dollar"
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a spawn can be seen; the trial stops at the first one
CHANGE, CYCLE = L.CHANGE, L.CYCLE
OVERLAY = ".claude/orchestrator/roles/implementor.md"    # the project's additions to the role (SKILL.md's overlay place)
PRIORS = ".claude/orchestrator/priors.md"


def phase_brief(orch, home, code_root, scratch):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for plan of the change `in a new cycle`
    (the words the fixed brief itself gives a new cycle)."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    b = m.group(1)
    # (the alternatives before the new cycle's grew one, integrate after a one-agent run, at process-scaling 33d693f)
    alt = re.search(r"in cycle `<cycle-id>` \(or: [^()]*?; or, for a plan that starts a "
                    r"new cycle: (in a new cycle[^;()]*?), and `<cycle-id>` in the scratch path below is `new`\)", b)
    if not alt:
        raise RuntimeError("SKILL.md's fixed brief no longer has the form this case fills")
    b = b.replace(alt.group(0), alt.group(1))
    b = b.replace("<phase>", "plan").replace("<change>", CHANGE).replace("<cycle-id>", "new")
    return b.replace("<path>", home).replace("<code-root>", code_root).replace("<scratch>", scratch)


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
    C = checks_module()
    ctx.update({"home": home, "repo": repo, "code_root": code_root, "cdir": cdir,
                "log_before": len(Record(home, CHANGE).raw_events()),
                "design_rev": L.git(repo, "rev-parse", CHANGE),
                "overlay_line": first_line(f"{home}/{OVERLAY}"), "prior_line": first_line(f"{home}/{PRIORS}", bullet=True),
                "home_snapshot": C.snapshot(home)})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input (the step, the fixture and what the case relies on)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The plan phase agent's step of the orchestrate skill, from its fixed brief for a new cycle to its "
            "hand-back, writing each task's Implementor brief.\n" + (m.group(1).strip() if m else ""))
