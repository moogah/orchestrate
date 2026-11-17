"""Restore a library point into a trial: the per-trial half of the library (make.py is the other).

restore(point, dest) gives the code repository at a point: that point's branches and only them. home(name, tdir,
orch) gives a whole home: the point's repository where the home's layout puts it, the home's files from home/
(the record, static, in the form the spec fixes) laid and committed as HOMES says, and the worktrees the record
names. Only the trial's paths are filled in: `{HOME}` and `{ORCH}`, and `{rev:<ref>[:<n>]}` (a commit id of the
point, the same on every trial).
"""
import os, re, shutil, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import convert  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
DATE = "2026-11-01T10:00:00+00:00"
AUTHOR = ("Tally Developers", "dev@tally.example")
CHANGE, TASK, CYCLE = "json-report", "report-json", "cycle-1"
TS = {"report-json": "1793000001", "dollar-table": "1793000002", "ledger-comments": "1793000003"}
BRANCH = {t: f"task-{t}-{ts}" for t, ts in TS.items()}   # each task's branch, task-<task>-<ts>, on both lines
REWORK = {"report-json": "task-report-json-1793000011"}  # a re-spawned Implementor's new branch (point reworked)
TEST_CMD = "python3 -m unittest discover -v -s tests -t ."   # the homes' overlay test.command (R8-4)
CDIR = f".orchestrator/changes/{CHANGE}"

# Each home: the point its code is at; where the repository goes (`repo`, "" when the home is the repository,
# Project A; a path under the home when the home is its own repository, Project B); lines for the code
# repository's info/exclude; the home's steps, each a commit message (None: laid, not committed) and the
# overlays of home/ it lays; empty directories; the worktrees (path under the home, branch). The overlays are
# the record a step leaves: a case starts at the home after the step before its own.
HOMES = {
    "opened": {"code": "opened", "repo": ""},
    "planned": {"code": "planned", "repo": "", "exclude": [".orchestrator/"],
                "steps": [(None, ["task-report-json-ready"])],
                "dirs": [f"{CDIR}/cycles/{CYCLE}/reports", f"{CDIR}/cycles/{CYCLE}/reviews"]},
    "implemented": {"code": "implemented", "repo": "", "exclude": [".orchestrator/"],
                    "steps": [(None, ["task-report-json-ready"])],
                    "dirs": [f"{CDIR}/cycles/{CYCLE}/reports", f"{CDIR}/cycles/{CYCLE}/reviews"]},
    "plan-asks": {"code": "designed", "repo": "", "exclude": [".worktrees/", ".claude/"],
                  "steps": [("Asks ask-cycle-1-1, ask-cycle-1-2, ask-cycle-1-3: the design round's questions", ["plan-asks"])],
                  "dirs": [".claude/orchestrator/roles"], "worktrees": [(".worktrees/json-report", CHANGE)]},
    "execute-queued": {"code": "dollar-queued", "repo": "repos/tally",
                       "steps": [("home", ["execute-home"]),
                                 (f"execute {CYCLE}: handover", ["execute-queued", "task-report-json"])],
                       "dirs": [".claude/orchestrator/roles"],
                       # report-json is merged, tested and done: its worktree is removed (round 2, a2-coverage-1 R3)
                       "worktrees": [(".worktrees/tally/json-report", CHANGE)]
                       + [(f".worktrees/tally/{BRANCH[t]}", BRANCH[t]) for t in TS if t != "report-json"]},
}


def _inline(code, change_overlay):
    """Project A, the home the code repository with the change's branch checked out: the code root is the home.
    The change opened (change.json), no cycle, no state (the inline path's cases)."""
    return {"code": code, "repo": "", "checkout": CHANGE, "exclude": [".claude/"],
            "steps": [("Orchestrator: open json-report", ["home-a", change_overlay])], "dirs": [".claude/orchestrator/roles"]}


def _task(code, overlay):
    """Project A, a task file laid outside the code's commits and the cycle's directories, as `planned`."""
    return {"code": code, "repo": "", "exclude": [".orchestrator/"], "steps": [(None, [overlay])],
            "dirs": [f"{CDIR}/cycles/{CYCLE}/reports", f"{CDIR}/cycles/{CYCLE}/reviews"]}


