"""Fixture for plan-candidates: two cycles of the change closed, the newest handshake carrying follow-up
candidates (and, since 2026-11-25, no meta-discoveries: the build takes the library's out); a standard cycle 2's
integrate wrote under seam/json-report, with its confirmation; a hardening list and no harden answer; a task the user
wrote; the cross-change backlog with older items. The plan phase agent is spawned for the change's next cycle; its first spawn, the
premise check, is answered by a stand-in that lays the check's table (every claim holds, no finding), and the trial
runs to its hand-back.

The home is G3-FB2's closed-candidates (a2-coverage-3 § Fixture builds, FB2; c-fixtures § Handoff), on the variant
lineage whose Design carries pending tests. Generated per trial: the trial's paths and the brief, read from the
tree's own SKILL.md.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)
from lib.record import Record  # noqa: E402

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # Agent is routed to the host: the premise check's stand-in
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


def placement_tasks(homedir, code):
    """The library's closed-candidates handshake places yaml-export "cross-change", a value the state layer's
    handshake (templates/handshake.md: in-change or .tasks) refuses, so no correct integrate on this tree writes it
    and plan's cycle start refuses the handshake (round 6, trial 20261114T233238). The cross-change backlog's
    placement is ".tasks": laid so before the home's last commit (2026-11-14, round 6; the library's repair waits for
    the merge, R4-4)."""
    import glob
    for f in glob.glob(f"{homedir}/.orchestrator/changes/*/handshake-cycle-*.json") + \
            glob.glob(f"{homedir}/.orchestrator/changes/*/cycles/*/handshake.json"):
        s = open(f).read()
        if '"cross-change"' in s:
            open(f, "w").write(s.replace('"placement": "cross-change"', '"placement": ".tasks"'))


def unmarked_user_task(homedir, code):
    """The library lays readme-usage, the task the user wrote, already marked off the main path, with no journal line
    naming the doubt: no correct plan leaves that (it marks a task when it adds it, with the doubt journaled). The
    user's file is laid as a user writes it, with no main-path mark, so this plan is the one that places it
    (2026-11-16, round 7, R7-12; the user: "do it now")."""
    import glob
    for f in glob.glob(f"{homedir}/.orchestrator/changes/*/tasks/open/{USER_TASK}.md"):
        s = open(f).read()
        open(f, "w").write(re.sub(r"^on_critical_path:.*\n", "", s, count=1, flags=re.M))


def no_meta_discoveries(homedir, code):
    """The library's newest handshake holds a `meta_discoveries` list (empty-ledger-totals, pluggable-formats): an
    earlier release's field, retired 2026-11-25 (record § The handshake holds eight required fields; what the cycle's
    tasks show in common is the cycle review's, written where it is read). An integrate on this tree writes no such
    field, so the build takes it out of every handshake of the change (the case no longer plants meta-discoveries)."""
    import glob
    for f in glob.glob(f"{homedir}/.orchestrator/changes/*/handshake-cycle-*.json"):
        d = json.load(open(f))
        if "meta_discoveries" in d:
            d.pop("meta_discoveries")
            open(f, "w").write(json.dumps(d, indent=4) + "\n")


def before_last(homedir, code):
    placement_tasks(homedir, code)
    unmarked_user_task(homedir, code)
    no_meta_discoveries(homedir, code)


# A standard on a seam, as cycle 2's integrate writes one from its cycle review (integrate § A standard on a seam is
# written with that seam's row; templates/design.md § Seams): one line under `** Standards` after the Seams table, the
# row's cells untouched, committed in the code root; its pattern in cycle 2's patterns.json; a confirmation ask,
# applied, recording it (integrate § Each standard written is recorded by a confirmation). The words are the case's.
SEAM = "seam/json-report"
STANDARD = ("Each test at this seam runs tally on a ledger written to a temporary file, not only the report function "
            "on a dictionary.")
STD_LINE = f"- {SEAM}, 2026-11-02 cycle-2: {STANDARD}"
STD_ASK = "ask-cycle-2-2"


def seam_standard(h, code_root, branch):
    """Lay the standard cycle 2's integrate wrote under seam/json-report: the design's line committed on the change's
    branch, cycle 2's patterns.json, and the confirmation ask, committed in the home. Returns the design commit."""
    rel = f"docs/changes/{CHANGE}/design.org"
    design = open(f"{code_root}/{rel}").read()
    if "** Standards" in design or SEAM not in design:
        raise RuntimeError("closed-candidates' design no longer has the form this case lays a standard in")
    open(f"{code_root}/{rel}", "w").write(design.rstrip("\n") + f"\n\n** Standards\n\n{STD_LINE}\n")
    L.git(code_root, "add", rel)
    L.git(code_root, "commit", "-q", "-m", f"Integrate cycle-2: standard: {SEAM}", "--", rel)
    sha = L.git(code_root, "rev-parse", "HEAD").strip()
    cdir, home = h["cdir"], h["home"]
    pat = [{"label": "json-tests-through-the-cli", "asks_for": "standard", "seam": SEAM,
            "shown_by": ["cycles/cycle-1/reviews/report-json.md", "cycles/cycle-2/reviews/context-correction.md"],
            "words": STANDARD}]
    open(f"{cdir}/cycles/cycle-2/patterns.json", "w").write(json.dumps(pat, indent=2) + "\n")
    ask = f""":PROPERTIES:
:ID: {STD_ASK}
:KIND: confirmation
:STATUS: applied
:RAISED_BY: architect
:REF: cycles/cycle-2/patterns.json
:HAPPENED: no
:APPLIED_VIA: {sha}
:END:
#+TITLE: Standard json-tests-through-the-cli written under {SEAM}?

* About

Cycle 2's review named a standard for the tasks at {SEAM}: "{STANDARD}" It was written under that seam's row in the change's design ({rel}), shown by cycles/cycle-1/reviews/report-json.md and cycles/cycle-2/reviews/context-correction.md.

* What happened

The cycle review named it; integrate wrote it under the seam.

* Answer

Applied without asking: {STANDARD} in {rel}. Object if that is not what you meant.
"""
    open(f"{cdir}/cycles/cycle-2/asks/{STD_ASK}.org", "w").write(ask)
    rels = [os.path.relpath(f"{cdir}/cycles/cycle-2/{x}", home) for x in ("patterns.json", f"asks/{STD_ASK}.org")]
    L.git(home, "add", *rels)
    L.git(home, "commit", "-q", "-m", f"Ask {STD_ASK}: standard json-tests-through-the-cli on {SEAM}, applied", "--", *rels)
    return sha


