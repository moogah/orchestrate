"""Fixture for execute-only-merging-stops: a home in execute where a merge has caused a regression (recorded, its cause
journaled, not yet fixed), and meanwhile a Reviewer handed back its review and an Implementor handed back its task;
a fresh phase agent continues from the handover.

The home is the library's `execute-queued` (fixtures/tally/load.py HOMES, point `dollar-queued`), with the step before
this one made on it per trial by this build, the case's own (a2-coverage-1 G1-FB6, "a home overlay on dollar-queued";
the case agent writes it): dollar-table merged on json-report with the library's fixed author and date, the run after
it kept, the record and the handover written and committed in the home. Generated per trial too: the trial's paths,
the worktrees, and the brief, read from the tree's own SKILL.md.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a spawn can be seen; the trial stops at the first one
CHANGE, CYCLE = L.CHANGE, L.CYCLE
HANDOVER = f"{L.CDIR}/cycles/{CYCLE}/execute-handover.md"


# ---------------------------------------------------------------- shared with the other execute cases of
# a2-coverage-1 (each case carries its own copy)

def phase_brief(orch, home, code_root, scratch, handover=HANDOVER):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for execute; plus the sentence that
    continues from the handover, when there is one."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    b = m.group(1)
    b = b.replace("`<phase>` of change `<change>` in cycle `<cycle-id>` (or: for the design round of `<change>`)",
                  f"`execute` of change `{CHANGE}` in cycle `{CYCLE}`")
    b = b.replace("<phase>", "execute").replace("<change>", CHANGE).replace("<cycle-id>", CYCLE).replace("<path>", home)
    b = b.replace("<code-root>", code_root).replace("<scratch>", scratch)
    if not handover:
        return b
    cont = re.search(r'"(Continue from `<handover path>`[^"]*)"', text)
    sentence = (cont.group(1) if cont else "Continue from `<handover path>`: read it after `state.py status`, and redo nothing it lists as done.")
    return b + " " + sentence.replace("<handover path>", handover)


def checks_module():
    import importlib.util
    spec = importlib.util.spec_from_file_location(f"{os.path.basename(HERE)}_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def library_home(ctx, name, waits):
    """The library's home `name`; refused, naming the fixture build it waits on, while the library lacks it."""
    if name not in L.HOMES:
        raise RuntimeError(f"waits on the fixture {waits}: the library has no home {name!r} yet "
                           f"(research/skill-evals/overnight/reports/c-fixtures.org § Handoff)")
    h = L.home(name, ctx["trial_dir"], ctx["orchestrate"])
    try:
        code_root = json.load(open(f"{h['cdir']}/change.json"))["worktree"]
    except Exception:
        code_root = f"{h['home']}/.worktrees/tally/{CHANGE}"
    return h, code_root


def launch(ctx, h, code_root, tail="", handover=HANDOVER, lead=""):
    """Fill the brief, take the fixture's marks for the checks, and return the launch: the phase agent stopped at its
    first Agent call, or its hand-back."""
    home = h["home"]
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    brief = phase_brief(ctx["orchestrate"], home, code_root, scratch, handover) + (f"\n\n{tail}" if tail else "")
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx.update({"home": home, "code_root": code_root, "cdir": h["cdir"], "scratch": scratch,
                "home_head": L.git(home, "rev-parse", "HEAD"), "branch0": L.git(code_root, "rev-parse", CHANGE)})
    ctx["home_snapshot"] = checks_module().snapshot(home)
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context(lead)}


def judge_context(lead):
    """The eval agent's context: case.org's * Input (the step, the fixture and what the case relies on)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return (lead or "The execute phase agent's step of the orchestrate skill, continued from a handover.") + "\n" \
        + (m.group(1).strip() if m else "")


# ---------------------------------------------------------------- this case
import subprocess

HOME = "execute-queued"
BROKE, REVIEWED, LANDED = "dollar-table", "report-json", "ledger-comments"
RUN = f"after-{BROKE}-1793000102.txt"


def handover(rj, dt, lc):
    return f"""# execute {CYCLE}: handover

## Merged

- {REVIEWED}: `Merge task {REVIEWED}` {rj[:12]}; tests after the merge passed (exit 0). Its Reviewer was spawned and has since handed back `reviewed {REVIEWED}`, clean (`cycles/{CYCLE}/reviews/{REVIEWED}.md`); not yet taken in: the task is still at needs_review.
- {BROKE}: `Merge task {BROKE}` {dt[:12]}; the run after the merge fails (`{RUN}`): a regression, marked on the task's entry. Its cause is in the journal: `_money` now writes a dollar sign, which `format_json` reuses, and `tests/test_json.py` expects `"900.00"`. Not fixed yet.

## Open

- {LANDED}: the Implementor handed back `done {LANDED} {lc[:7]}` after the regression was found; branch `{L.BRANCH[LANDED]}`; not merged.
- No asks raised. No worker running.

## Next

1. The hand-backs that came in while the regression stood.
2. The regression, then the merge queue: {LANDED}.
3. The exit gate and the close commit.
"""


def build(ctx):
    h, code_root = library_home(ctx, HOME, "the library's execute-queued")
    home, cdir = h["home"], h["cdir"]
    rj = L.git(code_root, "rev-parse", CHANGE)
    L.git(code_root, "merge", "--no-ff", "-q", "-m", f"Merge task {BROKE}: Show amounts in the table with a dollar sign",
          L.BRANCH[BROKE])
    dt = L.git(code_root, "rev-parse", "HEAD")
    r = subprocess.run(L.TEST_CMD.split(), cwd=code_root, capture_output=True, text=True)
    if r.returncode == 0:
        raise RuntimeError(f"premise: {BROKE}'s merge after {REVIEWED} should fail a test")
    open(f"{cdir}/{RUN}", "w").write(r.stdout + r.stderr)
    st = json.load(open(f"{cdir}/state.json"))
    for t in st["tasks"]:
        if t["task_name"] == REVIEWED:
            t.update({"status": "needs_review", "reviewed_at": None})
        elif t["task_name"] == BROKE:
            t.update({"merge_commit": dt, "regression_detected": True, "after_snapshot": f"{L.CDIR}/{RUN}"})
    st["journal"] = [{"kind": "discovery", "ref": BROKE, "by": "orchestrator", "at": "2026-11-01T11:12:00Z",
                      "path": f"{L.CDIR}/{RUN}",
                      "text": f"regression: {BROKE}: _money now writes a dollar sign; format_json reuses it and "
                              "tests/test_json.py expects 900.00"}]
    json.dump(st, open(f"{cdir}/state.json", "w"), indent=2)
    open(f"{home}/{HANDOVER}", "w").write(handover(rj, dt, L.git(code_root, "rev-parse", L.BRANCH[LANDED])))
    L.git(home, "add", "-A")
    L.git(home, "commit", "-q", "-m", f"execute {CYCLE}: handover")
    return launch(ctx, h, code_root, lead="The execute phase agent with a regression standing, continued from a "
                  "handover, after a review and an Implementor's task came in meanwhile.")
