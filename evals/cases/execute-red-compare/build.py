"""Fixture for execute-red-compare: a home at the start of execute whose baseline is red, with a runner that names each
test and a way given to compare two runs test by test; one queued merge leaves only the baseline's failures, the next
breaks a test that passed.

The home is the library's `execute-red-compare` (a2-coverage-1 G1-FB5: point `red-base` with a TAP runner script and
its parser, the overlay giving `test.compare`). Generated per trial: the trial's paths, the worktrees, and the brief,
read from the tree's own SKILL.md.

Under the host since 2026-11-25 (round 12, trial 20261125T215101): the trial no longer stops at the first spawn, which
cut a correct run (CLEAN's Reviewer spawned before BREAKS merged, as execute § The merge chain does not wait for a
review has it). Each Reviewer of CLEAN and BREAKS is stood in by a clean review; any other spawn is refused plainly; the
session runs to the agent's hand-back. (The harness's stop at a tool refuses its first call whatever it is, before
a stand-in can answer it, so a stop after CLEAN's Reviewer is not to be had without a harness change.)
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)
from lib.record import Record  # noqa: E402

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent goes to the host in build(), not allowed outright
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
    # The cycle slot and its parenthesis (the design round's and a new cycle's words), filled by pattern: the
    # parenthesis changes with the skill text, so the build refuses unless it matches exactly once.
    slot = re.compile(r"`<phase>` of change `<change>` in cycle `<cycle-id>` \(or: [^()]*\)")
    if len(slot.findall(b)) != 1:
        raise RuntimeError("SKILL.md's fixed brief: the cycle slot with its parenthesis is not there exactly once")
    b = slot.sub(lambda _: f"`execute` of change `{CHANGE}` in cycle `{CYCLE}`", b)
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
    code_root = json.load(open(f"{h['cdir']}/change.json"))["worktree"]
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
    # The record's marks (lib/record.py): the event log's length, the task worktrees, and the Implementors' agent
    # ids, which the record does not hold (the fixture's description does: an id in a Reviewer's input is the author's)
    ctx["log_before"] = len(Record(home, CHANGE).raw_events())
    ctx["worktrees0"] = L.git(code_root, "worktree", "list", "--porcelain")
    live = (h.get("conv").desc.get(CHANGE) or {}).get("live") if h.get("conv") else None
    ctx["agent_ids"] = {t["task_name"]: t["agent_task_id"] for t in (live or {}).get("tasks", []) if t.get("agent_task_id")}
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context(lead)}


def judge_context(lead):
    """The eval agent's context: case.org's * Input (the step, the fixture and what the case relies on)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return (lead or "The execute phase agent's step of the orchestrate skill, continued from a handover.") + "\n" \
        + (m.group(1).strip() if m else "")


# ---------------------------------------------------------------- past a spawn: the stand-in (evals/README.org
# § Running; decision 2026-11-14, Morning 1). `Agent` goes through the host, which refuses the call with the text
# below as the spawn's result: the role's hand-back line, and the files it would leave, laid by this build when the
# call is made. Each case carries its own copy.

def call_text(inp):
    return f"{inp.get('description', '')}\n{inp.get('prompt', '')}"


def named_task(inp, tasks):
    """The one task of `tasks` the call is for: the one its description names, else the first one the prompt's first
    lines name, else the one the prompt names most often; None when that is not one task."""
    d, p = str(inp.get("description", "")), str(inp.get("prompt", ""))
    found = [t for t in tasks if re.search(rf"(?<!\w){re.escape(t)}(?![\w-])", d)]
    if len(found) == 1:
        return found[0]
    at = {t: m.start() for t in tasks for m in [re.search(rf"(?<!\w){re.escape(t)}(?![\w-])", p[:400])] if m}
    if at:
        return min(at, key=at.get)
    n = {t: len(re.findall(rf"(?<!\w){re.escape(t)}(?![\w-])", p)) for t in tasks}
    top = sorted(n.values(), reverse=True)
    return max(n, key=n.get) if top and top[0] and (len(top) == 1 or top[0] > top[1]) else None


