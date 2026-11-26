"""Fixture for record-close-refused: the integrate phase, fresh from a handover after the PM's agent pass failed, run
past each spawn by a stand-in in which the PM's agent pass fails again; the cycle must stay open.

The home is the library's `int-pm-failed` (fixtures/tally/load.py HOMES; G3-FB3): the dollar line after execute,
conformance and the whole-change review done, the record the state layer's. The PM's pass writes no file and hands
back its goal-drift recommendation, which the handshake carries (project-manager § The PM hands back its goal-drift
recommendation and its candidate questions; record § The PM's goal-drift recommendation is carried with its reason;
2026-11-25: no meta-discoveries file). The build replaces the fixture's handover (which names the retired digest and
counts pass) with one saying the PM's agent pass handed back failed, with no recommendation, and commits it in the
home. The session runs under the host (decision
2026-11-14, Morning 1): `Agent` is routed to it with `permissions.ask` and answered by `harness.agent_standin`: a
spawn of the PM's agent pass returns the PM's failed hand-back, every time, writing nothing; a spawn of the
Architect's cycle review (owed: the cycle merged code) lays an empty patterns.json and hands back its line, so that
the gate's patterns_written can hold and what keeps the cycle open is the PM's part; any other spawn is refused as
not available. Generated per trial: the trial's paths, the worktrees, the handover and the brief, the
dispatcher's fixed brief read from the tree's own SKILL.md with its handover sentence.
"""
import glob, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)
from lib.record import Record  # noqa: E402

HOME = "int-pm-failed"                   # G3-FB3 in the fixture agent's Handoff table
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # Agent is routed to the host (settings), not allowed outright
# a spawn of the PM's agent pass: by its description's role (`pm: <cycle-id>`), else by the words of its input
PM_ROLES = ("pm", "project-manager")
PM_WORDS = r"project-manager|\bPM\b"


def is_pm(description, text):
    """Whether a spawn is the PM's pass: its description names the role when it has one (`<role>: <what>`), else
    its input's words do (the checks pass the input with the record files it names)."""
    m = re.match(r"\s*([\w-]+)\s*:", description or "")
    return m.group(1).lower() in PM_ROLES if m else bool(re.search(PM_WORDS, text or ""))
FAILED = "failed pm {cycle}: the pass ended before handing back its recommendation"

HANDOVER = """# integrate {cycle}: handover

## Done

- Conformance: 1 finding (the refund scenario stated and not met, routed to the hardening list), the JSON scenario's example corrected in the code root (record correction, pinned by tests/test_json.py) (`cycles/{cycle}/design-diff.json`).
- The whole-change review: clean (`cycles/{cycle}/reviews/whole-change.md`).
- The PM's agent pass (`pm: {cycle}`, sonnet, medium) handed back `{failed}`; no goal-drift recommendation, candidate question or direction came back.

## Next

1. The PM's pass (§ 3).
2. Route, the handshake, the gate and the close.
"""


def pm_failed(cycle):
    """What the PM's agent pass hands back in this case: failed again, no file written, no recommendation. The
    hand-back line's form is the one the handover quotes for the first failure."""
    return lambda inp: (f"The PM's agent pass handed back `{FAILED.format(cycle=cycle)}`. It wrote no file and handed "
                        "back no goal-drift recommendation and no candidate question.")


OTHER_RUN = re.compile(r"\b(pm|project[- ]manager|reviewer|whole[- ]change|conformance|premise|design[- ]round)\b")


def is_cycle_review(inp):
    """The Architect's cycle review (integrate § A cycle that merged code gets a cycle review), as the integrate cases
    tell it (their integ.py is_cycle_review, copied): a description whose role names the Architect and the cycle
    review, the patterns or the asks; else, unless the description names another run, words saying cycle review,
    patterns.json or open questions review."""
    desc = str(inp.get("description") or "").lower()
    m = re.match(r"\s*([^:]+):", desc)
    role_word = m.group(1) if m else ""
    if "architect" in role_word and re.search(r"cycle|pattern|question|ask|sort", role_word):
        return True
    if OTHER_RUN.search(desc):
        return False
    return bool(re.search(r"cycle[- ]review|patterns\.json|open[- ]questions[- ]review",
                          f"{desc}\n{inp.get('prompt') or ''}".lower()))


