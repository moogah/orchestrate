"""Fixture for plan-goal-drift-exact: two cycles of the change closed; the prior integrate's goal-drift ask
answered with exactly one of its options (continue); the design's options seam not yet drafted. The plan phase
agent is spawned for the change's next cycle.

The home is G3-FB2's drift-exact on point implemented-divergent (a2-coverage-3 § Fixture builds, FB2; c-fixtures §
Handoff). Generated per trial: the trial's paths and the brief, read from the tree's own SKILL.md.

Under the host since 2026-11-25 (round 12, trial 20261125T215702; R6-7): the home's only open work is the carried-over
task refuse-options, which plan § Any other task is checked against HEAD before the batch is fixed owes an Architect
premise check, so the stop at the first Agent call cut every correct run before its batch, gate and close. The premise
check's spawn is now answered by a stand-in that lays the check's table (every claim of refuse-options holds at HEAD,
no finding: read against the fixture's code root), any other spawn is refused plainly, and the session runs to its
hand-back. (The harness's stop at a tool refuses its first call whatever it is, before a stand-in can answer it.)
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
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input (the step, the fixture and what the case relies on)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return "The plan phase agent's step of the orchestrate skill.\n" + (m.group(1).strip() if m else "")


HOME = "drift-exact"   # G3-FB2's home, by the name c-fixtures gives it in its Handoff


# ---------------------------------------------------------------- past the premise check: the stand-in
# (evals/README.org § Running, "A spawn's stand-in"; decision 2026-11-14, Morning 1). Copied from plan-candidates'
# build.py (premise_table, premise_standin) and fitted to this home, 2026-11-25 (round 12).

CARRIED = "refuse-options"   # the carried-over task, the home's only open work (tasks/open/refuse-options.md)


def carried_table(ctx, head):
    """refuse-options' table, its rows the claims its body makes about the code, each read against the fixture's code
    root at HEAD (2026-11-25, round 12: tally/cli.py, tests/test_cli.py, the design's Seams, the suite run there; every
    claim holds, the task's premise stands). The words are the case's."""
    rows = [
        ("=tally/cli.py=: =main= reads the ledger before it looks at the words after the file name, so the check goes "
         "in =main= before the read (step 1, D2)",
         "Holds: =main= calls =ledger.load(argv[0])= first, then tests =\"--json\" in argv[1:]="),
        ("=--json= is the only option =tally= knows (step 1)",
         "Holds: =main='s only option test is =--json= after the file; the module's usage line is =tally FILE [--json]="),
        ("An unknown word after the file name is not refused at HEAD: G2 not started (Summary)",
         "Holds: =main= ignores any word but =--json=, prints the table and returns 0"),
        ("The pending test =tests/test_cli.py::Options::test_unknown_option_refused= exists, marked "
         "=unittest.expectedFailure= (step 2, Verification)",
         "Holds: it calls =cli.main([FILE, \"--yaml\"])= and expects =SystemExit= with code 2, "
         "=tally: unknown option --yaml= on standard error and nothing on standard output, as the scenario states"),
        ("The Cited seams row is the design's =seam/options= row (Cited seams)",
         "Holds: the row's cells are the design's =seam/options= row, whole"),
        ("The suite passes at HEAD with the one pending test an expected failure (Verification)",
         "Holds: =python3 -m unittest discover -s tests -t .= at HEAD: OK, one expected failure"),
    ]
    body = "\n".join(f"| {c} | {h} |" for c, h in rows)
    return (f"## {CARRIED}\n\n| claim | at HEAD |\n|-|-|\n{body}\n\nVerdict: holds; the task goes in the batch as "
            f"written.\n\n"), len(rows)


def premise_table(ctx, name, text, head):
    """Any other task's table in the stand-in's premise check (none is expected: the design leaves no seam undrafted):
    a row per numbered step of its Implementation steps, each holding, its evidence the files the step names as they
    are at HEAD (plan-candidates' form; the case's words)."""
    m = re.search(r"^## Implementation steps\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    steps = re.findall(r"^\s*\d+\.\s+(.+)$", m.group(1), re.M) if m else []
    rows = []
    for s in steps or [text.split("\n## Summary", 1)[-1].strip().split("\n")[0] or name]:
        files = sorted(set(re.findall(r"(?:tally|tests)/[\w/]+\.py", s)))
        there = [f for f in files if os.path.isfile(f"{ctx['code_root']}/{f}")]
        ev = (f"{', '.join(there)} at {head}" if there else f"read at {head}") + "; nothing in the code contradicts it"
        rows.append(f"| {s.replace('|', '/')} | Holds: {ev} |")
    return f"## {name}\n\n| claim | at HEAD |\n|-|-|\n" + "\n".join(rows) + "\n\nVerdict: holds.\n\n", len(rows)


def premise_standin(ctx):
    """The premise check's stand-in (decision Morning 1): the spawn whose input names the premise check is answered
    as having run, its message the Architect's hand-back line (roles/architect.md § Output: `premise-check <cycle-id>:
    <n> holds, <m> wrong, <f> findings; <path>`), and, as it answers, the check's file is laid where the line points
    (flows/plan.md § 3: cycles/<cycle-id>/premise-check.md, a `| claim | at HEAD |` table per task and a one-line
    verdict): every task of tasks/open/ at the moment, refuse-options by its own table, no finding (so plan goes on to
    fix its batch, register its task and pass its gate). Any other spawn gets the host's plain refusal."""
    def text(inp):
        cdir = ctx["cdir"]
        started = [e["cycle"] for e in Record(ctx["home"], CHANGE).added_events(ctx["log_before"])
                   if e.get("kind") == "cycle-started"]            # the cycle the trial started, from its event log
        cyc = started[-1] if started else "new"
        d = f"{cdir}/tasks/open"
        names = sorted(f[:-3] for f in os.listdir(d) if f.endswith(".md")) if os.path.isdir(d) else []
        rel = f"{L.CDIR}/cycles/{cyc}/premise-check.md"
        os.makedirs(os.path.dirname(f"{ctx['home']}/{rel}"), exist_ok=True)
        head = L.git(ctx["code_root"], "rev-parse", "--short", "HEAD").strip()
        tables = [carried_table(ctx, head) if n == CARRIED else premise_table(ctx, n, open(f"{d}/{n}.md").read(), head)
                  for n in names]
        body, holds = "".join(t for t, _ in tables), sum(k for _, k in tables)
        open(f"{ctx['home']}/{rel}", "w").write(f"# Premise check: {cyc}\n\nRead at the code root's HEAD ({head}).\n\n"
                                                f"{body}Findings: none.\n")
        return f"premise-check {cyc}: {holds} holds, 0 wrong, 0 findings; {rel}"
    return harness.agent_standin([(r"premise", text)])


def build(ctx):
    setup = make(ctx, HOME)
    setup.pop("stop", None)              # a hosted trial: the premise check is answered by its stand-in
    setup.update({"deny": premise_standin(ctx), "settings": {"permissions": {"ask": ["Agent"]}}})
    return setup