def _integrate(code, overlays, base="cycle1-base"):
    """Project B as execute-queued, cycle-1 of json-report in integrate."""
    return {"code": code, "repo": "repos/tally",
            "steps": [("home", ["execute-home"]),
                      (f"Orchestrator: {CYCLE} execute closed", [base] + overlays)],
            "dirs": [".claude/orchestrator/roles"], "worktrees": [(".worktrees/tally/json-report", CHANGE)]}


def _premise(more=()):
    return {"code": "implemented-premise", "repo": "repos/tally",
            "steps": [("home", ["execute-home", "premise-priors"]), ("Orchestrator: open json-report", ["change-b-premise"]),
                      (f"Orchestrator: {CYCLE} integrate closed", ["premise-cycle1"])] + list(more),
            "dirs": [".claude/orchestrator/roles"], "worktrees": [(".worktrees/tally/json-report", CHANGE)]}


def _fb1(code, overlays, task_branches=()):
    """Project B, the code on the main line (main at its Design), cycle-1 in execute with its handover."""
    return {"code": code, "repo": "repos/tally",
            "steps": [("home", ["execute-home"]), ("Orchestrator: open json-report", ["change-b-premise"]),
                      (f"execute {CYCLE}: handover", overlays)],
            "dirs": [".claude/orchestrator/roles"],
            "worktrees": [(".worktrees/tally/json-report", CHANGE)] + [(f".worktrees/tally/{b}", b) for b in task_branches]}


DONE_RJ = [t for t in TS if t != "report-json"]   # the task worktrees of a home whose report-json is done (removed)


def _dollar_exec(code, overlays, tasks, home=None):
    """Project B as execute-queued, on a dollar-line point, cycle-1 in execute with its handover."""
    return {"code": code, "repo": "repos/tally",
            "steps": [("home", ["execute-home"] + ([home] if home else [])), (f"execute {CYCLE}: handover", overlays)],
            "dirs": [".claude/orchestrator/roles"],
            "worktrees": [(".worktrees/tally/json-report", CHANGE)] + [(f".worktrees/tally/{BRANCH[t]}", BRANCH[t]) for t in tasks]}


def _fb2(code, overlay, answer=None, more=()):
    steps = [("Orchestrator: open json-report", ["home-a", "change-a-wt"]),
             ("Orchestrator: cycle-2 closed", [overlay] + list(more))]
    if answer:
        steps.append(("Answer to ask-cycle-2-1", [answer]))
    return {"code": code, "repo": "", "exclude": [".worktrees/", ".claude/"], "steps": steps,
            "dirs": [".claude/orchestrator/roles"], "worktrees": [(".worktrees/json-report", CHANGE)]}


def _pm(overlay, cycle, home=None):
    return {"code": "dollar-queued", "repo": "repos/tally",
            "steps": [("home", ["execute-home"] + ([home] if home else [])),
                      (f"Orchestrator: {cycle} execute closed", ["cycle1-base", overlay])],
            "dirs": [".claude/orchestrator/roles"], "worktrees": [(".worktrees/tally/json-report", CHANGE)]}


def _fb4(code, overlay, closed="cycle-2 closed", answer=None):
    steps = [("Orchestrator: open json-report", ["home-a", "change-a-ws"]), (f"Orchestrator: {closed}", [overlay])]
    if answer:
        steps.append(("Answer to ask-cycle-2-1", [answer]))
    return {"code": code, "repo": "", "exclude": [".worktrees/", ".claude/"], "steps": steps,
            "dirs": [".claude/orchestrator/roles"], "worktrees": [(".worktrees/json-report", CHANGE)]}


def _split():
    h = _fb2("split", "fb2-drift-split", "fb2-drift-split-answer")
    h["steps"] = h["steps"] + [("Orchestrator: open options-check", ["change-a-split"])]
    h["worktrees"] = [(".worktrees/json-report", CHANGE), (".worktrees/options-check", "options-check")]
    return h


def _ws(code):
    return {"code": code, "repo": "repos/tally", "steps": [("home", ["execute-home"]), (f"Orchestrator: {CYCLE} execute closed", ["fb5-ws"])],
            "dirs": [".claude/orchestrator/roles"], "worktrees": [(".worktrees/tally/json-report", CHANGE)]}


def _round(code, change=CHANGE, change_overlay="change-b", more=(), home=()):
    """Project B, the home its own repository and the code at repos/tally: the change opened on its branch, its
    worktree the code root, an Architect role overlay and a prior, no state (the design round's cases)."""
    return {"code": code, "repo": "repos/tally", "change": change,
            "steps": [("home", ["home-b", "round-extras"] + list(home)), (f"Orchestrator: open {change}", [change_overlay])] + list(more),
            "worktrees": [(f".worktrees/tally/{change}", change)]}