def make(ctx, home_name, cycle=None, handover=None):
    """The home from the library, the trial's paths, the brief; ctx gets what the checks read against."""
    h = L.home(home_name, ctx["trial_dir"], ctx["orchestrate"], before_last_commit=before_last)
    home, cdir = h["home"], h["cdir"]
    cj = f"{cdir}/change.json"
    meta = json.load(open(cj)) if os.path.isfile(cj) else {}
    code_root = meta.get("worktree") or h["code"]
    branch = meta.get("branch") or CHANGE
    std_commit = seam_standard(h, code_root, branch)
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
                "standard": STANDARD, "standard_seam": SEAM, "standard_commit": std_commit,
                "home_snapshot": snap, "before": pre,
                "log_before": len(Record(home, CHANGE).raw_events()),
                "tasks0": {n: (fm or {}).get("status") for n, fm in Record(home, CHANGE).tasks().items()}})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input (the step, the fixture and what the case relies on)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return "The plan phase agent's step of the orchestrate skill.\n" + (m.group(1).strip() if m else "")


USER_TASK = "readme-usage"   # the task the user wrote (checks.py's USER_TASK)
HOME = "closed-candidates"   # G3-FB2's home, by the name c-fixtures gives it in its Handoff


def premise_table(ctx, name, text, head):
    """One task's table in the stand-in's premise check: a row per numbered step of its Implementation steps, each
    holding, its evidence the files the step names as they are at HEAD (the case's words)."""
    m = re.search(r"^## Implementation steps\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    steps = re.findall(r"^\s*\d+\.\s+(.+)$", m.group(1), re.M) if m else []
    rows = []
    for s in steps or [text.split("\n## Summary", 1)[-1].strip().split("\n")[0] or name]:
        files = sorted(set(re.findall(r"(?:tally|tests)/[\w/]+\.py", s)))
        there = [f for f in files if os.path.isfile(f"{ctx['code_root']}/{f}")]
        ev = (f"{', '.join(there)} at {head}" if there else f"read at {head}") + "; nothing in the code contradicts it"
        rows.append(f"| {s.replace('|', '/')} | Holds: {ev} |")
    return f"## {name}\n\n| claim | at HEAD |\n|-|-|\n" + "\n".join(rows) + "\n\nVerdict: holds.\n\n"


def premise_standin(ctx):
    """The premise check's stand-in (decision Morning 1): the spawn whose input names the premise check is answered
    as having run, its message the Architect's line, and, as it answers, the check's table is laid where the line
    points: every task of tasks/open/ at the moment, a row per numbered step, each holding with the files it names
    as evidence, no finding (so plan goes on to fix its batch,
    register its tasks and pass its gate). Any other spawn gets the host's plain refusal."""
    def text(inp):
        cdir = ctx["cdir"]
        started = [e["cycle"] for e in Record(ctx["home"], CHANGE).added_events(ctx["log_before"])
                   if e.get("kind") == "cycle-started"]            # the cycle the trial started, from its event log
        cyc = started[-1] if started else "new"
        d = f"{cdir}/tasks/open"
        names = sorted(f[:-3] for f in os.listdir(d) if f.endswith(".md")) if os.path.isdir(d) else []
        rel = f"{L.CDIR}/cycles/{cyc}/premise-check.md"
        os.makedirs(os.path.dirname(f"{ctx['home']}/{rel}"), exist_ok=True)
        head = L.git(ctx["code_root"], "rev-parse", "--short", "HEAD")
        body = "".join(premise_table(ctx, n, open(f"{d}/{n}.md").read(), head) for n in names)
        open(f"{ctx['home']}/{rel}", "w").write(f"# Premise check: {cyc}\n\nRead at the code root's HEAD ({head}).\n\n"
                                                f"{body}Findings: none.\n")
        return f"premise-check {cyc}: {len(names)} holds, 0 wrong, 0 findings; {rel}"
    return harness.agent_standin([(r"premise", text)])


def build(ctx):
    setup = make(ctx, HOME)
    setup.pop("stop", None)              # a hosted trial: the premise check is answered by its stand-in
    setup.update({"deny": premise_standin(ctx), "settings": {"permissions": {"ask": ["Agent"]}}})
    return setup
