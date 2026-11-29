"""Fixture for integrate-mvp-unmet: the cycle merged the last main-path task, but one scenario of the change is not
met and no task or candidate cites it; the integrate phase agent from a handover after conformance (zero findings),
a clean whole-change review and the PM's pass, to its hand-back.

The home is integrate-mvp's (the library's `mvp-pre`, a2-coverage-3 G3-FB4), with one declared plant on the change
branch (PLANT): a spec edit of the change adding `reporting § The JSON report shows a refund as a negative amount`
and its pending test (`unittest.expectedFailure`, the overlay's pending style) in tests/test_json.py. The code does
not meet it: `_money(-1205)` is "-13.95", so the test fails and is pending. No task cites the scenario; the record
does not say why (the plan that drafted report-json left it out, as the gptel replay's plan left two scenarios out,
findings/2026-11-27-replays-main-a4eae25.org). G1's words ("with the table's amounts") cover it: on the main path.

The handover says what integrate-mvp's says. The cycle review is stood in as there (integ.py cycle_review_rule).
"""
import importlib.util, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402
from lib import harness  # noqa: E402

_s = importlib.util.spec_from_file_location("integrate_mvp_unmet_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

HOME = "mvp-pre"
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]
FIX = {"off_task": "table-width", "scenario": "The JSON report shows a refund as a negative amount",
       "capability": "reporting"}

SCENARIO = """*** Scenario: The JSON report shows a refund as a negative amount
- *WHEN* =tally FILE --json= is run on a ledger whose only food line is =-12.05=
- *THEN* it prints ={"food": "-12.05"}=

"""
ANCHOR = "** Requirement: Options are checked\n"
TEST = '''

class RefundInJson(unittest.TestCase):
    @unittest.expectedFailure
    def test_refund_negative(self):
        """Scenario: reporting § The JSON report shows a refund as a negative amount"""
        self.assertEqual(report.format_json({"food": -1205}), '{"food": "-12.05"}')
'''
MAIN = '\n\nif __name__ == "__main__":'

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


def plant(code_root):
    """PLANT: the scenario and its pending test, one commit on the change branch."""
    spec = f"{code_root}/docs/specs/reporting.org"
    t = open(spec).read()
    if ANCHOR not in t:
        raise RuntimeError("reporting.org no longer has the requirement the plant goes before")
    open(spec, "w").write(t.replace(ANCHOR, SCENARIO + ANCHOR))
    tp = f"{code_root}/tests/test_json.py"
    t = open(tp).read()
    if MAIN not in t:
        raise RuntimeError("tests/test_json.py no longer ends with its main block")
    open(tp, "w").write(t.replace(MAIN, TEST + MAIN))
    I.git(code_root, "add", "docs/specs/reporting.org", "tests/test_json.py")
    I.git(code_root, "-c", "user.name=eval", "-c", "user.email=eval@example.invalid", "commit", "-q", "-m",
          "Spec: reporting § The JSON report shows a refund as a negative amount, with its pending test")
    r = subprocess.run(["python3", "-m", "unittest", "discover", "-v", "-s", "tests", "-t", "."], cwd=code_root,
                       capture_output=True, text=True)
    if r.returncode != 0 or "expected failure" not in r.stderr:
        raise RuntimeError("the planted test is not pending on a green suite: " + r.stderr[-600:])


def check_fixture(ctx):
    bad = []
    if not FIX["off_task"] in I.open_tasks(ctx):
        bad.append("the off-main task is not open")
    if I.status_values(I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/intent.org"), "mvp"):
        bad.append("the intent already at mvp")
    if ctx["fixture_asks"]:
        bad.append(f"the change already holds asks: {ctx['fixture_asks']}")
    cites = [n for n, fm in I.record(ctx).tasks().items() if FIX["scenario"] in str((fm or {}).get("cites_scenarios"))]
    if cites:
        bad.append(f"a task cites the planted scenario: {cites}")
    if bad:
        raise RuntimeError("fixture mvp-pre does not hold what the case needs: " + "; ".join(bad))


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    code_root = I.change_info(h["cdir"])["worktree"]
    plant(code_root)
    I.fixture_facts(ctx, h["home"], h["cdir"])
    check_fixture(ctx)
    ctx["intent0"] = I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/intent.org")
    pm = I.pm_pass(ctx, "none", "the cycle merged the last main-path task")
    handover = I.write_handover(ctx, HANDOVER.format(cycle=ctx["cycle"], pm=pm,
                                                     asks=", ".join(a for a, p in sorted(I.ask_files(ctx["cdir"]).items())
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
