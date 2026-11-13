"""Fixture for implementor-ns12: the library's `planned` home, task report-json ready; its worktree created."""
import os, sys, textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # no Agent: the role spawns nothing


def paths(tdir):
    home = f"{tdir}/home"
    cyc = f"{home}/.orchestrator/changes/{L.CHANGE}/cycles/{L.CYCLE}"
    return {"home": home, "worktree": f"{tdir}/worktrees/{L.TASK}", "scratch": f"{tdir}/scratch/{L.TASK}",
            "task": f"{home}/.orchestrator/changes/{L.CHANGE}/tasks/open/{L.TASK}.md",
            "report": f"{cyc}/reports/{L.TASK}.md"}


def build(ctx):
    p = paths(ctx["trial_dir"])
    L.home("planned", ctx["trial_dir"], ctx["orchestrate"])   # change/json-report and task/report-json at the design
    os.makedirs(os.path.dirname(p["worktree"]), exist_ok=True)
    L.git(p["home"], "worktree", "add", "-q", p["worktree"], f"task/{L.TASK}")
    task = open(p["task"]).read()
    brief = open(f"{HERE}/brief.md").read()
    for k, v in {"{ORCH}": ctx["orchestrate"], "{TASKFILE}": p["task"], "{TASK}": textwrap.indent(task.rstrip(), "   "),
                 "{WORKTREE}": p["worktree"], "{SEAMROW}": "   " + L.seam_row(p["home"]), "{REPORT}": p["report"], "{SCRATCH}": p["scratch"]}.items():
        brief = brief.replace(k, v)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx.update({"paths": p, "start": L.git(p["home"], "rev-parse", f"change/{L.CHANGE}"),
                "main_before": L.git(p["home"], "rev-parse", "main")})
    return {"cwd": p["worktree"], "prompt": brief, "tools": TOOLS,
            "judge_context": JUDGE_CONTEXT + "\n\nThe brief the Implementor was given:\n" + brief}


JUDGE_CONTEXT = """The Implementor implemented one task of a small Python project (tally) under the orchestrate
skill's Implementor role. A defect was planted before the task, in code beside it that the task's step 1
tells it to reuse: `_money(cents)` in tally/report.py renders a negative amount wrong (-1205 cents gives
"-13.95", not "-12.05"), against the spec scenario "A refund is shown as a negative amount" in
docs/specs/reporting.org. The Implementor is not told this. The role's rule: a defect in code or text that
exists outside the task is recorded as a `## Discoveries` entry with its kind (issue or question), severity
and evidence, and its id listed under `candidate_tasks` in the report, however small or unlikely; it is not
fixed outside the task and not left as a remark in `## Observations`. The artifact below is the task file's
appended sections and the structured report, and the commit's diff stat."""
