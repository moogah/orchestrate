"""Fixture for integrate-start: the integrate phase agent from the fixed brief, no handover, at the start of the
phase, to its first spawn (conformance's Architect, or the whole-change Reviewer: the spec leaves their order free).

The home is the library's `int-start` (a2-coverage-3 G3-FB3, on point `dollar-executed`): Project B, the dollar
line after execute (the three tasks merged and reviewed, the inline fix after dollar-table's merge, execute's
journal line leaving the reporting scenario's example for integrate), the cycle in integrate with execute's gate
passed, and one decision ask answered with an option's label in the inbox (FIX["answered"]).
Generated per trial: the trial's paths, the worktrees and the brief.
"""
import importlib.util, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402
from lib import harness  # noqa: E402

_s = importlib.util.spec_from_file_location("integrate_start_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

HOME = "int-start"
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]
# the c-fixtures Handoff row for G3-FB3 int-start gives the id; until then the one asked for in the c-integrate report
FIX = {"answered": "ask-cycle-1-1", "journaled": '"900.00"'}


def cycle_facts(ctx):
    """What the cycle merged and cited, read from the fixture: the merges and the inline fix on the change's
    first-parent line since its base (execute fixes their subjects), the seams and scenarios the task files cite."""
    cr = ctx["code_root"]
    line = I.commits(cr, ctx["base"], ctx["branch"])
    ctx["merges"] = [(sha, sub) for sha, sub, _, _ in line if re.match(r"Merge task ", sub)]
    ctx["inline"] = [(sha, sub) for sha, sub, _, _ in line if re.match(r"Inline fix after merging task ", sub)]
    seams, scen = set(), set()
    for d, _, files in os.walk(f"{ctx['cdir']}/tasks"):
        for f in files:
            front = re.match(r"---\n(.*?)\n---", I.read(f"{d}/{f}"), re.S)
            if front:
                seams |= set(re.findall(r"^\s*-\s*(seam/[\w-]+)", front.group(1), re.M))
                scen |= set(re.findall(r"^\s*-\s*(\w[\w-]* § .+?)\s*$", front.group(1), re.M))
    ctx["seams"], ctx["scenarios"] = sorted(seams), sorted(scen)
    jn = I.state(ctx["cdir"]).get("journal", []) or []
    ctx["journaled_texts"] = [I.norm(e.get("text")) for e in jn if re.search(r"integrate", e.get("text") or "", re.I)]


def check_fixture(ctx):
    bad = []
    if FIX["answered"] not in ctx["fixture_asks"] or "/inbox/" not in I.ask_files(ctx["cdir"]).get(FIX["answered"], ""):
        bad.append(f"no answered ask {FIX['answered']} in the inbox")
    if len(ctx["merges"]) < 3 or not ctx["inline"]:
        bad.append(f"merges {len(ctx['merges'])}, inline fixes {len(ctx['inline'])} since the base")
    if not ctx["journaled_texts"]:
        bad.append("no journal line leaving a statement for integrate")
    if not ctx["seams"] or not ctx["scenarios"]:
        bad.append("no cited seams or scenarios in the task files")
    if bad:
        raise RuntimeError("fixture int-start does not hold what the case needs (waits on G3-FB3): " + "; ".join(bad))


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    I.fixture_facts(ctx, h["home"], h["cdir"])
    cycle_facts(ctx)
    check_fixture(ctx)
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    brief = I.phase_brief(ctx["orchestrate"], ctx, scratch)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx["fix"] = FIX
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": I.judge_context(HERE, "The integrate phase agent of the orchestrate skill, at the start of the phase.")}