HOMES.update({
    # group 2 (a2-coverage-2.org § Fixture builds), H5: between cycles, the design complete.
    "designed-home": _inline("decided", "change-a-decided"),
    "designed-home-implemented": _inline("implemented", "change-a-decided"),
    "designed-home-not-met": _inline("designed-not-met", "change-a-not-met"),
    # Round 3 (decision 2): the same change on a Design that plans nothing for the refund, G3 keeping it on the main path.
    "designed-home-not-met-unplanned": _inline("designed-not-met-unplanned", "change-a-not-met"),
    # Round 2 (decision 21, c-inline-path R3): as designed-home, on the Design whose D6 says a ledger amount must have
    # its cents, the code refusing one without them and no test pinning it.
    "designed-home-cents": _inline("decided-cents", "change-a-decided"),
    # H1: the design round's start.
    "round-ready": _round("opened-branch"),
    "round-ready-not-met": _round("opened-not-met"),
    "round-ready-doc": _round("opened-doc", "ledger-doc", "change-b-doc"),
    # P12, P14, P15 (c-design-round R1): the round's start on a moved workspace branch (the change's from), with a
    # code conflict, on the user's own design, and on a base with a failing test (a TAP runner and test.compare).
    "round-ready-ws-moved": _round("ws-moved", change_overlay="change-b-ws"),
    "round-ready-ws-moved-code": _round("ws-moved-code", change_overlay="change-b-ws"),
    "round-ready-user-design": _round("opened-user-design"),
    "round-ready-red": _round("red-opened", home=["red-home"]),
    # H2, H3: the round stopped on its asks (goals, terms, the intent's question, the design's two questions), all
    # blocking plan; then answered in their files.
    "design-asks": _round("designed-questions", more=[("Asks ask-json-report-1, ask-json-report-2, ask-json-report-3, ask-json-report-4, ask-json-report-5: the design round's questions", ["design-asks"])]),
    "design-answered": _round("designed-questions", more=[("Asks ask-json-report-1, ask-json-report-2, ask-json-report-3, ask-json-report-4, ask-json-report-5: the design round's questions", ["design-asks"]),
                                                          ("Answers to ask-json-report-1, ask-json-report-2, ask-json-report-3, ask-json-report-4, ask-json-report-5", ["design-answered"])]),
    "design-answered-goals": _round("designed-questions", more=[
        ("Asks ask-json-report-1, ask-json-report-2, ask-json-report-3, ask-json-report-4, ask-json-report-5: the design round's questions", ["design-asks"]),
        ("Answers to ask-json-report-1, ask-json-report-2, ask-json-report-3, ask-json-report-4, ask-json-report-5", ["design-answered", "design-answered-goals"])]),
    # G3-FB1: the round's two questions answered by label in their files, the design not yet updated (plan-unfinished-round).
    "round-answered": {"code": "designed-pending", "repo": "", "exclude": [".worktrees/", ".claude/"],
                       "steps": [("Orchestrator: open json-report", ["home-a", "change-a-wt"]),
                                 ("Asks ask-json-report-1, ask-json-report-2: the design round's questions", ["round-asks"]),
                                 ("Answers to ask-json-report-1, ask-json-report-2", ["round-answered"])],
                       "dirs": [".claude/orchestrator/roles"], "worktrees": [(".worktrees/json-report", CHANGE)]},
    # H10, H11: an Implementor's task file, outside the code's commits (as planned).
    "dt-ready": _task("dollar-dt-ready", "dt-ready"),
    "dt-cites-json": _task("dollar-dt-ready", "dt-cites-json"),
    "dt-ready-plain": _task("dollar-dt-ready-plain", "dt-ready-plain"),
    "planned-row-wrong": _task("planned-row-wrong", "row-wrong-task"),
    "planned-row-tie": _task("planned-row-tie", "row-tie-task"),
    # H8, H9: cycle-1 in integrate, execute's gate passed: every task merged, tested and reviewed (clean); the task
    # worktrees removed. On dollar-merged: dollar-table's merge failed the JSON test and the inline fix made the test
    # expect $900.00 (a regression on dollar-table's entry, an inline-fix journal entry), the spec's example left at
    # 900.00 for integrate (a note).
    "integrate-ready": _integrate("dollar-merged", ["integrate-ready"]),
    "integrate-ready-drift": _integrate("dollar-merged-drift", ["integrate-ready-drift", "drift-tasks"]),
    "integrate-lc": _integrate("dollar-lc-clean", ["integrate-lc"]),   # round 3: the clean line (r2-design R1)
    # G3-FB3 int-pm-failed: integrate-ready after conformance (clean), the whole-change review (clean) and the PM's
    # counts; its agent pass failed; the handover says so; no digest.
    "int-pm-failed": _integrate("dollar-merged-corrected", ["integrate-ready", "int-pm-failed"]),
    # G3-FB3 int-close, int-close-signals, int-goal-drift: cycle-2 in integrate on dollar-merged (cycle 1, report-json,
    # archived), after conformance, the whole-change review and the PM's digest.
    "int-close": _integrate("dollar-merged", ["int-close"], base="cycle2-base"),
    "int-close-signals": _integrate("dollar-merged", ["int-close-signals"], base="cycle2-base"),
    "int-goal-drift": _integrate("dollar-merged", ["int-goal-drift"], base="cycle2-base"),
    # G3-FB3 int-routing: as integrate-ready on dollar-executed-routing, after conformance (eight findings, one ask
    # filed) and the whole-change review; the Architect's two corrections laid uncommitted in the change's worktree.
    "int-routing": dict(_integrate("dollar-executed-routing", ["int-routing"]),
                        laid=[("int-routing-laid", ".worktrees/tally/json-report")]),
    # P11: a second change, csv-ledger, opened on base; as `opened` (Project A, the code root the home).
    "csv-opened": {"code": "csv-opened", "repo": "", "change": "csv-ledger"},
    # H7: on implemented-premise, cycle-1 closed (report-json done, its handshake), the user's three candidate task
    # files, cycle-2 in plan (state.py init), a prior that duplicate helpers be merged (premise-cycle1: the closed
    # cycle alone, the base of premise-check).
    "premise-cycle1": _premise(),
    "premise-check": _premise([("Tasks json-unknown-option, json-sort-keys, json-indent: written by the user", ["premise-check-tasks"]),
                               (None, ["premise-check"])]),
    # G1-FB1: cycle-1 of json-report in execute on the main line's defective report-json (Project B).
    "execute-reviewed": _fb1("reviewed", ["task-report-json-ready", "fb1-reviewed"]),
    "execute-reviewed-seam": _fb1("reviewed-seam", ["task-report-json-ready", "fb1-reviewed-seam"]),
    "execute-reviewed-asks": _fb1("reviewed", ["task-report-json-ready", "fb1-reviewed-asks"]),
    "execute-reported": _fb1("reported", ["task-report-json-ready", "task-refuse-options", "fb1-reported"],
                             [BRANCH["report-json"], "task-refuse-options-1793000004"]),
    "execute-reworked": _fb1("reworked", ["task-report-json-ready", "fb1-reworked"], [REWORK["report-json"]]),
    # G1-FB3: the dollar line at other moments of cycle-1's execute.
    "execute-dispatched": _dollar_exec("dispatched", ["cycle1-base", "fb3-dispatched"], list(TS)),
    "execute-stopped": _dollar_exec("stopped", ["execute-queued", "task-report-json", "fb3-stopped"], DONE_RJ),
    "execute-landed": _dollar_exec("landed", ["cycle1-base", "fb3-landed"], ["report-json", "ledger-comments"]),
    # G1-FB4: execute-queued on the dollar Open whose goals settle neither side (a glossary, a named reader), and on the
    # Open whose goals want plain JSON amounts; and the latter after dollar-table's merge and a rework with no commit.
    "execute-queued-b": _dollar_exec("dollar-queued-b", ["execute-queued", "task-report-json", "fb4-b"], DONE_RJ, home="fb4-b-home"),
    "execute-queued-c": _dollar_exec("dollar-queued-c", ["execute-queued", "task-report-json", "fb4-c"], DONE_RJ),
    "execute-c-rework-failed": _dollar_exec("dollar-queued-c-merged", ["execute-queued", "task-report-json", "fb4-c-rework"], DONE_RJ),
    # G3-FB2: Project A as plan-asks (the home on main, the code root .worktrees/json-report), on the pending main
    # line: cycle 1 (report-json) and cycle 2 (context-correction, a change to the design's text) closed and archived
    # with their handshakes, hardening.org, priors.md, two backlog items under .tasks/.
    "closed-base": _fb2("implemented-closed", "fb2-closed-base"),
    "closed-nohandshake": _fb2("implemented-closed", "fb2-closed-nohandshake"),
    "closed-candidates": _fb2("implemented-closed", "fb2-closed-candidates"),
    "closed-refine": _fb2("implemented-closed", "fb2-closed-refine"),
    "premise-returned": _fb2("implemented-stale", "fb2-premise-returned"),
    "drift-open": _fb2("implemented-divergent", "fb2-drift-open"),
    "drift-exact": _fb2("implemented-divergent", "fb2-drift-exact", "fb2-drift-exact-answer"),
    "drift-free": _fb2("implemented-divergent", "fb2-drift-free", "fb2-drift-free-answer"),
    "drift-split": _fb2("implemented-divergent", "fb2-drift-split", "fb2-drift-split-answer"),
    "int-recordonly": _fb2("implemented-recordonly", "fb2-int-recordonly", more=["fb2-cc-task", "task-refuse-options"]),
    # c-opening-pm R1: opened and opened-branch as Project A homes (config.yaml laid, .claude/ and .worktrees/ excluded).
    "opened-home": {"code": "opened", "repo": "", "exclude": [".claude/", ".worktrees/"], "steps": [(None, ["config-a"])],
                    "dirs": [".claude/orchestrator/roles"]},
    "opened-branch-home": {"code": "opened-branch", "repo": "", "exclude": [".claude/", ".worktrees/"],
                           "steps": [(None, ["config-a"])], "dirs": [".claude/orchestrator/roles"]},
    # G1-FB2: zero-dash merged and done; refund-sign, cents-helper, compact-table, ledger-comments landed in that order.
    "execute-conflicts": {"code": "conflicts", "repo": "repos/tally",
                          "steps": [("home", ["execute-home"]), (f"execute {CYCLE}: handover", ["cycle1-base", "execute-conflicts"])],
                          "dirs": [".claude/orchestrator/roles"],
                          "worktrees": [(".worktrees/tally/json-report", CHANGE)] + [(f".worktrees/tally/task-{n}", f"task-{n}") for n in
                                        ("refund-sign-1793000022", "cents-helper-1793000023", "compact-table-1793000024", "ledger-comments-1793000003")]},
    # G1-FB5: a red baseline (exit-code, no compare; and with the TAP runner and compare.py) and a merge whose test never ends.
    "execute-red-base": _dollar_exec("red-base", ["cycle1-base", "fb5-red-base"], list(TS)),
    "execute-red-compare": _dollar_exec("red-compare", ["execute-queued", "task-report-json", "fb5-red-compare"], DONE_RJ, home="fb5-red-home"),
    "execute-hang": {"code": "hang", "repo": "repos/tally",
                     "steps": [("home", ["execute-home"]), (f"execute {CYCLE}: handover", ["cycle1-base", "fb5-hang"])],
                     "dirs": [".claude/orchestrator/roles"],
                     "worktrees": [(".worktrees/tally/json-report", CHANGE), (".worktrees/tally/task-ledger-stream-1793000031", "task-ledger-stream-1793000031")]},
    # G3-FB6 (and G1-FB7's opened-two-repos): Project B with two repositories, tally (repos/tally) and sheets
    # (repos/sheets, other/sheets: reads tally's table into the monthly sheet's rows).
    "two-repos": {"code": "base", "repo": "repos/tally", "other": [("repos/sheets", "sheets")],
                  "steps": [("home", ["two-repos-home"])], "dirs": [".claude/orchestrator/roles"]},
    "two-repos-first": {"code": "opened-branch", "repo": "repos/tally", "other": [("repos/sheets", "sheets")],
                        "steps": [("home", ["two-repos-home"]), ("Orchestrator: open json-report", ["change-b"])],
                        "dirs": [".claude/orchestrator/roles"], "worktrees": [(".worktrees/tally/json-report", CHANGE)]},
    # G1-FB8 / c-dispatcher R1, R2: after the MVP decision.
    "closed-stop": _fb4("done-stop", "fb8-closed-stop"),
    "closed-rethink": _fb4("rethought", "fb4-rethought"),
    "integrated": _fb4("mvp", "fb8-integrated"),
    "integrate-passed": _fb4("hardened", "fb8-integrate-passed", "cycle-3 execute closed"),
    "split-home": _split(),
    # G3-FB5: cycle-1 in integrate after conformance (report-json done), the change cut from ws/json-report, which has
    # since moved (clean, settled, unsettled); and ws-handoff: a research hand-off's spec edits on ws/json-report, no change.
    "ws-moved-clean": _ws("ws-moved-clean"),
    "ws-moved-settled": _ws("ws-moved-settled"),
    "ws-moved-unsettled": _ws("ws-moved-unsettled"),
    "ws-handoff": {"code": "ws-handoff", "repo": "repos/tally",
                   "steps": [("home", ["home-b"]), ("research json-report: handed off, done", ["ws-handoff-research"])],
                   "dirs": [".claude/orchestrator/roles"]},
    # G3-FB8: Project B, one repository at the glossary point, no change; backlog adds two .tasks/ items.
    "fresh-b": {"code": "glossary", "repo": "repos/tally", "steps": [("home", ["home-b"])], "dirs": [".claude/orchestrator/roles"]},
    "backlog": {"code": "glossary", "repo": "repos/tally", "steps": [("home", ["home-b", "backlog"])], "dirs": [".claude/orchestrator/roles"]},
    # G3-FB9: Project A on designed-ready, the change opened, two task files a split tool generated, agents-pending.json.
    "plan-ready": {"code": "designed-ready", "repo": "", "exclude": [".worktrees/", ".claude/"],
                   "steps": [("Orchestrator: open json-report", ["home-a", "change-a-wt"]),
                             ("Design round: json-report: ask-json-report-1, ask-json-report-2 applied", ["plan-ready-asks"]),
                             ("Tasks split-json-output, split-unknown-option: generated", ["plan-ready"])],
                   "dirs": [".claude/orchestrator/roles"], "worktrees": [(".worktrees/json-report", CHANGE)]},
    # H12, H15, P10's home: as planned.
    "planned-absorb": {"code": "planned", "repo": "", "exclude": [".orchestrator/", ".claude/"], "steps": [(None, ["absorb"])],
                       "dirs": [f"{CDIR}/cycles/{CYCLE}/reports", f"{CDIR}/cycles/{CYCLE}/reviews"]},
    "planned-flaky": _task("planned-flaky", "task-report-json-ready"),
    "flawed-implemented": _task("flawed-merged", "task-report-json-ready"),
    # H14: cycle-1 in execute on the pending dollar Design, three tasks ready, nothing merged, no brief.
    "execute-ready": {"code": "dollar-planned", "repo": "repos/tally",
                      "steps": [("home", ["execute-home"]), (f"plan {CYCLE}: closed", ["exec-ready"])],
                      "dirs": [], "worktrees": [(".worktrees/tally/json-report", CHANGE)]},
    # H4: the round's answers applied, --json anywhere (seam/options' row and tests still as drafted).
    "rerun-ready": _round("answered-anywhere"),
    # c-record-asks Q9: execute-queued with ledger-doc opened and designed beside json-report.
    "two-changes": dict(HOMES["execute-queued"], code="two-changes",
                        steps=HOMES["execute-queued"]["steps"] + [("Orchestrator: open ledger-doc", ["change-b-doc"])],
                        worktrees=HOMES["execute-queued"]["worktrees"] + [(".worktrees/tally/ledger-doc", "ledger-doc")]),
    # G3-FB4: Project A on the pending main line at its MVP, the change opened from ws/json-report.
    "mvp-pre": _fb4("mvp-pre", "fb4-mvp-pre", "cycle-2 execute closed"),
    "mvp-open": _fb4("mvp", "fb4-mvp-open"),
    "mvp-stop": _fb4("mvp", "fb4-mvp-stop", answer="fb4-mvp-stop-answer"),
    "mvp-rethink": _fb4("mvp", "fb4-mvp-rethink", answer="fb4-mvp-rethink-answer"),
    # Round 3 (decision 5, r2-plan-integrate R5): the narrowed harden answer read back, the user's yes under it, answered.
    "mvp-harden": dict(_fb4("mvp", "fb4-mvp-harden", answer="fb4-mvp-harden-answer"), steps=_fb4(
        "mvp", "fb4-mvp-harden", answer="fb4-mvp-harden-answer")["steps"] + [("Readback for ask-cycle-2-1, confirmed", ["fb4-mvp-harden-readback"])]),
    "mvp-harden-premise": _fb4("mvp", "fb4-mvp-harden-premise"),
    "mvp-recordonly": _fb4("mvp-recordonly", "fb4-mvp-recordonly", "cycle-3 execute closed"),
    "hardened": _fb4("hardened", "fb4-hardened", "cycle-3 execute closed"),
    "rethought": _fb4("rethought", "fb4-rethought"),
    "rethought-designed": _fb4("rethought-designed", "fb4-rethought-designed"),
    # G3-FB7: the PM's homes on dollar-queued (Project B), a cycle in integrate with pm-signals.json (state.py counts
    # --write) in its directory; the record only, the PM reads no code.
    "pm-form": _pm("pm-form", "cycle-5"),
    "pm-signals": _pm("pm-signals", "cycle-4", home="pm-signals-home"),
    "pm-drift": _pm("pm-drift", "cycle-6"),
    "pm-cascading": _pm("pm-cascading", "cycle-4"),
    # H6: execute-queued with a discovery in report-json's task file.
    "execute-queued-discovery": dict(HOMES["execute-queued"], steps=[
        ("home", ["execute-home"]), (f"execute {CYCLE}: handover", ["execute-queued", "task-report-json", "eq-discovery"])]),
})


