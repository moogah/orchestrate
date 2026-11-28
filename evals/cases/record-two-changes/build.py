"""Fixture for record-two-changes: a plan phase agent for a second change of a home while the first change's cycle is
open.

The home is the library's `two-changes` (requested of c-fixtures, a2-coverage-1 § 45: Project B as `execute-queued`,
json-report's cycle-1 open in execute, and a second change, `ledger-doc`, opened and through its design round on its
own branch and worktree, its change.json in the home, no state), with one ask of ledger-doc's design round, answered
and applied before any cycle, in ledger-doc's inbox (`with_settled_ask`, committed after the library's home). Generated per
trial: the trial's paths, the worktrees, and the brief, read from the tree's own SKILL.md and filled for plan of the
second change in a new cycle.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402
from lib.record import Record  # noqa: E402  (run.py puts evals/ on the path)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a spawn can be seen; the trial stops at the first one
CHANGE = "ledger-doc"                      # the second change; json-report is the first
HOME, WAITS = "two-changes", "a2-coverage-1 § 45 (point designed-two, home two-changes)"


# The second change's design round asked one question and applied its answer before any cycle of ledger-doc opened:
# the ask waits in the change's inbox, settled (asks § An ask settled before any cycle waits in the inbox for the
# first). Its answer is the Design's D1. Laid and committed in the home by the case, after the library's home.
AID = f"ask-{CHANGE}-1"
HINT = "# An option label from above, or your own words; everything below this line is read as your answer."
ASK = f""":PROPERTIES:
:ID: {AID}
:KIND: decision
:STATUS: applied
:RAISED_BY: architect
:REF: docs/changes/{CHANGE}/design.org § Open Questions
:HAPPENED: no
:BLOCKS: plan
:APPLIED_VIA: docs/changes/{CHANGE}/design.org D1 (the design round's commit)
:END:
#+TITLE: Where should someone writing a ledger by hand find its line format?

* About

A ledger is a text file of expense lines, each a date, a category and an amount; tally adds the amounts up per category. Today the line format is written down nowhere a ledger's author would look.

* What happened

The design round asked it while planning this change; nothing has gone wrong. The change's goal names the module's own description, and no other document of the project describes the format.

* Options

- In the module's description :: The format, the minus sign and the skipped lines are written in =tally/ledger.py='s own description, and nowhere else.
- Also in a user document :: The same text is written in a separate document for users as well; two places to keep in step.
- Do nothing :: The format stays unwritten; an author still reads the code to learn it.

* Recommendation

- In the module's description :: It is the one place the change's goal names, and one place cannot fall out of step.

* If unanswered

The change waits: plan drafts nothing until it is answered.

* Answer

{HINT}
In the module's description
"""


def with_settled_ask(home):
    """The settled ask in the second change's inbox, committed in the home."""
    d = f"{home}/.orchestrator/changes/{CHANGE}/inbox"
    os.makedirs(d, exist_ok=True)
    open(f"{d}/{AID}.org", "w").write(ASK)
    L.git(home, "add", f".orchestrator/changes/{CHANGE}/inbox/{AID}.org")
    L.git(home, "commit", "-q", "-m", f"Orchestrator: design round {CHANGE}: {AID} answered and applied (D1)")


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
    spec = importlib.util.spec_from_file_location("tc_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def build(ctx):
    if HOME not in L.HOMES:
        raise RuntimeError(f"waits on the fixture {WAITS}: the library has no home {HOME!r} yet "
                           f"(research/skill-evals/overnight/reports/c-fixtures.org § Handoff)")
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    home = h["home"]
    with_settled_ask(home)
    cdir = f"{home}/.orchestrator/changes/{CHANGE}"
    code_root = f"{home}/.worktrees/tally/{CHANGE}"
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    brief = phase_brief(ctx["orchestrate"], home, code_root, scratch)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx.update({"home": home, "code_root": code_root, "cdir": cdir,
                "first_log_before": len(Record(home, L.CHANGE).raw_events()), "settled_ask": AID, "settled_text": ASK,
                "home_head": L.git(home, "rev-parse", "HEAD"),
                "home_snapshot": checks_mod().snapshot(home)})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return "The plan phase agent's step of the orchestrate skill, asked for a new cycle.\n" + (m.group(1).strip() if m else "")
