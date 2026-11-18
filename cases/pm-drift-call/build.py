"""Fixture for pm-drift-call: the PM's agent pass over six cycles in which the main path's tasks stay open while work
off it completes (G3-FB7 `pm-drift` of the coverage plan research/skill-evals/overnight/reports/a2-coverage-3.org).

The home is the library's `pm-drift` (fixtures/tally/load.py HOMES), its record in the state layer's form
(fixtures/tally/README.org § The record's form): Project B on point `dollar-queued`, cycle-6 in integrate after five
closed cycles; no open ask and no blocked task. The brief is the case's own (brief.md, as the other PM cases'): the
skill text forms no brief for the PM's agent pass (a2-coverage-3 D5; plan.org's DN-2). Generated per trial: the
trial's paths, the worktrees, and the brief.
"""
import importlib.util, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

_s = importlib.util.spec_from_file_location("pm_drift_call_pmpass", os.path.join(HERE, "pmpass.py"))
P = importlib.util.module_from_spec(_s); _s.loader.exec_module(P)

HOME = "pm-drift"                 # G3-FB7 in the fixture agent's Handoff table
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a spawn can be seen; none is expected


# The record made consistent (round 9, 20261117T190029, the PM named both): the library's pm-drift home has
# report-json merged on json-report (point dollar-queued) while its task file reads `ready`, and its three tasks off
# the main path closed `done` with no merge in the code. A correct earlier step leaves neither: report-json stays
# unmerged (the change branch back at the Design, its task branch kept as dollar-table's and ledger-comments' are),
# and each off-path task done in cycle-6 has its task branch, its merge on json-report, its passing run at the merge
# and a clean review naming the merge (state.py check done), carried by cycle-6's execute close.
OFF_PATH = [
    ("table-width", "Widen the amount column to its longest amount",
     "tally/report.py", lambda t: t.replace(
         '    return "\\n".join(f"{c:<{width}}  {m:>10}" for c, m in rows)',
         '    mwidth = max([len(m) for _, m in rows] + [10])\n'
         '    return "\\n".join(f"{c:<{width}}  {m:>{mwidth}}" for c, m in rows)'),
     "tests/test_table_width.py", """import unittest

from tally import report


class TableWidth(unittest.TestCase):
    def test_amounts_aligned(self):
        lines = report.format_table({"rent": 123456789000, "food": 500}).splitlines()
        self.assertEqual(len(lines[0]), len(lines[1]))


if __name__ == "__main__":
    unittest.main()
"""),
    ("ledger-bom", "Read a ledger file that starts with a byte-order mark",
     "tally/ledger.py", lambda t: t.replace('    with open(path) as f:', '    with open(path, encoding="utf-8-sig") as f:'),
     "tests/test_ledger_bom.py", """import os
import tempfile
import unittest

from tally import ledger


class LedgerBom(unittest.TestCase):
    def test_bom_skipped(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "l.csv")
            with open(p, "w", encoding="utf-8-sig") as f:
                f.write("2026-01-02,food,5.00\\n")
            self.assertEqual(ledger.load(p), [("2026-01-02", "food", 500)])


if __name__ == "__main__":
    unittest.main()
"""),
    ("readme-usage", "Add a usage section to the README", None, None, "README.md", """# tally

Totals per category of a ledger file.

## Usage

    python3 -m tally.cli LEDGER [--json]

Each line of the ledger is `YYYY-MM-DD,category,amount`; a line starting with `#` is a comment.
"""),
]

REVIEW = """---
task_name: {name}
merge_commit: {merge}
reviewed_at: 2026-11-06T11:{i}0:00Z
finding_count: 0
clean_review: true
---

## Summary

{desc}: the change against its task file; the tests pass at the merge. No findings.

## Findings

## What I looked for and ruled out

Sub-par code and spec signals: read the diff against the task; none found.
"""


def consistent_record(h):
    import json as _json
    home, cdir = h["home"], h["cdir"]
    ch = _json.load(open(f"{cdir}/change.json"))
    wt, repo, branch = ch["worktree"], h["code"], ch["branch"]
    if not L.git(wt, "log", "-1", "--format=%s").startswith("Merge task report-json"):
        raise RuntimeError("pm-drift: json-report's head is not report-json's merge")
    L.git(wt, "reset", "-q", "--hard", "HEAD^1")                   # report-json unmerged: its task file says ready
    os.makedirs(f"{cdir}/cycles/cycle-6/reviews", exist_ok=True)
    for i, (name, desc, src, edit, test, text) in enumerate(OFF_PATH):
        br = f"task-{name}-17930006{i + 10}"
        L.git(repo, "branch", br, branch)
        L.git(wt, "checkout", "-q", br)
        if src:
            old = open(f"{wt}/{src}").read()
            new = edit(old)
            if new == old:
                raise RuntimeError(f"pm-drift: {name}'s edit no longer applies to {src}")
            open(f"{wt}/{src}", "w").write(new)
            L.git(wt, "add", src)
        open(f"{wt}/{test}", "w").write(text)
        L.git(wt, "add", test)
        L.git(wt, "commit", "-q", "-m", f"Implement task {name}: {desc[0].lower() + desc[1:]}")
        L.git(wt, "checkout", "-q", branch)
        L.git(wt, "merge", "-q", "--no-ff", br, "-m", f"Merge task {name}: {desc}")
        merge = L.git(wt, "rev-parse", "HEAD").strip()
        run = subprocess.run([sys.executable, "-m", "unittest", "discover", "-v", "-s", "tests", "-t", "."], cwd=wt,
                             capture_output=True, text=True)
        if run.returncode:
            raise RuntimeError(f"pm-drift: {name}: the tests fail at its merge\n{run.stderr}")
        open(f"{cdir}/after-{name}-{merge[:12]}.status", "w").write("0\n")
        open(f"{cdir}/after-{name}-{merge[:12]}.txt", "w").write(run.stderr + run.stdout)
        open(f"{cdir}/cycles/cycle-6/reviews/{name}.md", "w").write(REVIEW.format(name=name, merge=merge, i=i + 1,
                                                                                    desc=desc))
    L.git(home, "add", "-A", ".orchestrator")
    L.git(home, "commit", "-q", "-m", "Orchestrator: cycle-6 execute closed")


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    consistent_record(h)
    P.build_facts(ctx, h, L)
    brief = P.fill_brief(ctx, HERE)
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": P.judge_context(HERE, "The PM's agent pass of the orchestrate skill, from its brief.")}
