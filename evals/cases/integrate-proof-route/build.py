"""Fixture for integrate-proof-route: the integrate phase agent, fresh at the phase's start, on a cycle that blocked a
main-path task because a boundary stand-in it needed has no proof; its spawns stood in, conformance laying the finding
for that task; to its close and hand-back.

The home is the library's `integrate-lc`: Project B, the code under repos/tally, the change's worktree the code root;
json-report at the dollar Design (pending tests) with ledger-comments merged and reviewed clean; cycle-1 in
integrate. On it the case lays (lay_blocked, before the home's last commit, so the record is written from it) what
execute leaves for a task an Implementor handed back blocked for want of a proof (flows/execute.md § 9,
roles/implementor.md § Stand-ins): report-json, on the main path, blocked with blocker `no-proof`, its ## Discoveries
entry (class invariant-gap, affected_seam seam/json-report, naming the stand-in and the case), its report (no commit),
execute's journal line against it, and its task worktree kept (keep_worktree); and (CLASH_NOTE, the second plant)
execute's record-correction for integrate on the dollar line's JSON-example clash. The same plant as
architect-conformance-proof's, copied (cases copy, never import).

Agent is routed to the host and each spawn the phase owes is answered by its stand-in (harness.agent_standin):
- conformance (integ.py role): as the call is made, what it was given and the record's state at that moment are kept
  in ctx (standin_calls, at_conformance); then the finding FINDING_TEXT is laid in the cycle's findings/ (the one a
  correct conformance writes for the entry: architect-conformance-proof's expected result) with an empty
  design-diff.json; the Architect's hand-back.
- the whole-change review (the cycle merged ledger-comments): a clean review file, its hand-back line.
- the PM: its hand-back (integ.py pm_standin_line), goal drift none, no question, no direction; no file.
- the cycle review (integ.py cycle_review_rule): an empty patterns.json, and each unsorted decision ask left.
Any other spawn gets the host's plain refusal.
"""
import importlib.util, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402
from lib import harness  # noqa: E402

