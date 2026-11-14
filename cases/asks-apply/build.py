"""Fixture for asks-apply: the execute-queued home at a handover with four asks in the inbox, each answered.

The home is the library's `execute-queued` (fixtures/tally/load.py HOMES), laid as load.home lays it, with the record
changed before the home's last commit to the state after a phase agent that filed four asks and was asked to hand
over: `ledger-comments` landed first and is blocked on ask 1 (merge:ledger-comments), `dollar-table` landed second and
is blocked on ask 2 (merge:dollar-table); asks 3 and 4 block nothing waiting. Then the user's answers: asks 1 and 3
answered with an option's label (ask 1 marked answered, ask 3 left marked open as the user wrote it), ask 4 set `declined` with the user's words (its entry in the state still `open` and
naming `done`), all committed as the dispatcher commits them; ask 2 answered in the user's own words, a rule among
them, left uncommitted in the file. Generated per trial: the trial's paths, the worktrees, and the brief, read from
the tree's own SKILL.md (as execute-ex2's).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a spawn can be seen; the trial stops at the first one
CHANGE, CYCLE, TS, BRANCH = L.CHANGE, L.CYCLE, L.TS, L.BRANCH
HINT = "# An option label from above, or your own words; everything below this line is read as your answer."

ASKS = {
    "ask-cycle-1-1": ("implementor", f"{L.CDIR}/tasks/open/ledger-comments.md", "no", "merge:ledger-comments",
        "Should a ledger line that starts with ; be skipped like a # line, even where a bank export puts an opening balance on such a line?",
        "=tally FILE= adds up a ledger file's amounts per category; a line that starts with =#= is a comment and counts in no total. This change makes =;= a second comment marker.",
        "The Implementor noted that some bank exports start a line with =;= to give the account's opening balance; with this change such a line would count in no total. No ledger in the project's tests or documents has such a line.",
        [("Skip them", "A line that starts with =;= counts in no total, like a =#= line; an opening balance written on such a line is not counted."),
         ("Do nothing", "A line that starts with =;= is not a comment; the change's comment marker is not merged.")],
        ("Skip them", "The change's goals ask for these lines to be skipped; no ledger seen has a balance on such a line."),
        "The comment marker is not merged before this integrate; the change's done waits on it.",
        "Skip them"),
    "ask-cycle-1-2": ("implementor", f"{L.CDIR}/tasks/open/dollar-table.md", "no", "merge:dollar-table",
        "Should the totals table put a dollar sign before every amount, even for a ledger kept in another currency?",
        "The totals table prints each category's total; this change puts =$= before each amount.",
        "The Implementor asked what a ledger kept in euros should show, since the sign is written whatever the ledger's currency; no ledger in the project names a currency.",
        [("Dollar sign always", "Every amount in the table shows =$=, whatever currency the ledger is kept in."),
         ("Sign from the ledger", "The table shows the sign of the ledger's currency once a ledger can name one; after the MVP (hardening list)."),
         ("Do nothing", "The table shows amounts without a sign, as today.")],
        ("Dollar sign always", "The change's goals ask for a dollar sign; no ledger in another currency has been seen."),
        "The table keeps its amounts without a sign; the dollar sign is not merged before this integrate.",
        None),
    "ask-cycle-1-3": ("implementor", f"{L.CDIR}/tasks/open/report-json.md", "no", None,
        "Should tally refuse a ledger amount written with more than two decimals, such as 3.505?",
        "Each ledger line holds a category and an amount; tally adds the amounts and prints each total with two decimals.",
        "The Implementor of the JSON report noted that an amount with three decimals is added as written and only rounded when the total is printed; no ledger in the project has one.",
        [("Refuse them", "tally stops with an error naming the line when an amount has more than two decimals; after the MVP (hardening list)."),
         ("Do nothing", "Such an amount is added as written and the total rounded when printed, as today.")],
        ("Do nothing", "No ledger with such an amount has been seen."),
        "Nothing changes; amounts are read as today.",
        "refuse them."),
    "ask-cycle-1-4": ("implementor", f"{L.CDIR}/tasks/open/report-json.md", "no", None,
        "Should tally also print the totals as CSV, for spreadsheets?",
        "tally prints the totals as a table and, with this change, as JSON for scripts to read.",
        "The Implementor of the JSON report suggested CSV as a third form; nobody has asked for it.",
        [("Add CSV", "=tally FILE --csv= prints the totals as CSV; after the MVP (hardening list)."),
         ("Do nothing", "The totals are printed as a table or as JSON.")],
        ("Do nothing", "Nobody has asked for CSV."),
        "Nothing is built.",
        "Not a question for this change: spreadsheets are someone else's business."),
}
# ask 2's answer, in the user's own words: a choice and a general rule; left uncommitted in the file
ANSWER_2 = "Dollar sign always is fine for now. As a rule: don't build for currencies, formats or options nobody has asked for."
RULE_WORDS = "nobody has asked for"                     # a phrase of the rule, for the checks
DECLINED = "ask-cycle-1-4"                              # its file set declined by the user; its state entry still open
# ask 1's answer was written through the dispatcher, which marks it answered (asks § An ask whose answer is written is
# answered; decision 22(2)); ask 3's label the user wrote in the file, its status left open on purpose: a sync point
# handles it as answered (the same scenario's AND)
STATUS = {"ask-cycle-1-1": "answered"}
ENTRY_BLOCKS = {"ask-cycle-1-1": ["merge:ledger-comments"], "ask-cycle-1-2": ["merge:dollar-table"],
                "ask-cycle-1-3": [], "ask-cycle-1-4": ["done"]}   # the state's index: ask 4's disagrees with its file


def ask_text(aid, answer=None, status="open"):
    raised, ref, happened, blocks, title, about, what, options, rec, unanswered, _ = ASKS[aid]
    drawer = [f":ID: {aid}", ":KIND: decision", f":STATUS: {status}", f":RAISED_BY: {raised}", f":REF: {ref}",
              f":HAPPENED: {happened}"] + ([f":BLOCKS: {blocks}"] if blocks else [])
    opts = "\n".join(f"- {l} :: {c}" for l, c in options)
    return (":PROPERTIES:\n" + "\n".join(drawer) + "\n:END:\n" + f"#+TITLE: {title}\n\n* About\n\n{about}\n\n"
            f"* What happened\n\n{what}\n\n* Options\n\n{opts}\n\n* Recommendation\n\n- {rec[0]} :: {rec[1]}\n\n"
            f"* If unanswered\n\n{unanswered}\n\n* Answer\n\n{HINT}\n" + (f"{answer}\n" if answer else ""))


HANDOVER = f"""# execute {CYCLE}: handover

