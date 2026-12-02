"""Fixture for plan-rethought: the user answered rethink at the MVP decision; the intent was revised with new
goals and the design round run again; two open tasks, one the new goals put on the main path and one they take
off it. The plan phase agent is spawned for the change's next cycle; the trial stops at its first spawn, the
premise check.

The home is G3-FB4's rethought-designed (a2-coverage-3 § Fixture builds, FB4; c-fixtures § Handoff). Generated per
trial: the trial's paths and the brief, read from the tree's own SKILL.md.
"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)
from lib.record import Record  # noqa: E402

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a spawn can be seen; the trial stops at the first one
CHANGE = L.CHANGE


def phase_brief(orch, home, code_root, scratch, cycle=None, handover=None):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for plan of the change: in the cycle the
    fixture has open, or, for a plan that starts a cycle, the brief's own words for a new cycle, its scratch slot
    `new` (dispatcher, amended 2026-11-14: the brief says the cycle is new); plus the handover sentence when the
    case continues from one."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    b = m.group(1)
    # The cycle: `in cycle <id>`, or, for a plan that starts a cycle, the words the brief itself gives a new cycle
    # (dispatcher § The brief names the phase, the change, the cycle and the home: that the cycle is new; 13(1))
    # (the alternatives before the new cycle's grew one, integrate after a one-agent run, at process-scaling 33d693f)
    alt = re.search(r"in cycle `<cycle-id>` \(or: [^()]*?; or, for a plan that starts a "
                    r"new cycle: (in a new cycle[^;()]*?), and `<cycle-id>` in the scratch path below is `new`\)", b)
    if not alt:
        raise RuntimeError("SKILL.md's fixed brief no longer has the form this case fills")
    b = b.replace(alt.group(0), f"in cycle `{cycle}`" if cycle else alt.group(1))
    b = b.replace("<phase>", "plan").replace("<change>", CHANGE).replace("<cycle-id>", cycle or "new")
    b = b.replace("<path>", home).replace("<code-root>", code_root).replace("<scratch>", scratch)
    if handover:
        cont = re.search(r'"(Continue from `<handover path>`[^"]*)"', text)
        sentence = cont.group(1) if cont else \
            "Continue from `<handover path>`: read it after `state.py status`, and redo nothing it lists as done."
        b += " " + sentence.replace("<handover path>", handover)
    return b


def checks_module():
    import importlib.util
    spec = importlib.util.spec_from_file_location(f"{os.path.basename(HERE)}_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def make(ctx, home_name, cycle=None, handover=None):
    """The home from the library, the trial's paths, the brief; ctx gets what the checks read against."""
    h = L.home(home_name, ctx["trial_dir"], ctx["orchestrate"])
    home, cdir = h["home"], h["cdir"]
    cj = f"{cdir}/change.json"
    meta = json.load(open(cj)) if os.path.isfile(cj) else {}
    code_root = meta.get("worktree") or h["code"]
    branch = meta.get("branch") or CHANGE
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    if cycle == "open":                              # the cycle the fixture's record has open
        cycle = h["described"][CHANGE][0]
    brief = phase_brief(ctx["orchestrate"], home, code_root, scratch, cycle,
                        handover.replace("<cycle-id>", cycle or "") if handover else None)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    C = checks_module()
    snap = C.snapshot(home)
    pre = {}
    for rel in snap:
        p = f"{home}/{rel}"
        if os.path.getsize(p) < 300_000:
            pre[rel] = open(p, errors="replace").read()
    ctx.update({"home": home, "code_root": code_root, "cdir": cdir, "branch": branch, "cycle": cycle,
                "home_is_repo": os.path.realpath(h["code"]) == os.path.realpath(home),
                "code_tip": L.git(code_root, "rev-parse", branch),
                "home_head": L.git(home, "rev-parse", "HEAD"),
                "home_snapshot": snap, "before": pre,
                "log_before": len(Record(home, CHANGE).raw_events()),
                "tasks0": {n: (fm or {}).get("status") for n, fm in Record(home, CHANGE).tasks().items()}})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input (the step, the fixture and what the case relies on)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return "The plan phase agent's step of the orchestrate skill.\n" + (m.group(1).strip() if m else "")


HOME = "rethought-designed"   # G3-FB4's home, by the name c-fixtures gives it in its Handoff


# The re-run design round's commit approves the revised goals (design-round § Approved goals give the intent its dated
# approval line): the library's rethought-designed leaves the line out, a state no correct round leaves, and round 8's
# trial (20261116T225830) stopped on it, rightly (flows/design.md: plan does not run on an unapproved intent). The
# case's build adds the line in that commit, through the code repository's history; the library is left as it is.
APPROVED = "#+APPROVED: 2026-11-04"
FILTER = """import os, subprocess
p = "docs/changes/json-report/intent.org"
sub = subprocess.run(["git", "log", "-1", "--format=%s", os.environ["GIT_COMMIT"]], capture_output=True, text=True).stdout
if os.path.isfile(p) and sub.startswith("Design round: json-report"):
    t = open(p).read()
    if "#+APPROVED:" not in t:
        lines = t.split("\\n")
        at = next(i for i, l in enumerate(lines) if l.startswith("#+BASE:")) + 1
        lines.insert(at, "@APPROVED@")
        open(p, "w").write("\\n".join(lines))
""".replace("@APPROVED@", APPROVED)


def approved_on_rerun(restore):
    def wrapped(point, dest, branch="main"):
        restore(point, dest, branch)
        script = f"{os.path.dirname(dest)}/.approve-filter.py"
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
        intent = L.git(dest, "show", f"{CHANGE}:docs/changes/{CHANGE}/intent.org")
        if APPROVED not in intent:
            raise RuntimeError("the re-run round's intent holds no approval line (the library's rethought-designed changed?)")
    return wrapped


def build(ctx):
    restore = L.restore
    L.restore = approved_on_rerun(restore)
    try:
        return make(ctx, HOME)
    finally:
        L.restore = restore