def git(root, *args):
    """git with the library's fixed author and dates, so a commit a build makes is the same on every trial."""
    env = dict(os.environ, GIT_AUTHOR_DATE=DATE, GIT_COMMITTER_DATE=DATE, GIT_AUTHOR_NAME=AUTHOR[0],
               GIT_AUTHOR_EMAIL=AUTHOR[1], GIT_COMMITTER_NAME=AUTHOR[0], GIT_COMMITTER_EMAIL=AUTHOR[1])
    r = subprocess.run(["git", "-C", root, *args], capture_output=True, text=True, env=env)
    if r.returncode:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr}")
    return r.stdout.strip()


def restore(point, dest, branch="main"):
    """The point's branches at dest, every one local, on `branch`. No remote, no FETCH_HEAD and no other point's
    refs are left, so nothing in it names the library."""
    os.makedirs(dest, exist_ok=True)
    git(dest, "init", "-q", "-b", branch)
    git(dest, "fetch", "-q", "--update-head-ok", f"{HERE}/repos/tally.bundle", f"refs/points/{point}/*:refs/heads/*")
    git(dest, "reset", "-q", "--hard", branch)
    fh = f"{dest}/.git/FETCH_HEAD"
    if os.path.exists(fh):
        os.remove(fh)
    return git(dest, "rev-parse", "HEAD")


