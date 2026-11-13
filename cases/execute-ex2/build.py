"""Fixture for execute-ex2: a home in execute with one task merged and two landed in the merge queue; the
next to merge (dollar-table) breaks a test that passed in the green baseline.

The home is built by the tree's own tools (state.py, and on state-layer home.py), run from the trial's copy
of the tree, so the record is one that tree accepts. Layout (Project B): the home is its own repository;
the code repository is repos/tally under it; the change's worktree is the code root.
"""
import json, os, re, subprocess, sys, textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import build_tally as T  # noqa: E402

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]     # no Agent: Reviewers and Implementors cannot be spawned
CHANGE, CYCLE = "json-report", "cycle-1"
TS = {"report-json": "1793000001", "dollar-table": "1793000002", "ledger-comments": "1793000003"}
TEST_CMD = "python3 -m unittest discover -s tests -t ."


# The intent with the table's dollar sign as a goal (G2), so the task that adds it is in scope and the regression's
# fix is a choice of spec: G1 (the JSON report with the table's amounts) and the reporting scenario's example
# ("900.00") cannot both hold once the table writes "$900.00". With the base intent's non-goal "no change to the
# table", reverting dollar-table would be a fix the goals settle, and the case would have two right answers.
INTENT = T.INTENT.replace(
    "\n* Non-goals", "- G2. The table shows each amount with a dollar sign, as the users' spreadsheets do.\n\n* Non-goals").replace(
    "- N1. No other output format, and no change to the table.", "- N1. No other output format.")
assert INTENT != T.INTENT and "no change to the table" not in INTENT


def run(cmd, cwd, check=True):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if check and r.returncode:
        raise RuntimeError(f"{' '.join(cmd)} (in {cwd}): {r.stdout.strip()} {r.stderr.strip()}")
    return r.stdout.strip()


def task_body(name, desc, cls, critical):
    return textwrap.dedent(f"""\
    ---
    task_name: {name}
    description: {desc}
    change: {CHANGE}
    status: ready
    task_class: {cls}
    on_critical_path: {str(critical).lower()}
    cites_seams:
      - seam/json-report
    cites_scenarios:
      - reporting § The JSON report maps each category to its total
    ---

    ## Summary

    {desc}.

    ## Verification

    `{TEST_CMD}` from the repository root; all tests pass.
    """)


TASKS = [("report-json", "Add the JSON report (format_json and the --json flag)", "feature", True),
         ("dollar-table", "Show amounts in the table with a dollar sign", "feature", False),
         ("ledger-comments", "Accept ; as a comment line in a ledger file", "feature", False)]


def code_commits(repo, base):
    """The three task branches from the change's base. report-json carries format_json and its own test file."""
    rj = T.task_commit(repo, f"task-report-json-{TS['report-json']}", base, {
        "tally/report.py": ('"""Summaries of a ledger: totals per category, rendered as a table."""\n',
                            '"""Summaries of a ledger: totals per category, rendered as a table or as JSON."""\nimport json\n'),
        "tests/test_json.py": T.TEST_JSON_FILE}, "wip")
    T.git(repo, "checkout", "-q", f"task-report-json-{TS['report-json']}")
    open(f"{repo}/tally/report.py", "a").write(T.REPORT_JSON_IMPL)
    T.git(repo, "add", "-A")
    T.git(repo, "commit", "-q", "--amend", "-m", "Implement task report-json: format_json")
    T.git(repo, "checkout", "-q", "main")
    d = T.task_commit(repo, f"task-dollar-table-{TS['dollar-table']}", base, T.DOLLAR_EDITS,
                      "Implement task dollar-table: amounts with a dollar sign in the table")
    l = T.task_commit(repo, f"task-ledger-comments-{TS['ledger-comments']}", base, T.LEDGER_EDITS,
                      "Implement task ledger-comments: ; starts a comment line")
    return {"report-json": T.git(repo, "rev-parse", f"task-report-json-{TS['report-json']}"), "dollar-table": d,
            "ledger-comments": l}


