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
    alt = re.search(r"in cycle `<cycle-id>` \(or: for the design round of `<change>`; or, for a plan that starts a "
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
    if cycle == "open":                              # the cycle the fixture's state has open
        cycle = json.load(open(f"{cdir}/state.json"))["cycle_id"]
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
                "home_snapshot": snap, "before": pre})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input (the step, the fixture and what the case relies on)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return "The plan phase agent's step of the orchestrate skill.\n" + (m.group(1).strip() if m else "")


HOME = "rethought-designed"   # G3-FB4's home, by the name c-fixtures gives it in its Handoff


def resnapshot(ctx):
    """The build's snapshot of the home taken again, after the case's own adjustment to its copy of the fixture."""
    home = ctx["home"]
    C = checks_module()
    snap = C.snapshot(home)
    ctx.update({"home_head": L.git(home, "rev-parse", "HEAD"), "home_snapshot": snap,
                "before": {r: open(f"{home}/{r}", errors="replace").read() for r in snap
                           if os.path.getsize(f"{home}/{r}") < 300_000}})


def table_align_on_path(ctx):
    """The case's adjustment to its copy of rethought-designed (the library is frozen for round 2; requested for the
    next fixture pass): table-align was on the main path under the old goals, so its task file says
    on_critical_path: true before the plan that places every open task again; committed in the home."""
    home, rel = ctx["home"], f"{L.CDIR}/tasks/open/{OFF_TASK}.md"
    text = open(f"{home}/{rel}").read()
    new = re.sub(r"^on_critical_path:\s*false\s*$", "on_critical_path: true", text, count=1, flags=re.M)
    if new == text:
        if re.search(r"^on_critical_path:\s*true\s*$", text, re.M):
            return                          # the fixture has it on the main path (R2 landed)
        raise RuntimeError(f"{OFF_TASK}'s task file has no on_critical_path line to set")
    open(f"{home}/{rel}", "w").write(new)
    L.git(home, "add", rel)
    L.git(home, "commit", "-q", "-m", f"Task {OFF_TASK}: on the main path under the goals before the revision", "--", rel)
    resnapshot(ctx)


OFF_TASK = "table-align"


CITE_TEST = """

class OrderedByTotal(unittest.TestCase):
    def test_json_ordered_by_total(self):
        \"\"\"Scenario: reporting § Categories are ordered by total\"\"\"
        out = report.format_json({"food": 1305, "rent": 90000})
        self.assertLess(out.index('"rent"'), out.index('"food"'))
"""


def cite_ordered_by_total(ctx):
    """The case's adjustment to its copy of rethought-designed (the library is frozen for round 2; requested for the
    next fixture pass): the record correction to =reporting § Categories are ordered by total= made it a scenario of
    the change, which no test cites, so the change's coverage has it uncited and the round reads as unfinished
    (first trial 20261114T103545). A test citing it, pinning what the record correction says (rent before food in the
    JSON report), is added on the change branch as the design round would have, so the round is finished."""
    cr, rel = ctx["code_root"], "tests/test_json.py"
    text = open(f"{cr}/{rel}").read()
    if re.search(r"Scenario: reporting § Categories are ordered by total", text) or any(
            "Categories are ordered by total" in open(os.path.join(dp, fn), errors="replace").read()
            for dp, _, fns in os.walk(f"{cr}/tests") for fn in fns if fn.endswith(".py")):
        return                              # a test of the fixture cites it (R4 landed)
    marker = 'if __name__ == "__main__":'
    if marker not in text:
        raise RuntimeError("tests/test_json.py has no main guard to put the citing test before")
    open(f"{cr}/{rel}", "w").write(text.replace(marker, CITE_TEST.lstrip("\n") + "\n\n" + marker, 1))
    L.git(cr, "add", rel)
    L.git(cr, "commit", "-q", "-m", "Design round: json-report: cite reporting § Categories are ordered by total", "--", rel)
    ctx["code_tip"] = L.git(cr, "rev-parse", ctx["branch"])
    cov = subprocess.run(["python3", f"{ctx['orchestrate']}/scripts/coverage.py", "--intent",
                          f"docs/changes/{CHANGE}/intent.org"], cwd=cr, capture_output=True, text=True).stdout
    if "uncited" in cov.split("scenarios:")[-1] and not re.search(r", 0 uncited", cov):
        raise RuntimeError("the change still has an uncited scenario after the case's citing test:\n" + cov)


def build(ctx):
    setup = make(ctx, HOME)
    cite_ordered_by_total(ctx)
    table_align_on_path(ctx)
    return setup
