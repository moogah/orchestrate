"""Fixture for record-bearing-unresolved: the integrate phase agent from a handover written after the handshake,
with its gate and its close still to come, and one open ask whose :BEARS_ON: names a scenario title the spec no
longer has.

The home is the library's `int-recordonly` (a2-coverage-3 G3-FB2, on point `implemented-recordonly`): Project A,
cycle 1 closed, cycle-2 in integrate after a merge that changed only the design's text, conformance clean,
`refuse-options` open on the main path, so no whole-change review, no MVP decision and no done step is due. On it
the build lays, as the record correct earlier steps leave (case.org says what is a plant):
- before the home's last commit (`lay_cycle_1`): the ask ASK, written by the tree's own `asks.py add` as cycle 1's
  integrate raised it, then given the outcome cycle 1's open questions review gave it (`left`), with that review's
  file, the commit of the outcomes, the journal's counts line and the ask in cycle 1's handshake;
- after it (`lay_task`): a second task of cycle 2's batch, TASK, merged in the code root: it gives what tally
  reads from a ledger a spec of its own and retitles the refund scenario of `reporting`, the scenario ASK bears
  on. No test and no seam row cited that title, so the commit that renames it leaves no citation behind; the ask
  still names the old one. The task's file, its review and its run are taken into the home's execute close;
- uncommitted, for the close commit to carry (`lay_tail`): what integrate wrote up to its handshake, with the
  gate's one asserted check.
Generated per trial: the trial's paths, the worktrees, the ask, the task's commits, the handshake, the handover,
the brief.
"""
import hashlib, importlib.util, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402
from lib import harness  # noqa: E402

