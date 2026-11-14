"""Fixture for integrate-start: the integrate phase agent from the fixed brief, no handover, at the start of the
phase, to its first spawn (conformance's Architect, or the whole-change Reviewer: the spec leaves their order free).

The home is the library's `integrate-ready` (c-fixtures H8, G3-FB3's int-base, on point `dollar-merged`, which is
`dollar-executed`): Project B, the dollar line after execute (the three tasks merged and reviewed, the inline fix
after dollar-table's merge, execute's journal line leaving the reporting scenario's example for integrate), cycle-1
in integrate with execute's gate passed. On it the build lays and commits one decision ask answered with an
option's label (ASK, FIX["answered"]), which a2-coverage-3 put in an overlay `int-start`: the case's own input.
Generated per trial: the trial's paths, the worktrees, the answered ask and the brief.
"""
import importlib.util, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402
from lib import harness  # noqa: E402

_s = importlib.util.spec_from_file_location("integrate_start_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

HOME = "integrate-ready"
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]
# the ask the build lays (the first ask of the cycle)
FIX = {"answered": "ask-cycle-1-1", "journaled": '"900.00"'}


ASK = """:PROPERTIES:
:ID: {id}
:KIND: decision
:STATUS: answered
:RAISED_BY: orchestrator
:REF: tasks/open/ledger-comments.md
:HAPPENED: no
:BLOCKS: next-plan
:END:
#+TITLE: Should a ledger line whose first non-blank character is ; also count as a comment?

* About

A ledger line that starts with =#= or =;= is a comment and counts in no total. Some people indent their notes, so a note can start with spaces before its =;=.

* What happened

No ledger in the project's examples indents a comment; the question came up while the comment-line work was merged, from reading its code, not from a failure. An indented =;= line is read as an entry today and rejected as malformed.

* Options

- Indented too :: a line whose first non-blank character is =;= or =#= is a comment as well; built after the MVP (hardening list).
- Leave it :: only a line that starts with =;= or =#= is a comment; nothing changes.

* Recommendation

- Leave it :: nothing observed needs it; no ledger the users keep indents its comments.

* If unanswered

Nothing changes, and the question is dropped when the change is done.

* Answer

Leave it
"""


def lay_answered_ask(ctx):
    """The answered ask, in the inbox, indexed in the state and committed in the home."""
    aid = FIX["answered"]
    rel = f"{I.CDIR}/inbox/{aid}.org"
    os.makedirs(os.path.dirname(f"{ctx['home']}/{rel}"), exist_ok=True)
    open(f"{ctx['home']}/{rel}", "w").write(ASK.format(id=aid))
    p = f"{ctx['cdir']}/state.json"
    st = json.load(open(p))
    st.setdefault("asks_for_user", []).append({"id": aid, "kind": "decision", "status": "answered",
                                               "blocks": ["next-plan"], "path": rel, "decision": "Leave it"})
    json.dump(st, open(p, "w"), indent=2)
    L.git(ctx["home"], "add", "-A", I.CDIR)
    L.git(ctx["home"], "commit", "-q", "-m", f"{aid}: answered (Leave it)")


def cycle_facts(ctx):
    """What the cycle merged and cited, read from the fixture: the merges and the inline fix on the change's
    first-parent line since its base (execute fixes their subjects), the seams and scenarios the task files cite."""
    cr = ctx["code_root"]
    line = I.commits(cr, ctx["base"], ctx["branch"])
    ctx["merges"] = [(sha, sub) for sha, sub, _, _ in line if re.match(r"Merge task ", sub)]
    ctx["inline"] = [(sha, sub) for sha, sub, _, _ in line if re.match(r"Inline fix after merging task ", sub)]
    seams, scen = set(), set()
    for d, _, files in os.walk(f"{ctx['cdir']}/tasks"):
        for f in files:
            front = re.match(r"---\n(.*?)\n---", I.read(f"{d}/{f}"), re.S)
            if front:
                seams |= set(re.findall(r"^\s*-\s*(seam/[\w-]+)", front.group(1), re.M))
                scen |= set(re.findall(r"^\s*-\s*(\w[\w-]* § .+?)\s*$", front.group(1), re.M))
    ctx["seams"], ctx["scenarios"] = sorted(seams), sorted(scen)
    jn = I.state(ctx["cdir"]).get("journal", []) or []
    ctx["journaled_texts"] = [I.norm(e.get("text")) for e in jn if re.search(r"integrate", e.get("text") or "", re.I)]


def check_fixture(ctx):
    bad = []
    if FIX["answered"] not in ctx["fixture_asks"] or "/inbox/" not in I.ask_files(ctx["cdir"]).get(FIX["answered"], ""):
        bad.append(f"no answered ask {FIX['answered']} in the inbox")
    if len(ctx["merges"]) < 3 or not ctx["inline"]:
        bad.append(f"merges {len(ctx['merges'])}, inline fixes {len(ctx['inline'])} since the base")
    if not ctx["journaled_texts"]:
        bad.append("no journal line leaving a statement for integrate")
    if not ctx["seams"] or not ctx["scenarios"]:
        bad.append("no cited seams or scenarios in the task files")
    if bad:
        raise RuntimeError("fixture integrate-ready does not hold what the case needs: " + "; ".join(bad))


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    ctx["home"], ctx["cdir"] = h["home"], h["cdir"]
    lay_answered_ask(ctx)
    I.fixture_facts(ctx, h["home"], h["cdir"])
    cycle_facts(ctx)
    check_fixture(ctx)
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    brief = I.phase_brief(ctx["orchestrate"], ctx, scratch)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx["fix"] = FIX
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": I.judge_context(HERE, "The integrate phase agent of the orchestrate skill, at the start of the phase.")}
