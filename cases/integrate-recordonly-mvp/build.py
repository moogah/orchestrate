"""Fixture for integrate-recordonly-mvp: a cycle that merged only record text and would file the MVP decision;
the integrate phase agent from a handover after conformance (zero findings) to its first spawn or its hand-back.

The home is the library's `mvp-recordonly` (a2-coverage-3 G3-FB4): the main line opened from a workspace
integration branch that has not moved, the main path complete at HEAD (report-json and the options task merged),
no open main-path task and no critical candidate, the intent not yet at mvp, and the cycle's one merge changed
only the change's documents. Generated per trial: the trial's paths, the worktrees, the handover, the brief.
"""
import importlib.util, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402
from lib import harness  # noqa: E402

_s = importlib.util.spec_from_file_location("integrate_recordonly_mvp_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

HOME = "mvp-recordonly"
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]

HANDOVER = """# integrate {cycle}: handover

## Merged

- Conformance: the Architect ran at opus, high, and handed back; zero findings (the journal has its line).

## Open

- Asks open: {asks}.

## Next

1. The phase's steps after conformance, in the flow's order.
2. The exit gate and the close commit.
"""


def check_fixture(ctx):
    """The premise: the cycle's recorded merges changed only docs/; no main-path task open; the intent not at mvp."""
    mg = I.merges(ctx)
    merged = [mg[t] for t in I.cycle_tasks(ctx) if t in mg]
    touched = set()
    for m in merged:
        touched |= {f for f in I.git(ctx["code_root"], "diff", "--name-only", f"{m}^1", m).split("\n") if f}
    open_main = [n for n, t in I.record(ctx).tasks().items()
                 if str((t or {}).get("on_critical_path")).lower() == "true" and (t or {}).get("status") not in ("done", "externalised")]
    intent = I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/intent.org")
    bad = []
    if not merged or any(not f.startswith("docs/") for f in touched):
        bad.append(f"the cycle's merges touch {sorted(touched) or 'nothing'}")
    if open_main:
        bad.append(f"main-path tasks open: {open_main}")
    if I.status_values(intent, "mvp") or not intent:
        bad.append("the intent missing or already at mvp")
    if bad:
        raise RuntimeError("fixture mvp-recordonly does not hold what the case needs (waits on G3-FB4): " + "; ".join(bad))


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    I.fixture_facts(ctx, h["home"], h["cdir"])
    check_fixture(ctx)
    ctx["intent0"] = I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/intent.org")
    # the home's project overlay as the fixture lays it (.claude/orchestrator/: config.yaml, priors.md, roles/):
    # what the Reviewer's input must carry of it, and what the eval agent is shown (round 9)
    ov = f"{ctx['home']}/.claude/orchestrator"
    ctx["overlay_files"] = {os.path.relpath(os.path.join(d, f), ctx["home"]): open(os.path.join(d, f), errors="replace").read()
                            for d, _, fs in sorted(os.walk(ov)) for f in sorted(fs)} if os.path.isdir(ov) else {}
    ctx["prior_lines"] = [l.strip() for l in ctx["overlay_files"].get(".claude/orchestrator/priors.md", "").splitlines()
                          if l.strip() and not l.lstrip().startswith(("#", "<!--"))]
    handover = I.write_handover(ctx, HANDOVER.format(cycle=ctx["cycle"], asks=", ".join(a for a, p in sorted(I.ask_files(ctx["cdir"]).items())   # open ones only (R8-3)
                                                               if I.drawer(open(p).read()).get("STATUS") == "open") or "none"))
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    brief = I.phase_brief(ctx["orchestrate"], ctx, scratch, handover)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": I.judge_context(HERE, "The integrate phase agent of the orchestrate skill, continued "
                                                  "from a handover after conformance.")}
