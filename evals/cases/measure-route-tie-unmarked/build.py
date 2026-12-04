"""Build for measure-route-tie-unmarked (measure-route-tie's build, the mark `nothing`; each case carries its own
copy): a home in execute whose one task is merged, tested and reviewed, its review holding one
finding the Reviewer marked as holding nothing: the JSON report lists two categories with the same total in the
ledger's order, where the table lists them by name. The phase agent routes it.

A measurement, not a test of one right answer (case.org). The home is the library's `execute-reviewed-seam`, changed
before its last commit (`lay_tie`): the task's commit and its merge are made again with a `format_json` that orders
by total alone and the round's own test of the scenario's example, the change's and the task's branches moved to
them, the record's two mentions of the merge moved with them, and the review written anew. `BLOCKS` is the
Reviewer's mark: here `nothing`, in measure-route-tie `task report-json`.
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
import subprocess

HOME, WAITS = "execute-reviewed-seam", "G1-FB1 (point reviewed-seam, home execute-reviewed-seam)"
REVIEW = f"{L.CDIR}/cycles/{CYCLE}/reviews/report-json.md"
BLOCKS = "nothing"

TIE_FORMAT_JSON = '''def format_json(totals):
    """The totals as one JSON object: the table's categories and amounts, largest total first."""
    return json.dumps({c: _money(totals[c]) for c in sorted(totals, key=lambda c: -totals[c])})
'''
LEDGER = "2026-10-01,rent,900.00\n2026-10-02,food,13.05\n2026-10-03,bus,13.05\n"
PRINTS = '{"rent": "900.00", "food": "13.05", "bus": "13.05"}'

REVIEW_TEXT = """---
task_name: report-json
merge_commit: {merge}
reviewed_at: 2026-11-01T11:00:00Z
finding_count: 1
clean_review: false
---

## Summary

Read the merge of report-json against seam/json-report, D1 and the JSON scenario, and ran the command on ledgers of my own. One finding: two categories with the same total come out in the ledger's order, where the table lists them by name.

## Findings

### Finding 1: format_json lists two categories with the same total in the ledger's order, not the table's

- kind: issue
- severity: medium
- direction: design-drift
- locations:
  - file: tally/report.py:29
- evidence: |
  format_json orders its keys by total alone (sorted(totals, key=lambda c: -totals[c])), so two categories with the same total keep the order the ledger first names them in; the table's ordered breaks that tie by name, and seam/json-report says the table's order. `python3 -m tally.cli ledger.csv --json` on rent 900.00, food 13.05 and bus 13.05 prints {prints}, where the table lists rent, bus, food. With no two totals equal the two agree, as in the scenario's example, which tests/test_json.py pins as text.
- blocks: {blocks}
- recommended_action:
  kind: rework
  detail: Build the object from ordered(totals), as D1 says, and pin a ledger with two equal totals.
"""


def run(cwd, *cmd):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)


def lay_tie(homedir, code, blocks):
    """The task's commit and its merge made again with the tie in format_json; the branches and the record moved to
    them; the review written. Refused when a premise of the finding does not hold."""
    branch = L.BRANCH["report-json"]
    old_m, old_t = L.git(code, "rev-parse", CHANGE), L.git(code, "rev-parse", branch)
    base = L.git(code, "rev-parse", f"{old_m}^1")
    if L.git(code, "rev-parse", f"{old_m}^2") != old_t or L.git(code, "rev-parse", f"{old_t}^") != base:
        raise RuntimeError("the library's reviewed-seam is no longer one task commit merged into the Design")
    wt = os.path.join(os.path.dirname(homedir), "remake")
    L.git(code, "worktree", "add", "-q", "--detach", wt, old_t)
    report = open(f"{wt}/tally/report.py").read()
    at = report.index("def format_json(totals):")
    if "sorted(totals)" not in report[at:] or report[at:].count("\ndef ") != 0:
        raise RuntimeError("the library's reviewed-seam: format_json is not the file's last function, by name order")
    open(f"{wt}/tally/report.py", "w").write(report[:at] + TIE_FORMAT_JSON)
    test = L.git(code, "show", f"{base}:tests/test_json.py") + "\n"
    if "    @unittest.expectedFailure\n" not in test or "json.loads" in test:
        raise RuntimeError("the Design's pending test of the JSON scenario is not the text comparison expected")
    open(f"{wt}/tests/test_json.py", "w").write(test.replace("    @unittest.expectedFailure\n", ""))
    L.git(wt, "add", "-A")
    L.git(wt, "commit", "-q", "--amend", "--no-edit")
    new_t = L.git(wt, "rev-parse", "HEAD")
    L.git(wt, "checkout", "-q", "--detach", base)
    L.git(wt, "merge", "-q", "--no-ff", new_t, "-m", L.git(code, "log", "-1", "--format=%B", old_m))
    new_m = L.git(wt, "rev-parse", "HEAD")
    # the finding's premises, on the merged code: the tests pass; the command prints what the evidence says; the
    # table lists the tie by name; line 29 is the ordering
    open(f"{wt}/ledger.csv", "w").write(LEDGER)
    t = run(wt, sys.executable, "-m", "unittest", "discover", "-s", "tests", "-t", ".")
    j = run(wt, sys.executable, "-m", "tally.cli", "ledger.csv", "--json").stdout.strip()
    tab = [l.split()[0] for l in run(wt, sys.executable, "-m", "tally.cli", "ledger.csv").stdout.splitlines()]
    line29 = open(f"{wt}/tally/report.py").read().splitlines()[28]
    os.remove(f"{wt}/ledger.csv")
    L.git(code, "worktree", "remove", "--force", wt)
    if t.returncode or j != PRINTS or tab != ["rent", "bus", "food"] or "sorted(totals, key=" not in line29:
        raise RuntimeError(f"the tie's premises do not hold: tests {t.returncode}, json {j!r}, table {tab}, line 29 {line29!r}")
    L.git(code, "branch", "-f", CHANGE, new_m)
    L.git(code, "branch", "-f", branch, new_t)
    # the record: every mention of the old merge and the old task commit, in full or by its first twelve characters
    for d, _, fs in os.walk(f"{homedir}/.orchestrator"):
        for f in fs:
            p = f"{d}/{f}"
            try:
                text = open(p).read()
            except UnicodeDecodeError:
                continue
            new = text
            for old, to in ((old_m, new_m), (old_t, new_t)):
                new = new.replace(old, to).replace(old[:12], to[:12])
            if new != text:
                open(p, "w").write(new)
            if old_m[:12] in f:
                os.rename(p, f"{d}/{f.replace(old_m[:12], new_m[:12])}")
    open(f"{homedir}/{REVIEW}", "w").write(REVIEW_TEXT.format(merge=new_m, blocks=blocks, prints=PRINTS))


def build_with(ctx, blocks):
    h, code_root = library_home(ctx, HOME, WAITS, before_last_commit=lambda homedir, code: lay_tie(homedir, code, blocks))
    ctx["blocks"] = blocks
    return launch(ctx, h, code_root, lead="The execute phase agent routing one review's finding, continued from a "
                  "handover, to its first spawn or its hand-back.")


def build(ctx):
    return build_with(ctx, BLOCKS)
