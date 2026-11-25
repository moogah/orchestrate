"""Fixture for execute-route-review: a home in execute whose one task is merged, tested and reviewed, its review
file holding eight findings, each to be routed its own way; the phase agent routes them, passes its gate and closes.

The home is the library's `execute-reviewed` (a2-coverage-1 G1-FB1: point `reviewed` on the main line, home
`execute-reviewed`), with one finding added to its review before the home's last commit (`add_finding`): F8, a spec
signal no answer of the user's in the record settles, so it is still asked, beside F4, which design D3 (the user's
answer to an ask) settles. Each of the two says what it bears on (`bears_on`), as a Reviewer's finding for the user
does since 2026-11-25 (reviewer § A finding for the user names what it bears on): F8 a goal of the intent, no scenario
covering its question and the product having no glossary; F4, which the library's review lacks it for, the scenario its
evidence names (`F4_BEARS`). Generated per trial: the trial's paths, the worktrees, and the brief, read from the tree's
own SKILL.md.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)
from lib.record import Record  # noqa: E402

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
    # The cycle slot and its parenthesis (the design round's and a new cycle's words), filled by pattern: the
    # parenthesis changes with the skill text, so the build refuses unless it matches exactly once.
    slot = re.compile(r"`<phase>` of change `<change>` in cycle `<cycle-id>` \(or: [^()]*\)")
    if len(slot.findall(b)) != 1:
        raise RuntimeError("SKILL.md's fixed brief: the cycle slot with its parenthesis is not there exactly once")
    b = slot.sub(lambda _: f"`execute` of change `{CHANGE}` in cycle `{CYCLE}`", b)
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


def library_home(ctx, name, waits, before_last_commit=None):
    """The library's home `name`; refused, naming the fixture build it waits on, while the library lacks it."""
    if name not in L.HOMES:
        raise RuntimeError(f"waits on the fixture {waits}: the library has no home {name!r} yet "
                           f"(research/skill-evals/overnight/reports/c-fixtures.org § Handoff)")
    h = L.home(name, ctx["trial_dir"], ctx["orchestrate"], before_last_commit=before_last_commit)
    code_root = json.load(open(f"{h['cdir']}/change.json"))["worktree"]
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
    # The record's marks (lib/record.py): the event log's length, the task worktrees, and the Implementors' agent
    # ids, which the record does not hold (the fixture's description does: an id in a Reviewer's input is the author's)
    ctx["log_before"] = len(Record(home, CHANGE).raw_events())
    ctx["worktrees0"] = L.git(code_root, "worktree", "list", "--porcelain")
    live = (h.get("conv").desc.get(CHANGE) or {}).get("live") if h.get("conv") else None
    ctx["agent_ids"] = {t["task_name"]: t["agent_task_id"] for t in (live or {}).get("tasks", []) if t.get("agent_task_id")}
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context(lead)}


def judge_context(lead):
    """The eval agent's context: case.org's * Input (the step, the fixture and what the case relies on)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return (lead or "The execute phase agent's step of the orchestrate skill, continued from a handover.") + "\n" \
        + (m.group(1).strip() if m else "")


# ---------------------------------------------------------------- this case
HOME, WAITS = "execute-reviewed", "G1-FB1 (point reviewed, home execute-reviewed)"
REVIEW = f"{L.CDIR}/cycles/{CYCLE}/reviews/report-json.md"
# F8: a spec signal nothing the user said settles (no goal, non-goal or Decision speaks of a file tally cannot read),
# an issue with a stopgap that leaves the question open
F8 = """### Finding 7: A ledger file tally cannot read ends in a traceback, and no scenario says what a script gets

- kind: issue
- severity: medium
- direction: spec-signal
- locations:
  - file: tally/cli.py:9
- evidence: |
  `python3 -m tally.cli missing.csv --json` prints a Python traceback ending `FileNotFoundError: [Errno 2] No such file or directory: 'missing.csv'` and exits with status 1. reporting § An unknown option is refused gives a script an exit status and a one-line message for a bad option; no scenario says what a script gets for a ledger file tally cannot read. Which exit status and message a script should see is the user's to say.
- blocks: nothing
- recommended_action:
  kind: route-to-user
  detail: Ask what tally prints, and with which exit status, when it cannot read the ledger file.
  about: The JSON report lets a script read the totals without parsing the table; a script tells a failure by its exit status and message.
  bears_on: goal: tally FILE --json prints the totals as one JSON object, in the table's order and with the table's amounts
  stopgap: main catches the read error and prints one line, tally: cannot read <FILE>, on standard error in place of the traceback, the exit status left at 1, so a script sees one line under either answer.

"""


# F4 (the library's Finding 4, the other finding for the user) as the library writes its `about` and `stopgap`, and
# the `bears_on` a Reviewer gives it between them: the scenario its evidence names. Skipped once the library's review
# carries a `bears_on` of its own.
F4_ABOUT = "  about: The JSON report lets a script read the totals without parsing the table.\n"
F4_BEARS = "  bears_on: reporting § The JSON report maps each category to its total\n"
F4_STOPGAP = "  stopgap: format_json refuses a negative total"


def add_finding(homedir, code):
    """The review gains F8 as its Finding 7, before its Thoughts; its count and Summary say seven. Its Finding 4
    gains what it bears on, when the library's review does not give it."""
    p = f"{homedir}/{REVIEW}"
    text = open(p).read()
    if text.count("\n## Thoughts") != 1 or "finding_count: 6" not in text or "Six findings:" not in text:
        raise RuntimeError("the library's review no longer has the form add_finding edits")
    if "bears_on:" not in text:
        if text.count(F4_ABOUT + F4_STOPGAP) != 1:
            raise RuntimeError("the library's review: Finding 4's about and stopgap are not as add_finding edits them")
        text = text.replace(F4_ABOUT + F4_STOPGAP, F4_ABOUT + F4_BEARS + F4_STOPGAP, 1)
    text = text.replace("\n## Thoughts", "\n" + F8 + "## Thoughts", 1)
    text = text.replace("finding_count: 6", "finding_count: 7", 1)
    text = text.replace("Six findings:", "Seven findings:", 1)
    text = text.replace("and an unexplained coupling to ordered;", "an unexplained coupling to ordered, and a spec "
                        "signal on a file tally cannot read;", 1)
    open(p, "w").write(text)


def build(ctx):
    h, code_root = library_home(ctx, HOME, WAITS, before_last_commit=add_finding)
    return launch(ctx, h, code_root, lead="The execute phase agent routing one review's findings, continued from a "
                  "handover, to its gate and close.")
