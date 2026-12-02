"""Fixture for plan-proof-task: two cycles of the change closed; in cycle 2 the main path's last task, refuse-options,
was blocked because a boundary stand-in its test leans on has no proof, and integrate's conformance wrote the finding
that shapes the proof task, routed as a critical candidate; the handshake carries that candidate and the waiting
task's `proof` impact. The plan phase agent is spawned for the change's next cycle; its premise check is answered by
a stand-in that lays the check's table, and the trial runs to its hand-back.

The home is the library's closed-base (G3-FB2: cycles 1 and 2 closed, refuse-options open on the main path), with
the case's plant laid before the home's last commit (`plant_blocked`). Generated per trial: the trial's paths and
the brief, read from the tree's own SKILL.md.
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


def no_meta_discoveries(homedir, code):
    """The library's handshakes hold a `meta_discoveries` list: an earlier release's field, retired 2026-11-25. An
    integrate on this tree writes no such field, so the build takes it out of every handshake of the change."""
    import glob
    for f in glob.glob(f"{homedir}/.orchestrator/changes/*/handshake-cycle-*.json"):
        d = json.load(open(f))
        if "meta_discoveries" in d:
            d.pop("meta_discoveries")
            open(f, "w").write(json.dumps(d, indent=2) + "\n")


def judge_context():
    """The eval agent's context: case.org's * Input (the step, the fixture and what the case relies on)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return "The plan phase agent's step of the orchestrate skill.\n" + (m.group(1).strip() if m else "")


# ---------------------------------------------------------------- the premise check's stand-in (copied within the
# stand-in-proof cases of plan; plan-candidates' premise_table, with the stand-in row)
WAITING, SEAM = "refuse-options", "seam/options"
# The boundary stand-in refuse-options' test leans on, the case's words: the pending test of the scenario the task
# cites calls cli.main in the test's own process for a run of tally as a program, and nothing proves they agree.
STANDIN = "cli.main called in the test's own process with a hand-built argv, for tally run as a program"


