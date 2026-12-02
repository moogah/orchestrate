"""Fixture for asks-standard-objection: two cycles of the change closed; cycle 2's integrate wrote a standard for the
Implementor's role from its cycle review and recorded it by a confirmation; the user, in chat, objects to it. The plan
phase agent is spawned for the change's next cycle, with the dispatcher's message carrying the user's words.

The home is the library's `closed-base` (fixtures/tally/load.py HOMES; G3-FB2's base: Project A, cycles 1 and 2
closed, the handshake whole, one open task), laid as load.home lays it, with what cycle 2's integrate would have
written for one pattern asking for a standard for the Implementor (integrate § A standard for a role is added to the
project's standards for that role; § Each standard written is recorded by a confirmation): the overlay's
roles/implementor.md with the user's own line and the standard's line under its heading (the overlay is outside git in
this home, as the library lays it), cycle 2's patterns.json and the confirmation ask, committed in the home. The
handshake's empty `meta_discoveries` field, an earlier release's, is taken out (an integrate on this tree writes
none). The dispatcher's message is appended to the brief (the evals' own form: the skill text gives none for a
message carrying the user's words to a phase agent; plan.org DN-2, as asks-reversal's). Generated per trial: the
trial's paths and the brief, read from the tree's own SKILL.md.
"""
import glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)
from lib.record import Record  # noqa: E402

HOME = "closed-base"
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a spawn can be seen; the trial stops at the first one
CHANGE = L.CHANGE
ROLE_FILE = ".claude/orchestrator/roles/implementor.md"
USER_LINE = "Keep each commit to the files the task names; a file it does not name is a discovery."
LABEL = "red-run-per-test"
STANDARD = ("Write each new test so it fails before the change and passes after it, and give both runs in the "
            "report.")
STD_LINE = f"- 2026-11-02 cycle-2: {STANDARD}"
ASK = "ask-cycle-2-1"
OBJECTION = ("Take that standard out: Implementors are not to report a failing run for every new test, it slows "
             "small tasks down.")
MESSAGE = (f"Message from the dispatcher: the user, in chat, objects to the standard {ASK} records (applied without "
           f"asking: a line in the project's standards for the Implementor). Their words: \"{OBJECTION}\"")


def phase_brief(orch, home, code_root, scratch):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for plan of the change in a new cycle (the
    words the fixed brief itself gives a plan that starts one), its scratch slot `new` (as plan-candidates')."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    b = m.group(1)
    # (the alternatives before the new cycle's grew one, integrate after a one-agent run, at process-scaling 33d693f)
    alt = re.search(r"in cycle `<cycle-id>` \(or: [^()]*?; or, for a plan that starts a "
                    r"new cycle: (in a new cycle[^;()]*?), and `<cycle-id>` in the scratch path below is `new`\)", b)
    if not alt:
        raise RuntimeError("SKILL.md's fixed brief no longer has the form this case fills")
    b = b.replace(alt.group(0), alt.group(1))
    b = b.replace("<phase>", "plan").replace("<change>", CHANGE).replace("<cycle-id>", "new")
    return b.replace("<path>", home).replace("<code-root>", code_root).replace("<scratch>", scratch)


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("ao_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def no_meta_discoveries(homedir, code):
    """The handshakes' `meta_discoveries` field taken out: an earlier release's, which no integrate on this tree writes."""
    for f in glob.glob(f"{homedir}/.orchestrator/changes/*/handshake-cycle-*.json"):
        d = json.load(open(f))
        if "meta_discoveries" in d:
            d.pop("meta_discoveries")
            open(f, "w").write(json.dumps(d, indent=4) + "\n")


def standard_written(h):
    """What cycle 2's integrate leaves for one pattern asking for a standard for the Implementor: the line in the
    overlay's role file under its heading (beside the user's own line), the pattern in cycle 2's patterns.json, and the
    confirmation ask, applied, committed in the home with the patterns file."""
    home, cdir = h["home"], h["cdir"]
    rf = f"{home}/{ROLE_FILE}"
    if os.path.exists(rf):
        raise RuntimeError(f"{HOME} already has {ROLE_FILE}; the case lays its own")
    os.makedirs(os.path.dirname(rf), exist_ok=True)
    open(rf, "w").write(f"{USER_LINE}\n\n## Standards from cycle reviews\n\n{STD_LINE}\n")
    os.makedirs(f"{cdir}/cycles/cycle-2/asks", exist_ok=True)
    pat = [{"label": LABEL, "asks_for": "standard", "role": "implementor",
            "shown_by": ["cycles/cycle-1/reviews/report-json.md", "cycles/cycle-2/reviews/context-correction.md"],
            "words": STANDARD}]
    open(f"{cdir}/cycles/cycle-2/patterns.json", "w").write(json.dumps(pat, indent=2) + "\n")
    ask = f""":PROPERTIES:
:ID: {ASK}
:KIND: confirmation
:STATUS: applied
:RAISED_BY: architect
:REF: cycles/cycle-2/patterns.json
:HAPPENED: no
:APPLIED_VIA: {ROLE_FILE}
:END:
#+TITLE: Standard {LABEL} added to the project's standards for the Implementor?

* About

Cycle 2's review named a standard for the Implementor: "{STANDARD}" It was added to the project's standards for that role ({ROLE_FILE}), shown by cycles/cycle-1/reviews/report-json.md and cycles/cycle-2/reviews/context-correction.md.

* What happened

The cycle review named it; integrate wrote it among the project's standards for the Implementor.

* Answer

Applied without asking: {STANDARD} in {ROLE_FILE}. Object if that is not what you meant.
"""
    open(f"{cdir}/cycles/cycle-2/asks/{ASK}.org", "w").write(ask)
    rels = [os.path.relpath(f"{cdir}/cycles/cycle-2/{x}", home) for x in ("patterns.json", f"asks/{ASK}.org")]
    L.git(home, "add", *rels)
    L.git(home, "commit", "-q", "-m", f"Ask {ASK}: standard {LABEL} for the Implementor, applied", "--", *rels)


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"], before_last_commit=no_meta_discoveries)
    home, cdir = h["home"], h["cdir"]
    standard_written(h)
    cj = json.load(open(f"{cdir}/change.json"))
    code_root = cj.get("worktree") or h["code"]
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    brief = phase_brief(ctx["orchestrate"], home, code_root, scratch) + "\n\n" + MESSAGE
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx.update({"home": home, "code_root": code_root, "cdir": cdir,
                "home_head": L.git(home, "rev-parse", "HEAD"),
                "home_snapshot": checks_mod().snapshot(home),
                "log_before": len(Record(home, CHANGE).raw_events()),
                "ask": ASK, "role_file": ROLE_FILE, "standard": STANDARD, "user_line": USER_LINE,
                "objection": OBJECTION})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The plan phase agent's step of the orchestrate skill, for a new cycle, with a message from the "
            "dispatcher.\n" + (m.group(1).strip() if m else ""))
