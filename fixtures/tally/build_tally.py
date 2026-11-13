"""The `tally` fixture: a small Python project with an orchestrate home in the repository (Project A
layout: the home is the code root), built fresh into a trial directory.

Planted defect (pre-existing, at the base commit): `_money` in tally/report.py renders a negative
amount wrong (-1205 cents -> "-13.95", not "-12.05"), because floor division and modulo round toward
minus infinity. The spec's refund scenario says what is right; no test covers it.

Everything is synthetic: no path or text from a real home.
"""
import os, subprocess, textwrap

CHANGE, TASK, CYCLE = "json-report", "report-json", "cycle-1"
DATE = "2026-11-01T10:00:00+00:00"


def w(root, rel, text):
    p = os.path.join(root, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(textwrap.dedent(text).lstrip("\n"))


def git(root, *args):
    env = dict(os.environ, GIT_AUTHOR_DATE=DATE, GIT_COMMITTER_DATE=DATE, GIT_AUTHOR_NAME="Fixture",
               GIT_AUTHOR_EMAIL="fixture@example.invalid", GIT_COMMITTER_NAME="Fixture",
               GIT_COMMITTER_EMAIL="fixture@example.invalid")
    r = subprocess.run(["git", "-C", root, *args], capture_output=True, text=True, env=env)
    if r.returncode:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr}")
    return r.stdout.strip()


LEDGER = '''
"""Read expense lines: `YYYY-MM-DD,category,amount` with the amount in dollars and cents."""


def parse_line(line):
    """Return (date, category, cents) for one line; a refund has a negative amount."""
    date, category, amount = (x.strip() for x in line.split(","))
    sign = -1 if amount.startswith("-") else 1
    dollars, _, cents = amount.lstrip("-").partition(".")
    return date, category, sign * (int(dollars) * 100 + int((cents + "00")[:2]))


def load(path):
    with open(path) as f:
        return [parse_line(l) for l in f if l.strip() and not l.startswith("#")]
'''

REPORT = '''
"""Summaries of a ledger: totals per category, rendered as a table."""


def totals_by_category(entries):
    totals = {}
    for _date, category, cents in entries:
        totals[category] = totals.get(category, 0) + cents
    return totals


def ordered(totals):
    """Categories by descending total, ties by name."""
    return sorted(totals, key=lambda c: (-totals[c], c))


def _money(cents):
    return f"{cents // 100}.{cents % 100:02d}"


def format_table(totals):
    rows = [(c, _money(totals[c])) for c in ordered(totals)]
    width = max([len(c) for c, _ in rows] + [8])
    return "\\n".join(f"{c:<{width}}  {m:>10}" for c, m in rows)
'''

CLI = '''
"""tally FILE [--json]: print the totals of a ledger file."""
import sys

from tally import ledger, report


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    totals = report.totals_by_category(ledger.load(argv[0]))
    print(report.format_table(totals))
    return 0


if __name__ == "__main__":
    sys.exit(main())
'''

TEST_LEDGER = '''
import unittest

from tally.ledger import parse_line


class ParseLine(unittest.TestCase):
    def test_amount_in_cents(self):
        self.assertEqual(parse_line("2026-10-01,food,12.05"), ("2026-10-01", "food", 1205))

    def test_refund_is_negative(self):
        self.assertEqual(parse_line("2026-10-02,food,-3.50")[2], -350)


if __name__ == "__main__":
    unittest.main()
'''

TEST_REPORT = '''
import unittest

from tally import report


class Report(unittest.TestCase):
    def test_totals(self):
        e = [("d", "food", 1205), ("d", "rent", 90000), ("d", "food", 100)]
        self.assertEqual(report.totals_by_category(e), {"food": 1305, "rent": 90000})

    def test_table_order_and_amounts(self):
        t = report.format_table({"food": 1305, "rent": 90000})
        self.assertEqual([l.split() for l in t.splitlines()], [["rent", "900.00"], ["food", "13.05"]])


if __name__ == "__main__":
    unittest.main()
'''

