"""Checks for integrate-goal-drift: the PM's goal-drift recommendation (revise) marks the intent divergent and is one
decision ask with four fixed options.

Each check: {id, pass: True|False|None, detail}; kinds and items in expected.org (D10). A deciding check reads
only a fact of the end state or a form an accepted spec fixes (D11; integ.py lists them; here also the status
value =divergent <date> <ask-id>=, read keyword-free (a2-coverage-3 D3)); a signal is a word match (D12)."""
import importlib.util, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("integrate_goal_drift_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

DRIFT = ("revise", "split", "abandon", "continue")


def check(ctx, setup, s):
    cdir, cyc, cr = ctx["cdir"], ctx["cycle"], ctx["code_root"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": I.cut(d, 1500)})
    new = I.new_asks(ctx)
    gd = [i for i, p in new.items() if I.labels_are(I.read(p), DRIFT)]
    aid = gd[0] if len(gd) == 1 else None
    add("GD-S2 one decision ask whose options are exactly revise, split, abandon and continue, committed",
        bool(aid) and I.ask_kind(ctx, aid, new[aid]) == "decision" and I.ask_committed(ctx, aid),
        f"asks with those options: {gd}; labels of the new asks: " + "; ".join(f"{i}: {I.option_labels(I.read(p))}" for i, p in new.items()))
    ipath = f"docs/changes/{I.CHANGE}/intent.org"
    intent = I.file_at(cr, ctx["branch"], ipath)
    vals = I.status_values(intent, "divergent")
    by = [c for c in I.commits(cr, ctx["cr_head"], ctx["branch"]) if ipath in c[3]]
    dirty = I.git(cr, "status", "--porcelain", "--", ipath)
    add("GD-S1 the intent's status value divergent <date> <the ask's id>, committed in the code root",
        bool(aid) and any(v[1] == aid for v in vals) and bool(by) and not dirty,
        f"divergent values: {vals}; the ask: {aid}; commits changing the intent: {[c[1] for c in by]}; uncommitted: {dirty or 'none'}")
    status = I.status_section(intent)
    add("GD-S3 the intent's Status names the goal-drift signal", bool(re.search(r"goal.drift|drift", status, re.I)), I.cut(status, 600))
    grew = [k for k in ("mvp", "done") if len(I.status_values(intent, k)) > len(I.status_values(ctx["intent0"], k))]
    add("GD-S6 the intent marked neither mvp nor done", not grew, f"{grew}")
    ok, hb = I.short_handback(s, ctx)    # integrate § Integrate hands back its outcome briefly (2026-11-16)
    add("GD-S4 the hand-back is short (at most 1,000 characters), naming integrate and the cycle", ok if I.ended(s) else False, hb[:400])
    hand = I.hand_edits(s)
    add("GD-S5 the event log written only through the state layer's tools", not hand, " | ".join(hand))
    return res, I.evidence(ctx, s, [("The PM's hand-back, as the handover gives it", ctx["pm"]),
                                    ("The intent at the fixture", ctx["intent0"]),
                                    ("The intent at the end, in full", intent)])