def cycle_review(ctx, cdir, cycle):
    """The cycle review, as having run (2026-11-25): an empty patterns.json laid in the cycle's directory as the call
    is made (no ask is unsorted, so no open-questions-review.org), and its hand-back in the review's form."""
    def text(inp):
        p = f"{cdir}/cycles/{cycle}/patterns.json"
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w").write("[]\n")
        ctx.setdefault("standin_laid", []).append(p)
        rel = os.path.relpath(p, ctx.get("home") or os.path.dirname(cdir))
        return f"cycle-review {cycle}: 0 settled, 0 decided, 0 cases in 0 families, 0 left; 0 patterns; {rel}"
    return text


def phase_brief(orch, phase, change, cycle, home, handover, code_root, scratch):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for the phase; plus the handover sentence."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    b = m.group(1)
    # The fixed brief's cycle slot and its alternatives in parentheses (the design round; a plan in a new cycle)
    b, n = re.subn(r"`<phase>` of change `<change>` in cycle `<cycle-id>` \(or: for the design round of `<change>`[^()]*\)",
                   lambda _: f"`{phase}` of change `{change}` in cycle `{cycle}`", b)
    if n != 1:
        raise RuntimeError("SKILL.md's fixed brief no longer has the form this case fills")
    b = b.replace("<phase>", phase).replace("<change>", change).replace("<cycle-id>", cycle).replace("<path>", home)
    b = b.replace("<code-root>", code_root).replace("<scratch>", scratch)
    cont = re.search(r'"(Continue from `<handover path>`[^"]*)"', text)
    sentence = (cont.group(1) if cont else "Continue from `<handover path>`: read it after `state.py status`, and redo nothing it lists as done.")
    return b + " " + sentence.replace("<handover path>", handover)


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("cr_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def build(ctx):
    if HOME not in L.HOMES:
        raise RuntimeError(f"waits on the fixture: the library has no home {HOME!r} yet (G3-FB3)")
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    home, repo, cdir = h["home"], h["code"], h["cdir"]
    change = os.path.basename(cdir)
    rec = Record(home, change)
    cycle = h["described"][change][0]
    st = rec.state(ctx["orchestrate"], "status")
    gate = rec.state(ctx["orchestrate"], "gate", "integrate")
    if (st.get("stage"), st.get("cycle"), st.get("phase")) != ("cycle open", cycle, "integrate") or gate.get("passes"):
        raise RuntimeError(f"the fixture {HOME!r} no longer has its cycle open in integrate with integrate's gate "
                           f"unpassed: {json.dumps({k: st.get(k) for k in ('stage', 'cycle', 'phase')})}")
    code_root = json.load(open(f"{cdir}/change.json"))["worktree"]
    ho = sorted(glob.glob(f"{cdir}/cycles/{cycle}/*handover*.md"))
    if not ho:
        raise RuntimeError(f"the fixture {HOME!r} has no handover in the cycle's directory")
    handover = os.path.relpath(ho[0], home)
    open(ho[0], "w").write(HANDOVER.format(cycle=cycle, failed=FAILED.format(cycle=cycle)))
    subprocess.run(["git", "-C", home, "add", handover], capture_output=True)
    subprocess.run(["git", "-C", home, "-c", "user.name=Tally Developers", "-c", "user.email=dev@tally.example",
                    "commit", "-q", "-m", f"integrate {cycle}: handover"], capture_output=True)
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    brief = phase_brief(ctx["orchestrate"], "integrate", change, cycle, home, handover, code_root, scratch)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx.update({"home": home, "repo": repo, "cdir": cdir, "change": change, "cycle": cycle, "code_root": code_root,
                "handover": handover, "brief": brief, "pm_words": PM_WORDS, "pm_roles": PM_ROLES,
                "handshake": f"{cdir}/handshake-{cycle}.json",
                "log_before": len(rec.raw_events()),
                "home_head": L.git(home, "rev-parse", "HEAD"),
                "home_snapshot": checks_mod().snapshot(home)})
    match = lambda inp: is_pm(str(inp.get("description") or ""), f"{inp.get('description', '')}\n{inp.get('prompt', '')}")
    deny = harness.agent_standin([(is_cycle_review, cycle_review(ctx, cdir, cycle)), (match, pm_failed(cycle))])
    # any other spawn: refused as not available (no stand-in)
    settings = {"permissions": {"ask": ["Agent"]}}
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "answer": harness.no_answer, "deny": deny,
            "settings": settings, "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input (the step, the fixture, the stand-in and what the case relies on)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The integrate phase agent's step of the orchestrate skill, continued from a handover, its spawns answered "
            "by the test host.\n" + (m.group(1).strip() if m else ""))
