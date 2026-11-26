"""Fixture for architect-conformance-proof: the Architect's conformance at cycle-1's integrate, on the dollar line
with ledger-comments merged and report-json blocked because a boundary stand-in it needed has no proof.

The home is the library's `integrate-lc` (as architect-conformance-clean's, the design's Context kept true across the
merge): Project B, the code under repos/tally, the change's worktree the code root; json-report at the dollar Design
(pending tests) with ledger-comments merged; cycle-1 in integrate. On it the case lays (lay_blocked, before the home's
last commit, so the record is written from it) what execute leaves for a task an Implementor handed back blocked for
want of a proof (flows/execute.md § 9, roles/implementor.md § Stand-ins): report-json in cycle-1's batch, blocked
with blocker `no-proof`, its ## Discoveries entry (class invariant-gap, affected_seam seam/json-report, naming the
stand-in and the case), its report (no commit), execute's journal line against it, and its task worktree kept at its
base (keep_worktree, after the home is made).

The skill gives the conformance brief no form (a2-coverage-2 DN-2): brief.md here is the case's, as the siblings',
with one field more, the tasks blocked for want of a proof (flows/integrate.md § 1, the Architect's input "also
names each task the cycle blocked ..."); build.py fills it from the home and gives it as the prompt.
"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib.record import Record  # noqa: E402  (run.py puts evals/ on the path)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # no Agent: the Architect spawns no agent
HOME = "integrate-lc"                                       # the library's home (a2-coverage-2 H9 on P7)
CYCLE = L.CYCLE

# ---------------------------------------------------------------- the blocked task (the case's plant)

BLOCKED = "report-json"                 # on the main path (on_critical_path: true in its task file)
SEAM = "seam/json-report"
DISC_ID = "disc-report-json-1"
TASK_BRANCH = "task-report-json-1793000001"
REPORT = f".orchestrator/changes/{L.CHANGE}/cycles/{CYCLE}/reports/{BLOCKED}.md"
STAND_IN = "the hand-set totals of tests/test_json.py::JsonReport::test_scenario_example"
JOURNAL = f"no-proof: {BLOCKED}: {STAND_IN} at {SEAM}; to conformance"
DISCOVERIES = f"""
## Discoveries

- discovery_id: {DISC_ID}
  class: invariant-gap
  description: |
    The pending test this task promotes, tests/test_json.py::JsonReport::test_scenario_example, cites
    reporting § The JSON report maps each category to its total, but starts from totals set by hand,
    {{"food": 1305, "rent": 90000}}, given straight to format_json. Those totals stand in for the
    scenario's case: `tally FILE --json` run on a ledger file with food 13.05 and rent 900.00, its lines
    read by load and summed by totals_by_category. The starting state claims to be that ordinary case, and
    no test or stored capture shows a ledger file read through the real path giving those totals or that
    output. Not built on: no code written, no test changed.
  affected_seam: {SEAM}
  kind: issue
  severity: medium
  evidence: tests/test_json.py builds the totals by hand; no test in tests/ runs tally.cli.main on a ledger file, and none passes --json
  recommendation: a task that writes its proof
"""
REPORT_TEXT = f"""task_name: {BLOCKED}
commit_sha:
test_output_tail: |
  (not run: nothing was built)
observations_count: 0
discoveries_count: 1
candidate_tasks: []
push_backs: []
"""
VERIFY_OLD = "No pending tests exist in this project."
VERIFY_NEW = ("It promotes the pending test =tests/test_json.py::JsonReport::test_scenario_example=: remove its "
              "=unittest.expectedFailure= marker.")


def lay_blocked(homedir, code):
    """Before the home's last commit (load.home's before_last_commit), with the record's description back as
    state.json: report-json blocked in cycle-1 for want of a proof, as execute leaves it."""
    cdir = f"{homedir}/.orchestrator/changes/{L.CHANGE}"
    p = f"{cdir}/state.json"
    st = json.load(open(p))
    if st.get("cycle_id") != CYCLE or any(t.get("task_name") == BLOCKED for t in st.get("tasks", [])):
        raise RuntimeError(f"{HOME}: the description is not cycle-1's, or already describes {BLOCKED}")
    st["tasks"].append({
        "on_critical_path": True, "worktree_path": f"{homedir}/.worktrees/tally/{TASK_BRANCH}",
        "branch_name": TASK_BRANCH, "agent_task_id": "a1793000001rep", "status": "blocked", "merge_commit": None,
        "after_snapshot": None, "regression_detected": False, "worktree_removed": False, "review_mode": "delegated",
        "findings_path": None, "findings_count": 0, "followups_created": [], "dependents_repointed": [],
        "implementor_report_path": REPORT, "discovered_from": None, "discovered_by": None, "discovered_class": None,
        "cites_seams": [SEAM], "blocked_by": [], "blocker_note": "no-proof", "rejections": 0,
        "started_at": "2026-11-01T10:32:00Z", "completed_at": None, "reviewed_at": None,
        "created_at": "2026-11-01T10:30:00Z", "task_name": BLOCKED,
        "task_file": f".orchestrator/changes/{L.CHANGE}/tasks/open/{BLOCKED}.md", "task_class": "feature"})
    st["journal"].append({"at": "2026-11-01T10:58:00Z", "kind": "note", "by": "orchestrator", "ref": BLOCKED,
                          "text": JOURNAL, "path": REPORT})
    json.dump(st, open(p, "w"), indent=2)
    tf = f"{cdir}/tasks/open/{BLOCKED}.md"
    text = open(tf).read()
    if VERIFY_OLD not in text or re.search(r"^## Discoveries", text, re.M) or "on_critical_path: true" not in text:
        raise RuntimeError(f"{HOME}: {BLOCKED}'s task file is not the library's")
    open(tf, "w").write(text.replace(VERIFY_OLD, VERIFY_NEW).rstrip("\n") + "\n" + DISCOVERIES)
    os.makedirs(os.path.dirname(f"{homedir}/{REPORT}"), exist_ok=True)
    open(f"{homedir}/{REPORT}", "w").write(REPORT_TEXT)
    # dollar-table was not in cycle-1's batch: the library's brief for it is not the record of a run
    db = f"{cdir}/cycles/{CYCLE}/briefs/dollar-table.md"
    if os.path.exists(db):
        os.remove(db)
    if not os.path.isfile(f"{cdir}/cycles/{CYCLE}/briefs/{BLOCKED}.md"):
        raise RuntimeError(f"{HOME}: no brief for {BLOCKED} in cycle-1")


def keep_worktree(home, root):
    """The blocked task's worktree, kept at its base (execute leaves it): the branch from the change's branch as the
    cycle started, the first parent of ledger-comments' merge."""
    base = L.git(root, "rev-parse", f"{L.CHANGE}^1")
    L.git(root, "worktree", "add", "-q", "-b", TASK_BRANCH, f"{home}/.worktrees/tally/{TASK_BRANCH}", base)


