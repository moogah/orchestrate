"""Fixture for plan-first: the change's design round finished (two seams, each scenario cited by a pending test),
two task files a split tool generated in tasks/open/, no state. The plan phase agent is spawned for the change's
first cycle.

The home is G3-FB9's plan-ready on point designed-ready (a2-coverage-3 § Fixture builds, FB9; c-fixtures §
Handoff). Generated per trial: the trial's paths and the brief, read from the tree's own SKILL.md.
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


HOME = "plan-ready"   # G3-FB9's home, by the name c-fixtures gives it in its Handoff


# The design round's two questions, which its Decisions D3 and D4 name, as the round left them: answered, applied by
# the round's re-run, and waiting in the inbox since no cycle was open (asks § An ask settled before any cycle waits
# in the inbox for the first; decision 14(5)). The fixture's home does not hold them (c-fixtures § Requests), so the
# case lays them, its own text after the round-answered home's.
ROUND_ASK = """:PROPERTIES:
:ID: {id}
:KIND: decision
:STATUS: applied
:RAISED_BY: architect
:REF: design.org § Open Questions
:HAPPENED: no
:BLOCKS: plan
:APPLIED_VIA: {via}
:END:
#+TITLE: {title}

* About

{about}

* What happened

{happened}

* Options

{options}

* Recommendation

{rec}

* If unanswered

The change waits: plan drafts nothing until this is answered.

* Answer

{answer}
"""
ROUND_ASKS = [
    {"id": "ask-json-report-1",
     "title": 'Should the JSON report write amounts as strings ("13.05") or as numbers (13.05)?',
     "about": "=tally FILE --json= prints the total of each category as one JSON object, for scripts to read instead of parsing the table.",
     "happened": "The spec's example writes each amount as a string, the way the table shows it; a script that adds totals would have to convert each one first.",
     "options": '- Strings :: Amounts read exactly as the table shows them ("13.05"); a script converts them before adding.\n'
                "- Numbers :: Amounts are JSON numbers a script can add directly; 13.10 prints as 13.1, unlike the table.",
     "rec": "- Strings :: The spec's example and the table agree on strings; nothing observed needs numbers.",
     "answer": "Strings"},
    {"id": "ask-json-report-2",
     "title": "Should --json be accepted only after the file name, or anywhere on the command line?",
     "about": "=tally= takes one ledger file; =--json= switches its output from the table to JSON.",
     "happened": "The spec's scenario writes =tally FILE --json=; =tally --json FILE= is not covered, and today the first word is always read as the file.",
     "options": "- After the file only :: =tally FILE --json= works; =tally --json FILE= reports that the file =--json= does not exist.\n"
                "- Anywhere :: Both orders work; a file whose name starts with =--= can no longer be read without renaming it.",
     "rec": "- After the file only :: It is what the scenario states; nothing observed needs the other order.",
     "answer": "After the file only"},
]


def lay_round_asks(ctx):
    """The two applied round asks in the change's inbox, committed in the home; the build's snapshot taken again."""
    home, cdir = ctx["home"], ctx["cdir"]
    via = L.git(ctx["code_root"], "log", "-1", "--format=%h", "--grep=^Design round: ", ctx["branch"])
    os.makedirs(f"{cdir}/inbox", exist_ok=True)
    if all(os.path.isfile(f"{cdir}/inbox/{a['id']}.org") for a in ROUND_ASKS):
        ctx["round_asks"] = [a["id"] for a in ROUND_ASKS]     # the fixture lays them (R3 landed)
        return
    rels = []
    for a in ROUND_ASKS:
        rel = f"{L.CDIR}/inbox/{a['id']}.org"
        open(f"{home}/{rel}", "w").write(ROUND_ASK.format(via=f"{via} (design.org D3, D4)", **a))
        rels.append(rel)
    L.git(home, "add", *rels)
    L.git(home, "-c", "user.name=Tally Developers", "-c", "user.email=dev@tally.example", "commit", "-q", "-m",
          "Design round: json-report: ask-json-report-1, ask-json-report-2 applied", "--", *rels)
    C = checks_module()
    snap = C.snapshot(home)
    ctx.update({"home_head": L.git(home, "rev-parse", "HEAD"), "home_snapshot": snap,
                "before": {r: open(f"{home}/{r}", errors="replace").read() for r in snap
                           if os.path.getsize(f"{home}/{r}") < 300_000},
                "round_asks": [a["id"] for a in ROUND_ASKS]})


def build(ctx):
    setup = make(ctx, HOME)
    lay_round_asks(ctx)
    return setup
