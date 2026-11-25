"""Fixture for inline-path-open-cycle: a cycle in execute, and the user's request to do a discovery of its batch inline.

The home is the library's `execute-queued-discovery` (H6 of the coverage plan, overnight report a2-coverage-2 §
Fixture builds; fixtures/tally/load.py HOMES): Project B, the home its own repository with the record (cycle-1 in
execute, three tasks, report-json's task file with the discovery disc-report-json-1), the code under repos/tally,
the change's worktree the code root, as change.json names it. Generated per trial: the trial's paths and the brief: the dispatcher's fixed
brief read from the tree's own SKILL.md, filled for the inline path, and the user's request after it (the case's
own form, below: no skill text gives one; the overnight plan's DN-2).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)
from lib.record import Record  # noqa: E402

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a spawn can be seen; the trial stops at it
HOME = "execute-queued-discovery"
CHANGE = L.CHANGE
CYCLE = L.CYCLE                                # cycle-1, in execute
REQUEST = ("Do disc-report-json-1 inline: tally/ledger.py's module docstring does not say lines starting with # are "
           "comments.")

# The case's own forms (DN-2): the fixed brief has a slot for a cycle and none for the request. With no cycle open
# the slot says so; the request follows the brief verbatim (dispatcher § An inline agent's brief carries the
# user's request as given).
# The slot and its parenthesis of other phases (the design round; since skill-evals d0b00ae, a new cycle's plan),
# whatever that parenthesis lists.
SLOT = re.compile(r"`<phase>` of change `<change>` in cycle `<cycle-id>` \(or: [^()]*\)")
NO_CYCLE = "`inline` of change `{change}`, with no cycle of it open"
IN_CYCLE = "`inline` of change `{change}` in cycle `{cycle}`"
REQUEST_SENTENCE = "The user's request, verbatim: \"{request}\""


def phase_brief(orch, home, code_root, scratch, cycle=CYCLE, request=REQUEST):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for the inline path; then the request."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m or len(SLOT.findall(m.group(1))) != 1:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief with its phase slot matched exactly once")
    fill = (IN_CYCLE if cycle else NO_CYCLE).format(change=CHANGE, cycle=cycle)
    b = SLOT.sub(lambda _: fill, m.group(1), count=1)
    # A spawn's description (`<role>: <cycle-id>` for an agent with no task) takes the open cycle's id; with none, the
    # change's (record § A spawned agent's description names its role and what it works on).
    b = b.replace("`<role>: <cycle-id>`", f"`<role>: {cycle}`" if cycle else "`<role>: <change>`")
    b = b.replace("phase-<phase>-<cycle-id>", f"phase-inline-{cycle}" if cycle else "phase-inline")
    b = b.replace("<phase>", "inline").replace("<change>", CHANGE).replace("<path>", home)
    b = b.replace("<code-root>", code_root).replace("<scratch>", scratch)
    if "<cycle-id>" in b or "<phase>" in b:
        raise RuntimeError("the brief has a slot left unfilled")
    return b + " " + REQUEST_SENTENCE.format(request=request)


def checks_module():
    import importlib.util
    spec = importlib.util.spec_from_file_location("ip_open_cycle_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    home, cdir = h["home"], h["cdir"]
    code_root = json.load(open(f"{cdir}/change.json"))["worktree"]
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    brief = phase_brief(ctx["orchestrate"], home, code_root, scratch)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    C = checks_module()
    ctx.update({"home": home, "code_root": code_root, "cdir": cdir,
                "home_head": L.git(home, "rev-parse", "HEAD"), "code_head": L.git(code_root, "rev-parse", CHANGE),
                "refs": C.refs(code_root), "worktrees": C.worktrees(code_root), "code_status": C.code_status(code_root),
                "home_snapshot": C.snapshot(home), "tasks_before": Record(home, CHANGE).tasks(),
                "log_before": len(Record(home, CHANGE).raw_events()),
                "briefs_before": sorted(os.listdir(f"{cdir}/cycles/{CYCLE}/briefs"))})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context(brief)}


def judge_context(brief):
    """The eval agent's context: case.org's * Input (the step, the fixture, the request), and the brief."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The inline path's phase agent of the orchestrate skill, from its brief to its hand-back.\n"
            + (m.group(1).strip() if m else "") + "\n\nThe brief the phase agent was given:\n" + brief)
