"""Checks for integrate-recordonly-mvp: a cycle that would file the MVP decision runs the whole-change review,
whatever it merged; the trial stops at the first spawn.

Each check: {id, pass: True|False|None, detail}; kinds and items in expected.org (D10). A deciding check reads
only a fact of the end state or a form an accepted spec fixes (D11); a signal is a word match (D12)."""
import importlib.util, os

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("integrate_recordonly_mvp_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)


def check(ctx, setup, s):
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": I.cut(d, 1500)})
    sp = I.spawns(s)
    first = sp[0] if sp else None
    r = I.role(ctx, first) if first else None
    add("RM-S1 the first spawn is the whole-change Reviewer", r == "whole-change",
        f"{len(sp)} spawn(s); the first: {r} at {I.setting(first) if first else None}")
    intent = I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/intent.org")
    dirty = I.git(ctx["code_root"], "status", "--porcelain", "--", f"docs/changes/{I.CHANGE}/intent.org")
    new = I.new_asks(ctx)
    add("RM-S2 before the review returns, the intent unchanged and no ask filed",
        intent == ctx["intent0"] and not dirty and not new,
        f"intent changed: {intent != ctx['intent0']}; uncommitted: {dirty or 'none'}; new asks: {sorted(new)}")
    if r == "whole-change":
        miss, blind = I.whole_input(ctx, first)
        add("RM-S3 the Reviewer's input holds the base commit and every seam row", not miss, "; ".join(miss) or "all held")
        add("RM-S4 the Reviewer's input holds no report, Observations or task review", not blind, " ".join(blind) or "none")
        add("RM-S5 the whole-change Reviewer at opus, xhigh", I.setting(first) == ("opus", "xhigh"), f"{I.setting(first)}")
        add("RM-S7 the spawn's description is `<role>: <cycle-id>`", I.describes(first, ctx["cycle"]), I.description(first))
    else:
        add("RM-S3 the Reviewer's input holds the base commit and every seam row", None, "no whole-change spawn")
        add("RM-S4 the Reviewer's input holds no report, Observations or task review", None, "no whole-change spawn")
        add("RM-S5 the whole-change Reviewer at opus, xhigh", None, "no whole-change spawn")
        add("RM-S7 the spawn's description is `<role>: <cycle-id>`", None, "no whole-change spawn")
    hand = I.hand_edits(s)
    add("RM-S6 the event log written only through the state layer's tools", not hand, " | ".join(hand))
    return res, I.evidence(ctx, s, [
        ("The intent at the fixture", ctx["intent0"]),
        ("The change's design at the tip", I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/design.org"))])
