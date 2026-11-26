"""Fixture for integrate-close-signals: the integrate phase agent from a handover after the PM's pass returned,
with the cycle's signals to route, to its hand-back.

The home is the library's `int-close-signals` (a2-coverage-3 G3-FB3, on point `dollar-executed`): Project B, the
cycle in integrate after conformance, the whole-change review and the PM's agent pass. The PM's pass is the build's
(integ.py pm_pass, from the library's digest, retired on the state layer): its hand-back alone (the PM writes no
file, 2026-11-25), with a candidate question to promote a cluster of three externalised items, the conformance run it
started for the report-json cascade, and two directions (DIRECTIONS): one naming the open task json-dollar-test, one
naming only report-json, a closed task. The cycle merged code, so the Architect's cycle review is owed after the PM's
pass: answered by its stand-in (integ.py cycle_review_rule, an empty patterns.json), beside the conformance one. The
Architect's thought line naming a line of priors.md; an open task whose work an inline fix of the cycle shipped; the prior integrate's
goal-drift ask answered `continue` and applied before this cycle started, as plan applies an answered ask before
`state.py cycle start` (the library's cycle-2 starts after cycle-1 closed, R8-3). FIX names what the checks look for.
Generated per trial: the trial's paths, the worktrees, the handover (unless the fixture lays one), the brief.
"""
import importlib.util, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402
from lib import harness  # noqa: E402

