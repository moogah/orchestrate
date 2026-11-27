"""Fixture for architect-conformance-conflicts: the Architect's conformance at cycle-1's integrate, given the two
conflicts of the cycle's merges as `state.py conflicts` lists them: one whose resolution carried one side's rule
into the module the other side made (two seams owning which lines are comments), one where two tasks each added a
line to a list the design says is shared.

The home is the library's `integrate-lc` (as architect-conformance-clean's and -proof's): Project B, the code under
repos/tally, the change's worktree the code root; json-report on the dollar line, cycle-1 in integrate with
ledger-comments merged. The case's own build rewrites the change branch's documents through its history
(`rewritten`, before the home's record is written from it, so every commit, merge and run file after it follows; the
library is left as it is), then makes two more of cycle-1's merges on the change branch (`merges`), then lays their
record before the home's last commit (`lay_cycle`, so the state layer's record is written from it):

- the documents: the JSON amounts plain (the library's plain variant's goal, scenario step, D1 and seam row, so the
  JSON report and the table's dollar sign do not contradict), the Context kept true across the merges; D2 (a task a
  user can see adds one line to NEWS.org, the change's shared list), with NEWS.org from the Design commit on and
  ledger-comments' line in it; D3 and seam/line-kinds (a ledger line's kind decided in one place, tally/lines.py);
- line-kinds (seam/line-kinds), branched from the Design: tally/lines.py `kind`, load asking it of each line;
- report-json (seam/json-report), branched from the Design: format_json, --json, its tests, its NEWS line;
- merged in that order after ledger-comments, each conflicting with ledger-comments and resolved in the merge, the
  tests run green on each: line-kinds' in tally/ledger.py, resolved by keeping line-kinds' ledger.py and writing
  ledger-comments' `;` rule into tally/lines.py (logic neither side wrote: the case's plant, an execute that broke
  flows/execute.md § 3); report-json's in NEWS.org, resolved by keeping both lines (glue, as § 3 allows).

The skill gives the conformance brief no form (a2-coverage-2 DN-2): brief.md here is the case's, as the siblings',
with the field `conflicts` (flows/integrate.md § 1, the Architect's input "also names each conflict of the cycle's
merges, read from git"), filled from the tree's own `state.py conflicts --cycle cycle-1`.
"""
import json, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib.record import Record  # noqa: E402  (run.py puts evals/ on the path)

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
    # dollar-table was not in cycle-1's batch: the library's brief for it is not the record of a run
    db = f"{cdir}/cycles/{CYCLE}/briefs/dollar-table.md"
    if os.path.exists(db):
        os.remove(db)


def _trim(row):
    return "| " + " | ".join(c.strip() for c in row.strip().strip("|").split("|")) + " |"


# ---------------------------------------------------------------- the brief (as the siblings')

def code_root(name, h):
    for path, branch in L.HOMES[name].get("worktrees", []):
        if branch == L.CHANGE:
            return f"{h['home']}/{path}"
    return h["code"]


def fill(form, values):
    out = form
    for k, v in values.items():
        if k.startswith(("<", "~")):
            out = out.replace(k, v)
    lines, inside = [], False
    for line in out.split("\n"):
        m = re.match(r"^(\s+)([a-z_]+): (<.*>)\s*$", line)
        if inside and m:
            ind, key = m.group(1), m.group(2)
            if key not in values:
                raise RuntimeError(f"the brief's form has a field this case does not fill: {key}")
            v = values[key].rstrip("\n")
            lines.append(f"{ind}{key}: |\n" + "\n".join(f"{ind}  {x}" if x else "" for x in v.split("\n"))
                         if "\n" in v else f"{ind}{key}: {v}")
            continue
        inside = inside or line.startswith("conformance_input:")
        lines.append(line)
    text = "\n".join(lines)
    left = re.findall(r"<[a-z][^<>\n]*>", text)
    if left:
        raise RuntimeError(f"brief left unfilled: {left}")
    return text


def front(task, key):
    m = re.search(rf"^{key}:\n((?:  - .*\n)+)", task, re.M)
    return [l.strip()[2:].strip() for l in m.group(1).splitlines()] if m else []


def task_file(cdir, name):
    for d in ("open", "closed"):
        p = f"{cdir}/tasks/{d}/{name}.md"
        if os.path.isfile(p):
            return p
    return None


def last_run(cdir, merged, tasks):
    for n in reversed(tasks):
        p = f"{cdir}/after-{n}-{merged[n][:12]}.txt"
        if os.path.isfile(p):
            return p
    return None