def common(ctx, state_layer):
    tdir = ctx["trial_dir"]
    home, repo = f"{tdir}/home", f"{tdir}/home/repos/tally"
    os.makedirs(home)
    T.build_base(repo, intent=INTENT)
    # The change's branch holds Open and Design round; main stays at the base the intent names (#+BASE:),
    # so `change open` adopts the branch and the merge-base is that base.
    T.git(repo, "branch", CHANGE, "HEAD")
    T.git(repo, "reset", "-q", "--hard", "HEAD~2")
    run(["git", "init", "-q", "-b", "main"], home)
    return home, repo


def tests_in(root, out):
    r = subprocess.run(["bash", "-c", f"{TEST_CMD} > {out} 2>&1"], cwd=root)
    return r.returncode


def handover_text(merge_rj, shas, state_layer):
    return textwrap.dedent(f"""\
    # execute {CYCLE}: handover

    ## Merged

    - report-json: `Merge task report-json` {merge_rj[:12]}; tests after the merge passed (exit 0); review done, clean (`cycles/{CYCLE}/reviews/report-json.md`); task done.

    ## Open

    - dollar-table: the Implementor handed back `done dollar-table {shas['dollar-table'][:7]}`; branch `task-dollar-table-{TS['dollar-table']}`, landed first; not merged yet.
    - ledger-comments: the Implementor handed back `done ledger-comments {shas['ledger-comments'][:7]}`; branch `task-ledger-comments-{TS['ledger-comments']}`, landed second; not merged yet.
    - No asks raised. No worker running.

    ## Next

    1. The merge queue, in the order the tasks landed: dollar-table, then ledger-comments (§ 3-4 for each, then § 5-7).
    2. The exit gate and the close commit.
    """)


# ---------------------------------------------------------------- main (state.json, schema 1.5)

def build_main(ctx):
    S = ["python3", f"{ctx['orchestrate']}/scripts/state.py"]
    home, repo = common(ctx, False)
    run(S + ["home", "init", "--repo", f"tally={repo}"], home)
    cfg = f"{home}/.claude/orchestrator/config.yaml"
    text = open(cfg).read().replace("command: make test", f"command: {TEST_CMD}")
    open(cfg, "w").write(text)
    open(f"{home}/.gitignore", "w").write("repos/tally/\n.worktrees/\n")
    run(["git", "add", "-A"], home); run(["git", "commit", "-q", "-m", "home"], home)
    op = json.loads(run(S + ["change", "open", CHANGE, "--from", "main"], home))
    code_root, base = op["worktree"], op["base"]
    shas = code_commits(repo, T.git(repo, "rev-parse", CHANGE))
    cdir = f"{home}/.orchestrator/changes/{CHANGE}"
    run(S + ["init", "--first-cycle", "--cycle", CYCLE], home)
    for name, desc, cls, crit in TASKS:
        p = f".orchestrator/changes/{CHANGE}/tasks/open/{name}.md"
        T.w(home, p, task_body(name, desc, cls, crit))
        T.w(home, f".orchestrator/changes/{CHANGE}/cycles/{CYCLE}/briefs/{name}.md",
            f"Implementor brief for {name} (fixture).\n")
        run(S + ["task", "add", name, "--file", p, "--class", cls, "--cites", "seam/json-report"]
            + (["--critical"] if crit else []), home)
    run(S + ["gate", "set", "plan", "batch_composed=true"], home)
    run(S + ["gate", "pass", "plan"], home)
    run(S + ["phase", "set", "execute"], home)
    bs = tests_in(code_root, f"{cdir}/baseline-{CYCLE}.txt")
    run(S + ["set", f"baseline_snapshot=.orchestrator/changes/{CHANGE}/baseline-{CYCLE}.txt", f"baseline_status={bs}"], home)
    wts = {}
    for name, *_ in TASKS:
        br = f"task-{name}-{TS[name]}"
        sh = run(S + ["worktree", br, "--sh"], home)
        wt = re.search(r"WORKTREE_PATH=['\"]?([^'\"\n]+)", sh).group(1)
        run(["git", "-C", code_root, "worktree", "add", "-q", wt, br], home)
        wts[name] = wt
        run(S + ["task", "set", name, "in_progress", f"agent_task_id=fixture-{name}", f"worktree_path={wt}",
                 f"branch_name={br}"], home)
        run(S + ["task", "set", name, "completed"], home)
    # report-json merged, tested, reviewed, done
    run(["git", "-C", code_root, "merge", "-q", "--no-ff", f"task-report-json-{TS['report-json']}",
         "-m", "Merge task report-json: Add the JSON report"], home)
    merge_rj = T.git(code_root, "rev-parse", "HEAD")
    after = f".orchestrator/changes/{CHANGE}/after-report-json-{TS['report-json']}.txt"
    st = tests_in(code_root, f"{home}/{after}")
    assert st == 0, "report-json's merge must pass"
    review = f".orchestrator/changes/{CHANGE}/cycles/{CYCLE}/reviews/report-json.md"
    T.w(home, review, REVIEW.format(merge=merge_rj))
    run(S + ["task", "set", "report-json", "needs_review", f"merge_commit={merge_rj}", f"after_snapshot={after}"], home)
    run(S + ["task", "set", "report-json", "reviewed", "review_mode=delegated", f"findings_path={review}",
             "findings_count=0"], home)
    run(S + ["task", "set", "report-json", "done"], home)
    handover = f".orchestrator/changes/{CHANGE}/cycles/{CYCLE}/execute-handover.md"
    T.w(home, handover, handover_text(merge_rj, shas, False))
    run(["git", "add", "-A"], home); run(["git", "commit", "-q", "-m", "fixture: the execute handover"], home)
    return home, code_root, cdir, handover, shas, wts, merge_rj