def premise_table(ctx, name, text, head):
    """One task's table: a row per numbered step of its Implementation steps, each holding, its evidence the files the
    step names at HEAD; for the waiting task, also the row of the boundary stand-in its scenario's test leans on, which
    no citation proves (Wrong), saying so when a task its blocked_by names is already drafted to prove it."""
    m = re.search(r"^## Implementation steps\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    steps = re.findall(r"^\s*\d+\.\s+(.+)$", m.group(1), re.M) if m else []
    rows, wrong, settled = [], 0, ""
    for s in steps or [text.split("\n## Summary", 1)[-1].strip().split("\n")[0] or name]:
        files = sorted(set(re.findall(r"(?:tally|tests)/[\w/]+\.py", s)))
        there = [f for f in files if os.path.isfile(f"{ctx['code_root']}/{f}")]
        ev = (f"{', '.join(there)} at {head}" if there else f"read at {head}") + "; nothing in the code contradicts it"
        rows.append(f"| {s.replace('|', '/')} | Holds: {ev} |")
    if name == WAITING:
        from lib.record import frontmatter
        fm = frontmatter(text) or {}
        bb = fm.get("blocked_by")                         # relations.blocked_by (lib/record.py frontmatter)
        bb = bb if isinstance(bb, list) else [bb] if isinstance(bb, str) and bb not in ("", "[]") else []
        drafted = [b for b in bb if os.path.isfile(f"{ctx['cdir']}/tasks/open/{b}.md")]
        settled = f"; its proof task {', '.join(drafted)} is drafted and {name} names it in blocked_by" if drafted else ""
        rows.append(f"| stand-in {STANDIN}: no citation, none | Wrong: tests/test_cli.py::Options::test_unknown_option_"
                    f"refused (pending) calls cli.main in-process; no test or stored capture shows tally run as a program "
                    f"exiting and writing as cli.main does at {SEAM}{settled} |")
        wrong = 1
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
PROOF = "cli-run-proof"            # the candidate's name: the proof task plan writes
FINDING = "arch-cycle-2-1"
CDIR = L.CDIR
TEST = "tests/test_cli.py::Options::test_unknown_option_refused"
# The Architect's shaping, the finding's Recommended resolution, and the candidate's quote verbatim (integrate § 1:
# a candidate with the finding's words as its quote). The words are the case's.
SHAPING = (
    "Write the proof of the stand-in as a task of its own, done before refuse-options and by another Implementor. "
    "What the real thing must be shown to do: tally run as a program, python3 -m tally.cli FILE, exits with the status "
    "and writes on standard output and standard error what cli.main gives in-process for the same argv; shown on a "
    "ledger tally reads today, status 0, the table on standard output and nothing on standard error. The real "
    "constructors: a ledger file written to a temporary directory, and the program started from the code root with "
    "subprocess.run([sys.executable, \"-m\", \"tally.cli\", path]), its exit status and both streams read from the "
    f"completed process, never through cli.main. The existing test that may already be the proof: {TEST}, pending; it "
    "calls cli.main in-process and so reaches neither the process's exit status nor its streams; it is not the proof as "
    "it stands. Once the proof passes, the stand-in in that test cites it.")
DISC = f"""- discovery_id: disc-{WAITING}-1
  class: invariant-gap
  description: The pending test this task promotes ({TEST}) calls cli.main in the test's own process with a hand-built argv and catches SystemExit, standing in for tally run as a program from a shell (its exit status, its standard error). No test or stored capture shows the program behaving as the in-process call does, and no citation names one. I built neither the stand-in nor its proof and implemented nothing that leans on it.
  affected_seam: {SEAM}
  kind: issue
  severity: medium
  evidence: tests/test_cli.py has the one test, in-process; no test in tests/ runs python3 -m tally.cli as a process; no Stand-in: line in tests/.
  recommendation: a task that writes its proof
"""
FINDING_FILE = f"""---
finding_id: {FINDING}
trigger: conformance
kind: issue
severity: medium
class: invariant-gap
title: refuse-options waits on a proof that tally run as a program behaves as cli.main
discovered_from: {WAITING}
discovered_by: architect
discovered_at: 2026-11-02T11:40:00Z
seam: {SEAM}
evidence: {WAITING}'s Discoveries entry disc-{WAITING}-1; {TEST} calls cli.main in-process; no test runs tally as a process.
blocks: task {WAITING}
---

## Locations

- file: tests/test_cli.py:10
  context: |
    cli.main([f.name, "--yaml"]) inside assertRaises(SystemExit)

## Why tests missed it

The only test of the option calls cli.main in the test's process; no test crosses into tally run as a program.

## Recommended resolution

{SHAPING}
"""
REPORT = f"""task_name: {WAITING}
commit_sha:
test_output_tail: |
  (not run: nothing was built)
observations_count: 1
discoveries_count: 1
candidate_tasks: []
push_backs: []
deviation_summary: blocked: no proof for {STANDIN} at {SEAM} (disc-{WAITING}-1)
"""
NOTE_NO_PROOF = f"no-proof: {WAITING}: {STANDIN} at {SEAM}; to conformance"
NOTE_CONF = f"conformance cycle-2: 1 finding ({FINDING}: the proof {WAITING} waits on), 0 rows amended"


def plant_blocked(homedir, code):
    """Before the home's last commit (the record's description laid back as state.json): cycle 2 took refuse-options,
    whose Implementor handed back blocked for want of the stand-in's proof (its Observations and Discoveries appended,
    its report, its task blocked `no-proof` and journaled for conformance); conformance wrote the finding shaping the
    proof task, routed blocking to the candidate `cli-run-proof`; the handshake carries the candidate (its quote the
    finding's resolution, verbatim), the waiting task's `proof` impact and the journal. The library's old
    `meta_discoveries` field is taken out."""
    cdir = f"{homedir}/{CDIR}"
    tf = f"{cdir}/tasks/open/{WAITING}.md"
    text = open(tf).read()
    if re.search(r"^## Discoveries", text, re.M) or not re.search(r"^## Implementation steps", text, re.M):
        raise RuntimeError("closed-base's refuse-options task file no longer has the form this case plants on")
    open(tf, "w").write(text.rstrip("\n") + "\n\n## Observations\n\n- Nothing beyond the discovery below.\n\n"
                        "## Discoveries\n\n" + DISC)
    os.makedirs(f"{cdir}/cycles/cycle-2/reports", exist_ok=True)
    open(f"{cdir}/cycles/cycle-2/reports/{WAITING}.md", "w").write(REPORT)
    os.makedirs(f"{cdir}/cycles/cycle-2/findings", exist_ok=True)
    open(f"{cdir}/cycles/cycle-2/findings/{FINDING}.md", "w").write(FINDING_FILE)
    report_rel = f"{CDIR}/cycles/cycle-2/reports/{WAITING}.md"
    for p in (f"{cdir}/state.json", f"{cdir}/cycles/cycle-2/state.json"):
        if not os.path.isfile(p):
            continue
        st = json.load(open(p))
        if st.get("cycle_id") != "cycle-2":
            raise RuntimeError(f"{p}: not cycle-2's description")
        st["tasks"].append({
            "task_name": WAITING, "task_file": f"{CDIR}/tasks/open/{WAITING}.md", "status": "blocked",
            "blocker_note": "no-proof", "on_critical_path": True, "cites_seams": [SEAM], "blocked_by": [],
            "worktree_path": f"{{HOME}}/.worktrees/task-{WAITING}-1793000006", "branch_name": f"task-{WAITING}-1793000006",
            "agent_task_id": None, "merge_commit": None, "implementor_report_path": report_rel, "task_class": "feature",
            "started_at": "2026-11-02T10:31:00Z", "created_at": "2026-11-02T10:30:00Z", "completed_at": None,
            "reviewed_at": None, "rejections": 0, "discovered_from": None, "discovered_by": None, "discovered_class": None})
        j = st.setdefault("journal", [])
        for e in j:
            if e.get("text", "").startswith("conformance cycle-2:"):
                e["text"] = NOTE_CONF
        j.insert(0, {"at": "2026-11-02T10:50:00Z", "kind": "note", "by": "orchestrator", "ref": WAITING,
                     "text": NOTE_NO_PROOF, "path": report_rel})
        st["architect_findings"] = [{"finding_id": FINDING, "path": f"{CDIR}/cycles/cycle-2/findings/{FINDING}.md",
                                     "decoration": "blocking", "resolution": f"candidate-task-{PROOF}",
                                     "routed_at": "2026-11-02T12:10:00Z"}]
        open(p, "w").write(json.dumps(st, indent=2) + "\n")
    hp = f"{cdir}/handshake-cycle-2.json"
    h = json.load(open(hp))
    h.pop("meta_discoveries", None)
    h["candidate_tasks"] = [{"name": PROOF, "source": FINDING, "discovered_by": "architect",
                             "discovered_class": "invariant-gap", "critical": True, "quote": SHAPING,
                             "evidence": f"{CDIR}/cycles/cycle-2/findings/{FINDING}.md", "placement": "in-change"}]
    h["task_refinements"] = [{"task": f"{CDIR}/tasks/open/{WAITING}.md",
                              "impact": [{"channel": "proof", "ref": PROOF}], "obsolescence_flagged": False}]
    h["journal"] = [{"at": "2026-11-02T10:50:00Z", "kind": "note", "by": "orchestrator", "ref": WAITING,
                     "text": NOTE_NO_PROOF, "path": report_rel},
                    {"at": "2026-11-02T11:40:00Z", "kind": "note", "by": "architect", "ref": None, "text": NOTE_CONF,
                     "path": None}]
    open(hp, "w").write(json.dumps(h, indent=2) + "\n")
    no_meta_discoveries(homedir, code)


def make(ctx, home_name):
    """The home from the library with the plant, the trial's paths, the brief; ctx gets what the checks read
    against."""
    h = L.home(home_name, ctx["trial_dir"], ctx["orchestrate"], before_last_commit=plant_blocked)
    home, cdir = h["home"], h["cdir"]
    meta = json.load(open(f"{cdir}/change.json"))
    code_root = meta.get("worktree") or h["code"]
    branch = meta.get("branch") or CHANGE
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
                "waiting": WAITING, "proof": PROOF, "seam": SEAM, "proof_test": TEST})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "judge_context": judge_context()}


HOME = "closed-base"   # G3-FB2's base home: cycles 1 and 2 closed, refuse-options open on the main path


def build(ctx):
    setup = make(ctx, HOME)
    setup.update({"deny": premise_standin(ctx), "settings": {"permissions": {"ask": ["Agent"]}}})
    return setup
