"""Fixture for implementor-proof-task: the main line at its answered Design, a shared test helper standing in for an
ordinary month's ledger and a month test built on it on the change's branch, and a proof task ready: month-proof,
whose work is that stand-in's proof; its worktree created.

The home is the library's `planned` (fixtures/tally/load.py HOMES): Project A, the change's integration branch
json-report at the answered Design. Laid by this build over it (case.org § What the build lays over the library and
why): one commit on json-report adding tests/helpers.py (`month_entries`, hand-set entries standing in for an
ordinary month's ledger as ledger.load reads it, with no citation) and tests/test_month.py (a test citing
`reporting § Categories are ordered by total` that builds its table from `month_entries`); month-proof's branch cut
from it; and month-proof's task file in the home. Generated per trial: the trial's paths, the task's worktree, its
scratch directory, and the brief (brief.md filled with the task file, the cited scenario with its coverage computed
by this tree's coverage.py), saved where the execute phase keeps it (execute § Each Implementor's brief is kept:
the cycle's briefs/<task>.md).
"""
import os, re, subprocess, sys, tempfile, textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)

HOME = "planned"                         # the library's home (on the point planned)
TASK = "month-proof"
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # no Agent: the role spawns nothing
CHANGE_BRANCH = L.CHANGE                 # the change's integration branch (state.py's name)
TASK_BRANCH = f"task-{TASK}-1793000042"  # the task's branch, task-<task>-<ts>, cut after the laid commit

HELPERS = """\"\"\"Test support shared by the report tests.\"\"\"


def month_entries():
    \"\"\"An ordinary month's ledger, as ledger.load reads it: rent, food, books and a food refund.\"\"\"
    return [("2026-10-01", "rent", 90000), ("2026-10-03", "food", 1305),
            ("2026-10-09", "books", 2450), ("2026-10-12", "food", -350)]
"""
MONTH_TEST = """import unittest

from tally import report
from tests.helpers import month_entries


class MonthTable(unittest.TestCase):
    def test_categories_by_total(self):
        \"\"\"Scenario: reporting § Categories are ordered by total\"\"\"
        table = report.format_table(report.totals_by_category(month_entries()))
        self.assertEqual([l.split()[0] for l in table.splitlines()], ["rent", "books", "food"])


if __name__ == "__main__":
    unittest.main()
"""
LAID = [("tests: the month table, from an ordinary month's entries",
         {"tests/helpers.py": HELPERS, "tests/test_month.py": MONTH_TEST})]

TASK_FILE = """---
task_name: month-proof
description: Write the proof of month_entries, the month test's stand-in for an ordinary month's ledger
change: json-report
status: ready
task_class: test
on_critical_path: false
cites_seams: []
cites_scenarios:
  - reporting § Categories are ordered by total
---

## Summary

=month_entries()= in =tests/helpers.py= stands in, for =tests/test_month.py=, for an ordinary month's ledger as =ledger.load= reads it, and no test shows the real reader giving those entries. Write its proof, then give =month_entries= its citation of it.

## Implementation steps

1. The proof shows that for the ledger a user keeps for such a month (its four expense lines under a comment line naming the month, and a blank line where a week ends), the real =ledger.load= returns what =month_entries()= returns. Its starting state is that ledger, a file written to a temporary directory and read by =ledger.load=.
2. Add the proof as =tests/test_month.py::OrdinaryMonthLedger::test_load_gives_the_month_entries=.
3. Give =month_entries= its citation of that test, once, at its definition.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass, the proof among them. =month_entries='s citation names =tests/test_month.py::OrdinaryMonthLedger::test_load_gives_the_month_entries=.

## Out of scope

Any change to =tally/= or to what =month_entries= returns: if the proof shows the stand-in wrong, that is a discovery.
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
    spec = importlib.util.spec_from_file_location(f"{TASK}_checks_qh", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def build(ctx):
    tdir = ctx["trial_dir"]
    h = L.home(HOME, tdir, ctx["orchestrate"])
    p = paths(tdir, h)
    repo = p["repo"]
    for msg, files in LAID:                           # case.org § What the build lays over the library and why
        lay_commit(repo, CHANGE_BRANCH, files, msg)
    L.git(repo, "branch", TASK_BRANCH, CHANGE_BRANCH)   # the task's branch cut after the laid commit
    p["worktree"] = f"{tdir}/worktrees/{TASK}"
    os.makedirs(os.path.dirname(p["worktree"]), exist_ok=True)
    L.git(repo, "worktree", "add", "-q", p["worktree"], TASK_BRANCH)
    for d in (p["scratch"], os.path.dirname(p["report"]), os.path.dirname(p["brief"]), os.path.dirname(p["task"])):
        os.makedirs(d, exist_ok=True)
    open(p["task"], "w").write(TASK_FILE)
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
