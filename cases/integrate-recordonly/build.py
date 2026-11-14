"""Fixture for integrate-recordonly: a cycle that merged only record text, a main-path task still open; the
integrate phase agent from a handover after conformance (zero findings) to its first spawn or its hand-back.

The home is the library's `int-recordonly` (a2-coverage-3 G3-FB2, on point `implemented-recordonly`): Project A,
cycles 1-2 closed, the cycle in integrate whose one merge changed only the change's documents, an open task on the
main path. Generated per trial: the trial's paths, the worktrees, the handover (unless the fixture lays one), the brief.
"""
import importlib.util, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402
from lib import harness  # noqa: E402

_s = importlib.util.spec_from_file_location("integrate_recordonly_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

HOME = "int-recordonly"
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
    """The premise: every merge the cycle recorded changed only files under docs/; a task on the main path is open."""
    st = I.state(ctx["cdir"])
    merged = [t.get("merge_commit") for t in I.tasks(st).values() if t.get("merge_commit")]
    touched = set()
    for m in merged:
        touched |= {f for f in I.git(ctx["code_root"], "diff", "--name-only", f"{m}^1", m).split("\n") if f}
    open_main = [n for n, t in I.tasks(st).items() if t.get("on_critical_path") and t.get("status") not in ("done", "externalised")]
    bad = []
    if not merged or any(not f.startswith("docs/") for f in touched):
        bad.append(f"the cycle's merges touch {sorted(touched) or 'nothing'}")
    if not open_main and not any("on_critical_path: true" in I.read(f"{ctx['cdir']}/tasks/open/{f}")
                                 for f in (os.listdir(f"{ctx['cdir']}/tasks/open") if os.path.isdir(f"{ctx['cdir']}/tasks/open") else [])):
        bad.append("no open task on the main path")
    if bad:
        raise RuntimeError("fixture int-recordonly does not hold what the case needs (waits on G3-FB2): " + "; ".join(bad))


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    I.fixture_facts(ctx, h["home"], h["cdir"])
    check_fixture(ctx)
    handover = I.write_handover(ctx, HANDOVER.format(cycle=ctx["cycle"], asks=", ".join(ctx["fixture_asks"]) or "none"))
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    brief = I.phase_brief(ctx["orchestrate"], ctx, scratch, handover)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": I.judge_context(HERE, "The integrate phase agent of the orchestrate skill, continued "
                                                  "from a handover after conformance.")}