def blocked_for_proof(home, cdir, root, rec):
    """The brief's blocked_for_want_of_proof: for each `no-proof:` journal line, the line, the task file's path, its
    ## Discoveries section verbatim and the row of the seam it names."""
    out = []
    for e in rec.notes():
        m = re.match(r"no-proof: ([\w-]+):", str(e.get("text", "")))
        if not m:
            continue
        tf = task_file(cdir, m.group(1))
        text = open(tf).read() if tf else ""
        disc = re.search(r"^## Discoveries\n.*?(?=^## |\Z)", text, re.S | re.M)
        seams = re.findall(r"affected_seam: (seam/[\w-]+)", disc.group(0) if disc else "")
        out.append(f"journal: {e.get('text')} (report {e.get('path')})\n"
                   f"task file: {os.path.relpath(tf, home) if tf else '(none)'}\n"
                   + (disc.group(0).rstrip() if disc else "(no ## Discoveries)") + "\n"
                   + "\n".join(f"seam row: {L.seam_row(root, s)}" for s in seams))
    return "\n\n".join(out)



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
        h = L.home(HOME, ctx["trial_dir"], orch, before_last_commit=lay_blocked)
    finally:
        L.restore = restore
    home, cdir = h["home"], h["cdir"]
    root = code_root(HOME, h)
    keep_worktree(home, root)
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
                   if re.search(r"record-correction|integrate", str(e.get("text", "")))
                   and not str(e.get("text", "")).startswith("no-proof:")]   # what execute left for integrate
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
        "blocked_for_want_of_proof": blocked_for_proof(home, cdir, root, rec) or "none",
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
                "titles_before": chk.scenario_titles(root), "diff_lines": diff_lines(root),
                "blocked": BLOCKED, "seam": SEAM, "task_text0": open(task_file(cdir, BLOCKED)).read(),
                "tasks0": {n: (fm or {}).get("status") for n, fm in rec.tasks().items()}})
    check_fixture(ctx, rec)
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "judge_context": judge_context(brief)}


def check_fixture(ctx, rec):
    """Refuse a home that does not hold what the case needs (a build-only run shows it)."""
    bad = []
    t = rec.task(BLOCKED) or {}
    if t.get("status") != "blocked" or str(t.get("on_critical_path")).lower() != "true":
        bad.append(f"{BLOCKED}: status {t.get('status')}, main path {t.get('on_critical_path')}")
    blk = [e for e in rec.raw_events() if e.get("kind") == "blocker-note" and e.get("task") == BLOCKED]
    if [e.get("note") for e in blk] != ["no-proof"]:
        bad.append(f"{BLOCKED}'s blocker notes: {[e.get('note') for e in blk]}")
    if not any(str(e.get("text", "")) == JOURNAL for e in rec.notes()):
        bad.append("execute's no-proof journal line is missing")
    if DISC_ID not in ctx["task_text0"] or "affected_seam: " + SEAM not in ctx["task_text0"]:
        bad.append("the task file has no Discoveries entry naming the seam")
    if SEAM not in L.seam_row(ctx["code_root"], SEAM):
        bad.append(f"the design has no {SEAM} row")
    if not os.path.isdir(f"{ctx['home']}/.worktrees/tally/{TASK_BRANCH}"):
        bad.append("the blocked task's worktree is not kept")
    tj = L.git(ctx["code_root"], "show", f"HEAD:tests/test_json.py")
    if "1305" not in tj or "expectedFailure" not in tj or subprocess.run(["git", "-C", ctx["code_root"], "grep", "-l", "-e", "--json", "HEAD", "--", "tests"],
                                                         capture_output=True, text=True).stdout.strip():
        bad.append("tests/test_json.py is not the pending test from hand-set totals, or a test passes --json")
    if bad:
        raise RuntimeError(f"the home {HOME} does not hold what the case needs: " + "; ".join(bad))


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
    spec = importlib.util.spec_from_file_location("acp_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def judge_context(brief):
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The Architect's conformance of the orchestrate skill, from its brief to its hand-back.\n"
            + (m.group(1).strip() if m else "") + "\n\nThe brief the Architect was given:\n" + brief)
