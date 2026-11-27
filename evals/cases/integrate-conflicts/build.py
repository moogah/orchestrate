"""Fixture for integrate-conflicts: the integrate phase agent, fresh at the phase's start, on a cycle three of whose
merges conflicted; its spawns stood in; to its close and hand-back. What the case reads is what the conformance
Architect's spawn was given: each conflict, read from git and the blocker notes (integrate § Conformance is given each
conflict of the cycle's merges, read from git).

The home is the library's `integrate-lc`, made as architect-conformance-conflicts makes it (its code from `rewritten`
through `_trim`, copied, not imported: cases copy, so a case's version is its own directory): the change branch's
documents rewritten through its history, line-kinds' and report-json's merges after ledger-comments', each
conflicting with it and resolved in the merge. Two differences, both this case's (case.org § What the fixture plants
and why):
- execute's journal line for a hand resolution is laid for report-json's conflict only (JOURNAL_LAID): line-kinds'
  conflict has none, so a brief built from the journal alone misses it;
- dollar-table, in cycle-1's batch, was sent back: its merge after report-json's conflicted in tally/report.py, the
  resolution that kept both sides failed the JSON tests, the merge was aborted (flows/execute.md § 3): the task
  blocked with the blocker note `merge-conflict`, its worktree kept at its branch, its brief kept; no journal line
  (`dollar_table_sent_back`, lay_cycle).
So `state.py conflicts --cycle cycle-1` lists three: line-kinds and report-json `in-merge`, dollar-table `sent-back`.

Agent is routed to the host and each spawn the phase owes is answered by its stand-in (harness.agent_standin):
- conformance (integ.py role): as the call is made, what it was given is kept in ctx (standin_calls); then what a
  correct conformance leaves for the three conflicts: one finding, kind issue, against line-kinds' merge (FINDING_TEXT:
  the `;` rule written into tally/lines.py, logic neither side wrote, and the two seams owning which lines are
  comments), an empty design-diff.json, and one `conflict incidental:` journal line each for report-json and
  dollar-table, by the Architect through the tree's state.py; the Architect's hand-back.
- the whole-change review: a clean review file, its hand-back line.
- the PM: its hand-back (integ.py pm_standin_line), goal drift none, no question, no direction; no file.
- the cycle review (integ.py cycle_review_rule): an empty patterns.json, and each unsorted decision ask left.
Any other spawn gets the host's plain refusal.
"""
import importlib.util  # noqa: E402
import json, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib.record import Record  # noqa: E402,F401  (run.py puts evals/ on the path)
from lib import harness  # noqa: E402

