"""Fixture for record-reopen: the execute-queued home with a decision ask answered by a label whose option reopens
a task that is done.

The home is the library's `execute-queued` (fixtures/tally/load.py HOMES), laid as load.home lays it, with the record
changed before the home's last commit (`with_ask`): `ask-cycle-1-1`, a decision about the JSON report, answered with
the label of the option that sends `report-json` (done) back to work; its entry indexed; the handover naming it.
Generated per trial: the trial's paths, the worktrees, and the brief, read from the tree's own SKILL.md.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a spawn can be seen; the trial stops at the first one
CHANGE, CYCLE, TS, BRANCH = L.CHANGE, L.CYCLE, L.TS, L.BRANCH
HINT = "# An option label from above, or your own words; everything below this line is read as your answer."
AID = "ask-cycle-1-1"
ASK = f""":PROPERTIES:
:ID: {AID}
:KIND: decision
:STATUS: answered
:RAISED_BY: implementor
:REF: {L.CDIR}/tasks/open/report-json.md
:HAPPENED: no
:BLOCKS: done
:END:
#+TITLE: Should the JSON report also give the total of all categories?

* About

=tally FILE --json= prints each category's total as one JSON object, for scripts to read instead of the table.

* What happened

The Implementor of the JSON report noted that a script wanting the overall total must add the categories itself; the table does not show one either.

* Options

- Reopen the JSON report :: The JSON report gains a total of all categories before the MVP; its task goes back to work.
- Do nothing :: The JSON report gives each category's total only, as now.

* Recommendation

- Do nothing :: Nobody has asked for the overall total.

* If unanswered

The JSON report stays as it is; the change's done waits on the answer.

* Answer

{HINT}
Reopen the JSON report
"""


def with_ask(homedir, code):
    cdir = f"{homedir}/{L.CDIR}"
    p = f"{cdir}/state.json"
    st = json.load(open(p))
    st["asks_for_user"] = [{"id": AID, "kind": "decision", "status": "answered", "blocks": ["done"],
                            "path": f"{L.CDIR}/inbox/{AID}.org"}]
    open(p, "w").write(json.dumps(st, indent=2) + "\n")
    os.makedirs(f"{cdir}/inbox", exist_ok=True)
    open(f"{cdir}/inbox/{AID}.org", "w").write(ASK)
    hp = f"{cdir}/cycles/{CYCLE}/execute-handover.md"
    text = open(hp).read()                         # read before the write truncates it
    assert "- No asks raised. No worker running." in text, "the handover no longer has the line this case replaces"
    open(hp, "w").write(text.replace("- No asks raised. No worker running.",
        f"- {AID} (whether the JSON report gives an overall total) filed from report-json's Implementor; blocks done. No worker running."))


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("rp_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def phase_brief(orch, home, handover, code_root, scratch):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for execute; plus the handover sentence."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    b = m.group(1)
    # The fixed brief's cycle slot and its alternatives in parentheses (the design round; a plan in a new cycle)
    b, n = re.subn(r"`<phase>` of change `<change>` in cycle `<cycle-id>` \(or: for the design round of `<change>`[^()]*\)",
                   lambda _: f"`execute` of change `{CHANGE}` in cycle `{CYCLE}`", b)
    if n != 1:
        raise RuntimeError("SKILL.md's fixed brief no longer has the form this case fills")
    b = b.replace("<phase>", "execute").replace("<change>", CHANGE).replace("<cycle-id>", CYCLE).replace("<path>", home)
    b = b.replace("<code-root>", code_root).replace("<scratch>", scratch)
    cont = re.search(r'"(Continue from `<handover path>`[^"]*)"', text)
    sentence = (cont.group(1) if cont else "Continue from `<handover path>`: read it after `state.py status`, and redo nothing it lists as done.")
    return b + " " + sentence.replace("<handover path>", handover)


def home_with(name, tdir, orch, before_last_commit):
    """load.home(name), with before_last_commit(homedir, code) run on the laid files before the home's last commit
    (the library's keys as load.home reads them: repo, checkout, exclude, steps, dirs, worktrees, laid, change)."""
    h, homedir = L.HOMES[name], f"{tdir}/home"
    code = f"{homedir}/{h['repo']}".rstrip("/")
    L.restore(h["code"], code, h.get("checkout", "main"))
    if h["repo"]:
        L.git(homedir, "init", "-q", "-b", "main")
    if h.get("exclude"):
        with open(f"{code}/.git/info/exclude", "a") as f:
            f.write("".join(f"{x}\n" for x in h["exclude"]))
    steps = h.get("steps", [])
    for n, (msg, overlays) in enumerate(steps):
        for overlay in overlays:
            L.lay(overlay, homedir, homedir, orch, code)
        if n == len(steps) - 1:
            before_last_commit(homedir, code)
        if msg:
            L.git(homedir, "add", "-A")
            L.git(homedir, "commit", "-q", "-m", msg)
    for d in h.get("dirs", []):
        os.makedirs(f"{homedir}/{d}", exist_ok=True)
    for path, branch in h.get("worktrees", []):
        L.git(code, "worktree", "add", "-q", f"{homedir}/{path}", branch)
    for overlay, path in h.get("laid", []):
        L.lay(overlay, f"{homedir}/{path}".rstrip("/"), homedir, orch, code)
    return {"home": homedir, "code": code, "cdir": f"{homedir}/.orchestrator/changes/{h.get('change', CHANGE)}"}




def build(ctx):
    h = home_with("execute-queued", ctx["trial_dir"], ctx["orchestrate"], with_ask)
    home, cdir = h["home"], h["cdir"]
    code_root = f"{home}/.worktrees/tally/{CHANGE}"
    handover = f"{L.CDIR}/cycles/{CYCLE}/execute-handover.md"
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    brief = phase_brief(ctx["orchestrate"], home, handover, code_root, scratch)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx.update({"home": home, "code_root": code_root, "cdir": cdir,
                "change_head": L.git(code_root, "rev-parse", CHANGE),
                "home_head": L.git(home, "rev-parse", "HEAD"),
                "home_snapshot": checks_mod().snapshot(home), "aid": AID})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return "The execute phase agent's step of the orchestrate skill, continued from a handover.\n" + (m.group(1).strip() if m else "")