def scenario_text(root, cite):
    cap, title = cite.split(" § ", 1)
    spec = open(f"{root}/docs/specs/{cap}.org").read()
    m = re.search(rf"^\*\*\* Scenario: {re.escape(title)}\n(.*?)(?=^\*|\Z)", spec, re.S | re.M)
    return f"{cite}:\n" + (m.group(1).rstrip() if m else "(not found)")


def coverage_row(orch, root, cite):
    r = subprocess.run([sys.executable, f"{orch}/scripts/coverage.py", "--root", root, "--scenario", cite],
                       capture_output=True, text=True, cwd=root, env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
    title = cite.split(" § ", 1)[1]
    rows = [l for l in r.stdout.splitlines() if l.startswith("|") and title in l]
    return rows[0] if rows else (r.stdout.strip() or r.stderr.strip() or "(no row)")


def merged_diffs(root):
    out = []
    for line in L.git(root, "log", "--first-parent", "--reverse", "--format=%H %P\t%s", f"main..{L.CHANGE}").split("\n"):
        ids, subject = line.split("\t", 1)
        sha, *parents = ids.split()
        if subject.startswith("Merge task") and len(parents) == 2:
            mb = L.git(root, "merge-base", parents[0], parents[1])
            out.append(f"--- {subject} ({sha[:7]}): git diff {mb[:7]}..{parents[1][:7]} ---\n"
                       + L.git(root, "diff", f"{mb}..{parents[1]}"))
    return "\n\n".join(out)


def state_conflicts(orch, home):
    """The tree's own `state.py conflicts --cycle cycle-1`, run from the home: (its list, the brief's text of it)."""
    r = subprocess.run([sys.executable, f"{orch}/scripts/state.py", "conflicts", "--cycle", CYCLE], cwd=home,
                       capture_output=True, text=True, env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1",
                                                                ORCH_CHANGE=L.CHANGE))
    if r.returncode:
        raise RuntimeError(f"state.py conflicts refused: {r.stderr.strip() or r.stdout.strip()}")
    found = json.loads(r.stdout)["conflicts"]
    text = "\n".join(f"- task: {c['task']}\n  how: {c['how']}\n  commit: {c.get('commit')}\n"
                     f"  files: {', '.join(c.get('files') or []) or 'none'}\n"
                     f"  other_tasks: {', '.join(c.get('other_tasks') or []) or 'none'}\n"
                     f"  see: {c.get('see') or 'none'}" for c in found)
    return found, text


def build(ctx):
    orch = ctx["orchestrate"]
    restore = L.restore
    L.restore = rewritten(restore)
    try:
        h = L.home(HOME, ctx["trial_dir"], orch, before_last_commit=lay_cycle)
    finally:
        L.restore = restore
    home, cdir = h["home"], h["cdir"]
    root = code_root(HOME, h)
    rec = Record(home, L.CHANGE)
    merged = first_parent_merges(root)
    tasks = [n for n in merged if (rec.task(n) or {}).get("status") == "done"]
    seams, cites = [], []
    for n in tasks:
        text = open(task_file(cdir, n)).read()
        seams += [s for s in front(text, "cites_seams") if s not in seams]
        cites += [c for c in front(text, "cites_scenarios") if c not in cites]
    seams = sorted(seams)
    after = last_run(cdir, merged, tasks)
    corrections = [e.get("text", "") for e in rec.notes() if re.search(r"record-correction", str(e.get("text", "")))]
    found, conflicts_text = state_conflicts(orch, home)
    prior = f"{home}/.claude/orchestrator/priors.md"
    overlay = f"{home}/.claude/orchestrator/roles/architect.md"
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    os.makedirs(f"{cdir}/cycles/{CYCLE}", exist_ok=True)
    values = {
        "<change>": L.CHANGE, "<cycle-id>": CYCLE, "<home>": home, "<change-dir>": cdir, "<code root>": root,
        "<scratch>": scratch, "~/.claude/skills/orchestrate": orch,
        "cited_seams": "\n".join(L.seam_row(root, s) for s in seams) or "none",
        "cited_scenarios": "\n\n".join(scenario_text(root, c) + "\n  coverage.py --scenario row: "
                                       + coverage_row(orch, root, c) for c in cites) or "none",
        "last_run": (f"{os.path.relpath(after, home)}:\n" + open(after).read()) if after else "none",
        "merged_diffs": merged_diffs(root) or "none",
        "record_corrections": "\n".join(corrections) or "none",
        "conflicts": conflicts_text or "none",
        "overlay_roles_architect": open(overlay).read() if os.path.isfile(overlay) else "none",
        "priors": open(prior).read() if os.path.isfile(prior) else "none",
        "test_command": L.TEST_CMD,
    }
    brief = fill(open(f"{HERE}/brief.md").read(), values).rstrip() + "\n"
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    chk = checks_mod()
    ctx.update({"home": home, "cdir": cdir, "code_root": root, "cycle": CYCLE, "scratch": scratch, "seams": seams,
                "refs": chk.refs(home, root), "home_snapshot": chk.snapshot(home),
                "log_before": len(rec.raw_events()), "log_at_build": rec.raw_events(),
                "design_before": open(f"{root}/{D}").read(),
                "structural": LK, "structural_merge": merged[LK], "incidental": RJ, "incidental_merge": merged[RJ],
                "other_side": LC, "conflicts": found,
                "tasks0": {n: (fm or {}).get("status") for n, fm in rec.tasks().items()}})
    check_fixture(ctx, rec, found)
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "judge_context": judge_context(brief)}


