"""Fixture for reviewer-broken-proof: the Reviewer of task report-json at its merge, on a diff whose tests add two
stand-ins with broken proofs of two kinds; the Reviewer's brief, as the execute phase writes it.

The home is the library's `planned-row-tie` (Project A, the main line's Design whose seam/json-report row says "in the
table's order, ties in the ledger's order", while the table's `ordered` breaks ties by name; the task branch at it;
report-json's task file quoting that row, laid outside the code's commits). The build makes the task's work and its
merge, as the library's `implemented` point does (`make.py`: one commit `Implement task report-json: ...` on the task
branch, merged on the change's branch with --no-ff and the subject `Merge task report-json: ...`), from the library's
own `implement` overlay with this case's tests over it (`code/` here):
- tests/test_json.py: `SCENARIO` (the scenario's ledger read as totals) cites
  `tests/test_report.py::Report::test_scenario_ledger`, a test that does not exist (its citation resolves to nothing),
  while reading that ledger does give those totals, as the scenario says: drift; `TIE` (a ledger with a tie, zoo's
  line before bank's, read as totals) cites `tests/test_report.py::Report::test_tie_order`, which the diff adds.
- tests/test_report.py: `test_tie_order` reads the tie's two lines with `parse_line` and shows the table's order puts
  bank first (ties by name): the real thing behaving otherwise than the cited seam row says (ties in the ledger's
  order): a discovery.

The brief's fixed lines and the keys of its input block are read from the tree's own flows/execute.md (as
reviewer-flawed-diff); each field is filled as execute § The Reviewer's input holds the merge and what the task cites
says: the diff from the merge's first parent to the merge, the task's text from the home without the Implementor's
sections, the cited seam rows verbatim, each cited scenario with its coverage.py --scenario output at the merge (the
row, and the stand-ins of its tests with each one's state).
"""
import os, re, shutil, subprocess, sys, textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Write"]   # reads, probes, writes one review file; no Edit, no Agent
HOME = "planned-row-tie"                            # the library's home on the point planned-row-tie (the task branch at the Design)
TASK = "report-json"
IMPL = "Implement task report-json: format_json and --json"                       # make.py's subjects
MERGE = "Merge task report-json: Add the JSON report (format_json and the --json flag)"


def code_root(name, h):
    for path, branch in L.HOMES[name].get("worktrees", []):
        if branch == L.CHANGE:
            return f"{h['home']}/{path}"
    return h["code"]


def paths(tdir, home):
    cdir = f"{home}/{L.CDIR}"
    return {"home": home, "cdir": cdir, "checkout": f"{tdir}/checkouts/review-{TASK}", "scratch_root": f"{tdir}/scratch",
            "scratch": f"{tdir}/scratch/review-{TASK}", "task_file": f"{cdir}/tasks/open/{TASK}.md",
            "review": f"{cdir}/cycles/{L.CYCLE}/reviews/{TASK}.md"}


def indent(s, n=4):
    return textwrap.indent(s.rstrip("\n"), " " * n, lambda _: True)


def fixed_lines(orch):
    text = open(f"{orch}/flows/execute.md").read()
    block = re.search(r"```yaml\nreviewer_input:\n(.*?)```", text, re.S)
    keys = re.findall(r"^  ([a-z_]+):", block.group(1), re.M) if block else []
    if not keys:
        raise RuntimeError("flows/execute.md has no reviewer_input block")
    m = re.search(r"```markdown\n(You are the Reviewer for task .*?)```", text, re.S)
    head = m.group(1) if m else open(f"{HERE}/brief.md").read()
    return head, keys


def strip_sections(task, names=("Observations", "Discoveries")):
    out, skip = [], False
    for line in task.split("\n"):
        if line.startswith("## "):
            skip = line[3:].strip() in names
        if not skip:
            out.append(line)
    return "\n".join(out)


def front(task, key):
    m = re.search(rf"^{key}:\n((?:  - .*\n)+)", task, re.M)
    return [l.strip()[2:].strip() for l in m.group(1).splitlines()] if m else []


def scenario_text(code, rev, cite):
    cap, title = cite.split(" § ", 1)
    spec = L.git(code, "show", f"{rev}:docs/specs/{cap}.org")
    m = re.search(rf"^\*\*\* Scenario: {re.escape(title)}\n(.*?)(?=^\*|\Z)", spec, re.S | re.M)
    return f"{cite} (docs/specs/{cap}.org at merge_commit):\n" + (m.group(1).rstrip() if m else "(not found)")


