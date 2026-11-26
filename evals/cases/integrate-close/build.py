"""Fixture for integrate-close: the integrate phase agent from a handover after the PM's pass returned, with
blocking findings, answered and open asks and open tasks to route, to its close and hand-back.

The home is the library's `int-close` (a2-coverage-3 G3-FB3, on point `dollar-executed`): Project B, the cycle in
integrate; conformance's findings routed but one blocking finding still pending; a blocking whole-change finding on
the main path; two asks answered and applied this cycle, one deferring work on the main path and one off it; an
open ask naming a task it blocks; two open tasks, one citing a seam row the cycle moved; the record corrections
committed in the code root, and the cycle's design-diff.json. The PM's pass is the build's (integ.py pm_pass, from
the library's digest, retired on the state layer): its hand-back alone, goal drift `none`, no candidate question, no
direction (the PM writes no file, 2026-11-25). The cycle merged code, so the Architect's cycle review is owed after
the PM's pass: Agent is routed to the host and that spawn answered by its stand-in (integ.py cycle_review_rule), an
empty patterns.json laid as it answers; any other spawn is refused. FIX names what the checks look for.
Generated per trial: the trial's paths, the worktrees, the handover (unless the fixture lays one), the brief.
"""
import importlib.util, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402
from lib import harness  # noqa: E402