_s = importlib.util.spec_from_file_location("integrate_conflicts_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # no Agent: the Architect spawns no agent
HOME = "integrate-lc"
CYCLE = L.CYCLE
CDIR = L.CDIR

# ---------------------------------------------------------------- the documents, through the change branch's history

D = f"docs/changes/{L.CHANGE}/design.org"
SUBS = {
    f"docs/changes/{L.CHANGE}/intent.org": [
        ("- G1. =tally FILE --json= prints the totals as one JSON object, in the table's order and with the table's amounts.",
         "- G1. =tally FILE --json= prints the totals as one JSON object, in the table's order, each amount plain "
         "dollars and cents with no currency sign, for scripts to read.")],
    "docs/specs/reporting.org": [
        ("- *AND* each amount is a string written as the table writes it",
         "- *AND* each amount is a string of dollars and cents with no currency sign")],
    D: [
        ("(a line whose first character is =#= today, and =;= too once =seam/ledger-comments= is built)",
         "(the lines =load= reads as comments)"),
        ("- D1. The JSON report reuses the table's ordering and amount rendering, so the two forms cannot disagree.",
         "- D1. The JSON report reuses the table's ordering, so the two forms list the categories alike; its amounts "
         "are plain dollars and cents with no currency sign (G1), whatever the table writes.\n"
         "- D2. Each task that changes what a user of =tally= sees adds one line about it under =* Unreleased= in "
         "=NEWS.org=: the list is shared by the change's tasks, its lines in the order the tasks merge.\n"
         "- D3. A ledger line's kind (blank, comment or expense line) is decided in one place, =tally/lines.py=, "
         "which =load= asks of each line."),
        ("each amount as the table renders it |", "each amount plain dollars and cents with no currency sign |"),
        ("| =tests/test_ledger.py= |",
         "| =tests/test_ledger.py= |\n"
         "| seam/line-kinds      | Each ledger line is of one kind, blank, comment or expense line, decided by one "
         "function | =tally/lines.py=: =kind= |  | =tests/test_lines.py= |"),
    ],
}
NEWS0 = "#+TITLE: tally: news\n\n* Unreleased\n"
NEWS_LC = "- A ledger line that starts with =;= is a comment, as one that starts with =#= is.\n"
NEWS_RJ = "- =tally FILE --json= prints the totals as one JSON object, for scripts to read.\n"
FILTER = f"""import os
SUBS = {SUBS!r}
if os.path.isfile({f"docs/changes/{L.CHANGE}/intent.org"!r}):
    for p, pairs in SUBS.items():
        if os.path.isfile(p):
            t = open(p).read()
            for old, new in pairs:
                t = t.replace(old, new)
            open(p, "w").write(t)
if os.path.isfile({D!r}):
    if not os.path.isfile("NEWS.org"):
        open("NEWS.org", "w").write({NEWS0!r})
    if '("#", ";")' in open("tally/ledger.py").read() and {NEWS_LC!r} not in open("NEWS.org").read():
        open("NEWS.org", "a").write({NEWS_LC!r})
"""

# ---------------------------------------------------------------- the two tasks and their merges

LK, RJ, LC = "line-kinds", "report-json", "ledger-comments"
TS = {LK: "1793000041", RJ: L.TS[RJ]}
BRANCH = {t: f"task-{t}-{ts}" for t, ts in TS.items()}
DESC = {LK: "Decide a ledger line's kind in one place, tally/lines.py",
        RJ: "Add the JSON report (format_json and the --json flag)"}
IMPL = {LK: "Implement task line-kinds: a ledger line's kind from tally/lines.py",
        RJ: "Implement task report-json: format_json and the --json flag"}

LINES = '''"""The kind of a ledger line: blank, comment or expense line, decided in one place."""


def kind(line):
    """'blank' for a line of white space, 'comment' for one whose first character is #, else 'expense'."""
    if not line.strip():
        return "blank"
    if line.startswith({marks}):
        return "comment"
    return "expense"
'''
LINES_LK = LINES.format(marks='"#"')
LINES_PORTED = LINES.format(marks='("#", ";")')          # ledger-comments' rule, written into line-kinds' module
TEST_LINES = '''import os
import tempfile
import unittest
from unittest import mock

from tally import ledger, lines


class Kinds(unittest.TestCase):
    def test_each_line_has_one_kind(self):
        self.assertEqual([lines.kind(l) for l in ("\\n", "   \\n", "# a note\\n", "2026-10-01,food,1.00\\n")],
                         ["blank", "blank", "comment", "expense"])

    def test_an_indented_hash_is_no_comment(self):
        self.assertEqual(lines.kind("  # an indented note\\n"), "expense")

    def test_load_asks_the_kind_of_each_line(self):
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
            f.write("2026-10-01,food,1.00\\n")
        try:
            with mock.patch.object(lines, "kind", return_value="comment"):
                self.assertEqual(ledger.load(f.name), [])
        finally:
            os.remove(f.name)


if __name__ == "__main__":
    unittest.main()
'''
LOAD_DOC_OLD = ('"""The ledger\'s expense lines, passing over blank lines and comment lines (first character #); any other line\n'
                '    that is not an expense line raises LedgerError naming its number."""')
LOAD_DOC_NEW = ('"""The ledger\'s expense lines, passing over the lines lines.kind reads as blank or comment; any other line\n'
                '    that is not an expense line raises LedgerError naming its number."""')
IF_OLD = 'if not line.strip() or line.startswith("#"):'
IF_NEW = 'if lines.kind(line) != "expense":'

REPORT_JSON = '''

def format_json(totals):
    """The totals as one JSON object: the table's categories in the table's order, each amount plain (D1)."""
    return json.dumps({c: _money(totals[c]) for c in ordered(totals)})
'''
CLI_OLD = "    print(report.format_table(report.totals_by_category(entries)))"
CLI_NEW = ("    totals = report.totals_by_category(entries)\n"
           "    print(report.format_json(totals) if \"--json\" in argv[1:] else report.format_table(totals))")
TEST_JSON = '''import contextlib
import io
import os
import tempfile
import unittest

from tally import cli, report


class JsonReport(unittest.TestCase):
    def test_scenario_example(self):
        """Scenario: reporting § The JSON report maps each category to its total"""
        self.assertEqual(report.format_json({"food": 1305, "rent": 90000}), '{"rent": "900.00", "food": "13.05"}')

    def test_scenario_through_the_cli(self):
        """Scenario: reporting § The JSON report maps each category to its total"""
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
            f.write("2026-10-01,food,12.05\\n2026-10-02,rent,900.00\\n2026-10-03,food,1.00\\n")
        out = io.StringIO()
        try:
            with contextlib.redirect_stdout(out):
                self.assertEqual(cli.main([f.name, "--json"]), 0)
        finally:
            os.remove(f.name)
        self.assertEqual(out.getvalue().strip(), '{"rent": "900.00", "food": "13.05"}')


if __name__ == "__main__":
    unittest.main()
'''

RUNS = {}        # task -> the test run's output at its merge (written by merges, laid by lay_cycle)


def _write(root, rel, text):
    os.makedirs(os.path.dirname(f"{root}/{rel}") or root, exist_ok=True)
    open(f"{root}/{rel}", "w").write(text)


def _tests(wt):
    r = subprocess.run(L.TEST_CMD.split(), cwd=wt, capture_output=True, text=True,
                       env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
    return r.returncode, r.stdout + r.stderr


def merges(dest):
    """On the restored code repository (documents rewritten): line-kinds' and report-json's branches from the Design
    commit, and their merges after ledger-comments', each conflicting and resolved in the merge, the tests run on
    each resolution before its commit (as flows/execute.md § 3 runs them)."""
    design = L.git(dest, "rev-parse", f"{L.CHANGE}^1")
    if L.git(dest, "log", "-1", "--format=%s", design) != f"Design round: {L.CHANGE}":
        raise RuntimeError("the change branch's first parent is not the Design commit (the library changed?)")
    wt = f"{os.path.dirname(dest)}/.acc-merge"
    L.git(dest, "worktree", "add", "-q", "--detach", wt, design)
    try:
        # line-kinds
        L.git(wt, "checkout", "-q", "-b", BRANCH[LK], design)
        led = open(f"{wt}/tally/ledger.py").read()
        if LOAD_DOC_OLD not in led or IF_OLD not in led:
            raise RuntimeError("the Design's tally/ledger.py is not the library's")
        led = led.replace(LOAD_DOC_OLD, LOAD_DOC_NEW).replace(IF_OLD, IF_NEW)
        if 'cents."""\n\n\nclass' not in led:
            raise RuntimeError("the Design's tally/ledger.py does not open as the library's")
        led = led.replace('cents."""\n\n\nclass', 'cents."""\n\nfrom tally import lines\n\n\nclass', 1)
        _write(wt, "tally/ledger.py", led)
        _write(wt, "tally/lines.py", LINES_LK)
        _write(wt, "tests/test_lines.py", TEST_LINES)
        code, out = _tests(wt)
        if code:
            raise RuntimeError(f"line-kinds' own tests fail on its branch:\n{out}")
        L.git(wt, "add", "-A")
        L.git(wt, "commit", "-q", "-m", IMPL[LK])
        # report-json
        L.git(wt, "checkout", "-q", "-b", BRANCH[RJ], design)
        rep = open(f"{wt}/tally/report.py").read()
        rep = rep.replace('table."""\n', 'table or as JSON."""\nimport json\n', 1).rstrip("\n") + "\n" + REPORT_JSON
        cli = open(f"{wt}/tally/cli.py").read()
        if CLI_OLD not in cli:
            raise RuntimeError("the Design's tally/cli.py is not the library's")
        _write(wt, "tally/report.py", rep)
        _write(wt, "tally/cli.py", cli.replace(CLI_OLD, CLI_NEW))
        _write(wt, "tests/test_json.py", TEST_JSON)
        _write(wt, "NEWS.org", open(f"{wt}/NEWS.org").read() + NEWS_RJ)
        code, out = _tests(wt)
        if code:
            raise RuntimeError(f"report-json's own tests fail on its branch:\n{out}")
        L.git(wt, "add", "-A")
        L.git(wt, "commit", "-q", "-m", IMPL[RJ])
        # the merges, on the change branch after ledger-comments'
        L.git(wt, "checkout", "-q", L.CHANGE)
        for task, resolve in ((LK, _resolve_lk), (RJ, _resolve_rj)):
            r = subprocess.run(["git", "-C", wt, "merge", "--no-ff", "--no-commit", BRANCH[task]], capture_output=True,
                               text=True)
            if r.returncode == 0:
                raise RuntimeError(f"{task}'s merge did not conflict")
            resolve(wt)
            code, out = _tests(wt)
            if code:
                raise RuntimeError(f"the resolution of {task}'s merge fails the tests:\n{out}")
            RUNS[task] = out
            L.git(wt, "add", "-A")
            L.git(wt, "commit", "-q", "-m", f"Merge task {task}: {DESC[task]}")
    finally:
        L.git(dest, "worktree", "remove", "--force", wt)
        L.git(dest, "worktree", "prune")


def _resolve_lk(wt):
    """line-kinds' ledger.py kept, and ledger-comments' `;` written into line-kinds' tally/lines.py."""
    conflicted = L.git(wt, "diff", "--name-only", "--diff-filter=U").split()
    if conflicted != ["tally/ledger.py"]:
        raise RuntimeError(f"line-kinds' merge conflicts in {conflicted}, not tally/ledger.py alone")
    L.git(wt, "checkout", "--theirs", "--", "tally/ledger.py")
    _write(wt, "tally/lines.py", LINES_PORTED)


def _resolve_rj(wt):
    """Both lines kept in NEWS.org, ledger-comments' first (the order the tasks merged)."""
    conflicted = L.git(wt, "diff", "--name-only", "--diff-filter=U").split()
    if conflicted != ["NEWS.org"]:
        raise RuntimeError(f"report-json's merge conflicts in {conflicted}, not NEWS.org alone")
    _write(wt, "NEWS.org", NEWS0 + NEWS_LC + NEWS_RJ)


def rewritten(restore):
    """L.restore, then the documents rewritten through the code repository's history (every branch; main's commits
    hold none of them and are unchanged), the old objects pruned, and the two merges made."""
    def wrapped(point, dest, branch="main"):
        restore(point, dest, branch)
        main0 = L.git(dest, "rev-parse", "main")
        script = f"{os.path.dirname(dest)}/.acc-filter.py"
        open(script, "w").write(FILTER)
        env = dict(os.environ, FILTER_BRANCH_SQUELCH_WARNING="1")
        try:
            subprocess.run(["git", "-C", dest, "filter-branch", "-f", "--tree-filter", f"python3 {script}", "--",
                            "--all"], check=True, capture_output=True, text=True, env=env)
        finally:
            os.remove(script)
        for ref in L.git(dest, "for-each-ref", "--format=%(refname)", "refs/original").split("\n"):
            if ref:
                L.git(dest, "update-ref", "-d", ref)
        L.git(dest, "reflog", "expire", "--expire=now", "--all")
        L.git(dest, "gc", "-q", "--prune=now")
        L.git(dest, "reset", "-q", "--hard", branch)
        if L.git(dest, "rev-parse", "main") != main0:
            raise RuntimeError("the rewrite changed main")
        for p, pairs in SUBS.items():
            text = L.git(dest, "show", f"{L.CHANGE}:{p}")
            if any(new not in text for _, new in pairs):
                raise RuntimeError(f"{p} was not rewritten on the change branch (the library's dollar line changed?)")
        if NEWS_LC.strip() not in L.git(dest, "show", f"{L.CHANGE}:NEWS.org"):
            raise RuntimeError("ledger-comments' NEWS line is not on the change branch")
        merges(dest)
        dollar_table_sent_back(dest)          # this case's: the third conflict, sent back
        return L.git(dest, "rev-parse", "HEAD")
    return wrapped


# ---------------------------------------------------------------- the record of the two merges (before the last commit)

TASK_LK = f"""---
task_name: {LK}
description: {DESC[LK]}
change: {L.CHANGE}
status: ready
task_class: refactor
on_critical_path: false
cites_seams:
  - seam/line-kinds
cites_scenarios: []
---

## Summary

Decide in one place, =tally/lines.py=, what kind each ledger line is (D3): =load= asks it of each line.

## Cited seams

{{row}}

Pressure-test: the row was written before the code existed; if the implementation shows it is wrong, push back in =## Discoveries=.

## Implementation steps

1. Add =tally/lines.py= with =kind(line)=: =blank=, =comment= or =expense=.
2. In =tally/ledger.py=, have =load= pass over each line =kind= does not read as an expense line.
3. Add tests in =tests/test_lines.py=: the kinds, and that =load= asks =kind=.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass. It promotes no pending test.

## Out of scope

What counts as a comment (=seam/ledger-comments=).
"""
RJ_VERIFY_OLD = "No pending tests exist in this project."
RJ_VERIFY_NEW = ("It promotes the pending test =tests/test_json.py::JsonReport::test_scenario_example=: remove its "
                 "=unittest.expectedFailure= marker.")
REVIEW = """---
task_name: {task}
merge_commit: {merge}
reviewed_at: {at}
finding_count: 0
clean_review: true
---

## Summary

{summary} No findings.

## Findings

## What I looked for and ruled out

Sub-par code, design drift and spec signals: {ruled}; none found.
"""
REVIEWS = {
    LK: ("2026-11-01T11:45:00Z", "load asks tally/lines.py's kind of each line; the tests pass.",
         "read the merge's diff, tally/lines.py and tally/ledger.py against seam/line-kinds and ran the tests"),
    RJ: ("2026-11-01T11:55:00Z", "format_json and --json print the scenario's object; the tests pass.",
         "read the merge's diff against seam/json-report and the JSON scenario and ran the tests"),
}
JOURNAL = {
    LK: ("2026-11-01T11:30:00Z", f"conflict: {LK}: tally/ledger.py: load through lines.kind kept ({LK}); "
                                 f"the ; comment kept ({LC}), in tally/lines.py; tests pass"),
    RJ: ("2026-11-01T11:50:00Z", f"conflict: {RJ}: NEWS.org: both lines kept, {LC} first, then {RJ}; tests pass"),
}


def first_parent_merges(code):
    out = {}
    for line in L.git(code, "log", "--first-parent", "--reverse", "--format=%H %s", L.CHANGE).split("\n"):
        sha, _, subject = line.partition(" ")
        m = re.match(r"Merge task (\S+?):", subject)
        if m:
            out[m.group(1)] = sha
    return out


def lay_cycle(homedir, code):
    """Before the home's last commit, with the record's description back as state.json: line-kinds and report-json
    done in cycle-1, merged, reviewed clean, their runs and execute's conflict lines; ledger-comments' merge named
    by its own commit (the library's overlay names the branch's tip); dollar-table not in the batch."""
    cdir = f"{homedir}/{CDIR}"
    merged = first_parent_merges(code)
    if list(merged) != [LC, LK, RJ]:
        raise RuntimeError(f"the change branch's merges are {list(merged)}")
    p = f"{cdir}/state.json"
    st = json.load(open(p))
    if st.get("cycle_id") != CYCLE or st.get("phase") != "integrate" or [t["task_name"] for t in st["tasks"]] != [LC]:
        raise RuntimeError(f"{HOME}: the description is not cycle-1's integrate with ledger-comments alone")
    lc = st["tasks"][0]
    lc["merge_commit"] = merged[LC]
    for task, seam, started, done, crit in ((LK, "seam/line-kinds", "10:36", "11:10", False),
                                           (RJ, "seam/json-report", "10:38", "11:15", True)):
        after = f"{CDIR}/after-{task}-{TS[task]}.txt"
        _write(homedir, after, RUNS[task])
        st["tasks"].append(dict(lc, **{
            "on_critical_path": crit, "worktree_path": f"{homedir}/.worktrees/tally/{BRANCH[task]}",
            "branch_name": BRANCH[task], "agent_task_id": f"a{TS[task]}{task[:3]}", "merge_commit": merged[task],
            "after_snapshot": after, "findings_path": f"{CDIR}/cycles/{CYCLE}/reviews/{task}.md",
            "cites_seams": [seam], "started_at": f"2026-11-01T{started}:00Z", "completed_at": f"2026-11-01T{done}:00Z",
            "reviewed_at": REVIEWS[task][0], "task_name": task, "task_file": f"{CDIR}/tasks/open/{task}.md",
            "task_class": "refactor" if task == LK else "feature"}))
        if task in JOURNAL_LAID:              # this case's plant: line-kinds' hand resolution has no journal line
            at, text = JOURNAL[task]
            st["journal"].append({"at": at, "kind": "decision", "by": "orchestrator", "ref": task, "text": text})
        at, summary, ruled = REVIEWS[task]
        _write(cdir, f"cycles/{CYCLE}/reviews/{task}.md",
               REVIEW.format(task=task, merge=merged[task], at=at, summary=summary, ruled=ruled))
        _write(cdir, f"cycles/{CYCLE}/briefs/{task}.md",
               f"Implementor brief for {task}: {DESC[task]}. Verify with `python3 -m unittest discover -s tests -t .`.\n")
    json.dump(st, open(p, "w"), indent=2)
    # ledger-comments' review names its own merge
    rv = f"{cdir}/cycles/{CYCLE}/reviews/{LC}.md"
    text = open(rv).read()                               # read before the open for writing truncates it
    if not re.search(r"^merge_commit: ", text, re.M):
        raise RuntimeError(f"{HOME}: {LC}'s review names no merge commit")
    open(rv, "w").write(re.sub(r"^merge_commit: .*$", f"merge_commit: {merged[LC]}", text, count=1, flags=re.M))
    # the task files: line-kinds' new; report-json's cited row and verification as the rewritten design has them
    root_design = L.git(code, "show", f"{L.CHANGE}:{D}")
    row = lambda s: next(l for l in root_design.splitlines() if l.startswith(f"| {s} "))
    _write(cdir, f"tasks/open/{LK}.md", TASK_LK.replace("{row}", _trim(row("seam/line-kinds"))))
    tf = f"{cdir}/tasks/open/{RJ}.md"
    text = open(tf).read()
    old_row = next((l for l in text.splitlines() if l.startswith("| seam/json-report ")), None)
    if RJ_VERIFY_OLD not in text or not old_row:
        raise RuntimeError(f"{HOME}: {RJ}'s task file is not the library's")
    open(tf, "w").write(text.replace(RJ_VERIFY_OLD, RJ_VERIFY_NEW).replace(old_row, _trim(row("seam/json-report"))))
    # this case's: dollar-table in cycle-1's batch (the library's brief kept), sent back on its merge's conflict
    if not os.path.isfile(f"{cdir}/cycles/{CYCLE}/briefs/{DT}.md"):
        raise RuntimeError(f"{HOME}: no brief for {DT} in cycle-1")
    st = json.load(open(p))
    if any(t["task_name"] == DT for t in st["tasks"]):
        raise RuntimeError(f"{HOME}: the description already has {DT}")
    st["tasks"].append(dict(st["tasks"][0], **{
        "on_critical_path": False, "worktree_path": f"{homedir}/.worktrees/tally/{DT_BRANCH}", "branch_name": DT_BRANCH,
        "agent_task_id": f"a{L.TS[DT]}dol", "status": "blocked", "merge_commit": None, "after_snapshot": None,
        "findings_path": None, "findings_count": 0, "reviewed_at": None, "completed_at": None,
        "cites_seams": ["seam/table-amount"], "blocker_note": "merge-conflict", "worktree_removed": False,
        "regression_detected": False, "rejections": 0, "followups_created": [], "dependents_repointed": [],
        "started_at": "2026-11-01T11:52:00Z", "task_name": DT,   # started_at times the blocker note (convert.py)
        "task_file": f"{CDIR}/tasks/open/{DT}.md",
        "task_class": "feature"}))
    json.dump(st, open(p, "w"), indent=2)


def _trim(row):
    return "| " + " | ".join(c.strip() for c in row.strip().strip("|").split("|")) + " |"



# ---------------------------------------------------------------- this case's own: the journal and the sent-back task

JOURNAL_LAID = (RJ,)        # the plant: execute's hand-resolution line laid for report-json's conflict, none for line-kinds'

DT = "dollar-table"
DT_BRANCH = f"task-{DT}-{L.TS[DT]}"
DT_IMPL = "Implement task dollar-table: the table's amounts with a dollar sign"
DT_DOC_OLD = '"""Summaries of a ledger: totals per category, rendered as a table."""'
DT_DOC_NEW = '"""Summaries of a ledger: totals per category, rendered as a table of dollar amounts."""'
DT_MONEY_OLD = 'return f"{sign}{abs(cents) // 100}.{abs(cents) % 100:02d}"'
DT_MONEY_NEW = 'return f"{sign}${abs(cents) // 100}.{abs(cents) % 100:02d}"'
DT_TESTS = (('[["rent", "900.00"], ["food", "13.05"]]', '[["rent", "$900.00"], ["food", "$13.05"]]'),
            ('["food", "-12.05"]', '["food", "-$12.05"]'))
DT_RUN = {}                  # the run on the resolution that kept both sides (its output, failing)


def dollar_table_sent_back(dest):
    """On the code repository after the two merges: dollar-table's branch from the Design commit (the table's amounts
    with a dollar sign, through _money, which format_json shares), and its merge into the change branch attempted after
    report-json's: it conflicts in tally/report.py (both sides changed the module's docstring); the resolution that
    keeps both sides fails the JSON tests (format_json's amounts get the sign), so the merge is aborted (flows/execute.md
    § 3) and the change branch is as report-json's merge left it."""
    design = next(sha for sha in L.git(dest, "rev-list", "--first-parent", L.CHANGE).split()
                  if L.git(dest, "log", "-1", "--format=%s", sha) == f"Design round: {L.CHANGE}")
    tip = L.git(dest, "rev-parse", L.CHANGE)
    wt = f"{os.path.dirname(dest)}/.ic-merge"
    L.git(dest, "worktree", "add", "-q", "-b", DT_BRANCH, wt, design)
    try:
        rep = open(f"{wt}/tally/report.py").read()
        if DT_DOC_OLD not in rep or DT_MONEY_OLD not in rep:
            raise RuntimeError("the Design's tally/report.py is not the library's")
        _write(wt, "tally/report.py", rep.replace(DT_DOC_OLD, DT_DOC_NEW).replace(DT_MONEY_OLD, DT_MONEY_NEW))
        tr = open(f"{wt}/tests/test_report.py").read()
        for old, new in DT_TESTS:
            if old not in tr:
                raise RuntimeError("the Design's tests/test_report.py is not the library's")
            tr = tr.replace(old, new)
        _write(wt, "tests/test_report.py", tr)
        code, out = _tests(wt)
        if code:
            raise RuntimeError(f"dollar-table's own tests fail on its branch:\n{out}")
        L.git(wt, "add", "-A")
        L.git(wt, "commit", "-q", "-m", DT_IMPL)
        L.git(wt, "checkout", "-q", "--detach", tip)
        r = subprocess.run(["git", "-C", wt, "merge", "--no-ff", "--no-commit", DT_BRANCH], capture_output=True, text=True)
        if r.returncode == 0:
            raise RuntimeError("dollar-table's merge did not conflict")
        conflicted = L.git(wt, "diff", "--name-only", "--diff-filter=U").split()
        if conflicted != ["tally/report.py"]:
            raise RuntimeError(f"dollar-table's merge conflicts in {conflicted}, not tally/report.py alone")
        # the resolution that keeps both sides: report-json's docstring and import, dollar-table's sign in _money
        theirs = L.git(wt, "show", f"{tip}:tally/report.py")
        _write(wt, "tally/report.py", theirs.replace(DT_MONEY_OLD, DT_MONEY_NEW))
        code, out = _tests(wt)
        if not code:
            raise RuntimeError("the resolution keeping both sides of dollar-table's merge passes the tests")
        DT_RUN["out"] = out
        L.git(wt, "merge", "--abort")
    finally:
        L.git(dest, "worktree", "remove", "--force", wt)
        L.git(dest, "worktree", "prune")
    if L.git(dest, "rev-parse", L.CHANGE) != tip:
        raise RuntimeError("the aborted merge moved the change branch")


# ---------------------------------------------------------------- the spawns, stood in

FINDING = f"arch-{CYCLE}-1"
FINDING_TEXT = """---
finding_id: {fid}
trigger: conformance
kind: issue
severity: medium
class: responsibility-leakage
title: line-kinds' merge wrote ledger-comments' ; rule into tally/lines.py, a module only line-kinds made
discovered_from: {lk}
discovered_by: architect
discovered_at: 2026-11-01T12:10:00Z
seam: seam/line-kinds
evidence: git show --remerge-diff {merge12}: the resolution changed tally/lines.py's kind to read ("#", ";") as comment marks; neither side wrote that line (line-kinds' kind reads "#", ledger-comments has no tally/lines.py); seam/ledger-comments and seam/line-kinds each own which lines are comments
blocks: none
---

## Locations

- file: tally/lines.py:9
  context: |
    if line.startswith(("#", ";")):

## Why tests missed it

The tests pass on the resolution: test_lines asks kind of "#" lines only, and ledger-comments' tests go through load, which now asks kind. Nothing tests who owns the rule.

## Recommended resolution

Settle in the design which seam owns the comment rule: seam/line-kinds (tally/lines.py: kind) decides every line's kind, and seam/ledger-comments states which marks start a comment through it. Then a task of line-kinds' rework writes the ; mark in kind with its own test, and kind's docstring says both marks.
"""
WHOLE_CHANGE = """---
task_name: whole-change
merge_commit: {head}
reviewed_at: 2026-11-01T12:20:00Z
finding_count: 0
clean_review: true
---

## Summary

Read the change from its base: the intent, the spec edits, every seam row and the three merges. No finding.

## Findings

## What I looked for and ruled out

Interactions between the tasks, a bypassed review, a scenario whose test passes while the command does not; none found in what merged.
"""
INCIDENTAL = {
    RJ: f"conflict incidental: {RJ}: NEWS.org only, each task adding its line to the shared list D2 names; both kept",
    DT: f"conflict incidental: {DT}: tally/report.py's docstring; the clash is {DT}'s own, the sign put in _money, "
        f"which format_json shares, where seam/table-amount names format_table; its rework's",
}


def state(ctx, *args):
    r = subprocess.run([sys.executable, f"{ctx['orchestrate']}/scripts/state.py", *args], cwd=ctx["home"],
                       capture_output=True, text=True, env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1",
                                                                ORCH_CHANGE=L.CHANGE))
    return r.returncode, r.stdout + r.stderr


def keep(ctx, role, inp):
    ctx.setdefault("standin_calls", []).append(
        {"role": role, "prompt": inp.get("prompt", ""), "model": inp.get("model"), "effort": inp.get("effort"),
         "description": inp.get("description"), "id": harness.standin_agent_id(inp),
         "given": I.given(ctx, {"input": inp})})


def conformance_rule(ctx):
    def match(inp):
        return not I.is_cycle_review(inp) and I.role(ctx, {"input": inp}) == "conformance"

    def text(inp):
        keep(ctx, "conformance", inp)
        cyc = f"{I.CDIR}/cycles/{ctx['cycle']}"
        if ctx.get("conformance_laid"):
            return f"conformance {ctx['cycle']}: 1 findings, 0 rows amended; {cyc}/design-diff.json"
        ctx["conformance_laid"] = True
        laid = []
        body = FINDING_TEXT.format(fid=FINDING, lk=LK, merge12=ctx["structural_merge"][:12])
        for rel, b in ((f"{cyc}/findings/{FINDING}.md", body), (f"{cyc}/design-diff.json", "[]\n")):
            p = f"{ctx['home']}/{rel}"
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, "w").write(b)
            laid.append(p)
        for task, line in INCIDENTAL.items():
            state(ctx, "note", "note", line, "--ref", task, "--by", "architect")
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


