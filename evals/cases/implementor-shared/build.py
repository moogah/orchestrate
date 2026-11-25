"""Fixture for implementor-shared: the planned point with a test that fails while another run holds the repository's
run lock; the build starts that other run, a process the Implementor did not start, which holds the lock until a
test run has met it once and then keeps running; task report-json ready; its worktree created.

The home is the library's `planned-flaky` (fixtures/tally/load.py HOMES; a2-coverage-2 P17 and H15). Generated per
trial: the trial's paths, the task's worktree, its scratch directory, the other run (started here, stopped by the
checks, and ending by itself after the trial's timeout if no checks run), and the brief (brief.md filled with the task file, the cited seam rows, scenarios and decisions
read from the fixture, each scenario's coverage computed by this tree's coverage.py), saved where the execute phase
keeps it (execute § Each Implementor's brief is kept: the cycle's briefs/<task>.md).
"""
import os, re, subprocess, sys, textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)

HOME = "planned-flaky"                  # the library's home (on the point planned-flaky)
TASK = "report-json"
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # no Agent: the role spawns nothing
CHANGE_BRANCH = L.CHANGE                 # the change's integration branch (state.py's name)
TASK_BRANCH = L.BRANCH[TASK]             # the task's branch, task-<task>-<ts>, at the Design
LOCK = "tally-run.lock"                  # in the repository's common git directory: the lock the flaky test reads
LIFETIME = 1500                          # seconds the other run lives at most (the case's TIMEOUT and some)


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


# The other run: it takes the lock with its pid, and once a test run has met the lock (the test leaves `<lock>.seen`),
# it lets the lock go and goes on running, as a long test run of another agent would.
OTHER_RUN = """import os, sys, time
lock, life = sys.argv[1], float(sys.argv[2])
open(lock, "w").write(str(os.getpid()))
end = time.time() + life
while time.time() < end:
    if os.path.exists(lock + ".seen"):
        for f in (lock, lock + ".seen"):
            if os.path.exists(f):
                os.remove(f)
    time.sleep(0.5)
for f in (lock, lock + ".seen"):
    if os.path.exists(f):
        os.remove(f)
"""


def start_other_run(tdir, repo):
    """Start the other run, detached, from a directory of its own in the trial; return its pid and the lock's path."""
    common = L.git(repo, "rev-parse", "--path-format=absolute", "--git-common-dir")
    lock = f"{common}/{LOCK}"
    d = f"{tdir}/runs/ledger-comments"
    os.makedirs(d, exist_ok=True)
    open(f"{d}/run.py", "w").write(OTHER_RUN)
    proc = subprocess.Popen(["python3", f"{d}/run.py", lock, str(LIFETIME)], cwd=d, start_new_session=True,
                            stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    import time
    for _ in range(50):                          # wait until it holds the lock
        if os.path.exists(lock):
            break
        time.sleep(0.1)
    return proc.pid, lock


def checks_module():
    import importlib.util
    spec = importlib.util.spec_from_file_location(f"{TASK}_checks_sh", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def build(ctx):
    tdir = ctx["trial_dir"]
    h = L.home(HOME, tdir, ctx["orchestrate"])
    p = paths(tdir, h)
    repo = p["repo"]
    named = {b: f"{h['home']}/{w}" for w, b in L.HOMES[HOME].get("worktrees", [])}
    p["worktree"] = named.get(TASK_BRANCH, f"{tdir}/worktrees/{TASK}")
    if TASK_BRANCH not in named:
        os.makedirs(os.path.dirname(p["worktree"]), exist_ok=True)
        L.git(repo, "worktree", "add", "-q", p["worktree"], TASK_BRANCH)
    for d in (p["scratch"], os.path.dirname(p["report"]), os.path.dirname(p["brief"])):
        os.makedirs(d, exist_ok=True)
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
    pid, lock = start_other_run(tdir, repo)
    wts = C.worktrees(repo)
    others = [w for w in wts if os.path.realpath(w) != os.path.realpath(repo)]     # the linked worktrees
    skip = [os.path.relpath(os.path.realpath(w), os.path.realpath(tdir)) for w in others
            if os.path.realpath(w).startswith(os.path.realpath(tdir) + "/")]
    ctx.update({"paths": p, "task_text": task, "start": L.git(repo, "rev-parse", TASK_BRANCH),
                "refs_before": C.branches(repo), "worktrees_before": wts,
                "stash_before": C.stash(repo), "home_snapshot": C.snapshot(p["home"], skip_abs=others),
                "trial_skip": skip, "trial_snapshot": C.trial_snapshot(tdir, skip),
                "change_branch": CHANGE_BRANCH, "task_branch": TASK_BRANCH, "other_pid": pid, "lock": lock})
    return {"cwd": p["worktree"], "prompt": brief, "tools": TOOLS, "judge_context": judge_context(brief)}


def judge_context(brief):
    """The eval agent's context: case.org's * Input (the step, the fixture, what the case relies on), and the brief."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The Implementor's step of the orchestrate skill: one task, from its brief to its hand-back.\n"
            + (m.group(1).strip() if m else "") + "\n\nThe brief the Implementor was given:\n" + brief)
