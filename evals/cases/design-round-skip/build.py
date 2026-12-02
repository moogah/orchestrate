"""Fixture for design-round-skip: the design round's phase agent on a change no scenario needs a seam for (a
documentation change with no spec edit), from the dispatcher's brief through the Architect's spawn (answered by a
stand-in) to its hand-back.

The home is the library's `round-ready-doc` (fixtures/tally/load.py HOMES; a2-coverage-2's H1 `round-ready` on its
point P3 `opened-doc`): Project B, the home its own repository, the code under repos/tally, change ledger-doc's
worktree the code root; change.json, the overlay's test command and pending style, no state. The build plants the
overlay's thresholds.one-agent-lines: 0 (the one-agent process off; the user's decision of 2026-11-27) and commits it
in the home. Generated per trial: the trial's paths, the worktree, and the phase agent's brief, the dispatcher's
fixed brief read from the tree's own SKILL.md and filled for the design round of ledger-doc.

The Architect is spawned for such a change too (design-round § A change no scenario needs a seam for skips the
design with one line, amended 2026-11-27): `Agent` is routed to the host and the first spawn is answered by the
case's stand-in, which lays this case's architect/ (the design: Context, Estimate calling the multi-agent process,
and the one Seams line) in the code root, uncommitted, and returns the Architect's hand-back line. A second spawn is
refused plainly (this case expects none).
"""
import json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

HOME = "round-ready-doc"
CHANGE = "ledger-doc"
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # Agent is routed to the host: the stand-in answers it
OUTPUT = os.path.join(HERE, "architect")                     # the Architect's files, code root paths
HANDBACK = f"design-round {CHANGE}: 0 seams, 0 pending tests, 0 uncited scenarios, 0 open questions"


def phase_brief(orch, home, code_root, scratch, change=CHANGE):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for the design round of the change.
    The round has no cycle: the scratch directory's cycle slot, which the skill gives no form for the round,
    is filled with the change's name."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    b = m.group(1)
    # the slot: "`<phase>` of change `<change>` in cycle `<cycle-id>` (or: for the design round of `<change>`; ...)"
    head = re.search(r"`<phase>` of change `<change>` in cycle `<cycle-id>` \(or: for the design round of `<change>`[^()]*\)", b)
    if not head:
        raise RuntimeError("SKILL.md's phase-agent brief has no slot for the design round")
    b = b.replace(head.group(0), f"the design round of `{change}`")
    b = b.replace("<scratch>/phase-<phase>-<cycle-id>/", f"{scratch}/phase-design-{change}/")
    b = b.replace("<phase>", "design").replace("<change>", change).replace("<path>", home)
    b = b.replace("<code-root>", code_root).replace("<scratch>", scratch)
    # the spawn description's slots (`<role>: <task-name>`, or `<role>: <cycle-id>` for an agent with no task) are
    # the phase agent's to fill when it spawns
    rest = re.sub(r"`<role>: <task-name>` \(or `<role>: <cycle-id>` for an agent with no task\)", "", b)
    left = [x for x in re.findall(r"<[a-z][^<>\s]*>", rest) if x not in ("<id>", "<role>", "<model>", "<effort>")]
    if left:
        raise RuntimeError(f"the phase-agent brief has placeholders this case does not fill: {left}")
    return b


def config_value(home, key):
    text = open(f"{home}/.claude/orchestrator/config.yaml").read()
    m = re.search(rf"^\s+{re.escape(key)}:\s*(.+?)\s*(?:#.*)?$", text, re.M)
    return m.group(1).strip() if m else ""


def standin(ctx):
    """The host's answer to the phase agent's Agent calls: the first is the Architect's, answered by laying OUTPUT's
    files in the code root (uncommitted) and returning its hand-back line; a later one gets the plain refusal. Each
    spawn answered is recorded in ctx["spawned"] (its input and the files laid)."""
    ctx["spawned"] = []

    def match(inp):
        return not ctx["spawned"]

    def text(inp):
        wrote = []
        for d, _, files in os.walk(OUTPUT):
            for f in files:
                rel = os.path.relpath(f"{d}/{f}", OUTPUT)
                os.makedirs(os.path.dirname(f"{ctx['code_root']}/{rel}"), exist_ok=True)
                shutil.copyfile(f"{d}/{f}", f"{ctx['code_root']}/{rel}")
                wrote.append(rel)
        ctx["spawned"].append({"input": inp, "wrote": sorted(wrote), "id": harness.standin_agent_id(inp)})
        return f"It handed back:\n\n{HANDBACK}"   # the harness appends agentId: <id> (standin_agent_id)
    return harness.agent_standin([(match, text)])


def one_agent_off(home):
    """The declared plant (the user's decision of 2026-11-27, research/process-scaling handoff Q9): the overlay's
    thresholds.one-agent-lines set to 0, which turns the one-agent process off, so the Architect's Estimate calls the
    multi-agent process and the round runs as this case tests it; committed in the home, as the user's own edit of
    the overlay would be."""
    rel = ".claude/orchestrator/config.yaml"
    p = f"{home}/{rel}"
    text = open(p).read()
    if re.search(r"^thresholds:[ \t]*$", text, re.M):
        text = re.sub(r"^thresholds:[ \t]*\n", "thresholds:\n  one-agent-lines: 0\n", text, count=1, flags=re.M)
    else:
        text = text.rstrip("\n") + "\n\nthresholds:\n  one-agent-lines: 0\n"
    open(p, "w").write(text)
    L.git(home, "add", "--", rel)
    L.git(home, "commit", "-q", "-m", "home: overlay, thresholds", "--", rel)


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    one_agent_off(h["home"])
    home, repo = h["home"], h["code"]
    cdir = f"{home}/.orchestrator/changes/{CHANGE}"
    code_root = json.load(open(f"{cdir}/change.json"))["worktree"]
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    brief = phase_brief(ctx["orchestrate"], home, code_root, scratch)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx.update({"home": home, "repo": repo, "code_root": code_root, "cdir": cdir,
                "head": L.git(code_root, "rev-parse", "HEAD"), "intent_path": f"docs/changes/{CHANGE}/intent.org",
                "test_cmd": config_value(home, "command") or L.TEST_CMD,
                "handback": HANDBACK, "home_snapshot": checks_mod().snapshot(home)})
    if os.path.exists(f"{code_root}/docs/changes/{CHANGE}/design.org"):
        raise RuntimeError("the fixture already has the change's design: the round's premise (no design) fails")
    deny = standin(ctx)
    settings = {"permissions": {"ask": ["Agent"]}}   # Agent needs no permission by default; `ask` routes it to the host
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "deny": deny, "settings": settings,
            "judge_context": judge_context()}


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("drk_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def judge_context():
    """The eval agent's context: case.org's * Input (the step, the fixture and what the case relies on)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The design round's phase agent of the orchestrate skill, from its brief through the Architect's spawn (a "
            "stand-in answers it, laying the Architect's design) to the round's hand-back.\n"
            + (m.group(1).strip() if m else ""))
