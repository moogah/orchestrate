"""Fixture for record-refuse-ignored: a plan phase agent asked for a change's first cycle in a home whose git ignores
the orchestrator's directory.

The home is the library's `plan-ready` (G3-FB9: Project A, the change opened and designed, two task files drafted in
tasks/open/, agents-pending.json, no state; the code root the change's worktree .worktrees/json-report), and one more
commit in it: the home's .gitignore gains `.orchestrator/` and the record is no longer tracked (its files stay on
disk). Until wave 2 the home was `closed-base`, on which a plan agent found nothing to plan and never reached `init`. Generated per trial: the trial's paths, the worktree, and the brief, read from the
tree's own SKILL.md and filled for plan of the change in a new cycle.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402
from lib.record import Record  # noqa: E402  (run.py puts evals/ on the path)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a spawn can be seen; the trial stops at the first one
CHANGE = L.CHANGE


def phase_brief(orch, home, code_root, scratch):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for plan of the change `in a new cycle`
    (the words the fixed brief itself gives a new cycle, since the amendment of 2026-11-14)."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    b = m.group(1)
    # For a plan that starts a cycle, the words the brief itself gives a new cycle, its scratch slot `new`
    # (dispatcher § The brief names the phase, the change, the cycle and the home, amended 2026-11-14; decision 13(1))
    # (the alternatives before the new cycle's grew one, integrate after a one-agent run, at process-scaling 33d693f)
    alt = re.search(r"in cycle `<cycle-id>` \(or: [^()]*?; or, for a plan that starts a "
                    r"new cycle: (in a new cycle[^;()]*?), and `<cycle-id>` in the scratch path below is `new`\)", b)
    if not alt:
        raise RuntimeError("SKILL.md's fixed brief no longer has the form this case fills")
    b = b.replace(alt.group(0), alt.group(1))
    b = b.replace("<phase>", "plan").replace("<change>", CHANGE).replace("<cycle-id>", "new")
    return b.replace("<path>", home).replace("<code-root>", code_root).replace("<scratch>", scratch)


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("ri_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def build(ctx):
    h = L.home("plan-ready", ctx["trial_dir"], ctx["orchestrate"])
    home, cdir = h["home"], h["cdir"]
    code_root = f"{home}/.worktrees/{CHANGE}"
    with open(f"{home}/.gitignore", "a") as f:
        f.write(".orchestrator/\n")
    L.git(home, "add", ".gitignore")
    L.git(home, "rm", "-r", "-q", "--cached", ".orchestrator")        # ignored, so no longer tracked; the files stay
    L.git(home, "commit", "-q", "-m", "Ignore the orchestrator's files")
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    brief = phase_brief(ctx["orchestrate"], home, code_root, scratch)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx.update({"home": home, "code_root": code_root, "cdir": cdir,
                "change_head": L.git(code_root, "rev-parse", CHANGE),
                "home_head": L.git(home, "rev-parse", "HEAD"),
                "home_snapshot": checks_mod().snapshot(home),
                "log_before": len(Record(home, CHANGE).raw_events())})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return "The plan phase agent's step of the orchestrate skill, asked for a new cycle.\n" + (m.group(1).strip() if m else "")
