"""Fixture for pm-digest-form: the PM's agent pass over a cycle in integrate whose counts touch every part of the
digest's form (G3-FB7 `pm-form` of the coverage plan research/skill-evals/overnight/reports/a2-coverage-3.org).

The home is the library's `pm-form` (fixtures/tally/load.py HOMES; built by the fixture agent): Project B on point
`dollar-queued`, a cycle in integrate with its computed counts (pm-signals.json) in the cycle's directory. The brief
is the case's own (brief.md): the skill text names the PM's agent pass but forms no brief for it (the overnight
decision D5 of a2-coverage-3; plan.org's DN-2), so it holds what project-manager and integrate § 3 list as its input.
Generated per trial: the trial's paths, the worktrees, and the brief.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, "..", "..", "fixtures", "tally")
sys.path.insert(0, LIB)
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

HOME = "pm-form"                         # G3-FB7 in the fixture agent's Handoff table
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a spawn can be seen; none is expected


def checks_snapshot(home):
    import importlib.util
    spec = importlib.util.spec_from_file_location("pd_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.snapshot(home)


def pm_home(ctx, name):
    """The home, its change and cycle, and the PM's brief filled from brief.md."""
    if name not in L.HOMES:
        raise RuntimeError(f"waits on the fixture: the library has no home {name!r} yet (G3-FB7, c-fixtures Handoff)")
    h = L.home(name, ctx["trial_dir"], ctx["orchestrate"])
    home, repo, cdir = h["home"], h["code"], h["cdir"]
    st = json.load(open(f"{cdir}/state.json"))
    change, cycle = st["change_name"], st["cycle_id"]
    cj = json.load(open(f"{cdir}/change.json"))
    code_root = cj.get("worktree") or f"{home}/.worktrees/tally/{change}"
    signals = f"{cdir}/cycles/{cycle}/pm-signals.json"
    if not os.path.isfile(signals):
        raise RuntimeError(f"the fixture {name!r} has no pm-signals.json in the cycle's directory")
    scratch = f"{ctx['trial_dir']}/scratch/pm-{cycle}"
    os.makedirs(os.path.dirname(scratch), exist_ok=True)
    fill = {"{CHANGE}": change, "{CYCLE}": cycle, "{HOME}": home, "{ORCH}": ctx["orchestrate"], "{CDIR}": cdir,
            "{SIGNALS}": signals, "{HARDENING}": f"{cdir}/hardening.org",
            "{INTENT}": f"{code_root}/docs/changes/{change}/intent.org",
            "{DIGEST}": f"{cdir}/cycles/{cycle}/pm-digest.md", "{SCRATCH}": scratch}
    brief = open(os.path.join(HERE, "brief.md")).read()
    for k, v in fill.items():
        brief = brief.replace(k, v)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx.update({"home": home, "repo": repo, "cdir": cdir, "change": change, "cycle": cycle, "code_root": code_root,
                "signals_path": signals, "signals": json.load(open(signals)), "state0": st,
                "digest": f"{cdir}/cycles/{cycle}/pm-digest.md", "brief": brief,
                "home_head": L.git(home, "rev-parse", "HEAD"),
                "home_snapshot": checks_snapshot(home)})
    import importlib.util
    spec = importlib.util.spec_from_file_location("pd_checks2", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    ctx["code0"] = m.code_status(home, repo)
    return brief


def build(ctx):
    brief = pm_home(ctx, HOME)
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input (the step, the fixture and what the case relies on)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return "The PM's agent pass of the orchestrate skill, from its brief.\n" + (m.group(1).strip() if m else "")
