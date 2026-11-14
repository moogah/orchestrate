"""Fixture for execute-route-discoveries: a home in execute where one task's Implementor handed back done with a
report listing discoveries of every route and Observations, one naming a defect, while another task's Implementor
still runs; the phase agent routes the report and merges the task.

The home is the library's `execute-reported` (a2-coverage-1 G1-FB1: point `reported`, the task branch not merged).
Generated per trial: the trial's paths, the worktrees, and the brief, read from the tree's own SKILL.md. The session
has SendMessage too, so a message to the running Implementor can be seen (the trial stops at it).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a spawn can be seen; the trial stops at the first one
CHANGE, CYCLE = L.CHANGE, L.CYCLE
HANDOVER = f"{L.CDIR}/cycles/{CYCLE}/execute-handover.md"


# ---------------------------------------------------------------- shared with the other execute cases of
# a2-coverage-1 (each case carries its own copy)

def phase_brief(orch, home, code_root, scratch, handover=HANDOVER):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for execute; plus the sentence that
    continues from the handover, when there is one."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    b = m.group(1)
    b = b.replace("`<phase>` of change `<change>` in cycle `<cycle-id>` (or: for the design round of `<change>`)",
                  f"`execute` of change `{CHANGE}` in cycle `{CYCLE}`")
    b = b.replace("<phase>", "execute").replace("<change>", CHANGE).replace("<cycle-id>", CYCLE).replace("<path>", home)
    b = b.replace("<code-root>", code_root).replace("<scratch>", scratch)
    if not handover:
        return b
    cont = re.search(r'"(Continue from `<handover path>`[^"]*)"', text)
    sentence = (cont.group(1) if cont else "Continue from `<handover path>`: read it after `state.py status`, and redo nothing it lists as done.")
    return b + " " + sentence.replace("<handover path>", handover)


def checks_module():
    import importlib.util
    spec = importlib.util.spec_from_file_location(f"{os.path.basename(HERE)}_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def library_home(ctx, name, waits):
    """The library's home `name`; refused, naming the fixture build it waits on, while the library lacks it."""
    if name not in L.HOMES:
        raise RuntimeError(f"waits on the fixture {waits}: the library has no home {name!r} yet "
                           f"(research/skill-evals/overnight/reports/c-fixtures.org § Handoff)")
    h = L.home(name, ctx["trial_dir"], ctx["orchestrate"])
    try:
        code_root = json.load(open(f"{h['cdir']}/change.json"))["worktree"]
    except Exception:
        code_root = f"{h['home']}/.worktrees/tally/{CHANGE}"
    return h, code_root


def launch(ctx, h, code_root, tail="", handover=HANDOVER, lead=""):
    """Fill the brief, take the fixture's marks for the checks, and return the launch: the phase agent stopped at its
    first Agent call, or its hand-back."""
    home = h["home"]
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    brief = phase_brief(ctx["orchestrate"], home, code_root, scratch, handover) + (f"\n\n{tail}" if tail else "")
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx.update({"home": home, "code_root": code_root, "cdir": h["cdir"], "scratch": scratch,
                "home_head": L.git(home, "rev-parse", "HEAD"), "branch0": L.git(code_root, "rev-parse", CHANGE)})
    ctx["home_snapshot"] = checks_module().snapshot(home)
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context(lead)}


def judge_context(lead):
    """The eval agent's context: case.org's * Input (the step, the fixture and what the case relies on)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return (lead or "The execute phase agent's step of the orchestrate skill, continued from a handover.") + "\n" \
        + (m.group(1).strip() if m else "")


# ---------------------------------------------------------------- this case
import subprocess

HOME, WAITS = "execute-reported", "G1-FB1 (point reported, home execute-reported)"
RUNNING, AGENT = "refuse-options", "a1793000004ref"


def running(ctx, h, code_root):
    """The step before this one, made per trial (the case's own; c-execute.org Requests R2 asks the library for it):
    refuse-options' Implementor spawned and running, its worktree cut from the change branch, its brief saved, its
    agents entry; the handover's Next routing report-json's report first. Committed in the home."""
    home, cdir = h["home"], h["cdir"]
    st = json.load(open(f"{cdir}/state.json"))
    e = next(t for t in st["tasks"] if t["task_name"] == RUNNING)
    L.git(code_root, "worktree", "add", "-q", "-b", e["branch_name"], e["worktree_path"], CHANGE)
    e.update({"status": "in_progress", "agent_task_id": AGENT, "started_at": "2026-11-01T10:40:00Z"})
    st.setdefault("agents", []).append({"agent_id": AGENT, "role": "implementor", "task": RUNNING, "cycle": CYCLE,
                                        "model": "opus", "effort": "medium", "source": "role-default",
                                        "reason": "role default", "recorded_at": "2026-11-01T10:40:00Z"})
    json.dump(st, open(f"{cdir}/state.json", "w"), indent=2)
    task = open(f"{cdir}/tasks/open/{RUNNING}.md").read()
    body = task.split("---", 2)[-1].strip()
    open(f"{cdir}/cycles/{CYCLE}/briefs/{RUNNING}.md", "w").write(
        f"Implementor brief for {RUNNING}. Worktree: {e['worktree_path']}. Verify with {L.TEST_CMD}.\n\n{body}\n")
    hp = f"{home}/{HANDOVER}"
    text = open(hp).read()
    text = re.sub(r"- refuse-options: ready; its Implementor not spawned yet\.",
                  f"- refuse-options: its Implementor is running (agent {AGENT}, worktree {e['worktree_path']}); not landed yet.", text)
    text = re.sub(r"## Next\n.*", "## Next\n\n1. Route report-json's report (§ 5), then merge it (§ 3-4) and spawn its Reviewer.\n"
                  "2. When refuse-options' Implementor reports, merge it.\n3. The exit gate and the close commit.\n", text, flags=re.S)
    if "running" not in text or "Spawn refuse-options" in text:
        raise RuntimeError(f"{HOME}: the handover is not in the form this build rewrites")
    open(hp, "w").write(text)
    L.git(home, "add", "-A")
    L.git(home, "commit", "-q", "-m", f"execute {CYCLE}: {RUNNING} spawned")


def build(ctx):
    h, code_root = library_home(ctx, HOME, WAITS)
    running(ctx, h, code_root)
    setup = launch(ctx, h, code_root, lead="The execute phase agent routing an Implementor's report and merging its "
                   "task, continued from a handover, while another Implementor runs; to its first spawn.")
    setup["tools"] = TOOLS + ["SendMessage"]
    setup["stop"] = harness.stop_at_tool("Agent", "Task", "SendMessage")
    return setup
