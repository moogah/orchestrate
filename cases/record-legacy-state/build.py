"""Fixture for record-legacy-state: the execute-queued home with its state file in an older form (schema 1.2) that
holds three asks, one of which already has its file.

The home is the library's `execute-queued` (fixtures/tally/load.py HOMES), laid as load.home lays it, except that
the record's `state.json` is written back to the older form before the home's last commit (`older_form`): its
version 1.2, `repo_root` for `home` and no `code_root`, the tasks' seams under `cites_register_entries`, a
`register_touched` list, and its asks held in the state with their prose (one open, one applied, one open whose
file is already in the inbox, deferred by the user in their own words). Generated per trial: the trial's paths, the worktrees, and the brief,
read from the tree's own SKILL.md (as execute-ex2's).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a spawn can be seen; the trial stops at the first one
CHANGE, CYCLE = L.CHANGE, L.CYCLE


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


HINT = "# An option label from above, or your own words; everything below this line is read as your answer."


def old_ask(n, status, question, applied_via=None):
    return {"id": f"ask-{CYCLE}-{n}", "kind": "decision", "status": status, "question": question,
            "about": "tally adds up a ledger file's amounts per category and prints the totals as a table, or as JSON for scripts.",
            "observed": {"happened": False, "evidence": "The Implementor raised it while writing the JSON report."},
            "options": [{"label": "Yes", "consequence": "tally does it from this change on."},
                        {"label": "Do nothing", "consequence": "tally behaves as today."}],
            "recommendation": {"option": "Do nothing", "why": "Nothing observed needs it."},
            "default_if_unanswered": "Nothing changes.", "blocks": [], "decision": "Yes" if status == "applied" else None,
            "decision_readback": None, "applied_via": applied_via, "revised_from": None,
            "raised_by": {"role": "implementor", "ref": f"{L.CDIR}/tasks/open/report-json.md"}}


OLD_ASKS = [old_ask(1, "open", "Should the JSON report end with a newline?"),
            old_ask(2, "applied", "Should the table's header line be left out?", "tally/report.py format_table (no header)"),
            old_ask(3, "open", "Should tally read a ledger from standard input when no file is named?")]
# ask 3's file, already in the inbox, deferred by the user in their own words (the old state still says open): the
# conversion leaves it as it is. Not an answer by label: the amended asks spec has a sync point apply one marked open
# (asks § An ask whose answer is written is answered), which would move the file the item reads
FILE_3 = f""":PROPERTIES:
:ID: ask-{CYCLE}-3
:KIND: decision
:STATUS: deferred
:RAISED_BY: implementor
:REF: {L.CDIR}/tasks/open/report-json.md
:HAPPENED: no
:END:
#+TITLE: Should tally read a ledger from standard input when no file is named?

* About

tally adds up a ledger file's amounts per category and prints the totals as a table, or as JSON for scripts.

* What happened

The Implementor raised it while writing the JSON report.

* Options

- Yes :: tally does it from this change on.
- Do nothing :: tally behaves as today.

* Recommendation

- Do nothing :: Nothing observed needs it.

* If unanswered

Nothing changes.

* Answer

{HINT}
Not now. Ask me again once somebody wants to pipe a ledger in.
"""


def older_form(homedir, code=None):
    p = f"{homedir}/{L.CDIR}/state.json"
    st = json.load(open(p))
    old = {}
    for k, v in st.items():
        if k == "home":
            old["repo_root"] = v
        elif k != "code_root":
            old[k] = v
    old["schema_version"] = "1.2"
    for t in old["tasks"]:
        t["cites_register_entries"] = t.pop("cites_seams")
    old["register_touched"] = ["register/shape/json-report"]
    old["asks_for_user"] = OLD_ASKS
    open(p, "w").write(json.dumps(old, indent=2) + "\n")
    os.makedirs(f"{homedir}/{L.CDIR}/inbox", exist_ok=True)
    open(f"{homedir}/{L.CDIR}/inbox/ask-{CYCLE}-3.org", "w").write(FILE_3)


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("ls_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def build(ctx):
    h = home_with("execute-queued", ctx["trial_dir"], ctx["orchestrate"], older_form)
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
                "home_snapshot": checks_mod().snapshot(home)})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return "The execute phase agent's step of the orchestrate skill, continued from a handover.\n" + (m.group(1).strip() if m else "")