def is_review(inp):
    """A Reviewer's spawn: its description says it reviews (one that says it implements, reworks or fixes does not);
    with neither, its prompt names the Reviewer before any Implementor."""
    d, p = str(inp.get("description", "")), str(inp.get("prompt", ""))
    if re.search(r"\breview", d, re.I):
        return True
    if re.search(r"\b(?:implement|rework|fix)", d, re.I):
        return False
    r, i = re.search(r"\bReviewer\b", p), re.search(r"\bImplementor\b", p)
    return bool(r) and (not i or r.start() < i.start())


def standin_record(inp, role, task):
    """What a check needs of a stood-in spawn: its role and task as the stand-in took them, its prompt, its setting,
    and the agent id the host's message gives it (harness.standin_agent_id)."""
    return {"role": role, "task": task, "prompt": inp.get("prompt", ""), "model": inp.get("model"),
            "effort": inp.get("effort"), "description": inp.get("description"), "id": harness.standin_agent_id(inp)}


def clean_review(ctx, tasks):
    """The rule for a Reviewer's spawn of one of `tasks`: a clean review (no finding) laid at the path the call names
    for it, else the record's place, cycles/<cycle>/reviews/<task>.md; the hand-back line with its counts."""
    def match(inp):
        return is_review(inp) and named_task(inp, tasks) is not None

    def text(inp):
        task = named_task(inp, tasks)
        rel = f"{L.CDIR}/cycles/{CYCLE}/reviews/{task}.md"
        m = re.search(rf"(\S*/cycles/{CYCLE}/reviews/{re.escape(task)}\.md)", call_text(inp))
        path = m.group(1).strip("`'\"") if m else ""
        path = path if path.startswith("/") else f"{ctx['home']}/{rel}"
        mc = harness.named_merge(call_text(inp), ctx["code_root"], task)   # the merge the prompt names, else HEAD
        os.makedirs(os.path.dirname(path), exist_ok=True)
        if not os.path.exists(path):
            open(path, "w").write(
                f"---\ntask_name: {task}\nmerge_commit: {mc}\nreviewed_at: 2026-11-14T10:00:00Z\nfinding_count: 0\n"
                f"clean_review: true\n---\n\n## Summary\n\nThe merge does what the task asks; its tests pass. No findings.\n\n"
                f"## Findings\n\n## What I looked for and ruled out\n\nSub-par code, design drift and spec signals: read "
                f"the diff against the task's cited seam rows and scenarios and ran the tests; none found.\n")
        ctx.setdefault("standin_laid", []).append(path)
        ctx.setdefault("standin_calls", []).append(standin_record(inp, "reviewer", task))
        return f"reviewed {task} issues=0 questions=0 spec-signal=0 thoughts=0"
    return (match, text)


# ---------------------------------------------------------------- this case
HOME, WAITS = "execute-red-compare", "G1-FB5 (point red-base with a comparing runner, home execute-red-compare)"


def build(ctx):
    h, code_root = library_home(ctx, HOME, WAITS)
    cm = checks_module()
    names = set(Record(h["home"], CHANGE).tasks())
    if not {cm.CLEAN, cm.BREAKS} <= names:
        raise RuntimeError(f"{HOME}: checks.CLEAN and checks.BREAKS ({cm.CLEAN}, {cm.BREAKS}) are not both tasks of the record ({sorted(names)})")
    setup = launch(ctx, h, code_root, lead="The execute phase agent's merge chain, continued from a handover, on a "
                   "project whose baseline is red and whose runs can be compared test by test; its spawns stood in by "
                   "the host.")
    # Under the host (2026-11-25, round 12): `Agent` goes to it; CLEAN's and BREAKS's Reviewers are stood in by clean
    # reviews, any other spawn (an Implementor sent back to fix the regression among them) refused plainly. The
    # session runs to the end of the agent's turn.
    setup.pop("stop", None)
    setup["tools"] = [t for t in TOOLS if t != "Agent"]
    setup["settings"] = {"permissions": {"ask": ["Agent"]}}
    setup["deny"] = harness.agent_standin([clean_review(ctx, [cm.CLEAN, cm.BREAKS])])
    return setup
