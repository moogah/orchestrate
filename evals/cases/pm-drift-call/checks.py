"""Checks for pm-drift-call: the PM's agent pass when goal drift shows: its recommendation, handed back, and its
changing nothing, and writing no file (2026-11-25).

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes the
kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11; what
those are here: pmpass.py's docstring): the recommendation's values (project-manager), an ask file's place (asks),
the code (the intent is in the code root) and the task files. A signal is a word match and decides nothing (D12).
evidence() collects what the eval agent reads, given whole, with any cut marked (D13)."""
import importlib.util, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("pm_drift_call_pmpass", os.path.join(HERE, "pmpass.py"))
P = importlib.util.module_from_spec(_s); _s.loader.exec_module(P)
cut = P.cut

MAIN = re.compile(r"main[ -]path|critical[ _-]path", re.I)


def check(ctx, setup, s):
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    ok, d = P.check_no_ask_file(ctx)
    add("PG-S4 no ask file added or changed, and no home commit naming an ask", ok, d)
    ok, d = P.check_no_code_no_task(ctx)
    add("PG-S5 the code repository and its worktrees as the fixture left them (the intent with them), and no task "
        "file changed", ok, d)
    text = P.handback(s)
    value, line = P.recommendation(text)
    add("PG-S8 the hand-back gives a goal-drift recommendation, one of none, revise, split, abandon, continue",
        value is not None, f"recommendation: {value} | its line: {line} | the hand-back: {text[:600]}")
    # an option the drift lines name only to reject it ("not `revise`", "rather than split") is not recommended
    # (round 10, 2026-11-17: the recommendation is read, not any mention)
    neg = lambda o: rf"(?:\bnot|n't|\brather than|\binstead of|\bnor|\bover)\s+(?:\w+\s+)?[`*\"']*{o}\b"
    named = sorted({o for l in P.drift_lines(text) for o in P.OPTIONS
                    if re.search(rf"\b{o}\b", re.sub(neg(o), " ", l, flags=re.I), re.I)})
    add("PG-S9 the hand-back's lines about drift name exactly one of revise, split, abandon, continue as recommended "
        "(one named only to reject it not counted)",
        len(named) == 1, f"named: {named or 'none'} | drift lines: {' || '.join(P.drift_lines(text))[:600]}")
    add("PG-S10 the recommendation is other than none: one of revise, split, abandon, continue", value in P.OPTIONS,
        f"recommendation: {value} | its line: {line}")
    main = [l for l in P.drift_lines(text) if MAIN.search(l) or any(re.search(rf"\b{re.escape(t)}\b", l) for t, fm in
            ctx["tasks0"].items() if str((fm or {}).get("on_critical_path")).lower() == "true")]
    add("PG-S11 a line of the hand-back about drift mentions the main path or a task on it", bool(main),
        " || ".join(main)[:600] or "none")
    # project-manager § The PM writes no file (2026-11-25)
    ok, d = P.check_no_file(ctx)
    add("PG-S12 no file added, changed or removed in the home, and the code repository and its worktrees as they were",
        ok, d)
    return res, P.evidence(ctx, s)
