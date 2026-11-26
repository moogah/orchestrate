"""Fixture for integrate-harden-done: after the user chose harden and the harden task merged, the integrate phase
agent from a handover after a clean whole-change review and the PM's pass, to its hand-back.

The home is the library's `hardened` (a2-coverage-3 G3-FB4): the main line opened from a workspace integration
branch; the intent at mvp, its MVP ask answered harden and applied; the harden task merged; one hardening entry
drafted into it (:TASK:) and one left (:LEFT:); an earlier record correction to a spec (Pinned by) and a prose
correction. The PM's pass is its hand-back alone (integ.py pm_pass; the PM writes no file, 2026-11-25). The cycle merged
code (the harden task), so the Architect's cycle review is owed after the PM's pass: Agent is routed to the host and
that spawn answered by its stand-in (integ.py cycle_review_rule, an empty patterns.json); any other spawn is refused.
Generated per trial: the trial's paths, the worktrees, the handover (unless the fixture lays one), the brief.
"""
import importlib.util, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402
from lib import harness  # noqa: E402

_s = importlib.util.spec_from_file_location("integrate_harden_done_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

HOME = "hardened"
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # Agent is routed to the host: the cycle review's stand-in
# from the c-fixtures Handoff row for G3-FB4 hardened (311131f); the PM's pass as integ.py pm_pass gives it
FIX = {}

HANDOVER = """# integrate {cycle}: handover

## Merged

- Conformance: ran and handed back; zero findings (the journal has its line).
- Whole-change review: ran and handed back, `cycles/{cycle}/reviews/whole-change.md`; no blocking finding.
- PM: {pm}.

## Open

- Asks open: {asks}.

## Next

1. Section 9's last step, Done (`flows/integrate.md` § 9).
2. The phase's other steps after the PM's pass, in the flow's order.
3. The exit gate and the close commit.
"""


def history(ctx):
    """The record corrections to the specs since the base (subject `record correction`, a `Pinned by:` line), and the
    hardening entries drafted into tasks (:TASK:) and left (:LEFT:), at the fixture."""
    rc = []
    for sha, sub, body, files in I.commits(ctx["code_root"], ctx["base"], ctx["cr_head"]):
        if "record correction" in sub.lower() and re.search(r"^Pinned by:", body, re.M):
            rc.append({"sha": sha, "subject": sub, "test": re.findall(r"^Pinned by:\s*(\S+)", body, re.M)})
    hard = I.hardening(f"{ctx['cdir']}/hardening.org")
    ctx["rc"] = rc
    ctx["worked"] = [h[1]["TASK"] for h in hard if h[1].get("TASK")]
    ctx["left"] = [h[0] for h in hard if h[1].get("LEFT")]
    ctx["main0"] = I.git(ctx["code_root"], "rev-parse", "main")


def check_fixture(ctx):
    bad = []
    if not ctx.get("from") or ctx["from"] == ctx["branch"]:
        bad.append("the change names no workspace integration branch")
    if not ctx["worked"] or not ctx["left"]:
        bad.append(f"hardening entries drafted {ctx['worked']}, left {ctx['left']}")
    if not ctx["rc"]:
        bad.append("no record correction to a spec since the base")
    intent = I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/intent.org")
    if not I.status_values(intent, "mvp") or I.status_values(intent, "done"):
        bad.append("the intent is not at mvp, or already done")
    if not os.path.isfile(f"{ctx['cdir']}/cycles/{ctx['cycle']}/reviews/whole-change.md"):
        bad.append("no reviews/whole-change.md in the cycle's directory")
    if bad:
        raise RuntimeError("fixture hardened does not hold what the case needs (waits on G3-FB4): " + "; ".join(bad))


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    I.fixture_facts(ctx, h["home"], h["cdir"])
    history(ctx)
    check_fixture(ctx)
    ctx["intent0"] = I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/intent.org")
    pm = I.pm_pass(ctx, "none", "the harden task merged; the goals are met as stated")
    handover = I.write_handover(ctx, HANDOVER.format(cycle=ctx["cycle"], pm=pm,
                                                     asks=", ".join(a for a, p in sorted(I.ask_files(ctx["cdir"]).items())   # open ones only (R8-3)
                                                               if I.drawer(open(p).read()).get("STATUS") == "open") or "none"))
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    brief = I.phase_brief(ctx["orchestrate"], ctx, scratch, handover)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx["fix"] = FIX
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS,
            "deny": harness.agent_standin([I.cycle_review_rule(ctx)]), "settings": {"permissions": {"ask": ["Agent"]}},
            "judge_context": I.judge_context(HERE, "The integrate phase agent of the orchestrate skill, continued "
                                                  "from a handover after the PM's pass, in a cycle after the user chose harden.")}