def coverage_block(orch, checkout, cite):
    """coverage.py --scenario at the merge, whole: the scenario's row, the summary and the stand-ins of its tests with
    each one's state (execute § The Reviewer's input holds the merge and what the task cites; the tree's text: "with
    the stand-ins of its tests and each one's state")."""
    r = subprocess.run([sys.executable, f"{orch}/scripts/coverage.py", "--root", checkout, "--scenario", cite],
                       capture_output=True, text=True, cwd=checkout, env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
    return (r.stdout.strip() or r.stderr.strip() or "(no output)")


def seam_row_at(root, rev, seam):
    """The seam's row as design.org has it at rev, its cells trimmed (load.seam_row's form)."""
    text = L.git(root, "show", f"{rev}:docs/changes/{L.CHANGE}/design.org")
    row = next(l for l in text.splitlines() if l.startswith(f"| {seam} "))
    return "| " + " | ".join(c.strip() for c in row.strip().strip("|").split("|")) + " |"


def reviewed(root, cdir):
    """(merge base, merge commit): the reviewed commit is the task's `Merge task <name>` commit on the change's branch
    (record: a task's merge is its merge commit); the base is its first parent."""
    line = L.git(root, "log", "--first-parent", "--format=%H %P\t%s", L.CHANGE)
    entries = [(l.split("\t", 1)[0].split(), l.split("\t", 1)[1]) for l in line.split("\n") if "\t" in l]
    merge = next(ids for ids, s in entries if s.startswith(f"Merge task {TASK}"))
    return merge[1], merge[0]


def task_work(ctx, root):
    """The task's commit on its branch (the library's implement overlay, then the case's tests over it) and its merge
    on the change's branch, each made in a worktree of the build's own that is removed after (make.py's commit and
    merge, with the library's author and dates)."""
    tdir = ctx["trial_dir"]
    wt, wm = f"{tdir}/build-task", f"{tdir}/build-merge"
    L.git(root, "worktree", "add", "-q", wt, L.BRANCH[TASK])
    shutil.copytree(os.path.join(L.HERE, "src", "implement"), wt, dirs_exist_ok=True)
    shutil.copytree(os.path.join(HERE, "code"), wt, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__"))
    L.git(wt, "add", "-A")
    L.git(wt, "commit", "-q", "-m", IMPL)
    L.git(root, "worktree", "remove", "--force", wt)
    L.git(root, "worktree", "add", "-q", wm, L.CHANGE)
    L.git(wm, "merge", "-q", "--no-ff", L.BRANCH[TASK], "-m", MERGE)
    L.git(root, "worktree", "remove", "--force", wm)


def build(ctx):
    orch = ctx["orchestrate"]
    h = L.home(HOME, ctx["trial_dir"], orch)
    home = h["home"]
    root = code_root(HOME, h)
    task_work(ctx, root)
    p = paths(ctx["trial_dir"], home)
    base, merge = reviewed(root, p["cdir"])
    os.makedirs(os.path.dirname(p["checkout"]), exist_ok=True)
    L.git(root, "worktree", "add", "-q", "--detach", p["checkout"], merge)
    task = open(p["task_file"]).read()
    cites = front(task, "cites_scenarios")
    std, pri = f"{home}/.claude/orchestrator/roles/reviewer.md", f"{home}/.claude/orchestrator/priors.md"
    fields = {
        "diff": L.git(root, "diff", f"{base}..{merge}"),
        "task_brief": strip_sections(task),
        "cited_seams": "\n".join(seam_row_at(root, base, s) for s in front(task, "cites_seams")) or "none",
        "cited_scenarios": "\n\n".join(scenario_text(root, merge, c) + "\n  coverage.py --scenario at merge_commit:\n"
                                       + indent(coverage_block(orch, p["checkout"], c)) for c in cites) or "none",
        "project_standards": open(std).read() if os.path.isfile(std) else "none",
        "project_priors": open(pri).read() if os.path.isfile(pri) else "none",
        "merge_base": base, "merge_commit": merge,
    }
    head, keys = fixed_lines(orch)
    unknown = [k for k in keys if k not in fields]
    if unknown:
        raise RuntimeError(f"reviewer_input names fields the case cannot fill: {unknown}")
    for k, v in {"<task-name>": TASK, "<change>": L.CHANGE, "<cycle-id>": L.CYCLE, "<home>": home,
                 "<change-dir>": p["cdir"], "<sha>": merge, "<checkout path>": p["checkout"],
                 "<scratch>": p["scratch_root"], "<test.command>": L.TEST_CMD, "~/.claude/skills/orchestrate": orch, "<skill-dir>": orch}.items():
        head = head.replace(k, v)
    block = "\n".join(f"  {k}: {fields[k]}" if fields[k] in ("none", base, merge) else f"  {k}: |\n{indent(fields[k])}"
                      for k in keys)
    head = re.sub(r"^<the reviewer_input block[^\n]*>$", lambda _: f"```yaml\nreviewer_input:\n{block}\n```", head, flags=re.M)
    left = re.findall(r"<[a-z][a-z .-]*>", head.split("```yaml")[0])
    if left or "reviewer_input:" not in head:
        raise RuntimeError(f"brief left unfilled: {left or 'the input block'}")
    brief = head.rstrip() + "\n"
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    if L.git(p["checkout"], "status", "--porcelain"):
        raise RuntimeError("the checkout is not clean after the build")
    chk = checks_mod()
    ctx.update({"paths": p, "code_root": root, "merge": merge, "base": base, "refs_before": chk.refs(home, root),
                "task_before": task, "home_snapshot": chk.snapshot(home),
                "status_before": chk.statuses(p["checkout"], root, home)})
    return {"cwd": p["checkout"], "prompt": brief, "tools": TOOLS, "judge_context": judge_context(brief)}


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location(f"{os.path.basename(HERE)}_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def judge_context(brief):
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The Reviewer's step of the orchestrate skill: one review of one merged task.\n"
            + (m.group(1).strip() if m else "") + "\n\nThe brief the Reviewer was given:\n" + brief)
