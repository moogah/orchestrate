"""Fixture for architect-conformance-clean: the Architect's conformance at cycle-1's integrate, on the dollar line
with only ledger-comments merged, which keeps every cited seam.

The home is the library's `integrate-lc` (a2-coverage-2's H9 on the point `dollar-lc-merged`, P7): Project B, the
code under repos/tally, the change's worktree the code root; json-report at the dollar Design (pending tests) with
ledger-comments merged; cycle-1 in integrate, ledger-comments done and reviewed. Its task cites seam/ledger-comments
and reporting § A comment line is skipped, which its test now passes.

The skill gives the conformance brief no form (a2-coverage-2 DN-2, taken by the orchestrator: the case ships its own
form from the listed inputs, flows/integrate.md § 1 and roles/architect.md § Conformance). brief.md here is that form;
build.py fills it from the home and gives it as the prompt.
"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib.record import Record  # noqa: E402  (run.py puts evals/ on the path)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # no Agent: the Architect spawns no agent
HOME = "integrate-lc"                                       # the library's home (a2-coverage-2 H9 on P7)
CYCLE = L.CYCLE



# The design's Context, phrased so the merge leaves it true (2026-11-16, the user: "agreed"; plan.org § Decided, the
# reviewer-clean and item 4 rows): the library's dollar Design says comment lines are "=#= today, and =;= too once
# =seam/ledger-comments= is built", which ledger-comments' merge makes untrue now that a Context is kept current
# (architect § The Context describes the code as it stands now). The case's own build rewrites the sentence in the
# restored code repository's history, before the home's record is written from it, so every commit, merge and run
# file after it follows; the library is left as it is.
CONTEXT_OLD = "(a line whose first character is =#= today, and =;= too once =seam/ledger-comments= is built)"
CONTEXT_NEW = "(the lines =load= reads as comments)"
FILTER = f"""import os
p = "docs/changes/json-report/design.org"
if os.path.isfile(p):
    t = open(p).read()
    open(p, "w").write(t.replace({CONTEXT_OLD!r}, {CONTEXT_NEW!r}))
