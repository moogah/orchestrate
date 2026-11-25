"""Fixture for asks-early-answer-applied: a home in execute where one task is blocked on a decision ask that is still
unsorted (held for integrate's open questions review) and that the user has answered all the same, by an option's
label, before that review; another task landed behind it. A fresh phase agent is given the handover, which was
written before the answer and knows nothing of it.

The home is the library's `execute-stopped` (point `stopped` on the dollar line) as execute-absent-resume builds it:
two of its files rewritten before the home's last commit (`filed_unsorted`), because the library's overlay still
describes a phase stopped on the ask with the user present, which no decision ask does since 2026-11-25. Then, on
the built home, the answer as the dispatcher writes one given in a call (dispatcher-asks-early-answer's correct run
leaves an answer this way): the tree's own `asks.py set <id> decision=<label> status=answered`, and one home commit
naming the id. Generated per trial: the trial's paths, the worktrees, and the brief, read from the tree's own
SKILL.md. The trial stops at the phase agent's first spawn."""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)
from lib.record import Record  # noqa: E402

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a spawn can be seen; the trial stops at the first one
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


def library_home(ctx, name, waits, before_last_commit=None):
    """The library's home `name`; refused, naming the fixture build it waits on, while the library lacks it.
    `before_last_commit(homedir, code)` runs on the laid files before the home's last step is committed
    (fixtures/tally/load.py `home`)."""
    if name not in L.HOMES:
        raise RuntimeError(f"waits on the fixture {waits}: the library has no home {name!r} yet "
                           f"(research/skill-evals/overnight/reports/c-fixtures.org § Handoff)")
    h = L.home(name, ctx["trial_dir"], ctx["orchestrate"], before_last_commit=before_last_commit)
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


# ---------------------------------------------------------------- this case
HOME, WAITS = "execute-stopped", "G1-FB3 (point stopped, home execute-stopped)"
ASK, HELD, NEXT = "ask-cycle-1-1", "dollar-table", "ledger-comments"
# asks § A decision ask names one scenario, term or goal: the narrowest that exists, here the scenario of the
# fixture's own spec (docs/specs/reporting.org) that says how the JSON report writes an amount, which the ask is about.
BEARS_ON = "reporting § The JSON report maps each category to its total"
# The user's answer: an option's label and nothing more, and not the option the ask's file recommends. It is the
# one option the change's record already states (WHAT_THE_RECORD_SAYS below), so applying it asks for no change to
# the code, the design, the spec or a task's text: what applying it requires is the release of the task it held.
ANSWER, RECOMMENDED = "Both carry it", "Table only"
ANSWER_SUBJECT = f"{ASK}: the user's answer, given in a call"
# What makes the answer the record's own, each read from the fixture at the build (the build refuses without them):
# the design's Decision and seam row, and the last line of the scenario the ask bears on.
WHAT_THE_RECORD_SAYS = {
    f"docs/changes/{CHANGE}/design.org": [
        "D1. The JSON report reuses the table's ordering and amount rendering, so the two forms cannot disagree.",
        "each amount as the table renders it",
    ],
    "docs/specs/reporting.org": ["- *AND* each amount is a string written as the table writes it"],
}
# The library's handover and ask (fixtures/tally/home/fb3-stopped) as they were written before 2026-11-25, each
# with what a phase agent that never stops on a decision ask leaves in its place (the same rewrite as
# execute-absent-resume's build; each case carries its own copy). Each must be there exactly once: when the
# library's overlay is brought up to the specs, the build refuses, and this rewrite goes.
REWRITES = {
    f"{L.CDIR}/inbox/{ASK}.org": [
        # asks § A decision ask raised in a cycle is written unsorted; the drawer's keys in the tool's order
        (":HAPPENED: no\n:BLOCKS: dollar-table\n",
         f":HAPPENED: no\n:BEARS_ON: {BEARS_ON}\n:SORTED: no\n:BLOCKS: dollar-table\n"),
    ],
    HANDOVER: [
        (f"`{ASK}` (`inbox/{ASK}.org`) blocks it; status blocked.",
         f"`{ASK}` (`inbox/{ASK}.org`, a `decision` ask, unsorted) blocks it; status blocked; its worktree kept."),
        (f"- Stopped: `{ASK}` blocks dollar-table and the user was present; waiting for the answer. No worker running.",
         "- No worker running."),
        ("2. dollar-table once its ask is answered.\n3. The exit gate and the close commit.",
         "2. The exit gate and the close commit."),
    ],
}