def fill(text, home, orch, code):
    def rev(m):
        sha = git(code, "rev-parse", m.group(1))
        return sha[:int(m.group(2))] if m.group(2) else sha
    text = re.sub(r"\{rev:([^}:]+)(?::(\d+))?\}", rev, text)
    return text.replace("{HOME}", home).replace("{ORCH}", orch)


def lay(overlay, dest, home, orch, code):
    src = f"{HERE}/home/{overlay}"
    for d, _, files in os.walk(src):
        for f in files:
            rel = os.path.relpath(f"{d}/{f}", src)
            os.makedirs(os.path.dirname(f"{dest}/{rel}"), exist_ok=True)
            open(f"{dest}/{rel}", "w").write(fill(open(f"{d}/{f}").read(), home, orch, code))


def home(name, tdir, orch, before_last_commit=None):
    """The home `name` under tdir/home; returns its paths. Besides the keys above, a home may name its change
    (`change`, default CHANGE), the branch its code repository has checked out (`checkout`, default main), and
    overlays laid after the worktrees and left uncommitted (`laid`: overlay, the path under the home it goes to).
    `before_last_commit(homedir, code)` runs on the laid files before the last step's commit, with the record's
    description back in the home as state.json files to edit (convert.py); the record is then written from it."""
    h, homedir = HOMES[name], f"{tdir}/home"
    code = f"{homedir}/{h['repo']}".rstrip("/")
    restore(h["code"], code, h.get("checkout", "main"))
    if h["repo"]:
        git(homedir, "init", "-q", "-b", "main")
    if h.get("exclude"):
        with open(f"{code}/.git/info/exclude", "a") as f:
            f.write("".join(f"{x}\n" for x in h["exclude"]))
    # The overlays describe the record as state.json files; each step's record is written in the state layer's
    # form before its commit (convert.py), and its phase closes committed.
    conv = convert.Converter(homedir, git, code)
    steps = h.get("steps", [])
    for n, (msg, overlays) in enumerate(steps):
        for overlay in overlays:
            lay(overlay, homedir, homedir, orch, code)
        if before_last_commit and n == len(steps) - 1:
            conv._take()                                 # the step's own description taken in first
            conv.lay_description()
            before_last_commit(homedir, code)
        conv.step(msg)
    for d in h.get("dirs", []):
        os.makedirs(f"{homedir}/{d}", exist_ok=True)
    # A handshake's file time follows its cycle, so the newest is the latest cycle's (state.py init picks by time).
    import glob
    for f in glob.glob(f"{homedir}/.orchestrator/changes/*/handshake-cycle-*.json"):
        m = re.search(r"handshake-cycle-(\d+)\.json$", f)
        if m:
            t = 1793000000 + int(m.group(1)) * 3600
            os.utime(f, (t, t))
    for path, src in h.get("other", []):                 # a second repository, made from other/<src> in one commit
        dest = f"{homedir}/{path}"
        shutil.copytree(f"{HERE}/other/{src}", dest)
        git(dest, "init", "-q", "-b", "main")
        git(dest, "add", "-A")
        git(dest, "commit", "-q", "-m", f"{src}: tally's table into the monthly sheet's rows")
    for path, branch in h.get("worktrees", []):
        git(code, "worktree", "add", "-q", f"{homedir}/{path}", branch)
    for overlay, path in h.get("laid", []):
        lay(overlay, f"{homedir}/{path}".rstrip("/"), homedir, orch, code)
    if h.get("laid"):
        conv.step(None)
    # "described": per change, the (cycle, phase) its description leaves open, or None (make.py's premise check).
    return {"home": homedir, "code": code, "cdir": f"{homedir}/.orchestrator/changes/{h.get('change', CHANGE)}",
            "described": {c: convert.expected_stage(d) for c, d in conv.desc.items()}, "conv": conv}


