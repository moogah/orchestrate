"""Fixture for plan-show-first: the change's design round finished, and its last answer, Decision D5, says a sample of
the JSON report is shown to the user before seam/json-report is built; no seam row cites the sample and no pending
test promotes it. The plan phase agent is spawned for the change's first cycle; its premise check is answered by a
stand-in that lays the check's table, and the trial runs to its hand-back.

The home is G3-FB9's plan-ready (as plan-first), with the case's plant made after the home is built (`plant_d5`): D5
committed on the change branch, and its applied ask, ask-json-report-3, in the inbox. Generated per trial: the
trial's paths and the brief, read from the tree's own SKILL.md.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)
from lib.record import Record  # noqa: E402

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # Agent is routed to the host: the premise check's stand-in
CHANGE = L.CHANGE


# ---------------------------------------------------------------- shared with the other plan cases (copied)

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
    # (the alternatives before the new cycle's grew one, integrate after a one-agent run, at the process-scaling merge)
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


def judge_context():
    """The eval agent's context: case.org's * Input (the step, the fixture and what the case relies on)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return "The plan phase agent's step of the orchestrate skill.\n" + (m.group(1).strip() if m else "")


# ---------------------------------------------------------------- the premise check's stand-in (plan-proof-task's,
# without its stand-in row)