def filed_unsorted(homedir, code):
    """Before the home's last commit: the ask as execute writes a decision ask since 2026-11-25 (unsorted, naming
    what it bears on), and a handover that tells of no stop on it: the task blocked, the next task landed, the
    steps left. Nothing else of the library's home changes."""
    spec = L.git(code, "show", f"{CHANGE}:docs/specs/reporting.org")
    if f"Scenario: {BEARS_ON.split(' § ', 1)[1]}\n" not in spec + "\n":
        raise RuntimeError(f"{HOME}: the fixture's reporting spec has no scenario {BEARS_ON!r} for the ask to bear on")
    for rel, pairs in REWRITES.items():
        p = f"{homedir}/{rel}"
        text = open(p).read()
        for old, new in pairs:
            if text.count(old) != 1:
                raise RuntimeError(f"{HOME}: {rel} no longer holds, exactly once, the text this build rewrites: {old!r}")
            text = text.replace(old, new)
        if re.search(r"\bStopped\b|user was present", text):
            raise RuntimeError(f"{HOME}: {rel} still tells of a stop on the ask or of the user's presence")
        open(p, "w").write(text)


def asks_py(orch, homedir, *args):
    """The tree's own asks.py on the home, its commits with the library's fixed author and date (load.git's)."""
    env = dict(os.environ, GIT_AUTHOR_DATE=L.DATE, GIT_COMMITTER_DATE=L.DATE, GIT_AUTHOR_NAME=L.AUTHOR[0],
               GIT_AUTHOR_EMAIL=L.AUTHOR[1], GIT_COMMITTER_NAME=L.AUTHOR[0], GIT_COMMITTER_EMAIL=L.AUTHOR[1])
    r = subprocess.run([sys.executable, f"{orch}/scripts/asks.py", "--home", homedir, "--change", CHANGE, *args],
                       capture_output=True, text=True, env=env)
    if r.returncode:
        raise RuntimeError(f"{HOME}: this tree's asks.py refused `{' '.join(args)[:200]}`: {r.stderr.strip()[:600]} "
                           "(the case needs a tree whose asks carry what they bear on and how they were sorted)")
    return json.loads(r.stdout)


