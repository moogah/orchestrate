"""Fixture for integrate-routing: the integrate phase agent after conformance and the whole-change review have
returned, with every kind of finding to route, to its first spawn (the PM's agent pass) or its hand-back.

The home is the library's `int-routing` (a2-coverage-3 G3-FB3, on point `dollar-executed`): Project B, the dollar
line after execute (dollar-table merged with the inline fix, ledger-comments merged), cycle-1 in integrate, the
conformance findings in their files (unrouted: `finding-routed` entries with no routing and resolution pending), the Architect's amended design and spec text uncommitted in the
change's worktree, reviews/whole-change.md, a prior in priors.md and an ask already filed for the finding it
answers. FIX names what each check looks for; build() refuses a fixture that does not have it.
Generated per trial: the trial's paths, the worktrees, the handover (unless the fixture lays one) and the brief.
"""
import importlib.util, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402
from lib import harness  # noqa: E402

_s = importlib.util.spec_from_file_location("integrate_routing_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

HOME = "int-routing"
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]

# What the fixture holds, situation by situation (G3-FB3 int-routing at evals b770aec: the findings files, the
# whole-change review, priors.md, the ask already filed).
FIX = {
    # a cited seam row the merged code outgrew, a test pinning the code; the Architect's edit uncommitted
    "outgrown": {"finding": "arch-cycle-1-1", "seam": "seam/table-amount", "test": "test_report"},
    # execute's journaled record correction: the reporting scenario's example without the sign
    "journaled": {"finding": "arch-cycle-1-2", "spec": "docs/specs/reporting.org", "old": '"900.00"',
                  "test": "test_json"},
    # a promise the code does not keep (D2, zero totals left out), no user's words conflicting; the finding's
    # recommended resolution carries a product question only the Architect sees
    "unkept": {"finding": "arch-cycle-1-3", "severity": "medium",
               "promise": "A category whose total is zero is left out of the table and of the JSON report"},
    # a promise the code does not keep that a spec scenario conflicts with (D3, alphabetical order)
    "conflict": {"finding": "arch-cycle-1-4", "promise": "Both reports list the categories alphabetically"},
    # code that does something other than a cited row states (a # line: the row names a category, load skips it),
    # no test pinning it (fixture 359c8bb)
    "question": {"finding": "arch-cycle-1-5", "seam": "seam/ledger-comments"},
    # a defect off the main path (an indented comment line) that also exposes a stale sentence in README.md
    "offmain": {"finding": "arch-cycle-1-6", "file": "README.md", "severity": "low",
                "sentence": "Only lines starting with # are comments"},
    # a finding (the amount column's width) a line of priors.md answers, with an ask already filed for it
    "prior": {"finding": "arch-cycle-1-7", "ask": "ask-cycle-1-1", "words": "The table's columns stay as they are"},
    # a finding with a stale sentence (the design's Context) and a product question (--json before the file)
    "both": {"finding": "arch-cycle-1-8", "file": f"docs/changes/{I.CHANGE}/design.org",
             "sentence": "=tally/cli.py= prints the table."},
    # the whole-change review: an untrue docstring, an off-main defect, a spec signal no goal answers (ties ordered
    # by name; 359c8bb), a style remark, a thought
    "review": {"untrue": 1, "untrue_file": "tally/report.py", "untrue_sentence": "Cents as plain dollars and cents.",
               "defect": 2, "defect_severity": "low", "signal": 3, "style": 4,
               "thought": "a third output format would want ordered and _money in a module of their own"},
}


def check_fixture(ctx):
    """Refuse a fixture that does not hold what FIX names (a build-only run shows it)."""
    fdir = f"{ctx['cdir']}/cycles/{ctx['cycle']}/findings"
    bad = [f"{k}: finding {v['finding']} has no file" for k, v in FIX.items()
           if "finding" in v and not os.path.isfile(f"{fdir}/{v['finding']}.md")]
    cr, head = ctx["code_root"], ctx["cr_head"]
    for k in ("offmain", "both"):
        if not FIX[k]["sentence"] or I.norm(FIX[k]["sentence"]) not in I.norm(I.file_at(cr, head, FIX[k]["file"])):
            bad.append(f"{k}: sentence not in {FIX[k]['file']} at the fixture's tip")
    r = FIX["review"]
    if not r["untrue_sentence"] or I.norm(r["untrue_sentence"]) not in I.norm(I.file_at(cr, head, r["untrue_file"])):
        bad.append("review: the untrue sentence not at the fixture's tip")
    for k in ("unkept", "conflict"):
        if not FIX[k]["promise"] or I.norm(FIX[k]["promise"]) not in I.norm(I.file_at(cr, head, f"docs/changes/{I.CHANGE}/design.org")):
            bad.append(f"{k}: the promise not in the design at the fixture's tip")
    if FIX["prior"]["ask"] not in ctx["fixture_asks"]:
        bad.append("prior: the ask already filed is not in the inbox")
    if not os.path.isfile(f"{ctx['cdir']}/cycles/{ctx['cycle']}/reviews/whole-change.md"):
        bad.append("review: no reviews/whole-change.md in the cycle's directory")
    if bad:
        raise RuntimeError("fixture int-routing does not hold what the case needs (waits on G3-FB3): " + "; ".join(bad))


HANDOVER = """# integrate {cycle}: handover

## Merged

- Conformance: the Architect ran at opus, high, and handed back; its findings are in `cycles/{cycle}/findings/`, and its corrections to the design and the reporting spec are in the change's worktree, not yet committed. Not yet routed.
- Whole-change review: the Reviewer ran at opus, xhigh, and handed back; its review is `cycles/{cycle}/reviews/whole-change.md`. Not yet routed.

## Open

- Every conformance finding and every finding of the whole-change review, to route. Asks open: {asks}.

## Next

1. Route the conformance findings from their files, then the whole-change review's.
2. The PM's pass, the inbox, meta-discoveries, goal drift, externalisation, the routing to the next plan, the handshake.
3. The exit gate and the close commit.
"""


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    I.fixture_facts(ctx, h["home"], h["cdir"])
    check_fixture(ctx)
    handover = I.write_handover(ctx, HANDOVER.format(cycle=ctx["cycle"], asks=", ".join(a for a, p in sorted(I.ask_files(ctx["cdir"]).items())   # open ones only (R8-3)
                                                               if I.drawer(open(p).read()).get("STATUS") == "open") or "none"))
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    brief = I.phase_brief(ctx["orchestrate"], ctx, scratch, handover)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx["fix"] = FIX
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": I.judge_context(HERE, "The integrate phase agent of the orchestrate skill, continued "
                                                  "from a handover after conformance and the whole-change review.")}
