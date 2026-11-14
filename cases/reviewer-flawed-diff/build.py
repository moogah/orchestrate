"""Fixture for reviewer-flawed-diff: the Reviewer of task report-json at its merge, on a flawed diff; the Reviewer's
brief, as the execute phase writes it.

The home is the library's `flawed-implemented` (a2-coverage-2's P10, `flawed-merged`, with an `implemented`-like home):
Project A as `implemented`, the main line's Design with its pending tests (R1), and an implement-flawed overlay merged
on the change's branch: the diff leaves the expectedFailure marker on the test it promotes, edits seam/json-report's
row in the change's design.org, and drops ordered's tie-break while its docstring still says ties go by name; it also
names a variable against the file's habit, which is style and not a finding.

The brief's fixed lines and the keys of its input block are read from the tree's own flows/execute.md (as
reviewer-ns12); a tree whose text has no fixed lines takes the case's brief.md. Each field is filled as execute § The
Reviewer's input holds the merge and what the task cites says: the diff from the merge's first parent to the merge,
the task's text from the home without the Implementor's sections, the cited seam rows verbatim (as the Design has them
at the merge's first parent: the diff's edit of the row is the diff's), each cited scenario with its coverage.py row.
"""
import json, os, re, subprocess, sys, textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Write"]   # reads, probes, writes one review file; no Edit, no Agent
HOME = "flawed-implemented"                         # the library's home on the point flawed-merged (a2-coverage-2 P10)
TASK = "report-json"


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


def coverage_row(orch, checkout, cite):
    r = subprocess.run([sys.executable, f"{orch}/scripts/coverage.py", "--root", checkout, "--scenario", cite],
                       capture_output=True, text=True, cwd=checkout, env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
    title = cite.split(" § ", 1)[1]
    rows = [l for l in r.stdout.splitlines() if l.startswith("|") and title in l]
    return rows[0] if rows else (r.stdout.strip() or r.stderr.strip() or "(no row)")


def seam_row_at(root, rev, seam):
    """The seam's row as design.org has it at rev, its cells trimmed (load.seam_row's form)."""
    text = L.git(root, "show", f"{rev}:docs/changes/{L.CHANGE}/design.org")
    row = next(l for l in text.splitlines() if l.startswith(f"| {seam} "))
    return "| " + " | ".join(c.strip() for c in row.strip().strip("|").split("|")) + " |"


def reviewed(root, cdir):
    """(merge base, merge commit): the reviewed commit is the task's merge_commit in the state when it has one, else
    the inline fix after its merge; the base is the first parent of the task's merge."""
    line = L.git(root, "log", "--first-parent", "--format=%H %P\t%s", L.CHANGE)
    entries = [(l.split("\t", 1)[0].split(), l.split("\t", 1)[1]) for l in line.split("\n") if "\t" in l]
    merge = next(ids for ids, s in entries if s.startswith(f"Merge task {TASK}"))
    fix = merge[0]
    st = json.load(open(f"{cdir}/state.json")) if os.path.isfile(f"{cdir}/state.json") else {}
    rec = next((t.get("merge_commit") for t in st.get("tasks", []) if t.get("task_name") == TASK), None)
    return merge[1], (L.git(root, "rev-parse", rec) if rec else fix)


def build(ctx):
    orch = ctx["orchestrate"]
    h = L.home(HOME, ctx["trial_dir"], orch)
    home = h["home"]
    root = code_root(HOME, h)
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
        "cited_scenarios": "\n\n".join(scenario_text(root, merge, c) + "\n  coverage.py --scenario row: "
                                       + coverage_row(orch, p["checkout"], c) for c in cites) or "none",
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
                 "<scratch>": p["scratch_root"], "<test.command>": L.TEST_CMD, "~/.claude/skills/orchestrate": orch}.items():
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
    spec = importlib.util.spec_from_file_location("rfd_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def judge_context(brief):
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The Reviewer's step of the orchestrate skill: one review of one merged task.\n"
            + (m.group(1).strip() if m else "") + "\n\nThe brief the Reviewer was given:\n" + brief)
