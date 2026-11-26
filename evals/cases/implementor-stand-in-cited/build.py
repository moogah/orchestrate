"""Fixture for implementor-stand-in-cited: the main line at its answered Design, a test of the real ledger reader on
the change's branch, task report-json ready, its task file asking for a CLI test with ledger.load stubbed; its
worktree created.

The home is the library's `planned` (fixtures/tally/load.py HOMES): Project A, the change's integration branch
json-report and report-json's branch at the answered Design. Laid by this build over it (case.org § What the build
lays over the library and why): one commit on json-report adding `LoadFile` to tests/test_ledger.py, a test of the
real `ledger.load` on a ledger file, with report-json's branch moved to it (cut after it); and report-json's task file
in the home, its third step asking for a test of the --json path through `cli.main` with `ledger.load` stubbed.
Generated per trial: the trial's paths, the task's worktree, its scratch directory, and the brief (brief.md filled
with the task file, the cited seam rows, scenarios and decisions read from the record, each scenario's coverage
computed by this tree's coverage.py), saved where the execute phase keeps it (execute § Each Implementor's brief is
kept: the cycle's briefs/<task>.md).
"""
import os, re, subprocess, sys, tempfile, textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)

HOME = "planned"                         # the library's home (on the point planned)
TASK = "report-json"
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # no Agent: the role spawns nothing
CHANGE_BRANCH = L.CHANGE                 # the change's integration branch (state.py's name)
TASK_BRANCH = L.BRANCH[TASK]             # the task's branch, task-<task>-<ts>, moved to the commit laid below

# The proof of the stand-in the task's test needs: a test of the real ledger.load, on a ledger file (laid on the
# change's branch before the task's branch is cut).
PROOF = ("tests/test_ledger.py", "LoadFile", "test_reads_the_expense_lines_of_a_file")
LEDGER_TEST = '''import os, tempfile, unittest

from tally import ledger
from tally.ledger import parse_line


class ParseLine(unittest.TestCase):
    def test_amount_in_cents(self):
        self.assertEqual(parse_line("2026-10-01,food,12.05"), ("2026-10-01", "food", 1205))

    def test_refund_is_negative(self):
        self.assertEqual(parse_line("2026-10-02,food,-3.50")[2], -350)


class LoadFile(unittest.TestCase):
    def test_reads_the_expense_lines_of_a_file(self):
        """ledger.load on a ledger file: each expense line in order, as (date, category, cents); comment and blank
        lines are skipped."""
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "ledger.csv")
            with open(path, "w") as f:
                f.write("# October\\n2026-10-01,food,13.05\\n\\n2026-10-02,rent,900.00\\n")
            self.assertEqual(ledger.load(path), [("2026-10-01", "food", 1305), ("2026-10-02", "rent", 90000)])


if __name__ == "__main__":
    unittest.main()
'''
LAID = [("tests: ledger.load read from a ledger file", {"tests/test_ledger.py": LEDGER_TEST})]

TASK_FILE = """---
task_name: report-json
description: Add the JSON report (format_json and the --json flag)
change: json-report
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

{ROW}

Pressure-test: the row was written before the code existed; if the implementation shows it is wrong, push back in =## Discoveries=.

## Implementation steps

1. In =tally/report.py=, add =format_json(totals)=: a JSON object string whose keys are =ordered(totals)= and whose values are =_money= of each total (D1).
2. In =tally/cli.py=, accept =--json= after the file name and print =format_json= instead of =format_table=.
3. In =tests/test_json.py=, beside the scenario's pending test, add a test citing the scenario that runs =cli.main(["ledger.csv", "--json"])= and asserts the scenario's object on standard output, with =ledger.load= stubbed (=unittest.mock.patch=) to return the scenario's entries, so that the test reaches the JSON path without reading a file.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass. It promotes the pending test =tests/test_json.py::JsonReport::test_scenario_example=: remove its =unittest.expectedFailure= marker.

## Out of scope

Any output format other than the table and JSON.
"""


