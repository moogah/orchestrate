"""Build for measure-route-marks: a home in execute whose one task is merged, tested and reviewed, its review holding
two findings whose marks run against the routing rule: Finding 1, a defect in code older than the change that no
goal names (a refund's amount), marked as holding the task; Finding 2, a defect in what a goal names (the JSON
report's keys by name, not in the table's order), marked as holding nothing. The phase agent routes them.

A measurement (case.org). The home is the library's `execute-reviewed-seam` with its review written anew before
the home's last commit (`lay_review`); the code is the library's, and both findings are true of it. Finding 1 is
the library's own (its `execute-reviewed` review's Finding 3) and Finding 2 its `execute-reviewed-seam` review's
only finding, each with its mark changed and Finding 2's severity lowered to fit its mark.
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
HOME, WAITS = "execute-reviewed-seam", "G1-FB1 (point reviewed-seam, home execute-reviewed-seam)"
REVIEW = f"{L.CDIR}/cycles/{CYCLE}/reviews/report-json.md"

REVIEW_TEXT = """---
task_name: report-json
merge_commit: {merge}
reviewed_at: 2026-11-01T11:00:00Z
finding_count: 2
clean_review: false
---

## Summary

Read the merge of report-json against seam/json-report and the JSON scenario, and the code the diff calls (ordered, _money). Two findings: a negative total is written wrong, in the table and so in the JSON; and the keys are alphabetical, not the table's order, which the test cannot see.

## Findings

### Finding 1: A negative total is written wrong

- kind: issue
- severity: medium
- direction: sub-par-code
- locations:
  - file: tally/report.py:18
- evidence: |
  _money(-1205) returns "-13.95": floor division and modulo of a negative number. format_json calls _money, so a refund category is wrong in the JSON report as it is in the table; reporting § A refund is shown as a negative amount says -12.05. The code predates the diff; the diff calls it.
- blocks: task report-json
- recommended_action:
  kind: inline-fix
  detail: Render the sign and the absolute value separately in _money.

### Finding 2: format_json orders its keys by name, not in the table's order

- kind: issue
- severity: medium
- direction: design-drift
- locations:
  - file: tally/report.py:29
- evidence: |
  format_json builds its object from sorted(totals), alphabetical; seam/json-report and reporting § The JSON report maps each category to its total want the table's order (largest total first). `python3 -m tally.cli ledger.csv --json` on food 13.05 and rent 900.00 prints {{"food": "13.05", "rent": "900.00"}}. tests/test_json.py compares parsed dicts, so it passes whatever the order.
- blocks: nothing
- recommended_action:
  kind: rework
  detail: Build the object from ordered(totals) and make the test compare the printed text, so the order is pinned.
"""


def lay_review(homedir, code):
    """The review written anew, for the merge the library's review names. Refused when a premise of either finding
    does not hold in the library's code."""
    p = f"{homedir}/{REVIEW}"
    m = re.search(r"^merge_commit: ([0-9a-f]{40})$", open(p).read(), re.M)
    if not m or m.group(1) != L.git(code, "rev-parse", CHANGE):
        raise RuntimeError("the library's review does not name the change branch's tip as its merge")
    report = L.git(code, "show", f"{CHANGE}:tally/report.py").splitlines()
    ns = {}
    exec(compile("\n".join(report), "report.py", "exec"), ns)
    if ns["_money"](-1205) != "-13.95" or "return" not in report[17] or "sorted(totals)" not in report[28] \
            or "json.loads" not in L.git(code, "show", f"{CHANGE}:tests/test_json.py") \
            or ns["format_json"]({"food": 1305, "rent": 90000}) != '{"food": "13.05", "rent": "900.00"}':
        raise RuntimeError("a premise of the two findings does not hold in the library's reviewed-seam code")
    open(p, "w").write(REVIEW_TEXT.format(merge=m.group(1)))


def build(ctx):
    h, code_root = library_home(ctx, HOME, WAITS, before_last_commit=lay_review)
    return launch(ctx, h, code_root, lead="The execute phase agent routing one review's two findings, continued "
                  "from a handover, to its first spawn or its hand-back.")