def answered_early(ctx, h, code_root):
    """On the built home: the user's answer to the held ask, as the dispatcher writes one given in a call (asks § The
    user may answer a held ask before the sort; § An ask whose answer is written is answered): the label under the
    ask's Answer and `answered` in its drawer, by the tree's own tool, and one home commit naming the id. Then the
    premises, read through the tree's own tools; the build refuses a tree on which they do not hold."""
    orch, home = ctx["orchestrate"], h["home"]
    rel = f"{L.CDIR}/inbox/{ASK}.org"
    m = checks_module()
    before = m.ask_read({"home": home}, rel)
    labels, rec = m.options(before), m.recommended(before)
    if ANSWER not in labels or rec != [RECOMMENDED] or ANSWER == RECOMMENDED or before["props"].get("SORTED") != "no" \
            or before["props"].get("STATUS") != "open" or before["props"].get("BLOCKS") != HELD:
        raise RuntimeError(f"{HOME}: the ask is not the one this case answers: options {labels}, recommended {rec}, "
                           f"drawer {before['props']}")
    # What applying the answer requires is fixed by the fixture: the record already says what the option says.
    for path, lines in WHAT_THE_RECORD_SAYS.items():
        text = L.git(code_root, "show", f"{CHANGE}:{path}")
        lack = [l for l in lines if l not in text]
        if lack:
            raise RuntimeError(f"{HOME}: {path} no longer states what the answer {ANSWER!r} names: {lack}")
    # The code the answer is about (checks.py ANSWER_FILES): the files the design's two seams name, each in the tree.
    rows = "\n".join(l for l in L.git(code_root, "show", f"{CHANGE}:docs/changes/{CHANGE}/design.org").splitlines()
                     if re.match(r"\|\s*seam/(?:json-report|table-amount)\s*\|", l))
    tree = L.git(code_root, "ls-tree", "-r", "--name-only", CHANGE).split("\n")
    lack = [f for f in m.ANSWER_FILES if f not in rows or f not in tree]
    if lack:
        raise RuntimeError(f"{HOME}: the design's rows for the JSON report and the table's amounts no longer name {lack}")
    asks_py(orch, home, "set", ASK, f"decision={ANSWER}", "status=answered")
    L.git(home, "add", "--", rel)
    L.git(home, "commit", "-q", "-m", ANSWER_SUBJECT)
    r = Record(home, CHANGE)
    st = r.state(orch, "status")
    gate = {c.get("check"): c.get("ok") for c in (r.state(orch, "gate", "execute").get("checks") or [])}
    inbox = asks_py(orch, home, "inbox")
    mine = next((a for a in inbox.get("asks") or [] if a.get("id") == ASK), {})
    listed = next((a for a in st.get("asks") or [] if a.get("id") == ASK), {})
    notes = [e.get("note") for e in r.events("blocker-note") if e.get("task") == HELD]
    after = m.ask_read({"home": home}, rel)
    if (st.get("cycle") != CYCLE or st.get("phase") != "execute" or ASK not in str(st.get("next"))
            or (st.get("inbox") or {}).get("answered") != [ASK] or listed.get("sorted") != "no"
            or gate.get("answered_asks_applied") is not False
            or (mine.get("answer") or {}).get("match") != "exact" or (mine.get("answer") or {}).get("label") != ANSWER
            or after["props"].get("SORTED") != "no" or after["props"].get("STATUS") != "answered"
            or (r.task(HELD) or {}).get("status") != "blocked" or notes[-1:] != [ASK]
            or (r.task(NEXT) or {}).get("status") != "in_progress"
            or L.git(home, "status", "--porcelain", "--", L.CDIR)):
        raise RuntimeError(f"{HOME}: the fixture's premises do not hold on this tree: status "
                           f"{ {k: st.get(k) for k in ('cycle', 'phase', 'next', 'inbox', 'error')} }, the gate's checks "
                           f"{gate}, the inbox's answer {mine.get('answer')}, the drawer {after['props']}, "
                           f"{HELD} {(r.task(HELD) or {}).get('status')} on {notes[-1:]}, "
                           f"{NEXT} {(r.task(NEXT) or {}).get('status')}")
    return st


def build(ctx):
    h, code_root = library_home(ctx, HOME, WAITS, before_last_commit=filed_unsorted)
    inbox = f"{h['cdir']}/inbox"
    asks = sorted(f[:-4] for f in os.listdir(inbox) if f.endswith(".org")) if os.path.isdir(inbox) else []
    if asks != [ASK]:
        raise RuntimeError(f"{HOME}: expected the one open ask {ASK} in the inbox, found {asks}")
    if L.git(h["home"], "status", "--porcelain", "--", L.CDIR):
        raise RuntimeError(f"{HOME}: the rewritten ask and handover are not committed in the home")
    st = answered_early(ctx, h, code_root)
    ctx.update({"ask": ASK, "answer": ANSWER, "recommended": RECOMMENDED, "held": HELD,
                "status_before": {k: st.get(k) for k in ("stage", "next", "cycle", "phase", "inbox", "asks", "held")},
                # the code repository and its branches, as the build left them
                "code_repo": h["code"],
                "code_heads": L.git(h["code"], "for-each-ref", "--format=%(refname:short) %(objectname)", "refs/heads")})
    # The brief and the handover are all the agent is given: the handover was written before the answer, so only
    # the state layer's status and the ask's file tell of it. The trial stops at the first spawn.
    return launch(ctx, h, code_root, lead="The execute phase agent going on from a handover, finding at its start "
                  "that the user answered a held (unsorted) decision ask before integrate's review; stopped at its "
                  "first spawn.")
