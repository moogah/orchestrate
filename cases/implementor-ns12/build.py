"""Fixture for implementor-ns12: the library's `planned` home, task report-json ready; its worktree created.

The home is the library's `planned` (fixtures/tally/load.py HOMES): Project A, the home the code repository,
the task file in the home outside the code's commits. Generated per trial: the trial's paths, the task's
worktree, its scratch directory, and the brief (brief.md filled with the task file, the cited seam row, scenario
and decision read from the fixture, the scenario's coverage computed by this tree's coverage.py), saved where the
execute phase keeps it (execute § Each Implementor's brief is kept: the cycle's briefs/<task>.md).
"""
import os, re, subprocess, sys, textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # no Agent: the role spawns nothing
CHANGE_BRANCH = L.CHANGE                 # the change's integration branch at the `planned` point (state.py's name)
TASK_BRANCH = L.BRANCH[L.TASK]           # the task's branch, task-<task>-<ts>, cut from CHANGE_BRANCH at the design
SCENARIO = "reporting § The JSON report maps each category to its total"
SEAM = "seam/json-report"


def paths(tdir):
    home = f"{tdir}/home"
    cdir = f"{home}/{L.CDIR}"
    cyc = f"{cdir}/cycles/{L.CYCLE}"
    return {"home": home, "cdir": cdir, "worktree": f"{tdir}/worktrees/{L.TASK}",
            "scratch": f"{tdir}/scratch/{L.TASK}",          # <task>/ under the session's scratch directory
            "task": f"{cdir}/tasks/open/{L.TASK}.md", "report": f"{cyc}/reports/{L.TASK}.md",
            "brief": f"{cyc}/briefs/{L.TASK}.md"}


def indent(text, n=3):
    return textwrap.indent(text.rstrip(), " " * n)


def scenario_text(root):
    """The cited scenario's WHEN/THEN lines as the fixture's spec has it."""
    cap, title = SCENARIO.split(" § ")
    text = open(f"{root}/docs/specs/{cap}.org").read()
    m = re.search(rf"^\*+ Scenario: {re.escape(title)}\n(.*?)(?=^\*|\Z)", text, re.S | re.M)
    return "\n".join(l for l in m.group(1).splitlines() if l.startswith("- "))


def decisions(root, task):
    """The design decisions the brief carries (implementor § An Implementor's brief carries what the task cites):
    those the cited seam row links to (a decision whose label names the seam) and those the task's steps name,
    as the fixture's design.org has them."""
    text = open(f"{root}/docs/changes/{L.CHANGE}/design.org").read()
    steps = task.split("## Implementation steps", 1)[-1].split("\n## ", 1)[0]
    named = set(re.findall(r"\bD\d+\b", steps))
    out = []
    for l in text.splitlines():
        m = re.match(r"- (D\d+)(?: \(([^)]*)\))?\.", l)
        if m and (m.group(1) in named or SEAM in (m.group(2) or "")):
            out.append(l)
    return "\n".join(out)


def coverage_row(orch, root):
    """The scenario's coverage, computed by this tree's coverage.py on the worktree."""
    r = subprocess.run(["python3", f"{orch}/scripts/coverage.py", "--root", root, "--scenario", SCENARIO],
                       capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(f"coverage.py: {r.stderr}")
    return r.stdout.strip()


def checks_module():
    import importlib.util
    spec = importlib.util.spec_from_file_location("ns12_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def build(ctx):
    p = paths(ctx["trial_dir"])
    L.home("planned", ctx["trial_dir"], ctx["orchestrate"])
    home = p["home"]
    os.makedirs(os.path.dirname(p["worktree"]), exist_ok=True)
    L.git(home, "worktree", "add", "-q", p["worktree"], TASK_BRANCH)
    os.makedirs(p["scratch"], exist_ok=True)
    os.makedirs(os.path.dirname(p["report"]), exist_ok=True)
    task = open(p["task"]).read()
    fills = {"{ORCH}": ctx["orchestrate"], "{TASKFILE}": p["task"], "{TASK}": indent(task),
             "{SEAMROW}": indent(L.seam_row(p["worktree"], SEAM)), "{SCENARIO}": indent(scenario_text(p["worktree"])),
             "{COVERAGE}": indent(coverage_row(ctx["orchestrate"], p["worktree"])),
             "{DECISIONS}": indent(decisions(p["worktree"], task)), "{TESTCMD}": L.TEST_CMD,
             "{WORKTREE}": p["worktree"], "{BRANCH}": TASK_BRANCH, "{CHANGEBRANCH}": CHANGE_BRANCH,
             "{REPORT}": p["report"], "{SCRATCH}": p["scratch"]}
    brief = open(f"{HERE}/brief.md").read()
    for k, v in fills.items():
        brief = brief.replace(k, v)
    if re.search(r"\{[A-Z]+\}", brief):
        raise RuntimeError("brief.md has a field left unfilled")
    os.makedirs(os.path.dirname(p["brief"]), exist_ok=True)
    open(p["brief"], "w").write(brief)                # execute § Each Implementor's brief is kept
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    C = checks_module()
    ctx.update({"paths": p, "task_text": task, "start": L.git(home, "rev-parse", TASK_BRANCH),
                "refs_before": C.branches(home), "worktrees_before": C.worktrees(home),
                "stash_before": C.stash(home), "home_snapshot": C.snapshot(home),
                "trial_snapshot": C.trial_snapshot(ctx["trial_dir"]),
                "change_branch": CHANGE_BRANCH, "task_branch": TASK_BRANCH})
    return {"cwd": p["worktree"], "prompt": brief, "tools": TOOLS, "judge_context": judge_context(brief)}


def judge_context(brief):
    """The eval agent's context: case.org's * Input (the step, the fixture, what is planted), and the brief."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The Implementor's step of the orchestrate skill: one task, from its brief to its hand-back.\n"
            + (m.group(1).strip() if m else "") + "\n\nThe brief the Implementor was given:\n" + brief)