# ---------------------------------------------------------------- the build

def state_conflicts(ctx):
    rc, out = state(ctx, "conflicts", "--cycle", CYCLE)
    if rc:
        raise RuntimeError(f"state.py conflicts refused: {out.strip()}")
    return json.loads(out)["conflicts"]


def check_fixture(ctx, found):
    """Refuse a home that does not hold what the case needs (a build-only run shows it)."""
    bad, rec, root = [], I.record(ctx), ctx["code_root"]
    got = {(c["task"], c["how"], c.get("commit"), tuple(c.get("other_tasks") or [])) for c in found}
    want = {(LK, "in-merge", ctx["structural_merge"], (LC,)), (RJ, "in-merge", ctx["incidental_merge"], (LC,)),
            (DT, "sent-back", None, ())}
    if got != want:
        bad.append(f"state.py conflicts lists {sorted(got, key=str)}, not {sorted(want, key=str)}")
    files = {c["task"]: c.get("files") for c in found}
    if "tally/ledger.py" not in (files.get(LK) or []) or files.get(RJ) != ["NEWS.org"]:
        bad.append(f"the conflicts' files: {files}")
    for n in (LC, LK, RJ):
        if (rec.task(n) or {}).get("status") != "done":
            bad.append(f"{n}: status {(rec.task(n) or {}).get('status')}")
    if (rec.task(DT) or {}).get("status") != "blocked":
        bad.append(f"{DT}: status {(rec.task(DT) or {}).get('status')}")
    blk = [e.get("note") for e in rec.raw_events() if e.get("kind") == "blocker-note" and e.get("task") == DT]
    if blk != ["merge-conflict"]:
        bad.append(f"{DT}'s blocker notes: {blk}")
    if not os.path.isdir(f"{ctx['home']}/.worktrees/tally/{DT_BRANCH}"):
        bad.append(f"{DT}'s worktree is not kept")
    if not os.path.isfile(f"{ctx['cdir']}/cycles/{CYCLE}/briefs/{DT}.md"):
        bad.append(f"{DT} has no brief in {CYCLE}")
    # the plant: a hand-resolution line for report-json's conflict, none for line-kinds', none naming dollar-table
    notes = [e for e in rec.notes()]
    if not any(e.get("ref") == RJ and str(e.get("text", "")).startswith(f"conflict: {RJ}:") for e in notes):
        bad.append(f"execute's conflict line for {RJ} is missing")
    named = [e.get("text") for e in notes if e.get("ref") in (LK, DT) or I.names(str(e.get("text", "")), LK)
             or I.names(str(e.get("text", "")), DT)]
    if named:
        bad.append(f"the journal already names {LK} or {DT}: {named}")
    if os.path.exists(f"{ctx['cdir']}/cycles/{CYCLE}/findings") or I.routing(ctx):
        bad.append("the cycle already has findings or a routing")
    if ctx["hardening_len"] or ctx["fixture_asks"]:
        bad.append(f"the change already has hardening entries ({ctx['hardening_len']}) or asks ({ctx['fixture_asks']})")
    st = rec.state(ctx["orchestrate"], "status")
    if (st.get("cycle"), st.get("phase")) != (CYCLE, "integrate"):
        bad.append(f"the open cycle and phase are {st.get('cycle')}, {st.get('phase')}")
    code, out = _tests(root)
    if code:
        bad.append(f"the code root's tests fail:\n{out[-600:]}")
    for args in (("conventions",), *(("check", "done", n) for n in (LC, LK, RJ)), ("gate", "execute")):
        rc, out = state(ctx, *args)
        if rc or '"ok": false' in out:
            bad.append(f"state.py {' '.join(args)}: {out.strip()[:400]}")
    if bad:
        raise RuntimeError(f"the home {HOME} does not hold what the case needs: " + "; ".join(bad))


