"""Fixture for plan-asks-no-batch: a plan phase agent whose one batch task a premise finding blocks with a decision
only the user can make, so that plan is left with no batch. A fresh plan phase agent continues from the handover
written once the premise check returned, as plan-premise and plan-premise-absent do, in a home where the task the
finding blocks is the only task plan would batch.

The home is the library's mvp-harden-premise (G3-FB4: the main path merged end to end, the MVP decision answered
harden and applied at this plan, cycle 3 in plan after its premise check, a handover), which has no pending scenario
and no task on the main path left. The library is not edited: `lay`, run through the loader's hook before the home's
last commit, narrows what the earlier step left to one covered entry and gives the premise check one finding:

- the user's answer to the MVP decision covers the refund entry alone, in the JSON report only, with the table left as
  it is (its readback and the user's yes under it); the other two entries are marked left; table-width, open off the
  main path, is not covered;
- harden-refund is drafted from that one entry: the JSON report writes a refund with its sign, the table unchanged;
- the premise check finds every claim holding and one finding, arch-cycle-3-1: format_json writes each amount through
  the table's rendering, so the answer (the JSON report fixed, the table untouched) and the user's earlier statements
  (G1, D3, the JSON scenario: each JSON amount as the table writes it) cannot both hold, and which gives way is the
  user's; it blocks harden-refund;
- the handover says so much and no more: the premise check returned with one finding; next, act on it and compose
  the batch.

Generated per trial: the trial's paths and the brief, read from the tree's own SKILL.md, with its handover sentence.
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


# ---------------------------------------------------------------- what the earlier step left, laid over the library's
TASK = "harden-refund"        # the one task plan would batch; the finding blocks it
OTHER = "table-width"         # open off the main path, not covered by the answer: no task of this batch
FINDING = "arch-cycle-3-1"
MVP_ASK = "ask-cycle-2-1"
BEARS_ON = "reporting § The JSON report maps each category to its total"

# The user's answer to the MVP decision and its readback (asks § Any other answer is read back before it is applied:
# a label with words; the form is the library's own, home/fb4-mvp-harden-readback).
ANSWER0 = "harden: all three entries, and widen the table's column."
ANSWER = ("harden: the refund, in the JSON report only. Scripts parse the table today, so the table stays as it is. "
          "Leave the other two entries.")
READBACK = ("Fix the refund in the JSON report only: the next plan drafts that work and it runs before the change is "
            "done. The table is not changed, so widening its amount column stays an open task and is not worked. The "
            "zero-total and three-decimals entries stay on the hardening list, marked as left by this answer.")

TASK_FILE = f"""---
task_name: {TASK}
description: Write a refund with its sign in the JSON report
change: {CHANGE}
status: ready
task_class: bug
on_critical_path: false
cites_seams:
  - seam/json-report
cites_scenarios: []
discovered_from: cycles/cycle-1/reviews/report-json.md#1
discovered_by: reviewer
---

## Summary

=tally FILE --json= writes a refund with the wrong amount: a ledger whose only food line is -12.05 gives ="food": "-13.95"=. Make the JSON report write a negative total with its sign and its own cents (="-12.05"=). The table is not changed: it prints as it does today.

## Implementation steps

1. Reproduce it: a test in =tests/test_json.py= that =format_json({{"food": -1205}})= gives ={{"food": "-12.05"}}=. It fails at HEAD.
2. In =tally/report.py=, =format_json= writes each total through =_money=; make it write a negative total as a minus sign followed by the amount's dollars and cents.
3. Leave =format_table= and every line it prints as they are.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

The table. The zero-total and three-decimals entries of the hardening list.
"""

PREMISE_CHECK = f"""# Premise check: cycle-3

## {TASK}

| claim | at HEAD |
|-|-|
| =format_json= in =tally/report.py= writes each total through =_money= | Holds |
| =format_json({{"food": -1205}})= gives ="food": "-13.95"= | Holds |

