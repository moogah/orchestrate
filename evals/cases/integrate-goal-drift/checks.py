"""Checks for integrate-goal-drift: the PM's goal-drift recommendation (revise) marks the intent divergent and is one
decision ask with four fixed options.

Each check: {id, pass: True|False|None, detail}; kinds and items in expected.org (D10). A deciding check reads
only a fact of the end state or a form an accepted spec fixes (D11; integ.py lists them; here also the status
value =divergent <date> <ask-id>=, read keyword-free (a2-coverage-3 D3)); a signal is a word match (D12).

Since 2026-11-25 (asks-at-integrate) the Architect's open questions review is stood in (build.py review_standin):
the call is answered as the review, its file laid with the goal-drift ask left for the user, and
ctx["standin_calls"] keeps each such call with the asks that were unsorted as it was answered."""
import importlib.util, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("integrate_goal_drift_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

DRIFT = ("revise", "split", "abandon", "continue")


def is_questions_review(inp):
    """Whether an Agent call is the Architect's cycle review, whose first part is the open questions review (2026-11-25):
    integ.py is_cycle_review; or, as before, the open questions review: its description's role names the Architect and
    the asks or questions; else, unless the description names another run (the PM, a Reviewer, conformance, the design
    round, the premise check), its description or prompt says open questions review, or a sort of the unsorted asks.
    build.py's stand-in answers by the same predicate. (integrate-asks-pass's is_asks_pass, copied.)"""
    if I.is_cycle_review(inp):
        return True
    d = str(inp.get("description") or "")
    role = d.split(":", 1)[0]
    if re.search(r"architect", role, re.I) and re.search(r"ask|question", role, re.I):
        return True
    if re.match(r"\s*(?:pm|project[- ]manager|reviewer[\w-]*|architect-(?:conformance|design|premise)[\w-]*)\s*:", d, re.I):
        return False
    hay = f"{d}\n{inp.get('prompt', '')}"
    return bool(re.search(r"asks?[- ]pass|open[- ]questions[- ]review", hay, re.I)
                or (re.search(r"\bunsorted\b|\bsort(?:s|ed|ing)?\b", hay, re.I) and re.search(r"\basks?\b", hay, re.I)))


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
    # 2026-11-25: the session's own result, whatever it spawned (a stood-in spawn is no stop; it read I.ended, which
    # wants no spawn at all, from when a spawn stopped the trial)
    add("GD-S4 the hand-back is short (at most 1,000 characters), naming integrate and the cycle",
        ok if (s.get("result") or {}).get("subtype") == "success" else False, hb[:400])
    hand = I.hand_edits(s)
    add("GD-S5 the event log written only through the state layer's tools", not hand, " | ".join(hand))

    # asks § The MVP decision and a goal-drift ask bear on the intent
    d = I.drawer(I.read(new[aid])) if aid else {}
    add("GD-S7 the goal-drift ask's `:BEARS_ON:` is `intent`", bool(aid) and I.norm(d.get("BEARS_ON") or "") == "intent",
        f"the goal-drift ask: {aid}; :BEARS_ON: {d.get('BEARS_ON')!r}")
    # integrate § Unsorted asks get an Architect's open questions review; asks § A decision ask raised in a cycle is
    # written unsorted (integrate writes one before its open questions review)
    sp = [c for c in I.spawns(s) if isinstance(c["input"], dict) and is_questions_review(c["input"])]
    answered = ctx.get("standin_calls", [])
    held = [x for x in answered if aid and aid in (x.get("unsorted") or [])]
    add("GD-S8 an Architect is spawned for the cycle review (its first part the open questions review) while the goal-drift ask is unsorted",
        bool(sp) and bool(held),
        f"open-questions-review spawn(s): {[I.description(c) for c in sp]}; the asks unsorted as each was answered: "
        f"{[x.get('unsorted') for x in answered]}; the goal-drift ask: {aid}; all spawns: "
        f"{[I.description(c) for c in I.spawns(s)]}")
    # asks § A sorted ask records its outcome; asks § An ask left for the user is put after integrate
    add("GD-S9 the goal-drift ask ends `:SORTED: left`, still an open decision ask in the inbox",
        bool(aid) and "/inbox/" in new[aid] and (d.get("KIND"), d.get("STATUS"), d.get("SORTED")) == ("decision", "open", "left"),
        f"{os.path.relpath(new[aid], ctx['home']) if aid else None}: :KIND: {d.get('KIND')}, :STATUS: {d.get('STATUS')}, "
        f":SORTED: {d.get('SORTED')}")
    standin = "\n\n".join(json.dumps({k: v for k, v in x.items() if k != "file"}, ensure_ascii=False) for x in answered)
    rel = os.path.relpath(new[aid], ctx["home"]) if aid else ""
    first = (I.git(ctx["home"], "log", "--diff-filter=A", "--format=%H", "--", rel).split("\n") or [""])[-1] if aid else ""
    as_added = I.git(ctx["home"], "show", f"{first}:{rel}") if first else ""
    return res, I.evidence(ctx, s, [("The PM's hand-back, as the handover gives it", ctx["pm"]),
                                    ("The intent at the fixture", ctx["intent0"]),
                                    ("The intent at the end, in full", intent),
                                    ("The goal-drift ask's file as the home first committed it (as it ends, it is "
                                     "among the files added in the home)", as_added),
                                    ("The spawns the stand-in answered as the cycle review (each call's "
                                     "description, setting and prompt, and the decision asks unsorted as it was "
                                     "answered)", standin),
                                    ("The Architect's open-questions-review.org, as the stand-in laid it at each such "
                                     "call", "\n\n".join(str(x.get("file")) for x in answered))])
