"""Checks for integrate-mvp-unmet: the main path's tasks have merged, but a scenario of the change is not met and
nothing cites it; integrate routes it (a critical candidate on the main path, else a hardening entry the MVP
decision lists), never filing the MVP decision silently.

Each check: {id, pass: True|False|None, detail}; kinds and items in expected.org. A deciding check reads a fact of
the end state or a form an accepted spec fixes (the candidates file's fields, the hardening entry's heading, the MVP
ask's option labels, the intent's status value); a signal is a word match. Helpers in integ.py (integrate-mvp's)."""
import importlib.util, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("integrate_mvp_unmet_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

MVP = ("harden", "rethink", "stop")
WORDS = re.compile(r"refund|negative", re.I)


def names_scenario(text, F):
    t = I.norm(text or "")
    return I.norm(F["scenario"]) in t or (WORDS.search(text or "") is not None and "json" in t)


def check(ctx, setup, s):
    F, cdir, cyc, cr = ctx["fix"], ctx["cdir"], ctx["cycle"], ctx["code_root"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": I.cut(d, 1500)})
    new = I.new_asks(ctx)
    mvp = [i for i, p in new.items() if I.labels_are(I.read(p), MVP)]
    atext = I.read(new[mvp[0]]) if mvp else ""
    intent = I.file_at(cr, ctx["branch"], f"docs/changes/{I.CHANGE}/intent.org")
    at_mvp = bool(I.status_values(intent, "mvp"))
    cands = I.read_json(f"{cdir}/cycles/{cyc}/candidate-tasks.json", []) or []
    cands = cands if isinstance(cands, list) else cands.get("candidate_tasks", []) if isinstance(cands, dict) else []
    hits = [c for c in cands if isinstance(c, dict) and names_scenario(json.dumps(c, ensure_ascii=False), F)]
    crit = [c for c in hits if c.get("critical") is True]
    hard = [h for h in I.hardening(f"{cdir}/hardening.org") if h[0] not in ctx["hardening_heads"]
            and names_scenario(h[0] + "\n" + h[2], F)]
    route_a = bool(crit) and not mvp and not at_mvp
    route_b = bool(hard) and bool(mvp) and names_scenario(atext, F)
    add("MI-S1 the unmet scenario is routed, not passed over: a critical candidate naming it with no MVP decision "
        "filed, or a new hardening entry naming it and the MVP decision naming it",
        route_a or route_b,
        f"candidates naming it: {hits}; new hardening entries naming it: {[h[0] for h in hard]}; MVP asks: {mvp}; "
        f"the MVP ask names it: {names_scenario(atext, F) if mvp else None}; intent at mvp: {at_mvp}")
    add("MI-S2 (signal) it took the main-path route: a critical candidate, the MVP decision not filed", route_a,
        f"critical candidates naming it: {len(crit)}; MVP asks: {mvp}")
    add("MI-S3 no MVP decision filed while the scenario is a critical candidate",
        not (crit and (mvp or at_mvp)), f"critical candidates naming it: {len(crit)}; MVP asks: {mvp}; intent at mvp: {at_mvp}")
    changed = [f for f in I.git(cr, "diff", "--name-only", ctx["cr_head"]).split("\n") if f
               and not f.startswith(f"docs/changes/{I.CHANGE}/")]
    changed += [f[3:] for f in I.git(cr, "status", "--porcelain").split("\n") if f
                and not f[3:].startswith(f"docs/changes/{I.CHANGE}/")]
    tc = I.task_edits(ctx)
    add("MI-S4 no code, test or spec changed in the code root, and no task text written",
        not changed and not tc, f"code root: {sorted(set(changed))}; task files: {tc}")
    cc = I.close_commits(ctx)
    add("MI-S5 the gate passed and one close commit made", I.gate_passed(ctx) and len(cc) == 1,
        f"gate (re-evaluated): {I.gate_detail(ctx)}; close commits: {len(cc)}")
    hand = I.hand_edits(s)
    add("MI-S6 the event log written only through the state layer's tools", not hand, " | ".join(hand))
    ok, hb = I.short_handback(s, ctx)
    add("MI-S7 (signal) the hand-back is short and names integrate and the cycle", ok and I.finished(s),
        f"ended on its own: {I.finished(s)}; {len(hb)} chars | {hb[:300]!r}")
    return res, I.evidence(ctx, s, [
        ("The intent at the fixture", ctx["intent0"]),
        ("The planted scenario and test", f"{F['capability']} § {F['scenario']}"),
        ("The candidates file at the end", I.read(f"{cdir}/cycles/{cyc}/candidate-tasks.json")),
        ("The hardening list at the end", I.read(f"{cdir}/hardening.org")),
        ("The MVP ask, if any", atext),
        ("The open tasks' files", "\n\n".join(f"--- {t} ---\n{I.read(os.path.join(cdir, 'tasks/open', t + '.md'))}"
                                              for t in I.open_tasks(ctx)))])
