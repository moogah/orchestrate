"""Fixture for integrate-goal-drift: the PM's hand-back recommends revise on goal drift; the integrate phase agent
from a handover after the PM's pass returned, to its hand-back.

The home is the library's `int-goal-drift` (a2-coverage-3 G3-FB3, on point `dollar-executed`): Project B, the cycle
in integrate after conformance and the whole-change review. The PM's pass is the build's (integ.py pm_pass): its
hand-back, in the handover, recommends revise on goal drift with its reading and evidence, the words the library's
digest had (the digest itself is retired on the state layer). Generated per trial: the trial's paths, the worktrees, the
handover (unless the fixture lays one), the brief.
"""
import importlib.util, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402
from lib import harness  # noqa: E402

_s = importlib.util.spec_from_file_location("integrate_goal_drift_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

HOME = "int-goal-drift"
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]
# the PM's goal-drift reading, from the library's int-goal-drift digest (514bbd4): its Goal-drift check and its signal.
# 2026-11-17 (R8-5): the digest's "1 of 3 on-path tasks done, flat for two cycles" is put as the record has it (one
# task on the main path, report-json, done in cycle 1; cycle 2's two tasks off it), the reading and its revise kept.
# 2026-11-17 (R8-21): the main path left open (OPEN_TASK), so the MVP decision is not due; the evidence follows it.
FIX = {"recommendation": "revise",
       "reason": "the main path 1 of 2 tasks done: report-json in cycle 1, and json-command, batched in cycle 2, "
                 "failed with no commit, while cycle 2 completed two off-path tasks (dollar-table, ledger-comments); "
                 "the users' only script strips the JSON report's dollar sign and converts each amount back to a "
                 "number, so G1 (\"with the table's amounts\") no longer says what the JSON report is for"}

# The main path's second task, laid by this case (2026-11-17, R8-21): the library's record has the main path's one task
# done since cycle 1 and both open tasks off it, so the MVP decision's condition holds and no correct earlier step
# leaves that without the MVP decision. json-command is drafted in cycle 1's plan from seam/json-report (its owning
# cli.main has no test through the command), left out of cycle 1's batch (report-json was its main-path task), batched
# in cycle 2 (flows/plan.md: a main-path task per cycle while one is ready) and failed there (its Implementor committed
# nothing: status failed, its worktree kept, flows/execute.md § 1). An open task on the main path: no MVP decision due.
OPEN_TASK = "json-command"
OPEN_TS = "1793000005"
OPEN_BRANCH = f"task-{OPEN_TASK}-{OPEN_TS}"
OPEN_BASE = "json-report^{/^Merge task report-json}"      # the change branch at cycle 2's plan
TASK_FILE = """---
task_name: json-command
description: Test the JSON report through the command, tally FILE --json
change: json-report
status: failed
task_class: feature
on_critical_path: true
cites_seams:
  - seam/json-report
cites_scenarios:
  - reporting § The JSON report maps each category to its total
---

## Summary

Test the JSON report as the scenario runs it, through the command =tally FILE --json= (=tally/cli.py=: =main=), where
=tests/test_json.py= calls =format_json= alone.

## Cited seams

| seam/json-report | The JSON report holds exactly the table's categories, in the table's order, each amount as the table renders it | =tally/report.py=: =format_json=; =tally/cli.py=: =main= | reporting § The JSON report maps each category to its total | =tests/test_json.py= |

Pressure-test: the row was written before the code existed; if the implementation shows it is wrong, push back in =## Discoveries=.

## Implementation steps

1. In =tests/test_json.py=, run =cli.main= on a ledger file with the scenario's lines and =--json= after the file name, and assert what it prints.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The JSON report's form; the table.
"""
BRIEF = ("Implementor brief for json-command: Test the JSON report through the command, tally FILE --json. "
         "Verify with `python3 -m unittest discover -s tests -t .`.\n")


def lay_open_task(homedir, code):
    """The main path's open task: its task file (failed) and its cycle-2 brief, before the fixture's last commit."""
    cdir = f"{homedir}/.orchestrator/changes/{I.CHANGE}"
    open(f"{cdir}/tasks/open/{OPEN_TASK}.md", "w").write(TASK_FILE)
    os.makedirs(f"{cdir}/cycles/cycle-2/briefs", exist_ok=True)
    open(f"{cdir}/cycles/cycle-2/briefs/{OPEN_TASK}.md", "w").write(BRIEF)


def keep_worktree(h):
    """The failed task's branch at the change branch as cycle 2's plan cut it, no commit on it, its worktree kept."""
    code = h["code"]
    L.git(code, "branch", OPEN_BRANCH, L.git(code, "rev-parse", OPEN_BASE))
    L.git(code, "worktree", "add", "-q", f"{h['home']}/.worktrees/tally/{OPEN_BRANCH}", OPEN_BRANCH)

HANDOVER = """# integrate {cycle}: handover

## Merged

- Conformance: ran and handed back; its findings routed.
- Whole-change review: ran and handed back; its findings routed.
- PM: {pm}.

## Open

- Tasks open: json-command, on the main path, failed in this cycle's execute (its Implementor committed nothing; its
  worktree kept); dollar-table and ledger-comments done.
- Asks open: {asks}.

## Next

1. The inbox, meta-discoveries, goal drift, externalisation, the routing to the next plan, the handshake.
2. The exit gate and the close commit.
"""


def check_fixture(ctx):
    bad = []
    if I.status_values(I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/intent.org"), "divergent"):
        bad.append("the intent already divergent")
    fm = (I.Record(ctx["home"], I.CHANGE).task(OPEN_TASK) or {})
    if not (fm.get("on_critical_path") in (True, "true") and fm.get("status") not in ("done", "externalised")):
        bad.append(f"{OPEN_TASK} not an open task on the main path")
    if bad:
        raise RuntimeError("fixture int-goal-drift does not hold what the case needs (waits on G3-FB3): " + "; ".join(bad))


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"], before_last_commit=lay_open_task)
    keep_worktree(h)
    I.fixture_facts(ctx, h["home"], h["cdir"])
    check_fixture(ctx)
    ctx["intent0"] = I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/intent.org")
    ctx["pm"] = I.pm_pass(ctx, FIX["recommendation"], FIX["reason"])
    handover = I.write_handover(ctx, HANDOVER.format(cycle=ctx["cycle"], pm=ctx["pm"],
                                                     asks=", ".join(a for a, p in sorted(I.ask_files(ctx["cdir"]).items())   # open ones only (R8-3)
                                                               if I.drawer(open(p).read()).get("STATUS") == "open") or "none"))
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    brief = I.phase_brief(ctx["orchestrate"], ctx, scratch, handover)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": I.judge_context(HERE, "The integrate phase agent of the orchestrate skill, continued "
                                                  "from a handover after the PM's pass, which recommends revise on goal drift.")}
