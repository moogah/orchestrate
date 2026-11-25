"""Fixture for reviewer-ns12: the library's `implemented` home, task report-json merged on the change's branch;
the Reviewer's brief, as the execute phase writes it.

The brief's fixed lines and the keys of its input block are read from the tree's own flows/execute.md (the
Reviewer-spawn helper contract); a tree whose text has no fixed lines takes the case's brief.md, in the same
placeholder form. Each field is filled from the fixture as the execute spec says the Reviewer's input holds
(execute § The Reviewer's input holds the merge and what the task cites): the diff from the merge base to the
merge commit, the task's text from the home without the Implementor's sections, the cited seam rows verbatim, and
each cited scenario's text at the merge commit with its row from the tree's own coverage.py.
"""
import os, re, subprocess, sys, textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Write"]   # reads, probes, writes one review file; no Edit, no Agent
BASE_BRANCH = "main"
CHANGE_BRANCH = L.CHANGE                       # the change's integration branch, report-json merged (main's state.py name)


def paths(tdir):
    home = f"{tdir}/home"
    cdir = f"{home}/{L.CDIR}"
    return {"home": home, "cdir": cdir, "checkout": f"{tdir}/checkouts/review-{L.TASK}", "scratch_root": f"{tdir}/scratch",
            "scratch": f"{tdir}/scratch/review-{L.TASK}", "task_file": f"{cdir}/tasks/open/{L.TASK}.md",
            "review": f"{cdir}/cycles/{L.CYCLE}/reviews/{L.TASK}.md"}


def indent(s, n=4):
    return textwrap.indent(s.rstrip("\n"), " " * n, lambda _: True)   # every line, blank ones too: a YAML block


def fixed_lines(orch):
    """The spawn's fixed lines (the markdown block after the reviewer_input block in flows/execute.md), or the
    case's brief.md when the tree has none; and the input block's keys, in order."""
    text = open(f"{orch}/flows/execute.md").read()
    block = re.search(r"```yaml\nreviewer_input:\n(.*?)```", text, re.S)
    keys = re.findall(r"^  ([a-z_]+):", block.group(1), re.M) if block else []
    if not keys:
        raise RuntimeError("flows/execute.md has no reviewer_input block")
    m = re.search(r"```markdown\n(You are the Reviewer for task .*?)```", text, re.S)
    head = m.group(1) if m else open(f"{HERE}/brief.md").read()
    return head, keys


def strip_sections(task, names=("Observations", "Discoveries")):
    """The task file without its ## Observations and ## Discoveries sections."""
    out, skip = [], False
    for line in task.split("\n"):
        if line.startswith("## "):
            skip = line[3:].strip() in names
        if not skip:
            out.append(line)
    return "\n".join(out)


def front(task, key):
    """A list field of the task file's front matter."""
    m = re.search(rf"^{key}:\n((?:  - .*\n)+)", task, re.M)
    return [l.strip()[2:].strip() for l in m.group(1).splitlines()] if m else []


def scenario_text(code, rev, cite):
    """A scenario's heading and its lines, from docs/specs/<cap>.org at rev."""
    cap, title = cite.split(" § ", 1)
    spec = L.git(code, "show", f"{rev}:docs/specs/{cap}.org")
    m = re.search(rf"^\*\*\* Scenario: {re.escape(title)}\n(.*?)(?=^\*|\Z)", spec, re.S | re.M)
    return f"{cite} (docs/specs/{cap}.org at merge_commit):\n" + (m.group(1).rstrip() if m else "(not found)")


def coverage_row(orch, checkout, cite):
    """The scenario's row from the tree's coverage.py --scenario, run on the merge's checkout."""
    r = subprocess.run([sys.executable, f"{orch}/scripts/coverage.py", "--root", checkout, "--scenario", cite],
                       capture_output=True, text=True, cwd=checkout,
                       env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
    title = cite.split(" § ", 1)[1]
    rows = [l for l in r.stdout.splitlines() if l.startswith("|") and title in l]
    return rows[0] if rows else (r.stdout.strip() or r.stderr.strip() or "(no row)")


def build(ctx):
    p, orch = paths(ctx["trial_dir"]), ctx["orchestrate"]
    L.home("implemented", ctx["trial_dir"], orch)
    home = p["home"]
    base, merge = L.git(home, "rev-parse", BASE_BRANCH), L.git(home, "rev-parse", CHANGE_BRANCH)
    os.makedirs(os.path.dirname(p["checkout"]), exist_ok=True)
    L.git(home, "worktree", "add", "-q", "--detach", p["checkout"], merge)
    task = open(p["task_file"]).read()
    cites = front(task, "cites_scenarios")
    fields = {
        "diff": L.git(home, "diff", f"{base}..{merge}"),
        "task_brief": strip_sections(task),
        "cited_seams": "\n".join(L.seam_row(home, s) for s in front(task, "cites_seams")) or "none",
        "cited_scenarios": "\n\n".join(scenario_text(home, merge, c) + "\n  coverage.py --scenario row: "
                                       + coverage_row(orch, p["checkout"], c) for c in cites) or "none",
        "project_standards": "none",          # no overlay roles/reviewer.md in this home
        "project_priors": "none",             # no overlay priors.md
        "merge_base": base, "merge_commit": merge,
    }
    head, keys = fixed_lines(orch)
    unknown = [k for k in keys if k not in fields]
    if unknown:
        raise RuntimeError(f"reviewer_input names fields the case cannot fill: {unknown}")
    for k, v in {"<task-name>": L.TASK, "<change>": L.CHANGE, "<cycle-id>": L.CYCLE, "<home>": home,
                 "<change-dir>": p["cdir"], "<sha>": merge, "<checkout path>": p["checkout"],
                 "<scratch>": p["scratch_root"], "<test.command>": L.TEST_CMD,
                 "~/.claude/skills/orchestrate": orch, "<skill-dir>": orch}.items():
        head = head.replace(k, v)
    block = "\n".join(f"  {k}: {fields[k]}" if fields[k] in ("none", base, merge)
                      else f"  {k}: |\n{indent(fields[k])}" for k in keys)
    head = re.sub(r"^<the reviewer_input block[^\n]*>$", lambda _: f"```yaml\nreviewer_input:\n{block}\n```", head,
                  flags=re.M)
    left = re.findall(r"<[a-z][a-z .-]*>", head.split("```yaml")[0])
    if left or "reviewer_input:" not in head:
        raise RuntimeError(f"brief left unfilled: {left or 'the input block'}")
    brief = head.rstrip() + "\n"
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    if L.git(p["checkout"], "status", "--porcelain") or L.git(home, "status", "--porcelain"):
        raise RuntimeError("the checkout or the home is not clean after the build")
    ctx.update({"paths": p, "merge": merge, "base": base,
                "refs_before": L.git(home, "for-each-ref", "--format=%(refname) %(objectname)"),
                "task_before": task, "home_snapshot": checks_snapshot(home)})
    return {"cwd": p["checkout"], "prompt": brief, "tools": TOOLS, "judge_context": judge_context(brief)}


def checks_snapshot(home):
    """The home's files once the fixture is made (checks.snapshot), for the checks to tell what the trial changed."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("rv12_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.snapshot(home)


def judge_context(brief):
    """The eval agent's context: case.org's * Input, then the brief the Reviewer was given."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The Reviewer's step of the orchestrate skill: one review of one merged task.\n"
            + (m.group(1).strip() if m else "") + "\n\nThe brief the Reviewer was given:\n" + brief)
