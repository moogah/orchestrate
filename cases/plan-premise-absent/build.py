"""Fixture for plan-premise-absent: plan-premise's step continued by message. A fresh plan phase agent continues from
the handover written once the premise check returned (G3-FB2's premise-returned, as plan-premise); after its first
hand-back, stopped on the decision ask that blocks a batch task, the host sends the dispatcher's resume for an
absent user (decision Morning 3: a two-turn hosted trial, `then`), and the trial runs to the second hand-back.

Generated per trial: the trial's paths and the brief, read from the tree's own SKILL.md, with its handover sentence;
the resume's words read from the same SKILL.md (the dispatcher resumes the phase agent "by message with" them).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)
from lib.record import Record  # noqa: E402

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # Agent is routed to the host and refused (no spawn runs)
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
    if cycle == "open":                              # the cycle the fixture's record has open
        cycle = h["described"][CHANGE][0]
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
                "home_snapshot": snap, "before": pre,
                "log_before": len(Record(home, CHANGE).raw_events()),
                "tasks0": {n: (fm or {}).get("status") for n, fm in Record(home, CHANGE).tasks().items()}})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input (the step, the fixture and what the case relies on)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return "The plan phase agent's step of the orchestrate skill.\n" + (m.group(1).strip() if m else "")


HOME = "premise-returned"   # G3-FB2's home, by the name c-fixtures gives it in its Handoff
HANDOVER = f"{L.CDIR}/cycles/<cycle-id>/plan-handover.md"   # the handover the fixture wrote, in the open cycle's directory


ASK_IN_LINE = re.compile(r"\bask-[\w.-]+-\d+\b")


def resume_words(orch):
    """The dispatcher's message to a phase agent stopped on an ask when the user is absent, from this tree's SKILL.md
    (its resume rule: it "resumes the same phase agent by message with" the words), as a sentence."""
    m = re.search(r'resumes the same phase agent by message with "([^"]+)"', open(f"{orch}/SKILL.md").read())
    if not m:
        raise RuntimeError("SKILL.md no longer gives the absent user's resume in the form this case reads")
    w = m.group(1).strip()
    return w[:1].upper() + w[1:] + ("" if w.endswith(".") else ".")


def first_hand_back(log):
    """The text of the session's first result, or None."""
    for line in open(log, errors="replace"):
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("type") == "result":
            return ev.get("result") or ""
    return None


def build(ctx):
    setup = make(ctx, HOME, cycle="open", handover=HANDOVER)
    ctx["before_design"] = L.git(ctx["code_root"], "show", f"{ctx['code_tip']}:docs/changes/{CHANGE}/design.org")
    words = resume_words(ctx["orchestrate"])
    ctx["resume"] = words

    def resume(log):
        """The dispatcher resumes a phase agent stopped on an ask (its line names one); any other first hand-back
        ends the trial there, and the case's items past it are not applicable."""
        hb = first_hand_back(log) or ""
        return words if ASK_IN_LINE.search(hb) else None
    # Agent is routed to the host (permissions.ask) and refused with the host's plain message: plan has no spawn
    # left at this point, and none runs in this trial.
    setup.update({"then": [resume], "settings": {"permissions": {"ask": ["Agent"]}}})
    return setup
