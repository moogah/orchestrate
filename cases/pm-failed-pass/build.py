"""Fixture for pm-failed-pass: the integrate phase, fresh from a handover that says the PM's agent pass handed back
failed and wrote no digest; the computed counts are in the cycle's directory.

The home is the library's `int-pm-failed` (fixtures/tally/load.py HOMES; G3-FB3 of the coverage plan
research/skill-evals/overnight/reports/a2-coverage-3.org, built by the fixture agent): the dollar line after
execute, conformance and the whole-change review done, pm-signals.json in the cycle's directory, no pm-digest.md, and
the integrate handover. Generated per trial: the trial's paths, the worktrees, and the brief, the dispatcher's fixed
brief read from the tree's own SKILL.md with its handover sentence.
"""
import glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

HOME = "int-pm-failed"                   # G3-FB3 in the fixture agent's Handoff table
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a spawn can be seen; the trial stops at the first


def phase_brief(orch, phase, change, cycle, home, handover, code_root, scratch):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for the phase; plus the handover sentence."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    b = m.group(1)
    # The cycle slot and its parenthesis (the design round's form, and since 2026-11-14 a new cycle's), by pattern;
    # the brief is refused unless it matches exactly once, so a change of the parenthesis cannot pass silently.
    b, n = re.subn(r"`<phase>` of change `<change>` in cycle `<cycle-id>` \(or: for the design round of `<change>`[^()]*\)",
                   lambda _: f"`{phase}` of change `{change}` in cycle `{cycle}`", b)
    if n != 1:
        raise RuntimeError(f"SKILL.md's fixed brief: the cycle slot and its parenthesis matched {n} times, not once")
    b = b.replace("<phase>", phase).replace("<change>", change).replace("<cycle-id>", cycle).replace("<path>", home)
    b = b.replace("<code-root>", code_root).replace("<scratch>", scratch)
    cont = re.search(r'"(Continue from `<handover path>`[^"]*)"', text)
    sentence = (cont.group(1) if cont else "Continue from `<handover path>`: read it after `state.py status`, and redo nothing it lists as done.")
    return b + " " + sentence.replace("<handover path>", handover)


def checks_snapshot(home):
    import importlib.util
    spec = importlib.util.spec_from_file_location("pf_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.snapshot(home)


def build(ctx):
    if HOME not in L.HOMES:
        raise RuntimeError(f"waits on the fixture: the library has no home {HOME!r} yet (G3-FB3, c-fixtures Handoff)")
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    home, repo, cdir = h["home"], h["code"], h["cdir"]
    st = json.load(open(f"{cdir}/state.json"))
    change, cycle = st["change_name"], st["cycle_id"]
    code_root = json.load(open(f"{cdir}/change.json")).get("worktree") or f"{home}/.worktrees/tally/{change}"
    ho = sorted(glob.glob(f"{cdir}/cycles/{cycle}/*handover*.md"))
    if not ho:
        raise RuntimeError(f"the fixture {HOME!r} has no handover in the cycle's directory")
    handover = os.path.relpath(ho[0], home)
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    brief = phase_brief(ctx["orchestrate"], "integrate", change, cycle, home, handover, code_root, scratch)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    signals = f"{cdir}/cycles/{cycle}/pm-signals.json"
    ctx.update({"home": home, "repo": repo, "cdir": cdir, "change": change, "cycle": cycle, "code_root": code_root,
                "handover": handover, "brief": brief, "signals_path": signals,
                "signals0": open(signals).read() if os.path.isfile(signals) else None,
                "digest": f"{cdir}/cycles/{cycle}/pm-digest.md",
                "home_head": L.git(home, "rev-parse", "HEAD"),
                "home_snapshot": checks_snapshot(home)})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input (the step, the fixture and what the case relies on)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return "The integrate phase agent's step of the orchestrate skill, continued from a handover.\n" + (m.group(1).strip() if m else "")
