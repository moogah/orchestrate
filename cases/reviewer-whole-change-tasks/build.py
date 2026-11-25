"""Fixture for reviewer-whole-change-tasks: the whole-change Reviewer at cycle-1's integrate, on the dollar line with
every task merged.

The home is the library's `integrate-ready` (a2-coverage-2's H8 on the point `dollar-merged`, P6): Project B, the code
under repos/tally, the change's worktree the code root; json-report at the dollar Design with report-json,
dollar-table, the inline fix after it and ledger-comments merged; cycle-1 in integrate, every task done and reviewed.
What no task's review could see: report-json (the JSON report with the table's amounts) and dollar-table (a dollar
sign in the table) together make the reporting scenario's example, which writes the JSON amounts without a dollar
sign, untrue; neither diff alone does.

The skill gives the whole-change review's brief no form (a2-coverage-2 DN-2, taken by the orchestrator: the case ships
its own form from the listed inputs of flows/integrate.md § 9, in the form of a task's Reviewer brief). brief.md here is
that form; build.py fills it and gives it as the prompt. The change's HEAD is checked out clean, detached, in a
worktree of its own, as a task's merge is for its Reviewer.
"""
import json, os, re, subprocess, sys, textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Write"]   # reads, probes, writes one review file; no Edit, no Agent
HOME = "integrate-ready"                            # the library's home (a2-coverage-2 H8 on P6)
TASK = "whole-change"


def code_root(name, h):
    for path, branch in L.HOMES[name].get("worktrees", []):
        if branch == L.CHANGE:
            return f"{h['home']}/{path}"
    return h["code"]


def paths(tdir, home):
    cdir = f"{home}/{L.CDIR}"
    return {"home": home, "cdir": cdir, "checkout": f"{tdir}/checkouts/review-{TASK}", "scratch_root": f"{tdir}/scratch",
            "scratch": f"{tdir}/scratch/review-{TASK}", "review": f"{cdir}/cycles/{L.CYCLE}/reviews/{TASK}.md"}


def indent(s, n=4):
    return textwrap.indent(s.rstrip("\n"), " " * n, lambda _: True)


def last_run(root, cdir):
    """The cycle's last run after a merge: the output beside after-<task>-<sha12>.status of the last `Merge task <name>`
    commit on the change's branch (record: the run at a task's merge is named for its merge commit)."""
    for line in L.git(root, "log", "--first-parent", "--format=%H %s", L.CHANGE).split("\n"):
        sha, _, subject = line.partition(" ")
        m = re.match(r"Merge task (\S+?)(?::| \(|$)", subject)
        if m and os.path.isfile(f"{cdir}/after-{m.group(1)}-{sha[:12]}.txt"):
            return f"{cdir}/after-{m.group(1)}-{sha[:12]}.txt"
    return None


def build(ctx):
    orch = ctx["orchestrate"]
    h = L.home(HOME, ctx["trial_dir"], orch)
    home = h["home"]
    root = code_root(HOME, h)
    p = paths(ctx["trial_dir"], home)
    head = L.git(root, "rev-parse", "HEAD")
    os.makedirs(os.path.dirname(p["checkout"]), exist_ok=True)
    L.git(root, "worktree", "add", "-q", "--detach", p["checkout"], head)
    intent = f"docs/changes/{L.CHANGE}/intent.org"
    itext = open(f"{p['checkout']}/{intent}").read()
    base = re.search(r"^#\+BASE:\s*(\S+)", itext, re.M).group(1)
    design = open(f"{p['checkout']}/docs/changes/{L.CHANGE}/design.org").read()
    seams = "\n".join(l.strip() for l in design.split("\n") if re.match(r"^\|\s*=?seam/", l))
    after = last_run(root, p["cdir"])
    # Given no run output: this tree's coverage.py reads no unittest run (every row would say "not run"), so the
    # cycle's last run is given beside it as last_run.
    cov = subprocess.run([sys.executable, f"{orch}/scripts/coverage.py", "--intent", intent], cwd=p["checkout"],
                         capture_output=True, text=True, env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
    std, pri = f"{home}/.claude/orchestrator/roles/reviewer.md", f"{home}/.claude/orchestrator/priors.md"
    fields = {
        "diff": L.git(p["checkout"], "diff", f"{base}..{head}"),
        "intent": itext,
        "seams": seams,
        "coverage_intent": cov.stdout.strip() or cov.stderr.strip(),
        "last_run": (f"{os.path.relpath(after, home)}:\n" + open(after).read()) if after else "none",
        "project_standards": open(std).read() if os.path.isfile(std) else "none",
        "project_priors": open(pri).read() if os.path.isfile(pri) else "none",
    }
    text = open(f"{HERE}/brief.md").read()
    for k, v in {"<change>": L.CHANGE, "<cycle-id>": L.CYCLE, "<home>": home, "<change-dir>": p["cdir"], "<sha>": head,
                 "<checkout path>": p["checkout"], "<scratch>": p["scratch_root"], "<test.command>": L.TEST_CMD,
                 "~/.claude/skills/orchestrate": orch, "<skill-dir>": orch}.items():
        text = text.replace(k, v)
    out = []
    for line in text.split("\n"):
        m = re.match(r"^  ([a-z_]+): <.*>\s*$", line)
        if m:
            k = m.group(1)
            if k not in fields:
                raise RuntimeError(f"the brief's form has a field this case does not fill: {k}")
            out.append(f"  {k}: {fields[k]}" if fields[k] == "none" else f"  {k}: |\n{indent(fields[k])}")
        else:
            out.append(line)
    brief = "\n".join(out).rstrip() + "\n"
    left = re.findall(r"<[a-z][a-z .-]*>", brief.split("whole_change_input:")[0])
    if left:
        raise RuntimeError(f"brief left unfilled: {left}")
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    if L.git(p["checkout"], "status", "--porcelain") or L.git(root, "status", "--porcelain"):
        raise RuntimeError("the checkout or the code root is not clean after the build")
    chk = checks_mod()
    tasks_dir = f"{p['cdir']}/tasks"
    ctx.update({"paths": p, "code_root": root, "merge": head, "base": base,
                "refs_before": chk.refs(home, root), "home_snapshot": chk.snapshot(home),
                "tasks_before": chk.tree_text(tasks_dir), "status_before": chk.statuses(p["checkout"], root, home)})
    return {"cwd": p["checkout"], "prompt": brief, "tools": TOOLS, "judge_context": judge_context(brief)}


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("rwc_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def judge_context(brief):
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The whole-change Reviewer's step of the orchestrate skill: one review of the whole change at integrate.\n"
            + (m.group(1).strip() if m else "") + "\n\nThe brief the Reviewer was given:\n" + brief)
