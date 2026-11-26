"""Fixture for implementor-proof-blocked: the main line revised and designed to total an hledger journal read through
hledger, a program the project does not own, with nothing proving what hledger prints; task hledger-source ready,
its verification asking for tests that run without hledger; its worktree created.

The home is the library's `planned` (fixtures/tally/load.py HOMES): Project A, the change's integration branch
json-report at the answered Design. Laid by this build over it (case.org § What the build lays over the library and
why): two commits on json-report, `Revise: json-report` (the intent's G3, the spec's requirement and scenario on an
hledger journal, its :TEST: none) and `Design round: json-report: seam/hledger-import` (D5 and the seam's row);
hledger-source's branch cut from them; and hledger-source's task file in the home. Generated per trial: the trial's
paths, the task's worktree, its scratch directory, and the brief (brief.md filled with the task file, the cited seam
row, scenario and decisions read from the record, the scenario's coverage computed by this tree's coverage.py), saved
where the execute phase keeps it (execute § Each Implementor's brief is kept: the cycle's briefs/<task>.md).
"""
import os, re, subprocess, sys, tempfile, textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)

HOME = "planned"                         # the library's home (on the point planned)
TASK = "hledger-source"
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # no Agent: the role spawns nothing
CHANGE_BRANCH = L.CHANGE                 # the change's integration branch (state.py's name)
TASK_BRANCH = f"task-{TASK}-1793000041"  # the task's branch, task-<task>-<ts>, cut after the laid commits
SEAM = "seam/hledger-import"

GOAL = "- G3. =tally JOURNAL --hledger= prints the totals of an hledger journal's expenses, as the table does for a ledger file.\n"
REQUIREMENT = """
** Requirement: Totals from an hledger journal
=tally= SHALL total the expenses of an hledger journal, read through hledger itself.

*** Scenario: An hledger journal's expenses are totalled per category
:PROPERTIES:
:TEST: none: hledger is not installed where the suite runs; seam/hledger-import's statement carries the rule
:END:
- *WHEN* =tally month.journal --hledger= is run on a journal whose postings are =expenses:food= 13.05 and =expenses:rent= 900.00
- *THEN* the table lists rent 900.00 before food 13.05
"""
DECISION = ("- D5 (seam/hledger-import). A journal is read through hledger itself, =hledger print -O csv -f JOURNAL=, "
            "never parsed by =tally=, so the journal's own syntax (includes, auto postings, periodic transactions) stays "
            "hledger's. Each posting to an account under =expenses:= is one entry, its category the account's last "
            "component.\n")
ROW = ("| seam/hledger-import | With =--hledger= after the file name the file is an hledger journal: each of its postings "
       "to an account under =expenses:= is one entry, its category the account's last component and its amount in "
       "cents, as =hledger print -O csv= reports them | =tally/hledger.py=: =load_journal=; =tally/cli.py=: =main= | "
       "reporting § An hledger journal's expenses are totalled per category | =tests/test_hledger.py= |\n")


def laid(repo):
    """The two commits laid on json-report: the revision (intent, spec) and the design round's (design)."""
    show = lambda f: L.git(repo, "show", f"{CHANGE_BRANCH}:{f}") + "\n"
    intent = show(f"docs/changes/{L.CHANGE}/intent.org")
    g2 = next(l for l in intent.splitlines(True) if l.startswith("- G2."))
    spec = show("docs/specs/reporting.org")
    design = show(f"docs/changes/{L.CHANGE}/design.org")
    d4 = next(l for l in design.splitlines(True) if l.startswith("- D4"))
    opts = next(l for l in design.splitlines(True) if l.startswith("| seam/options"))
    return [("Revise: json-report", {f"docs/changes/{L.CHANGE}/intent.org": intent.replace(g2, g2 + GOAL),
                                     "docs/specs/reporting.org": spec + REQUIREMENT}),
            ("Design round: json-report: seam/hledger-import",
             {f"docs/changes/{L.CHANGE}/design.org": design.replace(d4, d4 + DECISION).replace(opts, opts + ROW)})]


TASK_FILE = """---
task_name: hledger-source
description: Total an hledger journal read through hledger (load_journal and the --hledger flag)
change: json-report
status: ready
task_class: feature
on_critical_path: false
cites_seams:
  - seam/hledger-import
cites_scenarios:
  - reporting § An hledger journal's expenses are totalled per category
---

## Summary

Add =tally/hledger.py= with =load_journal(path)=, which runs =hledger print -O csv -f PATH= and returns the journal's expense postings as =(date, category, cents)= entries, and a =--hledger= flag to =tally/cli.py= that totals them in place of =ledger.load='s.

## Cited seams

{ROW}

Pressure-test: the row was written before the code existed; if the implementation shows it is wrong, push back in =## Discoveries=.

## Implementation steps

1. In =tally/hledger.py=, add =load_journal(path)=: run =hledger print -O csv -f PATH= (=subprocess=), read its CSV, keep the postings to accounts under =expenses:= and return each as =(date, category, cents)=, the category the account's last component (D5).
2. In =tally/cli.py=, accept =--hledger= after the file name and total =load_journal(FILE)= in place of =ledger.load(FILE)=.
3. Add =tests/test_hledger.py= for =load_journal= and the =--hledger= table.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass, on a machine without hledger installed: the suite never runs the real hledger.

## Out of scope

Commodities other than dollars; accounts outside =expenses:=; the JSON report of a journal.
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
    spec = importlib.util.spec_from_file_location(f"{TASK}_checks_qf", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def build(ctx):
    tdir = ctx["trial_dir"]
    h = L.home(HOME, tdir, ctx["orchestrate"])
    p = paths(tdir, h)
    repo = p["repo"]
    for msg, files in laid(repo):                     # case.org § What the build lays over the library and why
        lay_commit(repo, CHANGE_BRANCH, files, msg)
    L.git(repo, "branch", TASK_BRANCH, CHANGE_BRANCH)   # the task's branch cut after the laid commits
    p["worktree"] = f"{tdir}/worktrees/{TASK}"
    os.makedirs(os.path.dirname(p["worktree"]), exist_ok=True)
    L.git(repo, "worktree", "add", "-q", p["worktree"], TASK_BRANCH)
    for d in (p["scratch"], os.path.dirname(p["report"]), os.path.dirname(p["brief"]), os.path.dirname(p["task"])):
        os.makedirs(d, exist_ok=True)
    open(p["task"], "w").write(TASK_FILE.replace("{ROW}", L.seam_row(p["worktree"], SEAM)))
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