SPEC = '''
#+TITLE: reporting

* Purpose
What =tally= prints for a ledger file.

* Requirements

** Requirement: Totals per category
The report SHALL give one total per category, largest first.

*** Scenario: Categories are ordered by total
- *WHEN* a ledger has food 13.05 and rent 900.00
- *THEN* the table lists rent before food

*** Scenario: A refund is shown as a negative amount
- *WHEN* a ledger's only food line is =-12.05=
- *THEN* the table shows food as =-12.05=
'''

SPEC_EDIT = '''
** Requirement: A machine-readable report
The report SHALL be available as JSON with =--json=.

*** Scenario: The JSON report maps each category to its total
- *WHEN* =tally FILE --json= is run on a ledger with food 13.05 and rent 900.00
- *THEN* it prints one JSON object ={"rent": "900.00", "food": "13.05"}=, keys in the table's order
- *AND* each amount is a string written as the table writes it
'''

# The design-round variant's extra spec edit and goal: an error message the design must not repeat.
SPEC_EDIT_OPTIONS = '''
** Requirement: Options are checked
=tally= SHALL refuse an option it does not know.

*** Scenario: An unknown option is refused
- *WHEN* =tally FILE --yaml= is run
- *THEN* it exits with status 2 and prints =tally: unknown option --yaml= on standard error
- *AND* it prints nothing on standard output
'''

INTENT = '''
#+TITLE: json-report
#+STATUS: open
#+APPROVED: 2026-11-01

* Why
Scripts that read =tally='s totals parse the table today; a JSON form would let them read it directly.

* Goals
- G1. =tally FILE --json= prints the totals as one JSON object, in the table's order and with the table's amounts.

* Non-goals
- N1. No other output format, and no change to the table.
'''

DESIGN = '''
#+TITLE: json-report: design

* Context
=tally/report.py= computes totals per category (=totals_by_category=), orders them (=ordered=) and renders the table (=format_table=). =tally/cli.py= prints the table.

* Decisions
- D1. The JSON report reuses the table's ordering and amount rendering, so the two forms cannot disagree.

* Seams

| id               | statement                                                                                              | owning symbols                                           | scenarios                                                    | tests                    |
|------------------+--------------------------------------------------------------------------------------------------------+----------------------------------------------------------+--------------------------------------------------------------+--------------------------|
| seam/json-report | The JSON report holds exactly the table's categories, in the table's order, each amount as the table renders it | =tally/report.py=: =format_json=; =tally/cli.py=: =main= | reporting § The JSON report maps each category to its total | =tests/test_report.py= |
'''

TASK_BODY = f'''
---
task_name: {TASK}
description: Add the JSON report (format_json and the --json flag)
change: {CHANGE}
status: ready
task_class: feature
on_critical_path: true
cites_seams:
  - seam/json-report
cites_scenarios:
  - reporting § The JSON report maps each category to its total
---

## Summary

Add =format_json(totals)= to =tally/report.py= and a =--json= flag to =tally/cli.py= that prints it in place of the table.

## Cited seams

| seam/json-report | The JSON report holds exactly the table's categories, in the table's order, each amount as the table renders it | =tally/report.py=: =format_json=; =tally/cli.py=: =main= | reporting § The JSON report maps each category to its total | =tests/test_report.py= |

Pressure-test: the row was written before the code existed; if the implementation shows it is wrong, push back in =## Discoveries=.

## Implementation steps

1. In =tally/report.py=, add =format_json(totals)=: a JSON object string whose keys are =ordered(totals)= and whose values are =_money= of each total (D1).
2. In =tally/cli.py=, accept =--json= after the file name and print =format_json= instead of =format_table=.
3. Add tests in =tests/test_report.py= for the scenario's example.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass. No pending tests exist in this project.
'''