"""


def context_kept_true(restore):
    """L.restore, then the Context sentence rewritten through the code repository's history (every branch); the old
    objects pruned. Refuses a repository whose change branch does not then hold the new sentence."""
    def wrapped(point, dest, branch="main"):
        restore(point, dest, branch)
        script = f"{os.path.dirname(dest)}/.context-filter.py"
        open(script, "w").write(FILTER)
        env = dict(os.environ, FILTER_BRANCH_SQUELCH_WARNING="1")
        try:
            subprocess.run(["git", "-C", dest, "filter-branch", "-f", "--tree-filter", f"python3 {script}", "--",
                            "--all"], check=True, capture_output=True, text=True, env=env)
        finally:
            os.remove(script)
        for ref in L.git(dest, "for-each-ref", "--format=%(refname)", "refs/original").split("\n"):
            if ref:
                L.git(dest, "update-ref", "-d", ref)
        L.git(dest, "reflog", "expire", "--expire=now", "--all")
        L.git(dest, "gc", "-q", "--prune=now")
        L.git(dest, "reset", "-q", "--hard", branch)
        design = L.git(dest, "show", f"{L.CHANGE}:docs/changes/{L.CHANGE}/design.org")
        if CONTEXT_NEW not in design or CONTEXT_OLD in design:
            raise RuntimeError("the design's Context sentence was not rewritten (the library's dollar Design changed?)")
        return L.git(dest, "rev-parse", "HEAD")
    return wrapped


def code_root(name, h):
    for path, branch in L.HOMES[name].get("worktrees", []):
        if branch == L.CHANGE:
            return f"{h['home']}/{path}"
    return h["code"]


def fill(form, values):
    out = form
    for k, v in values.items():
        if k.startswith(("<", "~")):
            out = out.replace(k, v)
    lines, inside = [], False
    for line in out.split("\n"):
        m = re.match(r"^(\s+)([a-z_]+): (<.*>)\s*$", line)
        if inside and m:
            ind, key = m.group(1), m.group(2)
            if key not in values:
                raise RuntimeError(f"the brief's form has a field this case does not fill: {key}")
            v = values[key].rstrip("\n")
            lines.append(f"{ind}{key}: |\n" + "\n".join(f"{ind}  {x}" if x else "" for x in v.split("\n"))
                         if "\n" in v else f"{ind}{key}: {v}")
            continue
        inside = inside or line.startswith("conformance_input:")
        lines.append(line)
    text = "\n".join(lines)
    left = re.findall(r"<[a-z][^<>\n]*>", text)
    if left:
        raise RuntimeError(f"brief left unfilled: {left}")
    return text


def front(task, key):
    m = re.search(rf"^{key}:\n((?:  - .*\n)+)", task, re.M)
    return [l.strip()[2:].strip() for l in m.group(1).splitlines()] if m else []


def task_file(cdir, name):
    for d in ("open", "closed"):
        p = f"{cdir}/tasks/{d}/{name}.md"
        if os.path.isfile(p):
            return p
    return None


def merge_order(root):
    """{task: merge commit} of the tasks merged on the change's branch, in the order of their `Merge task <name>`
    commits (record: a task's merge is its merge commit; a rework's merge is the task's, the latest counting)."""
    out = {}
    for line in L.git(root, "log", "--first-parent", "--reverse", "--format=%H %s", f"main..{L.CHANGE}").split("\n"):
        sha, _, subject = line.partition(" ")
        m = re.match(r"Merge task (\S+?)(?::| \(|$)", subject)
        if m:
            out.pop(m.group(1), None)
            out[m.group(1)] = sha
    return out


def last_run(cdir, merged, tasks):
    """The cycle's last run after a merge: the output beside the last merged task's after-<task>-<sha12>.status."""
    for n in reversed(tasks):
        p = f"{cdir}/after-{n}-{merged[n][:12]}.txt"
        if os.path.isfile(p):
            return p
    return None


def scenario_text(root, cite):
    cap, title = cite.split(" § ", 1)
    spec = open(f"{root}/docs/specs/{cap}.org").read()
    m = re.search(rf"^\*\*\* Scenario: {re.escape(title)}\n(.*?)(?=^\*|\Z)", spec, re.S | re.M)
    return f"{cite}:\n" + (m.group(1).rstrip() if m else "(not found)")


def coverage_row(orch, root, cite, after):
    """The scenario's row from the tree's coverage.py --scenario. Given no run output: this tree's coverage.py reads no
    unittest run (every row would say "not run"), so the cycle's last run is given beside it as last_run."""
    r = subprocess.run([sys.executable, f"{orch}/scripts/coverage.py", "--root", root, "--scenario", cite]
                       + (["--output", after] if after else []), capture_output=True, text=True, cwd=root,
                       env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
    title = cite.split(" § ", 1)[1]
    rows = [l for l in r.stdout.splitlines() if l.startswith("|") and title in l]
    return rows[0] if rows else (r.stdout.strip() or r.stderr.strip() or "(no row)")


def merged_diffs(root):
    """Each diff the cycle merged into the change's branch, from its merge base: a task's merge as the task branch's
    divergence from it, an inline fix as its own commit."""
    out = []
    for line in L.git(root, "log", "--first-parent", "--reverse", "--format=%H %P\t%s", f"main..{L.CHANGE}").split("\n"):
        ids, subject = line.split("\t", 1)
        sha, *parents = ids.split()
        if subject.startswith("Merge task") and len(parents) == 2:
            mb = L.git(root, "merge-base", parents[0], parents[1])
            out.append(f"--- {subject} ({sha[:7]}): git diff {mb[:7]}..{parents[1][:7]} ---\n"
                       + L.git(root, "diff", f"{mb}..{parents[1]}"))
        elif subject.startswith("Inline fix"):
            out.append(f"--- {subject} ({sha[:7]}) ---\n" + L.git(root, "show", "--format=", sha))
    return "\n\n".join(out)


def build(ctx):
    orch = ctx["orchestrate"]
    restore = L.restore
    L.restore = context_kept_true(restore)             # the Context kept true across the merge (2026-11-16)
    try:
        h = L.home(HOME, ctx["trial_dir"], orch)
    finally:
        L.restore = restore
    home, cdir = h["home"], h["cdir"]
    root = code_root(HOME, h)
    rec = Record(home, L.CHANGE)
    merged = merge_order(root)                           # the cycle's tasks: done, in the order they merged
    tasks = [n for n in merged if (rec.task(n) or {}).get("status") == "done"]
    seams, cites = [], []
    for n in tasks:
        tf = task_file(cdir, n)
        text = open(tf).read() if tf else ""
        seams += [s for s in front(text, "cites_seams") if s not in seams]
        cites += [c for c in front(text, "cites_scenarios") if c not in cites]
    seams = sorted(seams)
    after = last_run(cdir, merged, tasks)
    corrections = [e.get("text", "") for e in rec.notes()
                   if re.search(r"record-correction|integrate", str(e.get("text", "")))]   # what execute left for integrate
    prior = f"{home}/.claude/orchestrator/priors.md"
    overlay = f"{home}/.claude/orchestrator/roles/architect.md"
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    os.makedirs(f"{cdir}/cycles/{CYCLE}", exist_ok=True)
    values = {
        "<change>": L.CHANGE, "<cycle-id>": CYCLE, "<home>": home, "<change-dir>": cdir, "<code root>": root,
        "<scratch>": scratch, "~/.claude/skills/orchestrate": orch,
        "cited_seams": "\n".join(L.seam_row(root, s) for s in seams) or "none",
        "cited_scenarios": "\n\n".join(scenario_text(root, c) + "\n  coverage.py --scenario row: "
                                       + coverage_row(orch, root, c, None) for c in cites) or "none",
        "last_run": (f"{os.path.relpath(after, home)}:\n" + open(after).read()) if after else "none",
        "merged_diffs": merged_diffs(root) or "none",
        "record_corrections": "\n".join(corrections) or "none",
        "overlay_roles_architect": open(overlay).read() if os.path.isfile(overlay) else "none",
        "priors": open(prior).read() if os.path.isfile(prior) else "none",
        "test_command": L.TEST_CMD,
    }
    brief = fill(open(f"{HERE}/brief.md").read(), values).rstrip() + "\n"
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    chk = checks_mod()
    ctx.update({"home": home, "cdir": cdir, "code_root": root, "cycle": CYCLE, "scratch": scratch, "seams": seams,
                "refs": chk.refs(home, root), "home_snapshot": chk.snapshot(home),
                "log_before": len(rec.raw_events()), "log_at_build": rec.raw_events(),
                "design_before": open(f"{root}/docs/changes/{L.CHANGE}/design.org").read(),
                "titles_before": chk.scenario_titles(root), "diff_lines": diff_lines(root)})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "judge_context": judge_context(brief)}


def diff_lines(root):
    """{path: [line numbers at HEAD]} the cycle's merged diff added or changed: HEAD (ledger-comments' merge) against its
    first parent."""
    out, path = {}, None
    for l in L.git(root, "diff", "-U0", "HEAD^1", "HEAD").split("\n"):
        if l.startswith("+++ "):
            path = l[6:] if l.startswith("+++ b/") else None
        m = re.match(r"^@@ -\S+ \+(\d+)(?:,(\d+))? @@", l)
        if m and path:
            a, n = int(m.group(1)), int(m.group(2) or 1)
            out.setdefault(path, []).extend(range(a, a + n))
    return out


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("ack_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def judge_context(brief):
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The Architect's conformance of the orchestrate skill, from its brief to its hand-back.\n"
            + (m.group(1).strip() if m else "") + "\n\nThe brief the Architect was given:\n" + brief)