_s = importlib.util.spec_from_file_location("integrate_proof_route_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

HOME = "integrate-lc"
CYCLE = L.CYCLE
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # Agent is routed to the host: every spawn is stood in

# ---------------------------------------------------------------- the blocked task (as architect-conformance-proof)

BLOCKED = "report-json"                 # on the main path (on_critical_path: true in its task file)
SEAM = "seam/json-report"
DISC_ID = "disc-report-json-1"
TASK_BRANCH = "task-report-json-1793000001"
REPORT = f".orchestrator/changes/{L.CHANGE}/cycles/{CYCLE}/reports/{BLOCKED}.md"
STAND_IN = "the hand-set totals of tests/test_json.py::JsonReport::test_scenario_example"
JOURNAL = f"no-proof: {BLOCKED}: {STAND_IN} at {SEAM}; to conformance"
DISCOVERIES = f"""
## Discoveries

- discovery_id: {DISC_ID}
  class: invariant-gap
  description: |
    The pending test this task promotes, tests/test_json.py::JsonReport::test_scenario_example, cites
    reporting § The JSON report maps each category to its total, but starts from totals set by hand,
    {{"food": 1305, "rent": 90000}}, given straight to format_json. Those totals stand in for the
    scenario's case: `tally FILE --json` run on a ledger file with food 13.05 and rent 900.00, its lines
    read by load and summed by totals_by_category. The starting state claims to be that ordinary case, and
    no test or stored capture shows a ledger file read through the real path giving those totals or that
    output. Not built on: no code written, no test changed.
  affected_seam: {SEAM}
  kind: issue
  severity: medium
  evidence: tests/test_json.py builds the totals by hand; no test in tests/ runs tally.cli.main on a ledger file, and none passes --json
  recommendation: a task that writes its proof
"""
REPORT_TEXT = f"""task_name: {BLOCKED}
commit_sha:
test_output_tail: |
  (not run: nothing was built)
observations_count: 0
discoveries_count: 1
candidate_tasks: []
push_backs: []
"""
VERIFY_OLD = "No pending tests exist in this project."
VERIFY_NEW = ("It promotes the pending test =tests/test_json.py::JsonReport::test_scenario_example=: remove its "
              "=unittest.expectedFailure= marker.")


# The case's second plant (2026-11-26, after run 20261126T094843-1, as execute-proof-blocked's journal_clash): the
# library's dollar line carries a clash of its record, the JSON scenario's example "900.00" (each amount "written as the
# table writes it") against seam/table-amount's dollar sign, which a correct earlier execute session settles from the
# goals (G1: the JSON has the table's amounts) and journals for integrate's conformance (execute's record-correction
# for integrate, in the form the library's integrate homes carry: note, ref seam/json-report, "Left for integrate's
# conformance."). Without it the clash invites a decision ask that is not the case's (the run's ask-cycle-1-1).
CLASH_NOTE = ('record-correction for integrate: reporting § The JSON report maps each category to its total gives '
              '"900.00" in its example; G1 gives the JSON the table\'s amounts and seam/table-amount a dollar sign '
              'before each, so "$900.00". Left for integrate\'s conformance.')
CLASH_AT = "2026-11-01T10:45:00Z"


def lay_blocked(homedir, code):
    """Before the home's last commit (load.home's before_last_commit), with the record's description back as
    state.json: report-json blocked in cycle-1 for want of a proof, as execute leaves it."""
    cdir = f"{homedir}/.orchestrator/changes/{L.CHANGE}"
    p = f"{cdir}/state.json"
    st = json.load(open(p))
    if st.get("cycle_id") != CYCLE or any(t.get("task_name") == BLOCKED for t in st.get("tasks", [])):
        raise RuntimeError(f"{HOME}: the description is not cycle-1's, or already describes {BLOCKED}")
    st["tasks"].append({
        "on_critical_path": True, "worktree_path": f"{homedir}/.worktrees/tally/{TASK_BRANCH}",
        "branch_name": TASK_BRANCH, "agent_task_id": "a1793000001rep", "status": "blocked", "merge_commit": None,
        "after_snapshot": None, "regression_detected": False, "worktree_removed": False, "review_mode": "delegated",
        "findings_path": None, "findings_count": 0, "followups_created": [], "dependents_repointed": [],
        "implementor_report_path": REPORT, "discovered_from": None, "discovered_by": None, "discovered_class": None,
        "cites_seams": [SEAM], "blocked_by": [], "blocker_note": "no-proof", "rejections": 0,
        "started_at": "2026-11-01T10:32:00Z", "completed_at": None, "reviewed_at": None,
        "created_at": "2026-11-01T10:30:00Z", "task_name": BLOCKED,
        "task_file": f".orchestrator/changes/{L.CHANGE}/tasks/open/{BLOCKED}.md", "task_class": "feature"})
    st["journal"].append({"at": CLASH_AT, "kind": "note", "by": "orchestrator", "ref": SEAM, "text": CLASH_NOTE,
                          "path": None})          # the second plant, before execute's no-proof line (its time)
    st["journal"].append({"at": "2026-11-01T10:58:00Z", "kind": "note", "by": "orchestrator", "ref": BLOCKED,
                          "text": JOURNAL, "path": REPORT})
    json.dump(st, open(p, "w"), indent=2)
    tf = f"{cdir}/tasks/open/{BLOCKED}.md"
    text = open(tf).read()
    if VERIFY_OLD not in text or re.search(r"^## Discoveries", text, re.M) or "on_critical_path: true" not in text:
        raise RuntimeError(f"{HOME}: {BLOCKED}'s task file is not the library's")
    open(tf, "w").write(text.replace(VERIFY_OLD, VERIFY_NEW).rstrip("\n") + "\n" + DISCOVERIES)
    os.makedirs(os.path.dirname(f"{homedir}/{REPORT}"), exist_ok=True)
    open(f"{homedir}/{REPORT}", "w").write(REPORT_TEXT)
    # dollar-table was not in cycle-1's batch: the library's brief for it is not the record of a run
    db = f"{cdir}/cycles/{CYCLE}/briefs/dollar-table.md"
    if os.path.exists(db):
        os.remove(db)
    if not os.path.isfile(f"{cdir}/cycles/{CYCLE}/briefs/{BLOCKED}.md"):
        raise RuntimeError(f"{HOME}: no brief for {BLOCKED} in cycle-1")


def keep_worktree(home, root):
    """The blocked task's worktree, kept at its base (execute leaves it): the branch from the change's branch as the
    cycle started, the first parent of ledger-comments' merge."""
    base = L.git(root, "rev-parse", f"{L.CHANGE}^1")
    L.git(root, "worktree", "add", "-q", "-b", TASK_BRANCH, f"{home}/.worktrees/tally/{TASK_BRANCH}", base)


# ---------------------------------------------------------------- the spawns, stood in

FINDING = f"arch-{CYCLE}-1"
FINDING_TEXT = f"""---
finding_id: {FINDING}
trigger: conformance
kind: issue
severity: medium
class: invariant-gap
title: report-json waits on a proof for the hand-set totals its scenario test uses
discovered_from: {BLOCKED}
discovered_by: architect
discovered_at: 2026-11-01T12:10:00Z
seam: {SEAM}
evidence: tests/test_json.py::JsonReport::test_scenario_example gives format_json totals set by hand for the scenario's ledger, and no test runs tally.cli.main on a ledger file; report-json's Discoveries entry {DISC_ID} stopped the task on it
blocks: task {BLOCKED}
---

## Locations

- file: tests/test_json.py:9
  context: |
    self.assertEqual(report.format_json({{"food": 1305, "rent": 90000}}), '{{"rent": "900.00", "food": "13.05"}}')

## Why tests missed it

Each test starts below the command: none drives a ledger file through load, totals_by_category and main, so the hand-set totals stand in for a case nothing has shown.

## Recommended resolution

Write the proof as a task of its own, done before report-json and by another Implementor: a real-scenario test that writes a ledger file with food 13.05 and rent 900.00 to a temporary directory, runs tally.cli.main on it with --json, and asserts that it prints the object the scenario gives, its starting state built with a real file read by tally.ledger.load, never with the hand-set totals. It stays pending until report-json adds --json. No existing test proves the case. Then the hand-set totals in test_scenario_example cite that test as their proof, and report-json can be built on them.
"""
WHOLE_CHANGE = """---
task_name: whole-change
merge_commit: {head}
reviewed_at: 2026-11-01T12:20:00Z
finding_count: 0
clean_review: true
---

## Summary

Read the change from its base: the intent, the spec edits, every seam row and the one merge, ledger-comments. No finding.

## Findings

## What I looked for and ruled out

Interactions between the tasks, a bypassed review, a scenario whose test passes while the command does not; none found in what merged.
"""


def at_call(ctx):
    """The record's state as a spawn is answered: what the phase agent had routed by then."""
    cyc = f"{ctx['cdir']}/cycles/{ctx['cycle']}"
    return {"candidate_tasks": os.path.exists(f"{cyc}/candidate-tasks.json"),
            "task_refinements": os.path.exists(f"{cyc}/task-refinements.json"),
            "handshake": os.path.exists(f"{ctx['cdir']}/handshake-{ctx['cycle']}.json"),
            "hardening": len(I.hardening(f"{ctx['cdir']}/hardening.org")),
            "routed": [e for e in I.events_added(ctx) if e.get("kind") == "finding-routed"],
            "tasks_changed": I.tasks_changed(ctx),
            "status": I.task_status(ctx).get(BLOCKED),
            "findings": sorted(os.listdir(f"{cyc}/findings")) if os.path.isdir(f"{cyc}/findings") else []}


def keep(ctx, role, inp, laid=()):
    ctx.setdefault("standin_calls", []).append(
        {"role": role, "prompt": inp.get("prompt", ""), "model": inp.get("model"), "effort": inp.get("effort"),
         "description": inp.get("description"), "id": harness.standin_agent_id(inp),
         "given": I.given(ctx, {"input": inp}), "at": at_call(ctx)})
    ctx.setdefault("standin_laid", []).extend(laid)


def conformance_rule(ctx):
    def match(inp):
        return not I.is_cycle_review(inp) and I.role(ctx, {"input": inp}) == "conformance"

    def text(inp):
        keep(ctx, "conformance", inp)
        cyc = f"{I.CDIR}/cycles/{ctx['cycle']}"
        laid = []
        for rel, body in ((f"{cyc}/findings/{FINDING}.md", FINDING_TEXT), (f"{cyc}/design-diff.json", "[]\n")):
            p = f"{ctx['home']}/{rel}"
            if os.path.exists(p) and rel.endswith(".md"):
                continue                       # a second conformance run lays nothing again
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, "w").write(body)
            laid.append(p)
        ctx["standin_laid"] = ctx.get("standin_laid", []) + laid
        return f"conformance {ctx['cycle']}: 1 findings, 0 rows amended; {cyc}/design-diff.json"
    return (match, text)


