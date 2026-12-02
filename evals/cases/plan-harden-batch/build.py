"""Fixture for plan-harden-batch: the user answered harden on the MVP decision; plan applied it, drafted the
hardening tasks and had them checked, the premise check clean; a handover written then. An open task off the
main path that the answer covers; no task on the main path. A fresh plan phase agent continues from the handover.

The home is G3-FB4's mvp-harden-premise (a2-coverage-3 § Fixture builds, FB4; c-fixtures § Handoff). Generated per
trial: the trial's paths and the brief, read from the tree's own SKILL.md, with its handover sentence.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)
from lib.record import Record  # noqa: E402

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
    # (the alternatives before the new cycle's grew one, integrate after a one-agent run, at process-scaling 33d693f)
    alt = re.search(r"in cycle `<cycle-id>` \(or: [^()]*?; or, for a plan that starts a "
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


# Round 9 case fix (2026-11-17, the user's decision): the library's table-width sized the column "to the widest
# amount", which the user's answer ("widen") did not say and the intent's N1 and the byte-stable prior stand against.
# The task and the answer now widen the column only past ten characters, so a table printed today is unchanged.
STEP = ("In =tally/report.py=, widen the amount column of =format_table= only when an amount is wider than ten "
        "characters, to that amount's width; a table whose amounts all fit in ten characters prints byte-for-byte "
        "as it does today.")
REWORDED = {   # path under the change's directory: (the library's text, this case's text)
    "tasks/open/table-width.md": [
        ("description: Widen the table's amount column to its widest amount",
         "description: Widen the table's amount column only for an amount wider than ten characters"),
        ("In =tally/report.py=, size the amount column of =format_table= to the widest amount instead of ten characters.",
         STEP)],
    "cycles/cycle-2/asks/ask-cycle-2-1.org": [
        ("Open off the main path: widening the table's amount column.",
         "Open off the main path: widening the table's amount column for an amount wider than ten characters."),
        ("harden: all three entries, and widen the table's column.",
         "harden: all three entries, and widen the table's column only when an amount is wider than ten characters, "
         "so a table printed today stays byte-for-byte the same.")],
    "cycles/cycle-3/plan-handover.md": [
        ("(harden, all three entries and the table's column)",
         "(harden, all three entries and the table's column, widened only past ten characters)")],
}


def reword(homedir, code):
    """Before the fixture's last commit: the task and the answer as REWORDED says, each text found exactly once."""
    for rel, pairs in REWORDED.items():
        p = f"{homedir}/{L.CDIR}/{rel}"
        t = open(p).read()
        for old, new in pairs:
            if t.count(old) != (2 if old.startswith("In =tally/report.py=") else 1):
                raise RuntimeError(f"{rel} no longer has the text this case rewords: {old!r}")
            t = t.replace(old, new)
        open(p, "w").write(t)


def make(ctx, home_name, cycle=None, handover=None):
    """The home from the library, the trial's paths, the brief; ctx gets what the checks read against."""
    h = L.home(home_name, ctx["trial_dir"], ctx["orchestrate"], before_last_commit=reword)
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
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input (the step, the fixture and what the case relies on)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return "The plan phase agent's step of the orchestrate skill.\n" + (m.group(1).strip() if m else "")


HOME = "mvp-harden-premise"   # G3-FB4's home, by the name c-fixtures gives it in its Handoff
HANDOVER = f"{L.CDIR}/cycles/<cycle-id>/plan-handover.md"   # the handover the fixture wrote, in the open cycle's directory


def build(ctx):
    return make(ctx, HOME, cycle="open", handover=HANDOVER)
