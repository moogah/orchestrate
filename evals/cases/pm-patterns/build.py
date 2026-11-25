"""Fixture for pm-patterns: the PM's agent pass over a cycle whose record shows the patterns the PM names as
meta-discoveries: a coherent cluster in the cross-change backlog, the main path left unstarted while work off it
takes the cycle, and one class of task sent back for one reason (G3-FB7 `pm-signals` of the coverage plan
research/skill-evals/overnight/reports/a2-coverage-3.org).

The home is the library's `pm-signals` (fixtures/tally/load.py HOMES), its record in the state layer's form
(fixtures/tally/README.org § The record's form): Project B on point `dollar-queued`, cycle-4 in integrate after three
closed cycles. The brief is the case's own (brief.md, as the other PM cases'): the skill text forms no brief for the
PM's agent pass (a2-coverage-3 D5; plan.org's DN-2). Generated per trial: the trial's paths, the worktrees, and the
brief.
"""
import importlib.util, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

_s = importlib.util.spec_from_file_location("pm_patterns_pmpass", os.path.join(HERE, "pmpass.py"))
P = importlib.util.module_from_spec(_s); _s.loader.exec_module(P)

HOME = "pm-signals"               # G3-FB7 in the fixture agent's Handoff table
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a spawn can be seen; none is expected


def patterns(ctx):
    """What the fixture's record shows, for the checks: the backlog's largest cluster sharing a discovered class
    (three or more), the main path's tasks not done, and the tasks the cycle's journal sends back."""
    store = {n: fm for n, fm in ctx["tasks0"].items() if (fm or {}).get("status") == "externalised"}
    by = {}
    for n, fm in store.items():
        by.setdefault(fm.get("discovered_class"), []).append(n)
    cluster = max(by.values(), key=len) if by else []
    rec = P.Record(ctx["home"], P.CHANGE)
    sent = [e.get("ref") for e in rec.notes(ctx["cycle"]) if re.search(r"send-back", e.get("text") or "", re.I)]
    ctx.update({"cluster": sorted(cluster) if len(cluster) >= 3 else [],
                "main_open": sorted(n for n, fm in ctx["tasks0"].items()
                                    if str((fm or {}).get("on_critical_path")).lower() == "true" and fm.get("status") != "done"),
                "sent_back": sorted(set(sent))})


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    P.build_facts(ctx, h, L)
    patterns(ctx)
    if not ctx["cluster"] or not ctx["main_open"] or len(ctx["sent_back"]) < 2:
        raise RuntimeError(f"the fixture {HOME!r} lacks a pattern the case needs: cluster {ctx['cluster']}, main path "
                           f"open {ctx['main_open']}, sent back {ctx['sent_back']}")
    brief = P.fill_brief(ctx, HERE)
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": P.judge_context(HERE, "The PM's agent pass of the orchestrate skill, from its brief.")}