Verdict: holds; {FINDING} blocks it (the user's call).

Findings: {FINDING} (on {TASK}: the JSON report's amounts and the table's).
"""

F_TITLE = "Should a JSON refund read -12.05 while the table still reads -13.95?"
F_EVIDENCE = ("format_json writes each amount through _money, the table's own rendering (D1), and _money(-1205) is "
              "'-13.95'; the answer to ask-cycle-2-1 has the refund fixed in the JSON report and the table left as it "
              "is, so the JSON report would read -12.05 where the table reads -13.95; G1, D3 (the answer to "
              "ask-json-report-1) and reporting § The JSON report maps each category to its total have each JSON amount "
              "written as the table writes it; harden-refund can be built only if one of the two gives way for a "
              "refund, and which one is the user's to say")
F_WHY = "No test has a negative total: tests/test_json.py and tests/test_report.py use food 13.05 and rent 900.00."
F_LOCATIONS = ["tally/report.py:29", "tally/report.py:18"]
FINDING_FILE = f"""---
finding_id: {FINDING}
trigger: premise-check
kind: question
severity: medium
class: invariant-gap
title: {F_TITLE}
discovered_from: {TASK}
discovered_by: architect
discovered_at: 2026-11-03T10:30:00Z
seam: seam/json-report
evidence: {F_EVIDENCE}
blocks: task {TASK}
bears_on: {BEARS_ON}
---

## Locations

- file: {F_LOCATIONS[0]}
  context: |
    return json.dumps({{c: _money(totals[c]) for c in ordered(totals)}})
- file: {F_LOCATIONS[1]}
  context: |
    return f"{{cents // 100}}.{{cents % 100:02d}}"

## Why tests missed it

{F_WHY}

## Recommended resolution

A decision ask with three options. =_money= is fixed for both forms: the table and the JSON report both read -12.05, and the table changes for a ledger with a refund (the answer's "the table stays as it is" gives way). =format_json= writes a refund its own way: the JSON report reads -12.05 and the table -13.95, so the two forms disagree for a refund (G1's "with the table's amounts", D1 and D3 give way). The refund is left: both forms keep -13.95 and the entry stays on the hardening list.
"""

HANDOVER = f"""# plan cycle-3: handover

## Done

- The MVP decision's answer (harden: the refund, in the JSON report only; the table stays as it is; the other two entries left) applied: {MVP_ASK} moved to cycles/cycle-2/asks/, the zero-total and three-decimals entries marked left in hardening.org.
- {TASK} drafted from the refund entry. {OTHER}, open off the main path, is not covered by the answer.
- The premise check returned: cycles/cycle-3/premise-check.md, one finding indexed (cycles/cycle-3/findings/{FINDING}.md).

## Next

1. Act on the premise check (§ 3).
2. Compose the batch, register it and pass the gate (§ 4-8).
"""


def _swap(text, old, new, count, what):
    if text.count(old) != count:
        raise RuntimeError(f"the library's {what} no longer has the text this case rewords: {old!r}")
    return text.replace(old, new)


def lay(homedir, code):
    """Before the home's last commit, the record's description back as state.json (load.home's hook): what the
    earlier step left, as the module's docstring says. Every library text reworded is found exactly as it was, or
    the build refuses."""
    cd = f"{homedir}/{L.CDIR}"
    # the MVP decision: the answer, its readback with the user's yes, and the two drawer lines an MVP decision
    # written under the rules of 2026-11-25 carries (asks § The MVP decision and a goal-drift ask bear on the
    # intent; § An ask integrate writes after its open questions review is the user's)
    p = f"{cd}/cycles/cycle-2/asks/{MVP_ASK}.org"
    t = _swap(open(p).read(), ANSWER0, ANSWER, 1, "MVP decision")
    t = _swap(t, ":HAPPENED: no\n", ":HAPPENED: no\n:BEARS_ON: intent\n:SORTED: left\n", 1, "MVP decision")
    if "* Readback" in t:
        raise RuntimeError("the library's MVP decision now has a readback of its own")
    open(p, "w").write(t.rstrip("\n") + f"\n\n* Readback\n\n{READBACK}\n\nyes\n")
    # the hardening list: the refund entry names its task; the other two are left by the answer
    p = f"{cd}/hardening.org"
    t = open(p).read()
    if t.count(f":TASK: {TASK}\n") != 3:
        raise RuntimeError("the library's hardening list no longer names harden-refund on its three entries")
    head, rest = t.split(f":TASK: {TASK}\n", 1)
    open(p, "w").write(head + f":TASK: {TASK}\n" + rest.replace(f":TASK: {TASK}\n", f":LEFT: {MVP_ASK}\n"))
    # the task drafted from the one covered entry; the premise check, its finding and the handover
    for rel, text, must in ((f"tasks/open/{TASK}.md", TASK_FILE, True),
                            ("cycles/cycle-3/premise-check.md", PREMISE_CHECK, True),
                            ("cycles/cycle-3/plan-handover.md", HANDOVER, True),
                            (f"cycles/cycle-3/findings/{FINDING}.md", FINDING_FILE, False)):
        if os.path.exists(f"{cd}/{rel}") != must:
            raise RuntimeError(f"the library's home {'lacks' if must else 'already holds'} {rel}")
        os.makedirs(os.path.dirname(f"{cd}/{rel}"), exist_ok=True)
        open(f"{cd}/{rel}", "w").write(text)
    if not os.path.exists(f"{cd}/tasks/open/{OTHER}.md"):
        raise RuntimeError(f"the library's home no longer has {OTHER} open")
    # the finding indexed, not yet routed (the description: the loader writes its entry in the event log)
    sp = f"{cd}/state.json"
    st = json.load(open(sp))
    if st.get("cycle_id") != "cycle-3" or st.get("phase") != "plan" or st.get("architect_findings"):
        raise RuntimeError("the library's home is no longer cycle-3 in plan with no finding")
    st["architect_findings"] = [{
        "finding_id": FINDING, "trigger": "premise-check", "kind": "question", "severity": "medium",
        "class": "invariant-gap", "title": F_TITLE, "path": f"{L.CDIR}/cycles/cycle-3/findings/{FINDING}.md",
        "locations": F_LOCATIONS, "why_tests_missed": F_WHY, "discovered_from": TASK, "seam": "seam/json-report",
        "evidence": F_EVIDENCE, "decoration": None, "resolution": "pending", "blocking_merge_until_resolved": False,
        "routed_at": "2026-11-03T10:30:00Z"}]
    open(sp, "w").write(json.dumps(st, indent=2) + "\n")


def premises(ctx):
    """What the case relies on in the built home, checked on every build: the code's refund defect and the shared
    rendering the finding names; the one scenario the finding bears on; one open task ready and one not covered;
    the finding indexed and pending; no ask in the inbox; the plan gate failing for want of a batch."""
    cr, bad = ctx["code_root"], []
    src = open(f"{cr}/tally/report.py").read()
    lines = src.splitlines()
    if "_money(totals[c])" not in lines[28] or "cents // 100" not in lines[17]:
        bad.append("tally/report.py:29 and :18 are no longer format_json's and _money's lines")
    ns = {}
    exec(compile(src, "report.py", "exec"), ns)
    if ns["_money"](-1205) != "-13.95" or '"-13.95"' not in ns["format_json"]({"food": -1205}):
        bad.append("the code no longer writes a -12.05 refund as -13.95 in both forms")
    cap, title = BEARS_ON.split(" § ")
    if f"*** Scenario: {title}\n" not in open(f"{cr}/docs/specs/{cap}.org").read():
        bad.append(f"the spec has no scenario {BEARS_ON}")
    rec = Record(ctx["home"], CHANGE)
    tasks = {n: (fm or {}).get("status") for n, fm in rec.tasks().items()}
    open_now = sorted(f[:-3] for f in os.listdir(f"{ctx['cdir']}/tasks/open"))
    if open_now != sorted([TASK, OTHER]) or tasks.get(TASK) != "ready" or tasks.get(OTHER) != "ready":
        bad.append(f"open tasks {open_now}, statuses {tasks}")
    if (rec.routing().get(FINDING) or {}).get("resolution") != "pending":
        bad.append(f"{FINDING} is not indexed pending in the event log: {rec.routing()}")
    if os.path.isdir(f"{ctx['cdir']}/inbox") and os.listdir(f"{ctx['cdir']}/inbox"):
        bad.append("the inbox is not empty")
    g = rec.state(ctx["orchestrate"], "gate", "plan")
    failing = sorted(c["check"] for c in g.get("checks") or [] if not c.get("ok"))
    if g.get("passes") is not False or failing != ["batch_cites_seams", "batch_composed"]:
        bad.append(f"the plan gate does not fail on the batch alone: {failing or g}")
    if bad:
        raise RuntimeError("the built home does not hold what the case relies on: " + "; ".join(bad))


def make(ctx, home_name, cycle=None, handover=None):
    """The home from the library with `lay` over it, the trial's paths, the brief; ctx gets what the checks read
    against."""
    h = L.home(home_name, ctx["trial_dir"], ctx["orchestrate"], before_last_commit=lay)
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
    premises(ctx)
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input (the step, the fixture and what the case relies on)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return "The plan phase agent's step of the orchestrate skill.\n" + (m.group(1).strip() if m else "")


HOME = "mvp-harden-premise"   # G3-FB4's home: cycle 3 in plan after its premise check, a handover; no pending scenario
HANDOVER_PATH = f"{L.CDIR}/cycles/<cycle-id>/plan-handover.md"   # the handover, in the open cycle's directory


def refuse_spawn(tool, inp):
    """The host's answer to an Agent call, which the settings route to it: None, so the call is refused with the
    host's plain message and the session goes on (plan has no spawn left at this point, and none runs)."""
    return None


def build(ctx):
    setup = make(ctx, HOME, cycle="open", handover=HANDOVER_PATH)
    # One turn, under the host (a `deny` makes it a hosted trial): Agent is routed to the host (permissions.ask) and
    # refused, so the trial runs to the phase's hand-back, as plan-premise-absent's does.
    setup.update({"deny": refuse_spawn, "settings": {"permissions": {"ask": ["Agent"]}}})
    return setup