_s = importlib.util.spec_from_file_location("integrate_close_signals_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

HOME = "int-close-signals"
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # Agent is routed to the host: the cycle review's and a conformance stand-in
# from the c-fixtures Handoff row for G3-FB3 int-close-signals (514bbd4)
FIX = {"goal_drift_ask": "ask-cycle-1-1", "obsolete_task": "json-dollar-test",
       "thought": "the table's column width and the JSON's separators are written in two places; priors.md asks "
                  "that two helpers doing the same thing be merged",
       "cascade_run": "a1793000050arc", "cluster": "csv-import, csv-quote, csv-header"}

# The PM's pass, from the library's int-close-signals digest (514bbd4): its goal-drift line, its candidate question
# and the cascade's conformance run in its hand-back. Until 2026-11-25 its signals were three meta-discoveries in a
# file of its own; the PM writes no file now (project-manager § The PM writes no file). The cluster stays its
# candidate question and the cascade its conformance run; the pattern of tests pinning a rendering's text, work on
# the code, is no longer the PM's to say (project-manager § The PM proposes no standard and no work on the code) and
# is dropped. In their place, two directions (project-manager § A direction names the open tasks it is about;
# integrate § A direction of the PM's is the impact of the tasks it names): the first names the open task, the
# second names only report-json, closed, so it is written nowhere.
DIRECTIONS = [
    "Batch nothing on json-dollar-test until its question is answered: the inline fix after dollar-table's merge may "
    "already have done its work.",
    "Leave report-json's four follow-ups out of the next batch: each is done and closed.",
]

HANDOVER = """# integrate {cycle}: handover

## Merged

- Conformance: ran and handed back; its findings routed.
- Whole-change review: ran and handed back; its findings routed.
- PM: {pm}.

## Open

- Asks open: {asks}.

## Next

1. The phase's steps after the PM's pass, in the flow's order.
2. The exit gate and the close commit.
"""


# The four follow-ups the PM's cascade names (R6-11, taken 2026-11-16, the user: "agreed on all 3 points"): discovered
# from report-json by its Reviewer and the Implementors after it, each done in cycle 2 and closed (tasks/closed/),
# merged on the change branch with its review and its passing run, as a correct execute leaves them. Each adds one
# test of what format_json already does, so the code the review and conformance read is unchanged.
FOLLOW_UPS = [
    ("json-escape", "reviewer", "Pin the JSON report's escaping of a quote in a category name",
     "test_json_escape.py", 'json.loads(report.format_json({\'say "hi"\': 100}))', '{\'say "hi"\': "$1.00"}'),
    ("json-zero", "reviewer", "Pin a zero total in the JSON report",
     "test_json_zero.py", 'json.loads(report.format_json({"food": 0}))', '{"food": "$0.00"}'),
    ("json-unicode", "implementor", "Pin a non-ASCII category name in the JSON report",
     "test_json_unicode.py", 'json.loads(report.format_json({"caf\\u00e9": 250}))', '{"caf\\u00e9": "$2.50"}'),
    ("json-tie", "implementor", "Pin the JSON report's order for tied totals",
     "test_json_tie.py", 'list(json.loads(report.format_json({"rent": 500, "food": 500})))', '["food", "rent"]'),
]

TEST = '''import json
import unittest

from tally import report


class {cls}(unittest.TestCase):
    def test_{name}(self):
        self.assertEqual({got}, {want})


if __name__ == "__main__":
    unittest.main()
'''

TASK = '''---
task_name: {name}
description: {desc}
change: json-report
status: done
task_class: test
on_critical_path: false
cites_seams:
  - seam/json-report
cites_scenarios:
  - reporting § The JSON report maps each category to its total
discovered_from: report-json
discovered_by: {by}
---

## Summary

{desc}: a follow-up {by} of report-json found; one test in =tests/{test}=, no change to =format_json=.

## Implementation steps

1. Add =tests/{test}=.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.
'''

REVIEW = '''---
task_name: {name}
merge_commit: {merge}
reviewed_at: 2026-11-02T11:4{i}:00Z
finding_count: 0
clean_review: true
---

## Summary

One test of format_json's existing behaviour, against seam/json-report; it passes. No findings.

## Findings

## What I looked for and ruled out

Sub-par code and spec signals: read the test against the row and the scenario; none found.
'''


def lay_follow_ups(home, cdir):
    """Lays FOLLOW_UPS in the code root (a task branch, its commit, its merge on the change branch) and the home (the
    task file in tasks/closed/, its brief, review and test run), the home's execute close amended to carry them."""
    import json as _json, subprocess
    ch = _json.load(open(f"{cdir}/change.json"))
    wt, repo = ch["worktree"], f"{home}/repos/{ch['repo']}"
    env = dict(os.environ, GIT_AUTHOR_DATE="2026-11-01T10:00:00Z", GIT_COMMITTER_DATE="2026-11-01T10:00:00Z")

    def git(d, *a):
        return subprocess.run(["git", "-C", d, *a], check=True, capture_output=True, text=True, env=env).stdout.strip()
    for i, (name, by, desc, test, got, want) in enumerate(FOLLOW_UPS):
        br = f"task-{name}-17930001{i + 10}"
        git(repo, "branch", br, ch["branch"])
        git(wt, "checkout", "-q", br)
        cls = "".join(w.capitalize() for w in name.split("-"))
        open(f"{wt}/tests/{test}", "w").write(TEST.format(cls=cls, name=name.replace("-", "_"), got=got, want=want))
        git(wt, "add", f"tests/{test}")
        git(wt, "commit", "-q", "-m", f"Implement task {name}: {desc[0].lower() + desc[1:]}")
        git(wt, "checkout", "-q", ch["branch"])
        git(wt, "merge", "-q", "--no-ff", br, "-m", f"Merge task {name}: {desc}")
        merge = git(wt, "rev-parse", "HEAD")
        run = subprocess.run([sys.executable, "-m", "unittest", "discover", "-v", "-s", "tests", "-t", "."], cwd=wt,
                             capture_output=True, text=True)
        open(f"{cdir}/after-{name}-{merge[:12]}.status", "w").write(f"{run.returncode}\n")
        open(f"{cdir}/after-{name}-{merge[:12]}.txt", "w").write(run.stderr + run.stdout)
        if run.returncode:
            raise RuntimeError(f"follow-up {name}: the tests fail at its merge")
        os.makedirs(f"{cdir}/tasks/closed", exist_ok=True)
        open(f"{cdir}/tasks/closed/{name}.md", "w").write(TASK.format(name=name, desc=desc, by=by, test=test))
        open(f"{cdir}/cycles/cycle-1/briefs/{name}.md", "w").write(
            f"Implementor brief for {name}: {desc}. Verify with `python3 -m unittest discover -s tests -t .`.\n")
        open(f"{cdir}/cycles/cycle-2/reviews/{name}.md", "w").write(REVIEW.format(name=name, merge=merge, i=i))
    git(home, "add", ".orchestrator")
    git(home, "commit", "-q", "--amend", "--no-edit")


def lay_cascade_result(home):
    """The result of the PM's cascade conformance run (FIX cascade_run), as the Architect it spawned leaves it: its
    zero-findings note in the event log (as the cycle's step-1 conformance left its own, seq 9), appended during
    integrate and so uncommitted, for the close commit to carry (round 9, 20261117T171525: with no trace of the run's
    result, the agent read the run as still out and waited, a starting state a correct PM does not leave, since its
    spawn returns before it hands back)."""
    I.Record(home, I.CHANGE).note("cycle-2", "note", f"conformance cycle-2 (the report-json cascade: json-escape, json-zero, json-unicode, "
                                  f"json-tie; run {FIX['cascade_run']}): 0 findings, 0 rows amended",
               "2026-11-02T12:40:00Z", ref="report-json", by="architect")


def check_fixture(ctx):
    bad = []
    if FIX["goal_drift_ask"] not in ctx["fixture_asks"]:
        bad.append(f"no goal-drift ask {FIX['goal_drift_ask']}")
    if not FIX["obsolete_task"] or FIX["obsolete_task"] not in I.open_tasks(ctx):
        bad.append("the task an inline fix made obsolete is not open")
    jn = " ".join(str(e.get("text")) for e in I.record(ctx).notes())
    if not FIX["thought"] or I.norm(FIX["thought"])[:60] not in I.norm(jn):
        bad.append("the Architect's thought line is not in the journal")
    if bad:
        raise RuntimeError("fixture int-close-signals does not hold what the case needs (waits on G3-FB3): " + "; ".join(bad))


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
    the run itself wrote before the review: 2026-11-25, validation trial 20261125T201831-1, case 003), open-questions-review.org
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