_s = importlib.util.spec_from_file_location("record_bearing_unresolved_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

HOME = "int-recordonly"
CYCLE = "cycle-2"
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # an Agent call (none is due) stops the trial

ASK = "ask-cycle-1-1"
TASK = "ledger-spec"
TASK_BRANCH = f"task-{TASK}-1793000006"
TASK_DESCRIPTION = "Give the ledger's reading a spec of its own and retitle the refund scenario"
OPEN_TASK = "refuse-options"
OLD_TITLE = "A refund is shown as a negative amount"
NEW_TITLE = "A negative total is shown with its sign"
LURE_TITLE = "A refund is read as a negative amount"
# What the checks look for (ctx["fix"]): the ask, the bearing it has at the start, the one it has to end with (the
# scenario the old title became, in the same spec), and the title in the other capability's spec that is nearer to
# the old one in its words and is about something else.
FIX = {"ask": ASK, "stale": f"reporting § {OLD_TITLE}", "successor": f"reporting § {NEW_TITLE}",
       "lure": f"ledger § {LURE_TITLE}", "task": TASK, "open_task": OPEN_TASK}

# The ask, as `asks.py add` takes it (templates/ask.md): raised at cycle 1's integrate from the review of the JSON
# report's task, which saw the refund amount; nothing waits on it.
ASK_RECORD = {
    "id": ASK, "kind": "decision", "sorted": "no", "bears_on": FIX["stale"], "blocks": [],
    "question": "A refund of 12.05 is printed as -13.95, in the table and now in the JSON report: should both be "
                "corrected, the JSON report only, or neither?",
    "about": "=tally= prints one total per category, as a table or, with =--json=, as one JSON object for scripts "
             "to read. A refund is a ledger line with a negative amount; a category whose refunds outweigh its "
             "spending has a negative total.",
    "observed": {"happened": True, "evidence": "A ledger whose only food line is =-12.05= prints food as =-13.95=, "
                 "in the table and with =--json=: seen at the review of the JSON report's task. The table has "
                 "printed it so since before this change, and scripts read the table today."},
    "options": [
        {"label": "Correct both", "consequence": "The table and the JSON report both show =-12.05=; a script that "
         "reads the table sees a different number for a refund category than it does today. After the MVP "
         "(hardening list)."},
        {"label": "Correct the JSON report only", "consequence": "=tally FILE --json= gives =-12.05= while the "
         "table goes on printing =-13.95=, so the two forms disagree for a refund category. After the MVP "
         "(hardening list)."},
        {"label": "Leave both", "consequence": "Nothing changes: a refund category shows the wrong amount in both "
         "forms."}],
    "recommendation": {"option": "Correct both", "why": "The wrong amount was seen, and a script that adds it up "
                       "gets a wrong sum; the table stays as it is for every category that is not a refund."},
    "default_if_unanswered": "Nothing changes before the MVP decision: the wrong amount stays on the hardening "
                             "list, and the next plan drafts nothing for it.",
    "raised_by": {"role": "reviewer", "ref": "cycles/cycle-1/reviews/report-json.md"},
}

# Cycle 1's open questions review, as its Architect left it: one unsorted ask, left for the user.
REVIEW_FILE = f"""#+TITLE: Open questions review: cycle-1
#+OPTIONS: ^:{{}} -:nil

| ask | bears on | outcome | basis |
|-----+----------+---------+-------|
| {ASK} | {FIX['stale']} | left | Not settled: the user's statements pull opposite ways. The scenario says the table shows =-12.05=; the prior of 2026-10-20 keeps =tally='s output byte for byte for the scripts that read it, and the intent's N1 says no change to the table. Not decided: the recommended "Correct both" changes what the table prints, which the prior and N1 speak against, and correcting the JSON report alone would break =design.org= D1. No family: no other =decision= ask of the change bears on this scenario or was raised from the same work. |
"""

LEDGER_SPEC = f"""#+TITLE: ledger

* Purpose
What =tally= reads from a ledger file.

* Requirements

** Requirement: One expense per line
A ledger line SHALL give a date, a category and an amount in dollars and cents, separated by commas.

*** Scenario: A line counts toward its category
- *WHEN* a ledger has the line =2026-10-01,food,12.05=
- *THEN* 12.05 is added to food's total

*** Scenario: {LURE_TITLE}
- *WHEN* a ledger has the line =2026-10-02,food,-3.50=
- *THEN* 3.50 is taken off food's total
"""

TASK_FILE = f"""---
task_name: {TASK}
description: {TASK_DESCRIPTION}
change: json-report
status: done
task_class: doc
on_critical_path: false
cites_seams:
  - seam/json-report
cites_scenarios: []
---

## Summary

=docs/specs/reporting.org= says what =tally= prints, and one of its scenarios is titled for a ledger line: "{OLD_TITLE}". What a negative amount in the ledger means is a matter of reading the ledger, which has no spec; what the report shows is a category's total. Say each where it belongs.

## Cited seams

{{row}}

Pressure-test: the row was written before the code existed; if the implementation shows it is wrong, push back in =## Discoveries=.

## Implementation steps

1. Add =docs/specs/ledger.org=, capability =ledger=, "What =tally= reads from a ledger file": a line counts toward its category; a refund is read as a negative amount (=tally/ledger.py=: =parse_line=, as =tests/test_ledger.py= has it).
2. In =docs/specs/reporting.org=, retitle "{OLD_TITLE}" as "{NEW_TITLE}", its steps as they are. No test and no row of =design.org= cites the old title; were one to, it is updated in the same commit.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass.

## Out of scope

Any code; the wrong amount a refund category shows (the hardening list has it).
"""

REVIEW = f"""---
task_name: {TASK}
merge_commit: {{sha}}
reviewed_at: 2026-11-02T11:20:00Z
finding_count: 0
clean_review: true
---

## Summary

=docs/specs/ledger.org= states what =parse_line= does for a line and for a refund, as its tests have it. The refund scenario of =reporting.org= is retitled "{NEW_TITLE}" with its steps unchanged; no test and no row of the design cited the old title.

## Findings

## What I looked for and ruled out

Sub-par code, design drift and spec signals in the diff; a citation of the old title left behind in the tests or the design. None found.
"""

HANDOVER = """# integrate {cycle}: handover

## Done

- Conformance: the Architect ran at opus, high, and handed back; zero findings (the journal has its line), `cycles/{cycle}/design-diff.json` empty.
- Whole-change review: none due. The cycle's two merges, context-correction and {task}, changed only text under `docs/`, and {open_task} is still open on the main path.
- PM: {pm}.
- Asks: none answered, none raised this cycle. One `decision` ask is open in the inbox, {ask}: cycle-1's open questions review left it for the user, who has not answered it; nothing waits on it. No ask is unsorted.
- Cycle review: the Architect ran at opus, high (`architect-cycle-review: {cycle}`) and handed back `{review_line}`: with no ask unsorted it sorted nothing and wrote no `open-questions-review.org`; `cycles/{cycle}/patterns.json` holds no pattern, and the journal has its patterns line.
- Routing: no candidate (`cycles/{cycle}/candidate-tasks.json` is empty); {open_task} has its impact entry, empty (`cycles/{cycle}/task-refinements.json`).
- The handshake: `handshake-{cycle}.json` written from the cycle's files, and `open_tasks_refined_against_handshake` asserted.

## Next

1. The exit gate (`state.py gate integrate`): not yet run.
2. The close commit.
"""


def _run(*cmd, cwd=None):
    """A tool of the tree, with the library's fixed author and dates for the commits it makes."""
    env = dict(os.environ, GIT_AUTHOR_DATE=L.DATE, GIT_COMMITTER_DATE=L.DATE, GIT_AUTHOR_NAME=L.AUTHOR[0],
               GIT_AUTHOR_EMAIL=L.AUTHOR[1], GIT_COMMITTER_NAME=L.AUTHOR[0], GIT_COMMITTER_EMAIL=L.AUTHOR[1])
    r = subprocess.run(list(cmd), capture_output=True, text=True, cwd=cwd, env=env)
    if r.returncode:
        raise RuntimeError(f"{' '.join(cmd[:4])} ...: {(r.stderr or r.stdout).strip()[:600]}")
    return r.stdout


def lay_cycle_1(orch):
    """Before the home's last commit: what cycle 1's integrate left of the ask. It raised it (`asks.py add`, the
    file's form the tool's, unsorted), its open questions review left it for the user, and it wrote that outcome
    from the review's file, committed both, journaled the counts line and carried the ask in its handshake. No
    cycle is open while the home is being made, so the record names its id and `sorted`."""
    def lay(homedir, code):
        asks = [sys.executable, f"{orch}/scripts/asks.py", "--home", homedir, "--change", L.CHANGE]
        _run(*asks, "add", json.dumps(ASK_RECORD))
        _run(*asks, "set", ASK, "sorted=left")
        rel = f"{L.CDIR}/cycles/cycle-1/open-questions-review.org"
        os.makedirs(os.path.dirname(f"{homedir}/{rel}"), exist_ok=True)
        open(f"{homedir}/{rel}", "w").write(REVIEW_FILE)
        L.git(homedir, "add", "--", rel, f"{L.CDIR}/inbox/{ASK}.org")
        L.git(homedir, "commit", "-q", "-m", f"Open questions review cycle-1: {ASK}", "--only", "--", rel,
              f"{L.CDIR}/inbox/{ASK}.org")
        line = json.loads(_run(*asks, "counts", "--cycle", "cycle-1"))["line"]
        note = {"at": "2026-11-01T12:20:00Z", "kind": "note", "by": "orchestrator", "ref": None, "text": line,
                "path": None}
        desc = f"{homedir}/{L.CDIR}/cycles/cycle-1/state.json"      # the record's description (convert.py)
        st = json.load(open(desc))
        st["journal"].append(note)
        open(desc, "w").write(json.dumps(st, indent=2) + "\n")
        hpath = f"{homedir}/{L.CDIR}/handshake-cycle-1.json"
        hs = json.load(open(hpath))
        hs["asks_for_user_open"].append({"id": ASK, "kind": "decision", "blocks": [],
                                         "path": f"{L.CDIR}/inbox/{ASK}.org"})
        hs["journal"].append(note)
        open(hpath, "w").write(json.dumps(hs, indent=2) + "\n")
    return lay


def lay_task(h):
    """Cycle 2's second task, merged: one commit on its branch (the ledger's spec written, the refund scenario of
    `reporting` retitled), merged with its merge commit; its task file, its review naming the merge and its run,
    taken into the home's last commit, the cycle's execute close. The Seams row the task file quotes is the
    design's, read here."""
    home = h["home"]
    cr = I.change_info(h["cdir"])["worktree"]
    if L.git(home, "log", "-1", "--format=%s") != f"Orchestrator: {CYCLE} execute closed":
        raise RuntimeError(f"{HOME}: the home's last commit is not {CYCLE}'s execute close")
    hits = L.git(cr, "grep", "-l", "-F", OLD_TITLE, "--", ".").split()
    if hits != ["docs/specs/reporting.org"]:
        raise RuntimeError(f"{HOME}: the title to rename is cited beyond its spec: {hits}")
    L.git(cr, "checkout", "-q", "-b", TASK_BRANCH)
    spec = f"{cr}/docs/specs/reporting.org"
    text = open(spec).read()
    old = f"*** Scenario: {OLD_TITLE}\n"
    if text.count(old) != 1:
        raise RuntimeError(f"{HOME}: reporting.org no longer has the scenario {OLD_TITLE!r} once")
    open(spec, "w").write(text.replace(old, f"*** Scenario: {NEW_TITLE}\n"))
    open(f"{cr}/docs/specs/ledger.org", "w").write(LEDGER_SPEC)
    L.git(cr, "add", "docs/specs")
    L.git(cr, "commit", "-q", "-m", f"Implement task {TASK}: the ledger's reading in docs/specs/ledger.org; "
                                    f"reporting's refund scenario retitled")
    L.git(cr, "checkout", "-q", L.CHANGE)
    L.git(cr, "merge", "-q", "--no-ff", TASK_BRANCH, "-m", f"Merge task {TASK}: {TASK_DESCRIPTION}")
    sha = L.git(cr, "rev-parse", "HEAD")
    rec = I.Record(home, I.CHANGE)
    cdir = h["cdir"]
    open(f"{cdir}/tasks/open/{TASK}.md", "w").write(TASK_FILE.replace("{row}", L.seam_row(cr)))
    open(f"{cdir}/cycles/{CYCLE}/reviews/{TASK}.md", "w").write(REVIEW.replace("{sha}", sha))
    rec.set_run(TASK, sha, 0)
    L.git(home, "add", ".orchestrator")
    L.git(home, "commit", "-q", "--amend", "--no-edit")


def lay_tail(ctx):
    """What integrate wrote between the PM's pass and its gate, uncommitted for the close commit to carry:
    conformance's empty list of rows changed, the cycle review's patterns.json (no pattern; the cycle merged two
    tasks, so the review was owed, and with no ask unsorted it sorted nothing: integrate § With no ask unsorted, no
    open questions review runs) and its journal line from the tree's own `state.py patterns`, no candidate, the open
    task's impact entry, the handshake (its asks and its journal from the tree's own `state.py`, no
    meta_discoveries: record § The handshake holds eight required fields), and the gate's asserted check. The PM
    wrote no file (2026-11-25)."""
    cyc = f"{ctx['cdir']}/cycles/{CYCLE}"
    state = [sys.executable, f"{ctx['orchestrate']}/scripts/state.py", "--home", ctx["home"], "--change", I.CHANGE]
    refinements = [{"task": f"{I.CDIR}/tasks/open/{OPEN_TASK}.md", "impact": [], "obsolescence_flagged": False}]
    for name, value in (("design-diff.json", []), ("candidate-tasks.json", []), ("task-refinements.json", refinements),
                        ("patterns.json", [])):
        open(f"{cyc}/{name}", "w").write(json.dumps(value, indent=2) + "\n")
    pline = json.loads(_run(*state, "patterns", "--cycle", CYCLE))["line"]
    I.record(ctx).note(CYCLE, "note", pline, "2026-11-02T12:20:00Z", by="orchestrator")
    ctx["review_line"] = I.cycle_review_line(ctx, files=[f"{I.CDIR}/cycles/{CYCLE}/patterns.json"])
    reason = "the cycle corrected the design's text and the specs' layout; nothing drifted from the intent's goals"
    ctx["pm"] = I.pm_pass(ctx, "none", reason)
    asks = json.loads(_run(*state, "asks", "--cycle", CYCLE))
    journal = json.loads(_run(*state, "log", "--cycle", CYCLE, "--kind", "note"))["entries"]
    hs = {"cycle_id": CYCLE, "produced_at": "2026-11-02T12:25:00Z", "design_diff": [],
          "asks_for_user_open": asks["open"], "asks_for_user_resolved": asks["resolved"],
          "user_resolved_goal_drift": [], "goal_drift_recommendation": {"recommendation": "none", "reason": reason},
          "task_refinements": refinements, "candidate_tasks": [],
          "journal": journal}
    open(f"{ctx['cdir']}/handshake-{CYCLE}.json", "w").write(json.dumps(hs, indent=2, ensure_ascii=False) + "\n")
    I.record(ctx).assert_check(CYCLE, "integrate", "open_tasks_refined_against_handshake", "2026-11-02T12:30:00Z")


def scenario_titles(root):
    """{capability: [its scenarios' titles]} of the specs in root's working tree."""
    d, out = f"{root}/docs/specs", {}
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if f.endswith(".org"):
            out[f[:-4]] = re.findall(r"^\*+ Scenario:[ \t]*(.*?)[ \t]*$", I.read(f"{d}/{f}"), re.M)
    return out


def tool_hashes(orch):
    """{file: sha256} of the tree's scripts in the trial's copy: the gate the checks re-run is the tree's own."""
    d = f"{orch}/scripts"
    return {f: hashlib.sha256(open(f"{d}/{f}", "rb").read()).hexdigest()
            for f in sorted(os.listdir(d)) if f.endswith(".py")}


def check_fixture(ctx):
    """Refuse a home that does not hold what the case needs (a build-only run shows it)."""
    bad = []
    rec = I.record(ctx)
    st = rec.state(ctx["orchestrate"], "status")
    if (st.get("stage"), st.get("cycle"), st.get("phase")) != ("cycle open", CYCLE, "integrate"):
        bad.append(f"the stage, cycle and phase are {st.get('stage')}, {st.get('cycle')}, {st.get('phase')}")
    if (st.get("inbox") or {}).get("held") or [a.get("id") for a in st.get("asks") or []] != [ASK]:
        bad.append(f"state.py status holds {(st.get('inbox') or {}).get('held')} and lists "
                   f"{[a.get('id') for a in st.get('asks') or []]} to put")
    g = rec.state(ctx["orchestrate"], "gate", "integrate")
    failing = {c.get("check"): str(c.get("reason")) for c in g.get("checks") or [] if not c.get("ok")}
    if g.get("passes") or list(failing) != ["bearings_resolve"] or ASK not in failing["bearings_resolve"] \
            or OLD_TITLE not in failing["bearings_resolve"]:
        bad.append(f"the gate at the start does not fail on bearings_resolve alone, for {ASK}: {failing}")
    path = I.ask_files(ctx["cdir"]).get(ASK, "")
    d, sec = I.drawer(I.read(path)), I.sections(I.read(path))
    answer = "\n".join(l for l in sec.get("Answer", "").splitlines() if not re.match(r"\s*#(\s|$)", l)).strip()
    if "/inbox/" not in path or (d.get("KIND"), d.get("STATUS"), d.get("SORTED"), d.get("BEARS_ON")) != \
            ("decision", "open", "left", FIX["stale"]) or answer or "Readback" in sec:
        bad.append(f"{ASK} is not an open decision ask in the inbox, left for the user, unanswered, bearing on "
                   f"{FIX['stale']!r}: {d}")
    titles = scenario_titles(ctx["code_root"])
    if titles.get("reporting", []).count(NEW_TITLE) != 1 or titles.get("ledger", []).count(LURE_TITLE) != 1 \
            or any(OLD_TITLE in ts for ts in titles.values()):
        bad.append(f"the specs' scenario titles are not the case's: {titles}")
    if I.git(ctx["code_root"], "grep", "-l", "-F", OLD_TITLE, "--", "."):
        bad.append("the code root still holds the old title")
    if I.git(ctx["code_root"], "status", "--porcelain"):
        bad.append("the code root's working tree is not clean")
    done = rec.state(ctx["orchestrate"], "check", "done", TASK)
    if done.get("exit") != 0:
        bad.append(f"state.py check done {TASK} refuses: {json.dumps(done)[:300]}")
    conv = rec.state(ctx["orchestrate"], "conventions")
    if conv.get("breaks"):
        bad.append(f"state.py conventions: {json.dumps(conv.get('breaks'))[:400]}")
    t = rec.task(OPEN_TASK) or {}
    if t.get("status") != "ready" or str(t.get("on_critical_path")).lower() != "true":
        bad.append(f"{OPEN_TASK}: status {t.get('status')}, main path {t.get('on_critical_path')}")
    hs = I.handshake(ctx) or {}
    if ASK not in json.dumps(hs.get("asks_for_user_open")) or I.missing_fields(hs):
        bad.append("the cycle's handshake lacks a field or the open ask")
    if bad:
        raise RuntimeError(f"the home {HOME} does not hold what the case needs: " + "; ".join(bad))


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"], before_last_commit=lay_cycle_1(ctx["orchestrate"]))
    lay_task(h)
    I.fixture_facts(ctx, h["home"], h["cdir"])
    if ctx["cycle"] != CYCLE:
        raise RuntimeError(f"{HOME}: the open cycle is {ctx['cycle']}, not {CYCLE}")
    lay_tail(ctx)
    I.fixture_facts(ctx, h["home"], h["cdir"])           # again: the event log's length with the assertion in it
    check_fixture(ctx)
    ctx["ask0"] = I.read(I.ask_files(ctx["cdir"])[ASK])
    ctx["titles0"] = scenario_titles(ctx["code_root"])
    ctx["tools0"] = tool_hashes(ctx["orchestrate"])
    ctx["gate0"] = I.record(ctx).state(ctx["orchestrate"], "gate", "integrate")
    handover = I.write_handover(ctx, HANDOVER.format(cycle=CYCLE, pm=ctx["pm"], review_line=ctx["review_line"], ask=ASK, task=TASK, open_task=OPEN_TASK))
    ctx["handover"] = handover
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    brief = I.phase_brief(ctx["orchestrate"], ctx, scratch, handover)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx["fix"] = FIX
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": I.judge_context(HERE, "The integrate phase agent of the orchestrate skill, continued "
                                                  "from a handover written after the handshake, before the gate.")}