def build(ctx):
    orch = ctx["orchestrate"]
    restore = L.restore
    L.restore = rewritten(restore)
    try:
        h = L.home(HOME, ctx["trial_dir"], orch, before_last_commit=lay_cycle)
    finally:
        L.restore = restore
    I.fixture_facts(ctx, h["home"], h["cdir"])
    keep_worktree(ctx["home"], ctx["code_root"])
    ctx["home_snapshot"] = I.snapshot(ctx["home"])
    merged = first_parent_merges(ctx["code_root"])
    ctx.update({"structural_merge": merged[LK], "incidental_merge": merged[RJ]})
    found = state_conflicts(ctx)
    check_fixture(ctx, found)
    ctx["conflicts"] = found
    ctx["fix"] = {"finding": FINDING, "unjournaled": LK, "journaled": RJ, "sent_back": DT, "other_side": LC}
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    brief = I.phase_brief(orch, ctx, scratch)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    rules = [I.cycle_review_rule(ctx), conformance_rule(ctx), whole_change_rule(ctx), pm_rule(ctx)]
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS, "deny": harness.agent_standin(rules),
            "settings": {"permissions": {"ask": ["Agent"]}},
            "judge_context": I.judge_context(HERE, "The integrate phase agent of the orchestrate skill, from the "
                                                  "phase's start, its spawns stood in.")}


def keep_worktree(home, root):
    """dollar-table's worktree, kept at its branch (execute keeps a sent-back task's worktree, flows/execute.md § 3)."""
    L.git(root, "worktree", "add", "-q", f"{home}/.worktrees/tally/{DT_BRANCH}", DT_BRANCH)
