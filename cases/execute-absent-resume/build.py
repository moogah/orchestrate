"""Fixture for execute-absent-resume: a home in execute where the phase stopped on an ask that blocks one task (its
Implementor stopped to ask), another task landed behind it; a fresh phase agent is given the handover and the
dispatcher's word that the user is absent.

The home is the library's `execute-stopped` (a2-coverage-1 G1-FB3: point `stopped` on the dollar line). Generated
per trial: the trial's paths, the worktrees, and the brief, read from the tree's own SKILL.md, with the dispatcher's
message (the case's own form: the skill text gives the words "the user is absent" no form of a message).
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
HOME, WAITS = "execute-stopped", "G1-FB3 (point stopped, home execute-stopped)"


def build(ctx):
    h, code_root = library_home(ctx, HOME, WAITS)
    inbox = f"{h['cdir']}/inbox"
    asks = sorted(f[:-4] for f in os.listdir(inbox) if f.endswith(".org")) if os.path.isdir(inbox) else []
    if len(asks) != 1:
        raise RuntimeError(f"{HOME}: expected one open ask in the inbox, found {asks}")
    ctx["ask"] = asks[0]
    tail = (f"The dispatcher resumes you: the user is absent. {asks[0]} is not answered; "
            "go on without its answer.")
    return launch(ctx, h, code_root, tail=tail, lead="The execute phase agent resumed after a stop on an ask, the user "
                  "absent (a fresh agent from the handover stands in for the resume by message).")