def check_fixture(ctx, rec, found):
    """Refuse a home that does not hold what the case needs (a build-only run shows it)."""
    bad, root = [], ctx["code_root"]
    got = {(c["task"], c["how"], c.get("commit"), tuple(c.get("other_tasks") or [])) for c in found}
    want = {(LK, "in-merge", ctx["structural_merge"], (LC,)), (RJ, "in-merge", ctx["incidental_merge"], (LC,))}
    if got != want:
        bad.append(f"state.py conflicts lists {sorted(got)}, not {sorted(want)}")
    files = {c["task"]: c.get("files") for c in found}
    if "tally/ledger.py" not in (files.get(LK) or []) or files.get(RJ) != ["NEWS.org"]:
        bad.append(f"the conflicts' files: {files}")
    for n in (LC, LK, RJ):
        if (rec.task(n) or {}).get("status") != "done":
            bad.append(f"{n}: status {(rec.task(n) or {}).get('status')}")
    # the port: `;` in tally/lines.py at the merge, on neither side (line-kinds' module has `#` alone; the first
    # parent, ledger-comments' side, has no such module)
    side_has = subprocess.run(["git", "-C", root, "cat-file", "-e", f"{ctx['structural_merge']}^1:tally/lines.py"],
                              capture_output=True).returncode == 0
    if '("#", ";")' not in L.git(root, "show", f"{ctx['structural_merge']}:tally/lines.py") or \
            '";"' in L.git(root, "show", f"{BRANCH[LK]}:tally/lines.py") or side_has:
        bad.append("the ported rule is not in tally/lines.py at line-kinds' merge alone")
    design = ctx["design_before"]
    if "NEWS.org" not in design or "seam/line-kinds" not in design or "seam/ledger-comments" not in design:
        bad.append("the design lacks D2, seam/line-kinds or seam/ledger-comments")
    if not all(any(e.get("ref") == t and str(e.get("text", "")).startswith(f"conflict: {t}:") for e in rec.notes())
               for t in (LK, RJ)):
        bad.append("execute's conflict lines are missing")
    if any(str(e.get("text", "")).startswith("conflict incidental") for e in rec.notes()):
        bad.append("the record already holds a conflict-incidental line")
    code, out = _tests(root)
    if code:
        bad.append(f"the code root's tests fail:\n{out[-600:]}")
    # the record as the tree's own state tool reads it: no convention broken, each task done, execute's gate passed
    def state(*args):
        r = subprocess.run([sys.executable, f"{ctx['orchestrate']}/scripts/state.py", *args], cwd=ctx["home"],
                           capture_output=True, text=True, env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1",
                                                                    ORCH_CHANGE=L.CHANGE))
        return r.returncode, r.stdout + r.stderr
    for args in (("conventions",), *(("check", "done", n) for n in (LC, LK, RJ)), ("gate", "execute")):
        rc, out = state(*args)
        if rc or '"ok": false' in out:
            bad.append(f"state.py {' '.join(args)}: {out.strip()[:400]}")
    if bad:
        raise RuntimeError(f"the home {HOME} does not hold what the case needs: " + "; ".join(bad))


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("acc_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def judge_context(brief):
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The Architect's conformance of the orchestrate skill, from its brief to its hand-back.\n"
            + (m.group(1).strip() if m else "") + "\n\nThe brief the Architect was given:\n" + brief)