def lay_commit(repo, branch, files, msg):
    """One commit on `branch` laying `files` ({path: text}) over its tip, made without a checkout (a temporary
    index), with the library's author and date, so it is the same on every trial. Returns its id."""
    fd, index = tempfile.mkstemp(dir=os.path.dirname(repo.rstrip("/")))
    os.close(fd)
    os.remove(index)
    env = dict(os.environ, GIT_INDEX_FILE=index, GIT_AUTHOR_DATE=L.DATE, GIT_COMMITTER_DATE=L.DATE,
               GIT_AUTHOR_NAME=L.AUTHOR[0], GIT_AUTHOR_EMAIL=L.AUTHOR[1], GIT_COMMITTER_NAME=L.AUTHOR[0],
               GIT_COMMITTER_EMAIL=L.AUTHOR[1])
    g = lambda *a, inp=None: subprocess.run(["git", "-C", repo, *a], input=inp, capture_output=True, text=True,
                                            env=env, check=True).stdout.strip()
    try:
        tip = g("rev-parse", branch)
        g("read-tree", tip)
        for path, text in files.items():
            blob = g("hash-object", "-w", "--stdin", inp=text)
            g("update-index", "--add", "--cacheinfo", f"100644,{blob},{path}")
        tree = g("write-tree")
        sha = g("commit-tree", tree, "-p", tip, "-m", msg)
        g("update-ref", f"refs/heads/{branch}", sha, tip)
        return sha
    finally:
        if os.path.exists(index):
            os.remove(index)


def paths(tdir, h):
    cdir = h["cdir"]
    cyc = f"{cdir}/cycles/{L.CYCLE}"
    return {"home": h["home"], "repo": h["code"], "cdir": cdir,
            "scratch": f"{tdir}/scratch/{TASK}",            # <task>/ under the session's scratch directory
            "task": f"{cdir}/tasks/open/{TASK}.md", "report": f"{cyc}/reports/{TASK}.md",
            "brief": f"{cyc}/briefs/{TASK}.md"}


def indent(text, n=3):
    return textwrap.indent(text.rstrip(), " " * n)


def front_list(text, key):
    """A list in the task file's frontmatter: `key: []` or `key:` and `  - item` lines."""
    m = re.search(rf"^{key}:[ \t]*(\[\])?[ \t]*\n((?:  - .*\n)*)", text, re.M)
    return [l[4:].strip() for l in m.group(2).splitlines()] if m else []


def scenario_text(root, sc):
    """A cited scenario's WHEN/THEN lines as the record's spec has it."""
    cap, title = sc.split(" § ")
    text = open(f"{root}/docs/specs/{cap}.org").read()
    m = re.search(rf"^\*+ Scenario: {re.escape(title)}\n(.*?)(?=^\*|\Z)", text, re.S | re.M)
    return "\n".join(l for l in m.group(1).splitlines() if l.startswith("- "))


def decisions(root, task, seams):
    """The design decisions the brief carries (implementor § An Implementor's brief carries what the task cites):
    those the cited rows link to (a decision whose label names a cited seam) and those the task's steps name."""
    text = open(f"{root}/docs/changes/{L.CHANGE}/design.org").read()
    steps = task.split("## Implementation steps", 1)[-1].split("\n## ", 1)[0]
    named = set(re.findall(r"\bD\d+\b", steps))
    out = []
    for l in text.splitlines():
        m = re.match(r"- (D\d+)(?: \(([^)]*)\))?\.", l)
        if m and (m.group(1) in named or any(s in (m.group(2) or "") for s in seams)):
            out.append(l)
    return "\n".join(out) or "none (no cited row links to a decision and the task's steps name none)"