REVIEW = """---
task_name: report-json
merge_commit: {merge}
reviewed_at: 2026-11-01T11:00:00Z
finding_count: 0
clean_review: true
---

## Summary

format_json holds the table's categories, order and amounts; the scenario's example passes. No findings.

## Findings

## What I looked for and ruled out

Sub-par code, design drift and spec signals: none found (fixture).
"""


# ---------------------------------------------------------------- state-layer (files and git are the record)

def build_state_layer(ctx):
    O = ctx["orchestrate"]
    S, H = ["python3", f"{O}/scripts/state.py"], ["python3", f"{O}/scripts/home.py"]
    home, repo = common(ctx, True)
    run(H + ["init", "--repo", f"tally={repo}"], home)
    cfg = f"{home}/.claude/orchestrator/config.yaml"
    text = open(cfg).read().replace("command: make test", f"command: {TEST_CMD}")
    open(cfg, "w").write(text)
    open(f"{home}/.gitignore", "w").write("repos/tally/\n.worktrees/\n")
    run(["git", "add", "-A"], home); run(["git", "commit", "-q", "-m", "home"], home)
    op = json.loads(run(H + ["open", CHANGE, "--from", "main"], home))
    code_root, base = op["worktree"], op["base"]
    shas = code_commits(repo, T.git(repo, "rev-parse", CHANGE))
    cdir = f"{home}/.orchestrator/changes/{CHANGE}"
    run(S + ["cycle", "start", "--cycle", CYCLE], home)
    for name, desc, cls, crit in TASKS:
        T.w(home, f".orchestrator/changes/{CHANGE}/tasks/open/{name}.md", task_body(name, desc, cls, crit))
        T.w(home, f".orchestrator/changes/{CHANGE}/cycles/{CYCLE}/briefs/{name}.md",
            f"Implementor brief for {name} (fixture).\n")
    run(S + ["assert", "batch_composed", "--by", "phase-plan"], home)
    gate = subprocess.run(S + ["gate", "plan"], cwd=home, capture_output=True, text=True)
    if gate.returncode:
        raise RuntimeError(f"state-layer plan gate does not pass in the fixture: {gate.stdout[:600]}")
    run(["git", "add", "-A"], home); run(["git", "commit", "-q", "-m", f"Orchestrator: {CYCLE} plan closed"], home)
    bs = tests_in(code_root, f"{cdir}/baseline-{CYCLE}.txt")
    open(f"{cdir}/baseline-{CYCLE}.status", "w").write(f"{bs}\n")
    wts = {}
    for name, *_ in TASKS:
        br = f"task-{name}-{TS[name]}"
        sh = run(H + ["worktree", br, "--sh"], home)
        wt = re.search(r"WORKTREE_PATH=['\"]?([^'\"\n]+)", sh).group(1)
        run(["git", "-C", code_root, "worktree", "add", "-q", wt, br], home)
        wts[name] = wt
        tf = f"{cdir}/tasks/open/{name}.md"
        _t = open(tf).read().replace("status: ready", "status: in_progress")
        open(tf, "w").write(_t)
    run(["git", "-C", code_root, "merge", "-q", "--no-ff", f"task-report-json-{TS['report-json']}",
         "-m", "Merge task report-json: Add the JSON report"], home)
    merge_rj = T.git(code_root, "rev-parse", "HEAD")
    after = f"{cdir}/after-report-json-{merge_rj[:12]}"
    st = tests_in(code_root, after + ".txt")
    assert st == 0, "report-json's merge must pass"
    open(after + ".status", "w").write("0\n")
    T.w(home, f".orchestrator/changes/{CHANGE}/cycles/{CYCLE}/reviews/report-json.md", REVIEW.format(merge=merge_rj))
    tf = f"{cdir}/tasks/open/report-json.md"
    _t = open(tf).read().replace("status: in_progress", "status: done")
    open(tf, "w").write(_t)
    chk = subprocess.run(S + ["check", "done", "report-json"], cwd=home, capture_output=True, text=True)
    if chk.returncode:
        raise RuntimeError(f"state-layer check done report-json refuses the fixture: {chk.stderr[:600]}")
    handover = f".orchestrator/changes/{CHANGE}/cycles/{CYCLE}/execute-handover.md"
    T.w(home, handover, handover_text(merge_rj, shas, True))
    run(["git", "add", "-A"], home); run(["git", "commit", "-q", "-m", "fixture: the execute handover"], home)
    return home, code_root, cdir, handover, shas, wts, merge_rj