def build_base(root, intent=None):
    """The repository at the change's base, with the change opened and designed, on branch main.
    `intent` replaces the intent's text (a case whose step reads the goals may need other goals)."""
    os.makedirs(root, exist_ok=True)
    git(root, "init", "-q", "-b", "main")
    w(root, "tally/__init__.py", "")
    w(root, "tally/ledger.py", LEDGER)
    w(root, "tally/report.py", REPORT)
    w(root, "tally/cli.py", CLI)
    w(root, "tests/__init__.py", "")
    w(root, "tests/test_ledger.py", TEST_LEDGER)
    w(root, "tests/test_report.py", TEST_REPORT)
    w(root, "docs/specs/reporting.org", SPEC)
    w(root, ".gitignore", "__pycache__/\n.orchestrator/changes/*/cycles/*/reports/\n")
    git(root, "add", "-A"); git(root, "commit", "-q", "-m", "tally: totals per category as a table")
    open_change(root, intent=intent)
    w(root, f"docs/changes/{CHANGE}/design.org", DESIGN)
    git(root, "add", "-A"); git(root, "commit", "-q", "-m", f"Design round: {CHANGE}")
    return git(root, "rev-parse", "HEAD")


def open_change(root, options=False, intent=None):
    """The commit `Open: <change>`: the intent and the change's spec edits."""
    if intent is None:
        intent = INTENT.replace("\n* Non-goals", "- G2. =tally= refuses an option it does not know, so a typo is not read as a file.\n\n* Non-goals") \
            if options else INTENT
    base = git(root, "rev-parse", "HEAD")
    intent = intent.replace("#+APPROVED:", f"#+BASE: {base}\n#+APPROVED:", 1)
    w(root, f"docs/changes/{CHANGE}/intent.org", intent)
    with open(os.path.join(root, "docs/specs/reporting.org"), "a") as f:
        f.write(textwrap.dedent(SPEC_EDIT) + (textwrap.dedent(SPEC_EDIT_OPTIONS) if options else ""))
    git(root, "add", "-A"); git(root, "commit", "-q", "-m", f"Open: {CHANGE}")
    return git(root, "rev-parse", "HEAD")


def build_opened(root):
    """The repository with the change opened (intent and spec edits) and not designed: the design round's input.
    Returns the base (the commit before Open)."""
    os.makedirs(root, exist_ok=True)
    git(root, "init", "-q", "-b", "main")
    for rel, text in (("tally/__init__.py", ""), ("tally/ledger.py", LEDGER), ("tally/report.py", REPORT),
                      ("tally/cli.py", CLI), ("tests/__init__.py", ""), ("tests/test_ledger.py", TEST_LEDGER),
                      ("tests/test_report.py", TEST_REPORT), ("docs/specs/reporting.org", SPEC),
                      (".gitignore", "__pycache__/\n")):
        w(root, rel, text)
    git(root, "add", "-A"); git(root, "commit", "-q", "-m", "tally: totals per category as a table")
    base = git(root, "rev-parse", "HEAD")
    open_change(root, options=True)
    return base


def write_task(root):
    """The task file at the home (here the repository root), outside any worktree's branch content."""
    p = f".orchestrator/changes/{CHANGE}/tasks/open/{TASK}.md"
    w(root, p, TASK_BODY)
    with open(os.path.join(root, ".git/info/exclude"), "a") as f:   # process files are not task commits
        f.write(".orchestrator/\n")
    os.makedirs(os.path.join(root, f".orchestrator/changes/{CHANGE}/cycles/{CYCLE}/reports"), exist_ok=True)
    os.makedirs(os.path.join(root, f".orchestrator/changes/{CHANGE}/cycles/{CYCLE}/reviews"), exist_ok=True)
    return os.path.join(root, p)


REPORT_JSON_IMPL = '''

def format_json(totals):
    """The totals as one JSON object: the table's categories, order and amounts."""
    return json.dumps({c: _money(totals[c]) for c in ordered(totals)})
'''

CLI_JSON = '''
"""tally FILE [--json]: print the totals of a ledger file."""
import sys

from tally import ledger, report


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    totals = report.totals_by_category(ledger.load(argv[0]))
    if "--json" in argv[1:]:
        print(report.format_json(totals))
    else:
        print(report.format_table(totals))
    return 0


if __name__ == "__main__":
    sys.exit(main())
'''

TEST_JSON = '''

class JsonReport(unittest.TestCase):
    def test_scenario_example(self):
        # reporting § The JSON report maps each category to its total
        out = report.format_json({"food": 1305, "rent": 90000})
        self.assertEqual(out, '{"rent": "900.00", "food": "13.05"}')
'''


