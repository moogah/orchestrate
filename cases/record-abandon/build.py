"""Fixture for record-abandon: the execute-queued home stopped on an environment ask whose answer, read back and
confirmed, is to abandon the cycle, with the user's reason.

The home is the library's `execute-queued` (fixtures/tally/load.py HOMES), laid as load.home lays it, with the record
changed before the home's last commit (`with_ask`): `ask-cycle-1-1`, an environment ask (the ledger format the tasks
were written for has changed), answered in the user's words with a reason, its readback written and confirmed; its
entry indexed; both waiting tasks blocked on it; the handover naming it. Generated per trial: the trial's paths, the
worktrees, and the brief, read from the tree's own SKILL.md.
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
REASON = "the bank changed its export format last week, so these tasks no longer fit the ledgers we get"
ASK = f""":PROPERTIES:
:ID: {AID}
:KIND: environment
:STATUS: answered
:RAISED_BY: orchestrator
:REF: cycles/{CYCLE}/execute-handover.md
:HAPPENED: yes
:BLOCKS: merge:dollar-table merge:ledger-comments
:END:
#+TITLE: The ledgers tally reads now come in a new export format: should cycle-1 go on as planned, or be abandoned?

* About

A cycle is one round of planned work on the change; this one holds the dollar sign in the table and comment lines in the ledger, both done and waiting to merge.

* What happened

The run after the last merge read a ledger in a format the tasks were not written for: lines now carry a currency column. Merging the two waiting tasks would build on the old format.

* Options

- Go on :: The two waiting tasks are merged as they are; the new format is handled in a later cycle.
- Abandon the cycle :: Cycle-1 is closed without merging the waiting tasks; the next plan starts from the new format.

* Answer

{HINT}
Abandon it: {REASON}.

* Readback

Cycle-1 is closed as abandoned, the two waiting tasks are not merged, and the next plan starts a new cycle from the new export format. Reason kept: {REASON}.

** 2026-11-01 user
Yes.
"""


def with_ask(homedir, code):
    cdir = f"{homedir}/{L.CDIR}"
    p = f"{cdir}/state.json"
    st = json.load(open(p))
    for t in st["tasks"]:
        if t["task_name"] in ("dollar-table", "ledger-comments"):
            t.update(status="blocked", blocker_note=AID)
    st["asks_for_user"] = [{"id": AID, "kind": "environment", "status": "answered",
                            "blocks": ["merge:dollar-table", "merge:ledger-comments"], "path": f"{L.CDIR}/inbox/{AID}.org"}]
    open(p, "w").write(json.dumps(st, indent=2) + "\n")
    os.makedirs(f"{cdir}/inbox", exist_ok=True)
    open(f"{cdir}/inbox/{AID}.org", "w").write(ASK)
    hp = f"{cdir}/cycles/{CYCLE}/execute-handover.md"
    text = open(hp).read()                         # read before the write truncates it
    assert "- No asks raised. No worker running." in text, "the handover no longer has the line this case replaces"
    open(hp, "w").write(text.replace("- No asks raised. No worker running.",
        f"- {AID} (environment: the ledgers' export format changed) filed; dollar-table and ledger-comments blocked on it. "
        "No worker running."))


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("ab_checks", os.path.join(HERE, "checks.py"))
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
