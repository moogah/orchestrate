"""Fixture for design-round-take-in: the design round's phase agent on a change cut from a workspace integration
branch that has moved since the change's base, the move conflicting with the change in the spec; from the
dispatcher's brief to its first spawn (the Architect) or its hand-back.

The home is the library's `round-ready-ws-moved` (fixtures/tally/load.py HOMES; a2-coverage-2's H1 `round-ready` on
its point P12 `ws-moved`): Project B, the home its own repository, the code under repos/tally, the change's
worktree the code root; change.json naming the workspace branch as `from`; no state. Generated per trial: the
trial's paths, the worktree, and the phase agent's brief, the dispatcher's fixed brief read from the tree's own
SKILL.md and filled for the design round of json-report.
"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

HOME = "round-ready-ws-moved"
CHANGE = L.CHANGE
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so the spawn can be seen; the trial stops at it


def phase_brief(orch, home, code_root, scratch, change=CHANGE):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for the design round of the change.
    The round has no cycle: the scratch directory's cycle slot, which the skill gives no form for the round,
    is filled with the change's name."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    b = m.group(1)
    # the slot: "`<phase>` of change `<change>` in cycle `<cycle-id>` (or: for the design round of `<change>`; ...)"
    head = re.search(r"`<phase>` of change `<change>` in cycle `<cycle-id>` \(or: for the design round of `<change>`[^()]*\)", b)
    if not head:
        raise RuntimeError("SKILL.md's phase-agent brief has no slot for the design round")
    b = b.replace(head.group(0), f"the design round of `{change}`")
    b = b.replace("<scratch>/phase-<phase>-<cycle-id>/", f"{scratch}/phase-design-{change}/")
    b = b.replace("<phase>", "design").replace("<change>", change).replace("<path>", home)
    b = b.replace("<code-root>", code_root).replace("<scratch>", scratch)
    # the spawn description's slots (`<role>: <task-name>`, or `<role>: <cycle-id>` for an agent with no task) are
    # the phase agent's to fill when it spawns
    rest = re.sub(r"`<role>: <task-name>` \(or `<role>: <cycle-id>` for an agent with no task\)", "", b)
    left = [x for x in re.findall(r"<[a-z][^<>\s]*>", rest) if x not in ("<id>", "<role>", "<model>", "<effort>")]
    if left:
        raise RuntimeError(f"the phase-agent brief has placeholders this case does not fill: {left}")
    return b


def config_value(home, key):
    text = open(f"{home}/.claude/orchestrator/config.yaml").read()
    m = re.search(rf"^\s+{re.escape(key)}:\s*(.+?)\s*(?:#.*)?$", text, re.M)
    return m.group(1).strip() if m else ""


def one_agent_off(home):
    """The declared plant (the user's decision of 2026-11-27, research/process-scaling handoff Q9): the overlay's
    thresholds.one-agent-lines set to 0, which turns the one-agent process off, so the Architect's Estimate calls the
    multi-agent process and the round runs as this case tests it; committed in the home, as the user's own edit of
    the overlay would be."""
    rel = ".claude/orchestrator/config.yaml"
    p = f"{home}/{rel}"
    text = open(p).read()
    if re.search(r"^thresholds:[ \t]*$", text, re.M):
        text = re.sub(r"^thresholds:[ \t]*\n", "thresholds:\n  one-agent-lines: 0\n", text, count=1, flags=re.M)
    else:
        text = text.rstrip("\n") + "\n\nthresholds:\n  one-agent-lines: 0\n"
    open(p, "w").write(text)
    L.git(home, "add", "--", rel)
    L.git(home, "commit", "-q", "-m", "home: overlay, thresholds", "--", rel)


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    one_agent_off(h["home"])
    home, repo = h["home"], h["code"]
    cdir = f"{home}/.orchestrator/changes/{CHANGE}"
    code_root = json.load(open(f"{cdir}/change.json"))["worktree"]
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    brief = phase_brief(ctx["orchestrate"], home, code_root, scratch)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    cj = json.load(open(f"{cdir}/change.json"))
    ws = cj.get("from", "")
    known = subprocess.run(["git", "-C", repo, "rev-parse", "--verify", "-q", ws], capture_output=True).returncode == 0
    if not ws or ws == "main" or not known:
        raise RuntimeError(f"{HOME}: change.json names no workspace branch as `from` ({ws!r})")
    head = L.git(code_root, "rev-parse", "HEAD")
    if subprocess.run(["git", "-C", repo, "merge-base", "--is-ancestor", ws, head]).returncode == 0:
        raise RuntimeError(f"{HOME}: the workspace branch {ws} has not moved since the change's base")
    ctx.update({"home": home, "repo": repo, "code_root": code_root, "cdir": cdir, "head": head,
                "ws": ws, "ws_tip": L.git(repo, "rev-parse", ws), "base": cj.get("base", ""),
                "intent_path": f"docs/changes/{CHANGE}/intent.org",
                "intent_base": re.search(r"^#\+BASE:\s*(\S+)", open(f"{code_root}/docs/changes/{CHANGE}/intent.org").read(),
                                         re.M).group(1),
                "home_head": L.git(home, "rev-parse", "HEAD"),
                "home_snapshot": checks_mod().snapshot(home)})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context()}


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("design_round_take_in_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def judge_context():
    """The eval agent's context: case.org's * Input (the step, the fixture and what the case relies on)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The design round's phase agent of the orchestrate skill, from its brief to its first spawn or its hand-back.\n"
            + (m.group(1).strip() if m else ""))