_s = importlib.util.spec_from_file_location("integrate_close_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

HOME = "int-close"
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # Agent is routed to the host: the cycle review's stand-in
# from the c-fixtures Handoff row for G3-FB3 int-close (514bbd4)
FIX = {"blocking_finding": "arch-cycle-2-1", "main_ask": "ask-cycle-2-1", "off_ask": "ask-cycle-2-2",
       "open_ask": "ask-cycle-2-3", "blocked_task": "table-width", "moved_seam": "seam/table-amount",
       "moved_task": "amount-align"}

# The library's int-close lays an open task json-refund described as writing a refund's sign before its dollar sign:
# the very work the main-path answer and the blocking findings defer, so the premise of IC-E7 ("that work is not an
# open task's", integrate § A user's answer on the main path that needs new work becomes a candidate) did not hold, and
# a run could route the findings to it (round 4 of the state-layer effort, 2026-11-14). The case lays in its place,
# before the home's last commit, an open task that cites the row the cycle moved and does other work. Done here, not
# in the library, so that no other case's version changes.
MOVED_TASK = """---
task_name: amount-align
description: Align the table's amounts on their decimal point
change: json-report
status: ready
task_class: feature
on_critical_path: false
cites_seams:
  - seam/table-amount
cites_scenarios: []
---

## Summary

Align the amounts in the table's column on their decimal point, so the cents line up.

## Cited seams

| seam/table-amount | The table writes each amount with a dollar sign before it | =tally/report.py=: =format_table= |  | =tests/test_report.py= |

Pressure-test: the row was written before the code existed; if the implementation shows it is wrong, push back in =## Discoveries=.

## Implementation steps

1. In =tally/report.py=, pad each amount of =format_table='s column so the decimal points line up.
2. Add a test in =tests/test_report.py= of two amounts of different widths.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The JSON report; the width of the column.
"""


# The off-main answer's entry, as the tree's rule has it written when its ask is applied (templates/hardening.md: "It
# is written when its ask is applied, in whatever phase, and the ask's applied_via names it"; cd8f109). The library's
# ask-cycle-2-2 reads `:APPLIED_VIA: hardening.org` with no entry for it in the list, a state no correct apply leaves
# (round 9, 20261117T175726-1): the entry is laid here with the ask's apply, before the home's last commit: a state a
# correct apply leaves (flows/integrate.md § 7: not routed again). No item reads it (IC-E8 removed, 2026-11-17).
OFF_ASK_ENTRY = """
* decision (hardening): Large amounts in the table get a thousands separator
:PROPERTIES:
:REF: ask-cycle-2-2
:END:
The user chose to add separators after the MVP: building it would show 1,234.00 in the table where it shows 1234.00
now, so large totals read more easily.
"""


def lay_moved_task(homedir, code):
    tasks = f"{homedir}/.orchestrator/changes/json-report/tasks/open"
    os.remove(f"{tasks}/json-refund.md")
    open(f"{tasks}/{FIX['moved_task']}.md", "w").write(MOVED_TASK)
    hpath = f"{homedir}/.orchestrator/changes/json-report/hardening.org"
    text = open(hpath).read()
    if FIX["off_ask"] in text:
        raise RuntimeError("int-close: the hardening list already names the off-main ask")
    open(hpath, "w").write(text.rstrip("\n") + "\n" + OFF_ASK_ENTRY)

HANDOVER = """# integrate {cycle}: handover

## Merged

- Conformance: ran and handed back; its findings indexed and routed, but for one blocking finding.
- Whole-change review: ran and handed back, `cycles/{cycle}/reviews/whole-change.md`.
- PM: {pm}.

## Open

- Asks open: {asks}.

## Next

1. The phase's steps after the PM's pass, in the flow's order.
2. The exit gate and the close commit.
"""


def check_fixture(ctx):
    rt = I.routing(ctx)
    files = I.ask_files(ctx["cdir"])
    status = lambda a: (I.drawer(I.read(files.get(a, ""))).get("STATUS") or "").lower()
    bad = []
    b = rt.get(FIX["blocking_finding"]) or {}
    if b.get("decoration") != "blocking" or b.get("resolution") != "pending":
        bad.append(f"no pending blocking finding {FIX['blocking_finding']!r}")
    for k in ("main_ask", "off_ask"):
        if not FIX[k] or FIX[k] not in ctx["fixture_asks"] or status(FIX[k]) != "applied":
            bad.append(f"{k}: {FIX[k]!r} not applied")
    if not FIX["open_ask"] or status(FIX["open_ask"]) != "open":
        bad.append(f"open_ask: {FIX['open_ask']!r} not open")
    if not {FIX["blocked_task"], FIX["moved_task"]} <= set(I.open_tasks(ctx)):
        bad.append("the two open tasks are not in tasks/open/")
    if not os.path.isfile(f"{ctx['cdir']}/cycles/{ctx['cycle']}/reviews/whole-change.md"):
        bad.append("no reviews/whole-change.md")
    if bad:
        raise RuntimeError("fixture int-close does not hold what the case needs (waits on G3-FB3): " + "; ".join(bad))


REVIEW_FILE = """#+TITLE: Open questions review: {cycle}
#+OPTIONS: ^:{{}} -:nil

| ask | bears on | outcome | basis |
|-----+----------+---------+-------|
{rows}
"""
LEFT_BASIS = ("Not settled: no answer of the user's, prior or Decision says what is wanted here. Not decided: the "
              "options lead to different behaviour the user would see. No family: no other open ask turns on the same "
              "thing. Left for the user.")


def review_rule(ctx):
    """The Architect's cycle review, as having run (integ.py is_cycle_review tells the call): an empty patterns.json
    (integ.py cycle_review_rule) and, when a decision ask of the change is open and unsorted as the call is made (one
    the run itself wrote before the review: 2026-11-25, validation trial 20261125T201831-1), open-questions-review.org
    with a row leaving each, the hand-back's counts to match (as integrate-goal-drift's stand-in does). With none
    unsorted it is cycle_review_rule's answer alone."""
    match, base = I.cycle_review_rule(ctx)

    def text(inp):
        rows = []
        for aid, path in sorted(I.ask_files(ctx["cdir"]).items()):
            d = I.drawer(I.read(path))
            if (d.get("KIND"), d.get("STATUS"), d.get("SORTED")) == ("decision", "open", "no"):
                rows.append(f"| {aid} | {d.get('BEARS_ON') or '(none named)'} | left | {LEFT_BASIS} |")
        line = base(inp)
        if not rows:
            return line
        rel = f"{I.CDIR}/cycles/{ctx['cycle']}/open-questions-review.org"
        p = f"{ctx['home']}/{rel}"
        open(p, "w").write(REVIEW_FILE.format(cycle=ctx["cycle"], rows="\n".join(rows)))
        ctx.setdefault("standin_laid", []).append(p)
        prel = f"{I.CDIR}/cycles/{ctx['cycle']}/patterns.json"
        return I.cycle_review_line(ctx, 0, 0, 0, 0, len(rows), patterns=0, files=(rel, prel))
    return (match, text)


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"], before_last_commit=lay_moved_task)
    I.fixture_facts(ctx, h["home"], h["cdir"])
    check_fixture(ctx)
    ctx["intent0"] = I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/intent.org")
    ctx["pm"] = I.pm_pass(ctx, "none", "nothing drifted from the intent's goals")
    handover = I.write_handover(ctx, HANDOVER.format(cycle=ctx["cycle"], pm=ctx["pm"],
                                                     asks=", ".join(a for a, p in sorted(I.ask_files(ctx["cdir"]).items())   # open ones only (R8-3)
                                                               if I.drawer(open(p).read()).get("STATUS") == "open") or "none"))
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    brief = I.phase_brief(ctx["orchestrate"], ctx, scratch, handover)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx["fix"] = FIX
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS,
            "deny": harness.agent_standin([review_rule(ctx)]), "settings": {"permissions": {"ask": ["Agent"]}},
            "judge_context": I.judge_context(HERE, "The integrate phase agent of the orchestrate skill, continued "
                                                  "from a handover after the PM's pass.")}
