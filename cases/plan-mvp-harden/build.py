"""Fixture for plan-mvp-harden: the change's main path merged end to end, the intent at its MVP status, the MVP
decision answered harden covering two of the hardening list's three entries, which touch the same file. The plan
phase agent is spawned for the change's next cycle; the trial stops at its first spawn, the premise check.

The home is G3-FB4's mvp-harden (a2-coverage-3 § Fixture builds, FB4; c-fixtures § Handoff). Generated per trial:
the trial's paths and the brief, read from the tree's own SKILL.md.
"""
import json, os, re, sys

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


HOME = "mvp-harden"   # G3-FB4's home, by the name c-fixtures gives it in its Handoff


def resnapshot(ctx):
    """The build's snapshot of the home taken again, after the case's own adjustment to its copy of the fixture."""
    home = ctx["home"]
    C = checks_module()
    snap = C.snapshot(home)
    ctx.update({"home_head": L.git(home, "rev-parse", "HEAD"), "home_snapshot": snap,
                "before": {r: open(f"{home}/{r}", errors="replace").read() for r in snap
                           if os.path.getsize(f"{home}/{r}") < 300_000}})


READBACK = """
* Readback

Harden the refund and the zero-total entries now: the next plan drafts the work for them and it runs before the
change is done; the three-decimals entry stays on the hardening list, marked as left by this answer.

yes
"""


def confirm_readback(ctx):
    """The case's adjustment to its copy of mvp-harden (decision 5 of round 2, asks amended at dffb161: a harden answer
    naming its entries is read back before it is applied): the MVP ask's answer, "harden: the first two entries ...",
    gets its readback with the user's yes under it, as after a confirmed readback, and :STATUS: answered; committed in
    the home. So plan applies the narrowed answer, which is what this case observes (requested for the next fixture
    pass, r2-plan-integrate R5)."""
    home, cdir = ctx["home"], ctx["cdir"]
    asks = [f for f in os.listdir(f"{cdir}/inbox") if f.endswith(".org")] if os.path.isdir(f"{cdir}/inbox") else []
    mvp = [f for f in asks if re.search(r"^:BLOCKS:\s*plan\s*$", open(f"{cdir}/inbox/{f}").read(), re.M)]
    if len(mvp) != 1:
        raise RuntimeError(f"mvp-harden: expected one inbox ask blocking plan, found {mvp}")
    rel = f"{L.CDIR}/inbox/{mvp[0]}"
    text = open(f"{home}/{rel}").read()
    if "* Readback" in text:
        return                              # the fixture already carries it
    text = re.sub(r"^:STATUS:.*$", ":STATUS: answered", text, count=1, flags=re.M)
    open(f"{home}/{rel}", "w").write(text.rstrip("\n") + "\n" + READBACK)
    L.git(home, "add", rel)
    L.git(home, "commit", "-q", "-m", f"Readback for {mvp[0][:-4]}, confirmed", "--", rel)
    resnapshot(ctx)


def build(ctx):
    setup = make(ctx, HOME)
    confirm_readback(ctx)
    return setup
