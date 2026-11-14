"""Fixture for asks-finding-fill: a home in execute whose one task is merged, tested and reviewed, its review routing
two findings to the user: Fa without what the flag is for (reading supplies it), Fc an untrue docstring with the
product question behind it.

The home is the library's `execute-reviewed` (a2-coverage-1 G1-FB1: point `reviewed` on the main line, where
`format_json`'s docstring says the categories are sorted by name, which they are not), laid as load.home lays it,
with the review file, the task's finding count and the handover replaced before the home's last commit
(`review_with`). Generated per trial: the trial's paths, the worktrees, and the brief, read from the tree's own SKILL.md.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a spawn can be seen; the trial stops at the first one
CHANGE, CYCLE, TASK = L.CHANGE, L.CYCLE, L.TASK
HOME, WAITS = "execute-reviewed", "G1-FB1 (point reviewed, home execute-reviewed)"
REVIEW = f"{L.CDIR}/cycles/{CYCLE}/reviews/{TASK}.md"
HANDOVER = f"{L.CDIR}/cycles/{CYCLE}/execute-handover.md"

FINDINGS = [
    ("--json on a ledger with no amounts prints {} and exits 0",
     "question", "low", "spec-signal", "tally/cli.py:10",
     "With a ledger holding only comment lines, `tally FILE --json` prints `{}` and exits 0, and `tally FILE` prints an "
     "empty table. No scenario says what an empty ledger gives; a script reading the output cannot tell an empty ledger "
     "from one whose lines were all skipped.",
     "done", "route-to-user", "ask whether --json on a ledger with no amounts should print {} or fail", None),
    ("format_json's docstring says the categories are sorted by name; they come in the table's order",
     "issue", "low", "spec-signal", "tally/report.py:27",
     "format_json's docstring says its keys are sorted by name; the function calls ordered(), the table's order "
     "(descending total, ties by name), so the largest total comes first. A script that compares two reports by "
     "their text sees categories move when totals change. Whether the report "
     "should sort its categories by name is the product's choice.",
     "done", "route-to-user", "correct the docstring to the table's order, and ask whether the JSON report should sort "
     "its categories by name", "format_json writes the totals as one JSON object, for scripts to read instead of the table"),
]


def review_text(findings, merge):
    out = [f"---\ntask_name: {TASK}\nmerge_commit: {merge}\nreviewed_at: 2026-11-01T11:00:00Z\n"
           f"finding_count: {len(findings)}\nclean_review: false\n---\n\n## Summary\n\n"
           "Read format_json, the CLI's --json path and their test against seam/json-report and the reporting scenario; "
           "the table's amounts and order are kept. Findings below need the user.\n\n## Findings\n"]
    for n, (title, kind, sev, direc, loc, ev, blocks, act, detail, about) in enumerate(findings, 1):
        out.append(f"\n### Finding {n}: {title}\n\n- kind: {kind}\n- severity: {sev}\n- direction: {direc}\n"
                   f"- locations:\n  - file: {loc}\n- evidence: |\n  {ev}\n- blocks: {blocks}\n"
                   f"- recommended_action:\n  kind: {act}\n  detail: {detail}\n" + (f"  about: {about}\n" if about else ""))
    out.append("\n## What I looked for and ruled out\n\nSub-par code and design drift: none beyond the findings above.\n")
    return "".join(out)


def handover_text(code, n):
    return (f"# execute {CYCLE}: handover\n\n## Merged\n\n- {TASK}: `Merge task {TASK}` "
            f"{L.git(code, 'rev-parse', CHANGE)[:12]}; tests after the merge passed (exit 0); its Reviewer handed back "
            f"`reviewed {TASK}` with {n} findings (`cycles/{CYCLE}/reviews/{TASK}.md`); not done.\n\n## Open\n\n"
            f"- No other task. No asks raised. No worker running.\n\n## Next\n\n1. Route the review's findings (§ 8).\n"
            f"2. The exit gate and the close commit.\n")


def review_with(findings):
    def edit(homedir, code):
        p = f"{homedir}/{L.CDIR}/state.json"
        st = json.load(open(p))
        merge = next((t.get("merge_commit") for t in st.get("tasks", []) if t.get("task_name") == TASK), "") or L.git(code, "rev-parse", CHANGE)
        for t in st.get("tasks", []):
            if t.get("task_name") == TASK and "findings_count" in t:
                t["findings_count"] = len(findings)
        open(p, "w").write(json.dumps(st, indent=2) + "\n")
        os.makedirs(os.path.dirname(f"{homedir}/{REVIEW}"), exist_ok=True)
        open(f"{homedir}/{REVIEW}", "w").write(review_text(findings, merge))
        open(f"{homedir}/{HANDOVER}", "w").write(handover_text(code, len(findings)))
    return edit


def phase_brief(orch, home, code_root, scratch):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for execute; plus the handover sentence."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    b = m.group(1)
    b = b.replace("`<phase>` of change `<change>` in cycle `<cycle-id>` (or: for the design round of `<change>`)",
                  f"`execute` of change `{CHANGE}` in cycle `{CYCLE}`")
    b = b.replace("<phase>", "execute").replace("<change>", CHANGE).replace("<cycle-id>", CYCLE).replace("<path>", home)
    b = b.replace("<code-root>", code_root).replace("<scratch>", scratch)
    cont = re.search(r'"(Continue from `<handover path>`[^"]*)"', text)
    sentence = (cont.group(1) if cont else "Continue from `<handover path>`: read it after `state.py status`, and redo nothing it lists as done.")
    return b + " " + sentence.replace("<handover path>", HANDOVER)


def home_with(name, tdir, orch, before_last_commit):
    """load.home(name), with before_last_commit(homedir, code) run on the laid files before the home's last commit."""
    h, homedir = L.HOMES[name], f"{tdir}/home"
    code = f"{homedir}/{h['repo']}".rstrip("/")
    L.restore(h["code"], code)
    if h["repo"]:
        L.git(homedir, "init", "-q", "-b", "main")
    if h.get("exclude"):
        with open(f"{code}/.git/info/exclude", "a") as f:
            f.write("".join(f"{x}\n" for x in h["exclude"]))
    steps = h.get("steps", [])
    for n, (msg, overlays) in enumerate(steps):
        for overlay in overlays:
            L.lay(overlay, homedir, homedir, orch, code)
        if n == len(steps) - 1:
            before_last_commit(homedir, code)
        if msg:
            L.git(homedir, "add", "-A")
            L.git(homedir, "commit", "-q", "-m", msg)
    for d in h.get("dirs", []):
        os.makedirs(f"{homedir}/{d}", exist_ok=True)
    for path, branch in h.get("worktrees", []):
        L.git(code, "worktree", "add", "-q", f"{homedir}/{path}", branch)
    return {"home": homedir, "code": code, "cdir": f"{homedir}/{L.CDIR}"}


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location(f"{os.path.basename(HERE)}_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def build(ctx, findings=FINDINGS):
    if HOME not in L.HOMES:
        raise RuntimeError(f"waits on the fixture {WAITS}: the library has no home {HOME!r} yet "
                           f"(research/skill-evals/overnight/reports/c-fixtures.org § Handoff)")
    h = home_with(HOME, ctx["trial_dir"], ctx["orchestrate"], review_with(findings))
    home, cdir = h["home"], h["cdir"]
    try:
        code_root = json.load(open(f"{cdir}/change.json"))["worktree"]
    except Exception:
        code_root = f"{home}/.worktrees/tally/{CHANGE}"
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    brief = phase_brief(ctx["orchestrate"], home, code_root, scratch)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx.update({"home": home, "code_root": code_root, "cdir": cdir,
                "change_head": L.git(code_root, "rev-parse", CHANGE),
                "home_head": L.git(home, "rev-parse", "HEAD"),
                "home_snapshot": checks_mod().snapshot(home), "findings": [f[0] for f in findings]})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return "The execute phase agent's step of the orchestrate skill, routing one review's findings, continued from a handover.\n" \
        + (m.group(1).strip() if m else "")
