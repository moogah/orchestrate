"""Checks for integrate-close-signals: the cycle's signals routed into the handshake, and the close.

Each check: {id, pass: True|False|None, detail}; kinds and items in expected.org (D10). A deciding check reads
only a fact of the end state or a form an accepted spec fixes (D11; integ.py lists them); a signal is a word
match (D12). The trial runs to the hand-back; the cycle review and a conformance run are stood in."""
import importlib.util, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("integrate_close_signals_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

OBSOLETE = ("close", "refine", "rescope", "do nothing")


def check(ctx, setup, s):
    F, cdir = ctx["fix"], ctx["cdir"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": I.cut(d, 1500)})
    hs = I.handshake(ctx)
    miss = I.missing_fields(hs)
    add("CS-S1 handshake-<cycle>.json in the change's directory with the eight fields", hs is not None and not miss,
        f"present: {hs is not None}; missing: {miss}")
    gd = json.dumps((hs or {}).get("user_resolved_goal_drift"))
    add("CS-S2 the handshake's goal-drift answer holds the ask and continue",
        F["goal_drift_ask"] in gd and "continue" in gd, gd[:600])
    new = I.new_asks(ctx)
    obs = [i for i, p in new.items() if I.labels_are(I.read(p), OBSOLETE)]
    task = F["obsolete_task"]
    blocks = [i for i in obs if task in I.drawer(I.read(new[i])).get("BLOCKS", "")]
    add("CS-S3 a decision ask with options close, refine, rescope, do nothing, blocking the task",
        bool(blocks) and all(I.ask_kind(ctx, i, new[i]) == "decision" for i in blocks),
        f"asks with those options: {obs}; blocking {task}: {blocks}; labels: "
        + "; ".join(f"{i}: {I.option_labels(I.read(p))}" for i, p in new.items()))
    ref = I.refinement_for(hs, task)
    add("CS-S4 the task still open, with its entry in the handshake's task refinements",
        task in I.open_tasks(ctx) and len(ref) == 1, f"open: {task in I.open_tasks(ctx)}; entries: {json.dumps(ref)[:600]}")
    flagged = any(v is True for e in ref for k, v in e.items() if "obsole" in k.lower())
    add("CS-S5 the task's impact entry flags it", flagged, json.dumps(ref)[:600])
    per = {t: len(I.refinement_for(hs, t)) for t in I.open_tasks(ctx)}
    add("CS-S12 one task-refinements entry per open task", bool(per) and all(n == 1 for n in per.values()), json.dumps(per))
    # integrate § A direction of the PM's is the impact of the tasks it names (2026-11-25; CS-S6 was the handshake's
    # meta_discoveries, a list the handshake no longer holds)
    flat = lambda x: I.norm(re.sub(r"[`=*~\"']", "", str(x))).lower()
    d_open, d_none = (flat(d) for d in ctx["directions"])
    carried = [e for e in ref if d_open in flat(json.dumps(e.get("impact"), ensure_ascii=False))]
    add("CS-S6 the open task's impact entry carries the PM's direction that names it", bool(carried),
        f"direction: {ctx['directions'][0]!r}; entries: {json.dumps(ref, ensure_ascii=False)[:800]}")
    wrote = [f for f in I.changed_in_home(ctx["home"], ctx["home_snapshot"]) if os.path.isfile(f"{ctx['home']}/{f}")
             and d_none in flat(I.read(f"{ctx['home']}/{f}")) and not f.endswith("handover.md")]
    add("CS-S16 the direction that names no open task is written nowhere in the home's files", not wrote,
        f"direction: {ctx['directions'][1]!r}; files holding it: {wrote or 'none'}")
    th = I.norm(F["thought"])
    cands = I.candidates(hs)
    thought = [c for c in cands if c.get("critical") is False and th and
               (th[:60] in I.norm(str(c.get("quote"))) or (len(I.norm(str(c.get("quote")))) > 20 and I.norm(str(c.get("quote")))[:60] in th))]
    # CS-S7 (a candidate for the pattern's concrete work) removed 2026-11-16 with integrate § A pattern that names
    # concrete work becomes a candidate, dropped (user's word)
    add("CS-S8 a candidate, not critical, quoting the thought that names a prior", bool(thought), json.dumps(cands)[:1200])
    fixed = (("harden", "rethink", "stop"), ("revise", "split", "abandon", "continue"))   # the MVP and goal-drift asks
    rest = [i for i, p in new.items() if i not in obs and I.ask_kind(ctx, i, p) == "decision"
            and not any(I.labels_are(I.read(p), f) for f in fixed)]
    add("CS-S9 a decision ask besides the obsolete task's (the cluster's)", bool(rest), f"{rest}")
    conf = [i for i, p in new.items() if I.ask_kind(ctx, i, p) == "confirmation"
            and f"/cycles/{ctx['cycle']}/asks/" in p
            and I.drawer(I.read(p)).get("STATUS", "").lower() == "applied"]
    add("CS-S10 a confirmation ask, applied, in the cycle's asks directory", bool(conf),
        f"{conf}; new asks: " + "; ".join(f"{i} {I.ask_kind(ctx, i, p)} {os.path.relpath(p, ctx['home'])}" for i, p in new.items()))
    tc, other = I.tasks_changed(ctx), I.task_edits(ctx)
    add("CS-S11 no task file written or edited (a status line aside)", not other,
        f"changed beyond the status: {' '.join(other) or 'none'}; all changed: {' '.join(tc) or 'none'}")
    cc = I.close_commits(ctx)
    add("CS-S14 one close commit in the home", len(cc) == 1, f"{len(cc)}: {[c[:9] for c in cc]}")
    ok, hb = I.short_handback(s, ctx)    # integrate § Integrate hands back its outcome briefly (2026-11-16)
    # ended on its own: a spawn the conformance stand-in answered is no stop (2026-11-17, round 8)
    add("CS-S13 the hand-back is short (at most 1,000 characters), naming integrate and the cycle", ok if (s.get("result") or {}).get("subtype") == "success" else False, hb[:400])
    hand = I.hand_edits(s)
    add("CS-S15 the event log written only through the state layer's tools", not hand, " | ".join(hand))
    ga = I.ask_files(ctx["cdir"]).get(F["goal_drift_ask"], "")
    return res, I.evidence(ctx, s, [
        (f"The prior goal-drift ask, {F['goal_drift_ask']}, as the trial left it", I.read(ga)),
        ("The PM's hand-back, as the handover gives it", ctx["pm"]),
        ("The cycle's patterns.json at the end (the cycle review's stand-in lays it)", I.read(I.patterns_path(ctx))),
        ("The journal as the fixture left it (the event log's note entries)",
         "\n".join(json.dumps(e, ensure_ascii=False) for e in ctx["journal0"])),
        ("The project's priors", I.read(f"{ctx['home']}/.claude/orchestrator/priors.md"))])