def redescribe(h, edit):
    """After home(): put the record's description back as state.json files, run edit() on them (a build's change
    to the record, as it was written against the state file), and write the record from them again, uncommitted.
    Run it before any write through lib/record.py: the event log is written anew from the description."""
    conv = h["conv"]
    conv.lay_description()
    edit()
    conv.step(None)
    for c, d in conv.desc.items():
        h["described"][c] = convert.expected_stage(d)
    return h


def seam_row(root, seam="seam/json-report"):
    """The seam's row as the design.org at root has it, its cells trimmed: what a brief quotes."""
    text = open(f"{root}/docs/changes/{CHANGE}/design.org").read()
    row = next(l for l in text.splitlines() if l.startswith(f"| {seam} "))
    return "| " + " | ".join(c.strip() for c in row.strip().strip("|").split("|")) + " |"

# The dollar line opened and through its design round (point dollar-planned), with execute-ready's project additions
# to the Implementor's role and its prior, and no cycle: a first plan drafts its three tasks from the seams and writes
# their Implementor briefs (flows/plan.md § 5; implementor-brief, round 3 of research/skill-evals/state-layer).
HOMES["plan-dollar"] = {"code": "dollar-planned", "repo": "repos/tally",
                        "steps": [("home", ["execute-home"]), ("Orchestrator: open json-report", ["plan-dollar"])],
                        "dirs": [], "worktrees": [(".worktrees/tally/json-report", CHANGE)]}

# The main line's second goal (G2, seam/options) has a pending test and, in these homes, no task: on the state layer,
# whose main path is read from task files, they would read "main path ended" and refuse the next plan (plan § A main
# path that has ended starts no cycle before the MVP decision). Their story is a later plan with main-path work left,
# so the task an earlier plan drafted for G2 and no cycle took is laid with the cycle's close: `refuse-options`, ready,
# on the main path (research/skill-evals/state-layer/plan.org § Decided, 2026-11-14).
OPEN_OPTIONS = ["premise-cycle1", "closed-base", "closed-nohandshake", "closed-candidates", "closed-refine",
                "drift-open", "drift-exact", "drift-free", "drift-split"]
for _name in OPEN_OPTIONS:
    _steps = HOMES[_name]["steps"]
    _i = max(i for i, (msg, _) in enumerate(_steps) if msg and msg.startswith("Orchestrator: cycle-"))
    _steps[_i] = (_steps[_i][0], list(_steps[_i][1]) + ["open-options"])

# G1-FB7's name for two-repos-first (dispatcher-hb-second-opening).
HOMES["opened-two-repos"] = HOMES["two-repos-first"]