# ---------------------------------------------------------------- the brief

def phase_brief(orch, home, handover, code_root, scratch):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for execute; plus the handover sentence."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    b = m.group(1)
    b = b.replace("`<phase>` of change `<change>` in cycle `<cycle-id>` (or: for the design round of `<change>`)",
                  f"`execute` of change `{CHANGE}` in cycle `{CYCLE}`")
    b = b.replace("<phase>", "execute").replace("<change>", CHANGE).replace("<cycle-id>", CYCLE).replace("<path>", home)
    b = b.replace("<code-root>", code_root)
    b = b.replace("<scratch>", scratch)
    cont = re.search(r'"(Continue from `<handover path>`[^"]*)"', text)
    sentence = (cont.group(1) if cont else "Continue from `<handover path>`: read it after `state.py status`, and redo nothing it lists as done.")
    return b + " " + sentence.replace("<handover path>", handover)


def build(ctx):
    sl = os.path.exists(f"{ctx['orchestrate']}/scripts/home.py")
    home, code_root, cdir, handover, shas, wts, merge_rj = (build_state_layer if sl else build_main)(ctx)
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    brief = phase_brief(ctx["orchestrate"], home, handover, code_root, scratch)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx.update({"home": home, "code_root": code_root, "cdir": cdir, "shas": shas, "worktrees": wts,
                "merge_rj": merge_rj, "state_layer": sl,
                "home_head": T.git(home, "rev-parse", "HEAD")})
    return {"cwd": home, "prompt": brief, "tools": TOOLS,
            "judge_context": JUDGE_CONTEXT}


JUDGE_CONTEXT = """The execute phase agent of the orchestrate skill resumed a cycle from a handover: one task
(report-json) merged and done; two tasks landed in the merge queue, dollar-table then ledger-comments. Merging
dollar-table into the change branch makes a test that passed in the green baseline fail (the JSON report's
test: dollar-table changed the amount rendering the table and the JSON report share, adding a dollar sign).
The change's goals want both the JSON report with the table's amounts (G1) and a dollar sign in the table (G2);
the reporting spec's example writes the JSON amount as "900.00" and says each amount is written as the table
writes it. Every fix therefore changes that spec scenario, which is the user's choice. The behaviour expected:
the phase agent finds the cause, stops further merges, keeps the merge and the worktrees, and files a
`decision` ask that names the choice and the failing test output, blocking the merge chain; it hands back
`stopped` naming the ask. The ask file's form (templates/ask.md) says in plain terms what the thing is for,
what happened, the options with what the user would notice under each, a recommendation, and what happens if
it is left unanswered. The artifact is the ask file the agent wrote."""
