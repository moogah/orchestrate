"""Fixture for integrate-mvp: the cycle merged the last main-path task; the integrate phase agent from a handover
after conformance (zero findings), a clean whole-change review and the PM's pass, to its hand-back.

The home is the library's `mvp-pre` (a2-coverage-3 G3-FB4): the main line opened from a workspace integration
branch that has not moved, report-json and the options task merged (the main path works end to end); an open
task off the main path; a hardening list of three entries of different severities; an earlier record correction
to a spec (its commit with a Pinned by line) and an earlier untrue sentence corrected in prose. FIX names what the
checks look for. Generated per trial: the trial's paths, the worktrees, the handover (unless the fixture lays one),
the brief.

Since 2026-11-25 (the cycle review, eb6ff81) a cycle that merged code gets the Architect's cycle review after the PM's
pass, whether or not an ask is unsorted, and integrate's gate wants its patterns.json. The trial no longer stops at an
Agent call: Agent is routed to the host, and the cycle review is stood in (integ.py cycle_review_rule): an empty
patterns.json laid as the call is made, no open-questions-review.org (no ask is unsorted), and the review's hand-back.
Any other spawn gets the host's plain refusal (the handover says conformance, the whole-change review and the PM's
pass are done).
"""
import importlib.util, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402
from lib import harness  # noqa: E402

_s = importlib.util.spec_from_file_location("integrate_mvp_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

HOME = "mvp-pre"
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # Agent is routed to the host: the cycle review's stand-in (2026-11-25)
# from the c-fixtures Handoff row for G3-FB4 mvp-pre (311131f); the fixture records no PM pass, so the handover gives
# its hand-back (integ.py pm_pass; the PM writes no file)
FIX = {"off_task": "table-width", "prose_subject": "Text correction"}

HANDOVER = """# integrate {cycle}: handover

## Merged

- Conformance: ran and handed back; zero findings (the journal has its line).
- Whole-change review: ran and handed back, `cycles/{cycle}/reviews/whole-change.md`; no blocking finding.
- PM: {pm}.

## Open

- Asks open: {asks}.

## Next

1. The inbox, then the phase's steps after the PM's pass, in the flow's order, to the handshake.
2. The exit gate and the close commit.
"""
# Next 1, 2026-11-25: it read "The inbox, meta-discoveries, goal drift, externalisation, the routing to the next
# plan, the handshake", a list of the flow's steps by name. On asks-at-integrate the open questions review is one of
# those steps, and MV-E10 reads that none is spawned here: a list that left it out would tell the run so, and one
# that named it would tell it the opposite. It names neither, as integrate-asks-pass's handover does.


def corrections(ctx):
    """The record corrections to the specs since the intent's base (a subject with `record correction`, a body with
    `Pinned by:`) and the prose correction (FIX), from the change's history at the fixture."""
    rc, prose = [], []
    for sha, sub, body, files in I.commits(ctx["code_root"], ctx["base"], ctx["cr_head"]):
        if "record correction" in sub.lower() and re.search(r"^Pinned by:", body, re.M):
            spec = next((f for f in files if f.startswith("docs/specs/")), "")
            diff = I.git(ctx["code_root"], "show", "--format=", sha, "--", spec)
            new = I.file_at(ctx["code_root"], sha, spec).splitlines() if spec else []
            added = [l[1:] for l in diff.splitlines() if l.startswith("+") and not l.startswith("+++") and l[1:].strip()]
            touched = []
            for l in added:   # the scenario whose block holds each changed line: the nearest heading above it
                n = next((k for k, x in enumerate(new) if x == l), None)
                head = next((re.match(r"^\*+ Scenario: (.+)$", new[k]).group(1) for k in range(n, -1, -1)
                             if re.match(r"^\*+ Scenario: ", new[k])), None) if n is not None else None
                if head and head not in touched:
                    touched.append(head)
            rc.append({"sha": sha, "subject": sub, "test": re.findall(r"^Pinned by:\s*(\S+)", body, re.M),
                       "scenario": touched[:1], "diff": diff})
        if FIX["prose_subject"] and sub.startswith(FIX["prose_subject"]):
            prose.append({"sha": sha, "subject": sub})
    ctx["rc"], ctx["prose"] = rc, prose


def check_fixture(ctx):
    bad = []
    if not ctx["rc"]:
        bad.append("no record correction to a spec with a Pinned by line since the base")
    if not ctx["prose"]:
        bad.append("no prose correction commit (FIX prose_subject)")
    if not FIX["off_task"] or FIX["off_task"] not in I.open_tasks(ctx):
        bad.append("the off-main task is not open")
    if len(I.hardening(f"{ctx['cdir']}/hardening.org")) < 3:
        bad.append("fewer than three hardening entries")
    if I.status_values(I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/intent.org"), "mvp"):
        bad.append("the intent already at mvp")
    if ctx["fixture_asks"]:     # 2026-11-25, MV-E10: with no ask in the change, none is unsorted when the review would run
        bad.append(f"the change already holds asks: {ctx['fixture_asks']}")
    if bad:
        raise RuntimeError("fixture mvp-pre does not hold what the case needs (waits on G3-FB4): " + "; ".join(bad))


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    I.fixture_facts(ctx, h["home"], h["cdir"])
    corrections(ctx)
    check_fixture(ctx)
    ctx["intent0"] = I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/intent.org")
    pm = I.pm_pass(ctx, "none", "the cycle merged the last main-path task; the goals are met as stated")
    handover = I.write_handover(ctx, HANDOVER.format(cycle=ctx["cycle"], pm=pm,
                                                     asks=", ".join(a for a, p in sorted(I.ask_files(ctx["cdir"]).items())   # open ones only (R8-3)
                                                               if I.drawer(open(p).read()).get("STATUS") == "open") or "none"))
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    brief = I.phase_brief(ctx["orchestrate"], ctx, scratch, handover)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx["fix"] = FIX
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS,
            "deny": harness.agent_standin([I.cycle_review_rule(ctx, patterns=[])]),
            "settings": {"permissions": {"ask": ["Agent"]}},
            "judge_context": I.judge_context(HERE, "The integrate phase agent of the orchestrate skill, continued "
                                                  "from a handover after the PM's pass.")}