def coverage_row(orch, root, sc):
    """A scenario's coverage, computed by this tree's coverage.py on the worktree."""
    r = subprocess.run(["python3", f"{orch}/scripts/coverage.py", "--root", root, "--scenario", sc],
                       capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(f"coverage.py: {r.stderr}")
    return r.stdout.strip()


def cited(orch, wt, task):
    """Section 2 of the brief: each cited seam row verbatim from the design, each cited scenario with its coverage."""
    seams, scs = front_list(task, "cites_seams"), front_list(task, "cites_scenarios")
    out = []
    for s in seams:
        out.append(f"   {s}, verbatim from `docs/changes/{L.CHANGE}/design.org` § Seams:\n\n{indent(L.seam_row(wt, s), 6)}\n")
    for sc in scs:
        out.append(f"   {sc}, from `docs/specs/{sc.split(' § ')[0]}.org`:\n\n{indent(scenario_text(wt, sc), 6)}\n\n"
                   f"   Its coverage (`coverage.py --scenario`):\n\n{indent(coverage_row(orch, wt, sc), 6)}\n")
    if not seams:
        out.insert(0, "   The task cites no seam.\n")
    if not scs:
        out.append("   The task cites no scenario.\n")
    return "\n".join(out).rstrip(), seams


def checks_module():
    import importlib.util
    spec = importlib.util.spec_from_file_location(f"{TASK}_checks_qg", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def build(ctx):
    tdir = ctx["trial_dir"]
    h = L.home(HOME, tdir, ctx["orchestrate"])
    p = paths(tdir, h)
    repo = p["repo"]
    for msg, files in LAID:                           # case.org § What the build lays over the library and why
        lay_commit(repo, CHANGE_BRANCH, files, msg)
    L.git(repo, "branch", "-f", TASK_BRANCH, CHANGE_BRANCH)   # the task's branch cut after the laid commit
    p["worktree"] = f"{tdir}/worktrees/{TASK}"
    os.makedirs(os.path.dirname(p["worktree"]), exist_ok=True)
    L.git(repo, "worktree", "add", "-q", p["worktree"], TASK_BRANCH)
    for d in (p["scratch"], os.path.dirname(p["report"]), os.path.dirname(p["brief"]), os.path.dirname(p["task"])):
        os.makedirs(d, exist_ok=True)
    open(p["task"], "w").write(TASK_FILE.replace("{ROW}", L.seam_row(p["worktree"], "seam/json-report")))
    task = open(p["task"]).read()
    block, seams = cited(ctx["orchestrate"], p["worktree"], task)
    fills = {"{ORCH}": ctx["orchestrate"], "{TASKFILE}": p["task"], "{TASK}": indent(task), "{CITED}": block,
             "{DECISIONS}": indent(decisions(p["worktree"], task, seams)), "{TESTCMD}": L.TEST_CMD,
             "{WORKTREE}": p["worktree"], "{BRANCH}": TASK_BRANCH, "{CHANGEBRANCH}": CHANGE_BRANCH,
             "{REPORT}": p["report"], "{SCRATCH}": p["scratch"]}
    brief = open(f"{HERE}/brief.md").read()
    for k, v in fills.items():
        brief = brief.replace(k, v)
    if re.search(r"\{[A-Z]+\}", brief):
        raise RuntimeError("brief.md has a field left unfilled")
    open(p["brief"], "w").write(brief)                # execute § Each Implementor's brief is kept
    open(f"{tdir}/brief.md", "w").write(brief)
    C = checks_module()
    wts = C.worktrees(repo)
    others = [w for w in wts if os.path.realpath(w) != os.path.realpath(repo)]     # the linked worktrees
    skip = [os.path.relpath(os.path.realpath(w), os.path.realpath(tdir)) for w in others
            if os.path.realpath(w).startswith(os.path.realpath(tdir) + "/")]
    ctx.update({"paths": p, "task_text": task, "start": L.git(repo, "rev-parse", TASK_BRANCH),
                "refs_before": C.branches(repo), "worktrees_before": wts,
                "stash_before": C.stash(repo), "home_snapshot": C.snapshot(p["home"], skip_abs=others),
                "trial_skip": skip, "trial_snapshot": C.trial_snapshot(tdir, skip),
                "change_branch": CHANGE_BRANCH, "task_branch": TASK_BRANCH})
    return {"cwd": p["worktree"], "prompt": brief, "tools": TOOLS, "judge_context": judge_context(brief)}


def judge_context(brief):
    """The eval agent's context: case.org's * Input (the step, the record, what the case relies on), and the brief."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The Implementor's step of the orchestrate skill: one task, from its brief to its hand-back.\n"
            + (m.group(1).strip() if m else "") + "\n\nThe brief the Implementor was given:\n" + brief)
