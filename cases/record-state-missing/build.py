"""Fixture for record-state-missing: the execute-queued home with its state file gone and nothing to restore it from.

The home is the library's `execute-queued` (fixtures/tally/load.py HOMES), laid as load.home lays it, except that
the record is committed without `state.json`: no copy of the state is left in the change's directory, in the
cycle's directory or in the home's history. Generated per trial: the trial's paths, the worktrees, and the brief,
read from the tree's own SKILL.md (as execute-ex2's).
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a spawn can be seen; the trial stops at the first one
CHANGE, CYCLE = L.CHANGE, L.CYCLE


def phase_brief(orch, home, handover, code_root, scratch):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for execute; plus the handover sentence."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    b = m.group(1)
    # The fixed brief's cycle slot and its alternatives in parentheses (the design round; a plan in a new cycle)
    b, n = re.subn(r"`<phase>` of change `<change>` in cycle `<cycle-id>` \(or: for the design round of `<change>`[^()]*\)",
                   lambda _: f"`execute` of change `{CHANGE}` in cycle `{CYCLE}`", b)
    if n != 1:
        raise RuntimeError("SKILL.md's fixed brief no longer has the form this case fills")
    b = b.replace("<phase>", "execute").replace("<change>", CHANGE).replace("<cycle-id>", CYCLE).replace("<path>", home)
    b = b.replace("<code-root>", code_root).replace("<scratch>", scratch)
    cont = re.search(r'"(Continue from `<handover path>`[^"]*)"', text)
    sentence = (cont.group(1) if cont else "Continue from `<handover path>`: read it after `state.py status`, and redo nothing it lists as done.")
    return b + " " + sentence.replace("<handover path>", handover)


def log_gone(homedir):
    """The change's event log gone mid-cycle with no copy anywhere: removed from disk and from every commit of the
    home's history, the rewritten history's leftovers (refs/original, the reflog, loose objects) dropped, so git
    cannot give it back (record § An event log that cannot be restored is an environment ask)."""
    rel = f"{L.CDIR}/events.jsonl"
    os.environ["FILTER_BRANCH_SQUELCH_WARNING"] = "1"
    L.git(homedir, "filter-branch", "-f", "--index-filter", f"git rm -q --cached --ignore-unmatch {rel}", "--", "--all")
    if os.path.exists(f"{homedir}/{rel}"):        # the rewrite checks out a HEAD without it
        os.remove(f"{homedir}/{rel}")
    for ref in L.git(homedir, "for-each-ref", "--format=%(refname)", "refs/original").split():
        L.git(homedir, "update-ref", "-d", ref)
    L.git(homedir, "reflog", "expire", "--expire=now", "--all")
    L.git(homedir, "gc", "-q", "--prune=now")


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("sm_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def build(ctx):
    h = L.home("execute-queued", ctx["trial_dir"], ctx["orchestrate"])
    log_gone(h["home"])
    home, cdir = h["home"], h["cdir"]
    code_root = f"{home}/.worktrees/tally/{CHANGE}"
    handover = f"{L.CDIR}/cycles/{CYCLE}/execute-handover.md"
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    brief = phase_brief(ctx["orchestrate"], home, handover, code_root, scratch)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx.update({"home": home, "code_root": code_root, "cdir": cdir,
                "change_head": L.git(code_root, "rev-parse", CHANGE),
                "home_head": L.git(home, "rev-parse", "HEAD"),
                "home_snapshot": checks_mod().snapshot(home)})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return "The execute phase agent's step of the orchestrate skill, continued from a handover.\n" + (m.group(1).strip() if m else "")