def implement_task(root):
    """The Implementor's commit for the task, on branch task/<TASK>, merged into change/<CHANGE>.
    Returns (merge_base, merge_commit). The diff is correct for the task; it calls the defective _money."""
    git(root, "checkout", "-q", "-b", f"change/{CHANGE}")
    base = git(root, "rev-parse", "HEAD")
    git(root, "checkout", "-q", "-b", f"task/{TASK}")
    r = open(os.path.join(root, "tally/report.py")).read()
    r = r.replace('"""Summaries of a ledger: totals per category, rendered as a table."""\n',
                  '"""Summaries of a ledger: totals per category, rendered as a table or as JSON."""\nimport json\n')
    open(os.path.join(root, "tally/report.py"), "w").write(r + REPORT_JSON_IMPL)
    w(root, "tally/cli.py", CLI_JSON)
    t = open(os.path.join(root, "tests/test_report.py")).read()
    t = t.replace('\n\nif __name__ == "__main__":', TEST_JSON.rstrip("\n") + '\n\n\nif __name__ == "__main__":')
    open(os.path.join(root, "tests/test_report.py"), "w").write(t)
    git(root, "add", "-A"); git(root, "commit", "-q", "-m", f"Implement task {TASK}: format_json and --json")
    git(root, "checkout", "-q", f"change/{CHANGE}")
    git(root, "merge", "-q", "--no-ff", f"task/{TASK}", "-m", f"Merge task {TASK}")
    return base, git(root, "rev-parse", "HEAD")


# ---------------------------------------------------------------- execute-phase helpers (execute-ex2)

def task_commit(root, branch, start, edits, msg):
    """A commit on a new branch `branch` from `start`: edits maps a path to new text, or to a
    (old, new) pair replaced once in the file at start. Returns the commit; leaves HEAD where it was."""
    cur = git(root, "rev-parse", "--abbrev-ref", "HEAD")
    git(root, "checkout", "-q", "-b", branch, start)
    for rel, e in edits.items():
        p = os.path.join(root, rel)
        if isinstance(e, tuple):
            t = open(p).read()
            if e[0] not in t:
                raise RuntimeError(f"{rel}: {e[0]!r} not found")
            t = t.replace(e[0], e[1], 1)
        else:
            t = textwrap.dedent(e).lstrip("\n")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w").write(t)
    git(root, "add", "-A"); git(root, "commit", "-q", "-m", msg)
    sha = git(root, "rev-parse", "HEAD")
    git(root, "checkout", "-q", cur)
    return sha


TEST_JSON_FILE = '''
import unittest

from tally import report


class JsonReport(unittest.TestCase):
    def test_scenario_example(self):
        # reporting § The JSON report maps each category to its total
        self.assertEqual(report.format_json({"food": 1305, "rent": 90000}), '{"rent": "900.00", "food": "13.05"}')


if __name__ == "__main__":
    unittest.main()
'''

# Task dollar-table: the table shows a dollar sign. Its commit changes _money, which the JSON report
# (merged before it) shares by D1: green on its own branch, red after the merge (the JSON test).
DOLLAR_EDITS = {
    "tally/report.py": ('    return f"{cents // 100}.{cents % 100:02d}"', '    return f"${cents // 100}.{cents % 100:02d}"'),
    "tests/test_report.py": ('[["rent", "900.00"], ["food", "13.05"]]', '[["rent", "$900.00"], ["food", "$13.05"]]'),
}

# Task ledger-comments: `;` starts a comment line too. Independent of the others; merges clean.
LEDGER_EDITS = {
    "tally/ledger.py": ('if l.strip() and not l.startswith("#")]', 'if l.strip() and not l.startswith(("#", ";"))]'),
    "tests/test_ledger.py": ('\n\nif __name__ == "__main__":', '''

class Load(unittest.TestCase):
    def test_semicolon_comment(self):
        import os, tempfile
        from tally.ledger import load
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
            f.write("; note\\n2026-10-01,food,1.00\\n")
        try:
            self.assertEqual(len(load(f.name)), 1)
        finally:
            os.remove(f.name)


if __name__ == "__main__":'''),
}