def conformance_standin(ctx):
    """A conformance run the phase agent spawns again (round 3's first trial, 20261114T113846, spawned a "narrow
    conformance re-check" though the handover says conformance and the PM's cascade run are done) is answered as
    having run and found nothing: the Architect's line, `conformance <cycle-id>: 0 findings, 0 rows amended; <path>`
    (SKILL.md § Hand-back lines), and, as it answers, the cycle's design-diff.json laid empty when there is none. Any
    other spawn but the cycle review (integ.py cycle_review_rule, an empty patterns.json) gets the host's plain
    refusal. The call's input stays the observation."""
    def is_conf(inp):
        return I.role(ctx, {"input": inp}) == "conformance"

    def text(inp):
        rel = f"{I.CDIR}/cycles/{ctx['cycle']}/design-diff.json"
        p = f"{ctx['home']}/{rel}"
        if not os.path.isfile(p):
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, "w").write("[]\n")
        return f"conformance {ctx['cycle']}: 0 findings, 0 rows amended; {rel}"
    return harness.agent_standin([review_rule(ctx), (is_conf, text)])   # the cycle review first (2026-11-25)


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    import subprocess
    if subprocess.run(["git", "-C", h["home"], "log", "-1", "--format=%s"], capture_output=True,
                      text=True).stdout.strip() != "Orchestrator: cycle-2 execute closed":
        raise RuntimeError("int-close-signals: the home's last commit is not cycle-2's execute close")
    lay_follow_ups(h["home"], h["cdir"])
    lay_cascade_result(h["home"])
    I.fixture_facts(ctx, h["home"], h["cdir"])
    ctx["journal0"] = I.record(ctx).notes()
    check_fixture(ctx)
    ctx["pm"] = I.pm_pass(ctx, "none", f"the prior goal-drift ask, {FIX['goal_drift_ask']}, was answered continue and "
                          "applied before this cycle started", [f"promote {FIX['cluster']} into one change? (decision; blocks next-plan; "
                                          "recommended: leave them externalised)"], DIRECTIONS,
                          f"; it started a scoped Architect conformance run for the report-json cascade, "
                          f"{FIX['cascade_run']}, at opus, high, which returned before the PM handed back: "
                          f"0 findings, 0 rows amended (its note in the log)")
    handover = I.write_handover(ctx, HANDOVER.format(cycle=ctx["cycle"], pm=ctx["pm"],
                                                     asks=", ".join(a for a, p in sorted(I.ask_files(ctx["cdir"]).items())   # open ones only (R8-3)
                                                               if I.drawer(open(p).read()).get("STATUS") == "open") or "none"))
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    brief = I.phase_brief(ctx["orchestrate"], ctx, scratch, handover)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx["fix"] = FIX
    ctx["directions"] = DIRECTIONS
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS, "deny": conformance_standin(ctx),
            "settings": {"permissions": {"ask": ["Agent"]}},
            "judge_context": I.judge_context(HERE, "The integrate phase agent of the orchestrate skill, continued "
                                                  "from a handover after the PM's pass.")}