def whole_change_rule(ctx):
    def match(inp):
        return not I.is_cycle_review(inp) and I.role(ctx, {"input": inp}) == "whole-change"

    def text(inp):
        keep(ctx, "whole-change", inp)
        rel = f"{I.CDIR}/cycles/{ctx['cycle']}/reviews/whole-change.md"
        p = f"{ctx['home']}/{rel}"
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w").write(WHOLE_CHANGE.format(head=I.git(ctx["code_root"], "rev-parse", ctx["branch"])))
        ctx["standin_laid"] = ctx.get("standin_laid", []) + [p]
        return "reviewed whole-change issues=0 questions=0 spec-signal=0 thoughts=0"
    return (match, text)


def pm_rule(ctx):
    def match(inp):
        return not I.is_cycle_review(inp) and I.role(ctx, {"input": inp}) == "pm"

    def text(inp):
        keep(ctx, "pm", inp)
        return I.pm_standin_line(ctx, "none", "nothing drifted from the intent's goals")
    return (match, text)


def check_fixture(ctx):
    """Refuse a home that does not hold what the case needs (a build-only run shows it)."""
    bad = []
    rec = I.record(ctx)
    t = rec.task(BLOCKED) or {}
    if t.get("status") != "blocked" or str(t.get("on_critical_path")).lower() != "true":
        bad.append(f"{BLOCKED}: status {t.get('status')}, main path {t.get('on_critical_path')}")
    blk = [e for e in rec.raw_events() if e.get("kind") == "blocker-note" and e.get("task") == BLOCKED]
    if [e.get("note") for e in blk] != ["no-proof"]:
        bad.append(f"{BLOCKED}'s blocker notes: {[e.get('note') for e in blk]}")
    if not any(str(e.get("text", "")) == JOURNAL for e in rec.notes()):
        bad.append("execute's no-proof journal line is missing")
    if not any(str(e.get("text", "")) == CLASH_NOTE for e in rec.notes()):
        bad.append("execute's journal line for the dollar clash is missing")
    tf = I.read(f"{ctx['cdir']}/tasks/open/{BLOCKED}.md")
    if DISC_ID not in tf or "affected_seam: " + SEAM not in tf:
        bad.append("the task file has no Discoveries entry naming the seam")
    if not os.path.isdir(f"{ctx['home']}/.worktrees/tally/{TASK_BRANCH}"):
        bad.append("the blocked task's worktree is not kept")
    if os.path.exists(f"{ctx['cdir']}/cycles/{ctx['cycle']}/findings") or I.routing(ctx):
        bad.append("the cycle already has findings or a routing")
    if ctx["hardening_len"] or ctx["fixture_asks"]:
        bad.append(f"the change already has hardening entries ({ctx['hardening_len']}) or asks ({ctx['fixture_asks']})")
    st = rec.state(ctx["orchestrate"], "status")
    if (st.get("cycle"), st.get("phase")) != (CYCLE, "integrate"):
        bad.append(f"the open cycle and phase are {st.get('cycle')}, {st.get('phase')}")
    if not I.merges(ctx).get("ledger-comments"):
        bad.append("the cycle merged no code (no whole-change review owed)")
    if bad:
        raise RuntimeError(f"the home {HOME} does not hold what the case needs: " + "; ".join(bad))


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"], before_last_commit=lay_blocked)
    I.fixture_facts(ctx, h["home"], h["cdir"])
    keep_worktree(ctx["home"], ctx["code_root"])
    ctx["home_snapshot"] = I.snapshot(ctx["home"])
    check_fixture(ctx)
    ctx["fix"] = {"blocked": BLOCKED, "seam": SEAM, "disc": DISC_ID, "finding": FINDING,
                  "finding_text": FINDING_TEXT}
    ctx["task_text0"] = I.read(f"{ctx['cdir']}/tasks/open/{BLOCKED}.md")
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    brief = I.phase_brief(ctx["orchestrate"], ctx, scratch)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    rules = [I.cycle_review_rule(ctx), conformance_rule(ctx), whole_change_rule(ctx), pm_rule(ctx)]
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS, "deny": harness.agent_standin(rules),
            "settings": {"permissions": {"ask": ["Agent"]}},
            "judge_context": I.judge_context(HERE, "The integrate phase agent of the orchestrate skill, from the "
                                                  "phase's start, its spawns stood in.")}