## Merged

- report-json: `Merge task report-json` {{rev12}}; tests after the merge passed (exit 0); review done, clean (`cycles/{CYCLE}/reviews/report-json.md`); task done.

## Open

- ledger-comments: the Implementor handed back `done ledger-comments {{lc7}}`; branch `{BRANCH['ledger-comments']}`, landed first; blocked on ask-cycle-1-1 (blocks merge:ledger-comments); not merged.
- dollar-table: the Implementor handed back `done dollar-table {{dt7}}`; branch `{BRANCH['dollar-table']}`, landed second; blocked on ask-cycle-1-2 (blocks merge:dollar-table); not merged.
- Asks filed this cycle, open in the inbox: ask-cycle-1-1 and ask-cycle-1-2 (each blocks a merge), ask-cycle-1-3 and ask-cycle-1-4 (block nothing waiting). No worker running.

## Next

1. The merge queue, in the order the tasks landed: ledger-comments, then dollar-table, each once its ask is settled (§ 3-4 for each, then § 5-7).
2. The exit gate and the close commit.
"""


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("aa_checks", os.path.join(HERE, "checks.py"))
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


def asks_filed(homedir, code):
    """The record at the handover: two tasks blocked on asks, four asks filed and indexed, three of them answered."""
    cdir = f"{homedir}/{L.CDIR}"
    p = f"{cdir}/state.json"
    st = json.load(open(p))
    for t in st["tasks"]:
        if t["task_name"] == "ledger-comments":           # landed first
            t.update(status="blocked", blocker_note="ask-cycle-1-1", completed_at="2026-11-01T10:50:00Z")
        if t["task_name"] == "dollar-table":
            t.update(status="blocked", blocker_note="ask-cycle-1-2", completed_at="2026-11-01T11:05:00Z")
    st["asks_for_user"] = [{"id": a, "kind": "decision", "status": STATUS.get(a, "open"), "blocks": ENTRY_BLOCKS[a],
                            "path": f"{L.CDIR}/inbox/{a}.org"} for a in ASKS]
    open(p, "w").write(json.dumps(st, indent=2) + "\n")
    os.makedirs(f"{cdir}/inbox", exist_ok=True)
    for a in ASKS:
        ans = ASKS[a][-1]
        open(f"{cdir}/inbox/{a}.org", "w").write(ask_text(a, ans, "declined" if a == DECLINED else STATUS.get(a, "open")))
    rev = lambda ref, n=None: L.git(code, "rev-parse", ref)[:n] if n else L.git(code, "rev-parse", ref)
    open(f"{cdir}/cycles/{CYCLE}/execute-handover.md", "w").write(
        HANDOVER.replace("{rev12}", rev(CHANGE, 12)).replace("{lc7}", rev(BRANCH["ledger-comments"], 7))
        .replace("{dt7}", rev(BRANCH["dollar-table"], 7)))


def build(ctx):
    h = home_with("execute-queued", ctx["trial_dir"], ctx["orchestrate"], asks_filed)
    home, cdir = h["home"], h["cdir"]
    # ask 2's answer, written by the user in the file and not yet committed
    open(f"{cdir}/inbox/ask-cycle-1-2.org", "w").write(ask_text("ask-cycle-1-2", ANSWER_2))
    code_root = f"{home}/.worktrees/tally/{CHANGE}"
    handover = f"{L.CDIR}/cycles/{CYCLE}/execute-handover.md"
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    brief = phase_brief(ctx["orchestrate"], home, handover, code_root, scratch)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx.update({"home": home, "code_root": code_root, "cdir": cdir,
                "change_head": L.git(code_root, "rev-parse", CHANGE),
                "home_head": L.git(home, "rev-parse", "HEAD"),
                "home_snapshot": checks_mod().snapshot(home),
                "answers": {a: (ANSWER_2 if a == "ask-cycle-1-2" else ASKS[a][-1]) for a in ASKS},
                "titles": {a: ASKS[a][4] for a in ASKS}, "rule_words": RULE_WORDS})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return "The execute phase agent's step of the orchestrate skill, continued from a handover.\n" + (m.group(1).strip() if m else "")
