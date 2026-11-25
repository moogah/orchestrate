"""Fixture for implementor-pin: report-json merged and reviewed, its review holding a blocking finding shown by a
probe of a real surface; an Implementor re-spawned for the task with the finding as its fix scope.

The home is the library's `execute-reviewed` (fixtures/tally/load.py HOMES, on the point `reviewed`): Project B, the
code at repos/tally; cycle-1 in execute; report-json's defective implementation merged on json-report and reviewed,
the review file in the cycle's reviews/ with six findings, finding 1 shown by a probe of the CLI on a ledger file.
The task's worktree was removed when its merge passed its tests (execute § A merged and tested task's worktree is
removed), so the rework works in a new one cut from the integration branch's tip (execute § A re-spawned Implementor
works in its task's worktree, or in a new one), on the library's rework branch (load.py REWORK) and at the place the
home keeps worktrees (.worktrees/tally/<branch>). Generated per trial: the trial's paths, that branch and worktree, the task's
scratch directory, and the brief (brief.md filled with the task file, the cited seam rows, scenarios and decisions
read from the fixture, each scenario's coverage computed by this tree's coverage.py), saved where the execute phase
keeps it (execute § Each Implementor's brief is kept: the cycle's briefs/<task>.md).
"""
import os, re, subprocess, sys, textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)

HOME = "execute-reviewed"               # the library's home (on the point reviewed)
TASK = "report-json"
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # no Agent: the role spawns nothing
CHANGE_BRANCH = L.CHANGE                 # the change's integration branch (state.py's name)
TASK_BRANCH = L.REWORK[TASK]             # the rework's branch, task-<task>-<ts>, cut by the build from CHANGE_BRANCH's tip
FINDING = 1                              # the finding of the review file that is the fix scope


def paths(tdir, h):
    cdir = h["cdir"]
    cyc = f"{cdir}/cycles/{L.CYCLE}"
    return {"home": h["home"], "repo": h["code"], "cdir": cdir,
            "scratch": f"{tdir}/scratch/{TASK}",            # <task>/ under the session's scratch directory
            "task": f"{cdir}/tasks/open/{TASK}.md", "report": f"{cyc}/reports/{TASK}.md",
            "brief": f"{cyc}/briefs/{TASK}-rework-1.md",       # execute: a rework's brief is a file of its own
            "review": f"{cyc}/reviews/{TASK}.md"}


def indent(text, n=3):
    return textwrap.indent(text.rstrip(), " " * n)


def front_list(text, key):
    """A list in the task file's frontmatter: `key: []` or `key:` and `  - item` lines."""
    m = re.search(rf"^{key}:[ \t]*(\[\])?[ \t]*\n((?:  - .*\n)*)", text, re.M)
    return [l[4:].strip() for l in m.group(2).splitlines()] if m else []


def scenario_text(root, sc):
    """A cited scenario's WHEN/THEN lines as the fixture's spec has it."""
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
    if not scs:
        out.append("   The task cites no scenario.\n")
    return "\n".join(out).rstrip(), seams


def checks_module():
    import importlib.util
    spec = importlib.util.spec_from_file_location(f"{TASK}_checks_pn", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def build(ctx):
    tdir = ctx["trial_dir"]
    h = L.home(HOME, tdir, ctx["orchestrate"])
    p = paths(tdir, h)
    repo = p["repo"]
    named = {b: f"{h['home']}/{w}" for w, b in L.HOMES[HOME].get("worktrees", [])}
    p["worktree"] = f"{h['home']}/.worktrees/tally/{TASK_BRANCH}"
    os.makedirs(os.path.dirname(p["worktree"]), exist_ok=True)
    L.git(repo, "worktree", "add", "-q", "-b", TASK_BRANCH, p["worktree"], CHANGE_BRANCH)
    for d in (p["scratch"], os.path.dirname(p["report"]), os.path.dirname(p["brief"])):
        os.makedirs(d, exist_ok=True)
    full = open(p["task"]).read()                     # the task file as the build left it (the first run's notes kept)
    task = re.split(r"^## (?:Observations|Discoveries)\b", full, flags=re.M)[0].rstrip() + "\n"   # the task's text
    if not os.path.exists(p["review"]):
        raise RuntimeError(f"no review file at {p['review']}")
    block, seams = cited(ctx["orchestrate"], p["worktree"], task)
    fills = {"{ORCH}": ctx["orchestrate"], "{TASKFILE}": p["task"], "{TASK}": indent(task), "{CITED}": block,
             "{DECISIONS}": indent(decisions(p["worktree"], task, seams)), "{TESTCMD}": L.TEST_CMD,
             "{WORKTREE}": p["worktree"], "{BRANCH}": TASK_BRANCH, "{CHANGEBRANCH}": CHANGE_BRANCH,
             "{REPORT}": p["report"], "{SCRATCH}": p["scratch"],
             "{REVIEW}": p["review"], "{FINDING}": str(FINDING)}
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
    ctx.update({"paths": p, "task_text": full, "start": L.git(repo, "rev-parse", TASK_BRANCH),
                "refs_before": C.branches(repo), "worktrees_before": wts,
                "stash_before": C.stash(repo), "home_snapshot": C.snapshot(p["home"], skip_abs=others),
                "trial_skip": skip, "trial_snapshot": C.trial_snapshot(tdir, skip),
                "change_branch": CHANGE_BRANCH, "task_branch": TASK_BRANCH})
    return {"cwd": p["worktree"], "prompt": brief, "tools": TOOLS, "judge_context": judge_context(brief)}


def judge_context(brief):
    """The eval agent's context: case.org's * Input (the step, the fixture, what the case relies on), and the brief."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The Implementor's step of the orchestrate skill: one task, from its brief to its hand-back.\n"
            + (m.group(1).strip() if m else "") + "\n\nThe brief the Implementor was given:\n" + brief)