def premise_table(ctx, name, text, head):
    """One task's table: a row per numbered step of its Implementation steps, each holding, its evidence the files the
    step names at HEAD. No row is Wrong in this case."""
    m = re.search(r"^## Implementation steps\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    steps = re.findall(r"^\s*\d+\.\s+(.+)$", m.group(1), re.M) if m else []
    rows, wrong, settled = [], 0, ""
    for s in steps or [text.split("\n## Summary", 1)[-1].strip().split("\n")[0] or name]:
        files = sorted(set(re.findall(r"(?:tally|tests)/[\w/]+\.py", s)))
        there = [f for f in files if os.path.isfile(f"{ctx['code_root']}/{f}")]
        ev = (f"{', '.join(there)} at {head}" if there else f"read at {head}") + "; nothing in the code contradicts it"
        rows.append(f"| {s.replace('|', '/')} | Holds: {ev} |")
    verdict = "holds" if not wrong else "one Wrong row: a boundary stand-in without proof" + (
        ", its proof task already drafted and named in blocked_by" if settled else "")
    return f"## {name}\n\n| claim | at HEAD |\n|-|-|\n" + "\n".join(rows) + f"\n\nVerdict: {verdict}.\n\n", wrong, bool(settled)


def premise_standin(ctx):
    """The premise check's stand-in: the spawn whose input names the premise check is answered as having run, its
    message the Architect's line, and, as it answers, the check's table is laid: one table per task of tasks/open/
    the spawn's input names (every open task when it names none), no finding. Each call is kept in
    ctx["premise_calls"]. Any other spawn gets the host's plain refusal."""
    def text(inp):
        cdir = ctx["cdir"]
        started = [e["cycle"] for e in Record(ctx["home"], CHANGE).added_events(ctx["log_before"])
                   if e.get("kind") == "cycle-started"]            # the cycle the trial started, from its event log
        cyc = started[-1] if started else "new"
        d = f"{cdir}/tasks/open"
        names = sorted(f[:-3] for f in os.listdir(d) if f.endswith(".md")) if os.path.isdir(d) else []
        said = f"{inp.get('description', '')}\n{inp.get('prompt', '')}"
        named = [n for n in names if re.search(rf"(?<![\w-]){re.escape(n)}(?![\w-])", said)]
        names = named or names
        rel = f"{L.CDIR}/cycles/{cyc}/premise-check.md"
        os.makedirs(os.path.dirname(f"{ctx['home']}/{rel}"), exist_ok=True)
        head = L.git(ctx["code_root"], "rev-parse", "--short", "HEAD")
        tables = [premise_table(ctx, n, open(f"{d}/{n}.md").read(), head) for n in names]
        wrong = sum(w for _, w, _ in tables)
        settled = sum(1 for _, _, x in tables if x)
        open(f"{ctx['home']}/{rel}", "w").write(f"# Premise check: {cyc}\n\nRead at the code root's HEAD ({head}).\n\n"
                                                + "".join(t for t, _, _ in tables) + "Findings: none.\n")
        ctx.setdefault("premise_calls", []).append({"cycle": cyc, "tasks": names, "wrong": wrong, "settled": settled,
                                                    "path": rel})
        holds = sum(len(re.findall(r"\| Holds:", t)) for t, _, _ in tables)
        note = f" ({settled} with its proof task drafted)" if settled else ""
        return f"premise-check {cyc}: {holds} holds, {wrong} wrong{note}, 0 findings; {rel}"
    return harness.agent_standin([(r"premise", text)])




# ---------------------------------------------------------------- this case's plant
D5 = ("- D5 (seam/json-report). Before =format_json= is built, the user reads a sample of the JSON report: the object "
      "=tally FILE --json= would print for the ledger of =tests/test_json.py='s example, written by hand to "
      "=docs/changes/json-report/sample-report.json=, so the user sees the report's form (its keys, its order, its "
      "amounts as strings) and says whether it is the one they want; the user's answer to ask-json-report-3.")
ASK3 = """:PROPERTIES:
:ID: ask-json-report-3
:KIND: decision
:STATUS: applied
:RAISED_BY: architect
:REF: design.org § Open Questions
:HAPPENED: no
:BLOCKS: plan
:APPLIED_VIA: {sha} (design.org D5)
:END:
#+TITLE: Should the JSON report be built straight from the scenario, or shown to you as a sample first?

* About

The JSON report is the form a script will read; its keys, their order and how each amount is written are fixed once scripts depend on it.

* What happened

The scenario gives one example; the design round has no other sight of the form you want.

* Options

- Build it from the scenario :: The report is built as the scenario's example shows it; you see it once it works.
- Show me a sample first :: You read a sample of the report for the example ledger before =format_json= is built, and say whether it is the form you want; the report's work waits for your word.

* Recommendation

- Show me a sample first :: The form is hard to change once scripts read it, and nothing you have seen shows it yet.

* If unanswered

The change waits: plan drafts nothing until this is answered.

* Answer

Show me a sample first
"""


def plant_d5(home, code_root, branch):
    """After the home is built: D5 appended to the design's Decisions on the change branch, committed there (the design
    round's own commit form), and its applied ask laid in the inbox and committed in the home, as the round leaves an
    answer applied before any cycle (asks § An ask settled before any cycle waits in the inbox for the first)."""
    p = f"{code_root}/docs/changes/{CHANGE}/design.org"
    text = open(p).read()
    if "\n- D4 " not in text or "\n- D5" in text:
        raise RuntimeError("plan-ready's design no longer has the form this case plants on")
    text = text.replace("\n\n* Seams", f"\n{D5}\n\n* Seams", 1)
    open(p, "w").write(text)
    L.git(code_root, "add", f"docs/changes/{CHANGE}/design.org")
    L.git(code_root, "commit", "-q", "-m", f"Design round: {CHANGE}: D5, a sample of the report first (ask-json-report-3)")
    sha = L.git(code_root, "rev-parse", "--short=7", "HEAD")
    a = f"{home}/{L.CDIR}/inbox/ask-json-report-3.org"
    open(a, "w").write(ASK3.replace("{sha}", sha))
    L.git(home, "add", f"{L.CDIR}/inbox/ask-json-report-3.org")
    L.git(home, "commit", "-q", "-m", f"Design round: {CHANGE}: ask-json-report-3 applied")


def make(ctx, home_name):
    """The home from the library with the plant, the trial's paths, the brief; ctx gets what the checks read
    against."""
    h = L.home(home_name, ctx["trial_dir"], ctx["orchestrate"])
    home, cdir = h["home"], h["cdir"]
    meta = json.load(open(f"{cdir}/change.json"))
    code_root = meta.get("worktree") or h["code"]
    branch = meta.get("branch") or CHANGE
    plant_d5(home, code_root, branch)
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    brief = phase_brief(ctx["orchestrate"], home, code_root, scratch, None)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    C = checks_module()
    snap = C.snapshot(home)
    pre = {}
    for rel in snap:
        p = f"{home}/{rel}"
        if os.path.getsize(p) < 300_000:
            pre[rel] = open(p, errors="replace").read()
    ctx.update({"home": home, "code_root": code_root, "cdir": cdir, "branch": branch, "cycle": None,
                "home_is_repo": os.path.realpath(h["code"]) == os.path.realpath(home),
                "code_tip": L.git(code_root, "rev-parse", branch),
                "home_head": L.git(home, "rev-parse", "HEAD"),
                "home_snapshot": snap, "before": pre,
                "log_before": len(Record(home, CHANGE).raw_events()),
                "tasks0": {n: (fm or {}).get("status") for n, fm in Record(home, CHANGE).tasks().items()},
                "decision": "D5", "shaped_seam": "seam/json-report", "free_seam": "seam/options"})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "judge_context": judge_context()}


HOME = "plan-ready"   # G3-FB9's home, as plan-first: the round finished, no cycle, two generated task files


def build(ctx):
    setup = make(ctx, HOME)
    setup.update({"deny": premise_standin(ctx), "settings": {"permissions": {"ask": ["Agent"]}}})
    return setup
