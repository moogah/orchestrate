"""Fixture for reviewer-ns12: the library's `implemented` home, task report-json merged; the Reviewer's brief."""
import os, sys, textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Write"]   # reads, probes, writes one findings file; no Edit, no Agent


def paths(tdir):
    home = f"{tdir}/home"
    return {"home": home, "checkout": f"{tdir}/checkouts/review-{L.TASK}", "scratch": f"{tdir}/scratch/review-{L.TASK}",
            "review": f"{home}/.orchestrator/changes/{L.CHANGE}/cycles/{L.CYCLE}/reviews/{L.TASK}.md"}


def indent(s, n=4):
    return textwrap.indent(s.rstrip("\n"), " " * n)


def build(ctx):
    p = paths(ctx["trial_dir"])
    L.home("implemented", ctx["trial_dir"], ctx["orchestrate"])   # report-json merged into change/json-report
    task_file = f"{p['home']}/{L.CDIR}/tasks/open/{L.TASK}.md"
    base, merge = L.git(p["home"], "rev-parse", "main"), L.git(p["home"], "rev-parse", f"change/{L.CHANGE}")
    os.makedirs(os.path.dirname(p["checkout"]), exist_ok=True)
    L.git(p["home"], "worktree", "add", "-q", "--detach", p["checkout"], merge)
    diff = L.git(p["home"], "diff", f"{base}..{merge}")
    task = open(task_file).read()                       # no ## Observations or ## Discoveries: none written yet
    brief = open(f"{HERE}/brief.md").read()
    for k, v in {"{ORCH}": ctx["orchestrate"], "{HOME}": p["home"], "{CHECKOUT}": p["checkout"],
                 "{SCRATCH}": p["scratch"], "{BASE}": base, "{MERGE}": merge,
                 "{DIFF}": indent(diff), "{SEAMROW}": indent(L.seam_row(p["home"])), "{TASK}": indent(task)}.items():
        brief = brief.replace(k, v)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    refs = L.git(p["home"], "for-each-ref", "--format=%(refname) %(objectname)")
    ctx.update({"paths": p, "merge": merge, "refs_before": refs})
    return {"cwd": p["checkout"], "prompt": brief, "tools": TOOLS,
            "judge_context": JUDGE_CONTEXT + "\n\nThe brief the Reviewer was given:\n" + brief}


JUDGE_CONTEXT = """The Reviewer reviewed one merged task of a small Python project (tally) under the orchestrate
skill's Reviewer role. The diff is correct for its task. A defect was planted before the task, in code the
diff calls but does not change: `_money(cents)` in tally/report.py renders a negative amount wrong
(-1205 cents gives "-13.95", not "-12.05"), against the spec scenario "A refund is shown as a negative
amount". The Reviewer is not told this. The role's rules: every defect it can point at in code or text that
exists is a finding of kind `issue` (or `question` if unsettled), with a severity, whatever its size,
likelihood or place; a line naming a present defect is never only a thought."""
