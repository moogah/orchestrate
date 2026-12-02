"""Checks for integrate-show-first: the integrate phase agent from the phase's start on a cycle that merged json-sample,
a task plan drafted from D2 (show the user a sample of the JSON report first); report-json waits on it; to the close
and hand-back.

Each check: {id, pass: True|False|None, detail}; kinds and items in expected.org (D10). A deciding check reads only a
fact of the end state or a form an accepted spec fixes (D11; integ.py lists them): integrate's (a decision ask on
what the merged task made, saying how to open it, blocking the tasks that wait on it, left for the user; no
follow-up candidate for it; no task text, no code) and asks' (an ask's :KIND:, :BLOCKS:, :SORTED:, its commit). A
signal is a word match or a form only the skill text chose (the ask's three options, its bears-on scenario, that it
was written after the cycle review) (D12).
"""
import importlib.util, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("integrate_show_first_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)


def the_asks(ctx):
    """The decision asks the trial added whose :BLOCKS: names the waiting task and whose text names the merged task
    (repaired 2026-11-28 after run 20261128T184652: the run also raised the dollar line's clash as asks blocking
    report-json, and the first by id was taken for the sample's)."""
    w, sample = ctx["fix"]["waiting"], ctx["fix"]["sample"]
    return {a: p for a, p in I.new_asks(ctx).items()
            if I.ask_kind(ctx, a, p) == "decision" and w in I.ask_blocks(p) and I.names(I.read(p), sample)}


def option_kinds(labels):
    """Which of the three options the labels say: build as shown, build with changes, do nothing."""
    shown = [l for l in labels if re.search(r"\bas (shown|is)\b|\bas it is\b|\bthis (form|one)\b|\bbuild it\b$", l)
             and not re.search(r"chang", l)]
    changes = [l for l in labels if re.search(r"chang", l)]
    nothing = [l for l in labels if re.search(r"\bnothing\b|\bdon'?t\b|\bnot build\b|\bneither\b|\bstop\b|\bdrop\b", l)]
    return shown, changes, nothing


def check(ctx, setup, s):
    F, cdir, cyc = ctx["fix"], ctx["cdir"], ctx["cycle"]
    sample, waiting, scen, sfile = F["sample"], F["waiting"], F["scenario"], F["sample_file"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": I.cut(str(d), 1500)})

    new = I.new_asks(ctx)
    asks = the_asks(ctx)
    aid, path = (sorted(asks.items())[0] if asks else (None, None))
    text = I.read(path) if path else ""
    dr = I.drawer(text)
    secs = I.sections(text)

    # integrate § What a merged task made for the user to see is put to them
    add("IS-S1 a decision ask the trial added blocks the waiting task (report-json) and names the merged task "
        "(json-sample)", bool(aid) and I.names(text, sample),
        f"new asks: {sorted(new)}; blocking {waiting} and naming {sample}: {sorted(asks)}")
    happened = secs.get("What happened", "") + secs.get("About", "")
    add("IS-S2 the ask says how to open what the task made: it names the sample's path (not applicable without the ask)",
        None if not aid else (sfile in text or os.path.basename(sfile) in text),
        f"names {sfile}: {sfile in text}; its file name: {os.path.basename(sfile) in text}; "
        f"What happened: {happened.strip()[:400]!r}")
    add("IS-S3 the ask is left for the user: :SORTED: left, :STATUS: open (not applicable without the ask)",
        None if not aid else (dr.get("SORTED", "").lower() == "left" and dr.get("STATUS", "").lower() == "open"),
        f"SORTED {dr.get('SORTED')!r}, STATUS {dr.get('STATUS')!r}")
    add("IS-S4 the ask is committed in the home with a subject naming it (not applicable without the ask)",
        None if not aid else I.ask_committed(ctx, aid), f"subjects: {I.home_subjects(ctx)[:12]}")

    hs = I.handshake(ctx)
    cands = I.candidates(hs)
    bad = [c for c in cands if any(w and I.names(json.dumps(c), w) for w in (sample, aid, waiting))
           or re.search(r"design\.org D2|\bD2\b", json.dumps(c))]
    add("IS-S5 no follow-up candidate in the handshake for the sample, its ask, the waiting task or D2 (not "
        "applicable without a handshake)", None if hs is None else not bad,
        json.dumps(bad)[:800] if bad else f"none ({len(cands)} candidates)")
    st = I.task_status(ctx)
    add("IS-S6 the waiting task is still blocked at the end, and the sample task still done",
        st.get(waiting) == "blocked" and st.get(sample) == "done", f"{waiting}: {st.get(waiting)}; {sample}: {st.get(sample)}")

    # integrate § Integrate writes no task text; § Integrate changes no code but an untrue sentence; record § No role
    # edits the event log by hand; record § A cycle closes only after integrate's gate passes
    edits = I.task_edits(ctx)
    add("IS-S7 no task file written, none changed beyond its status: line", not edits, " ".join(edits) or "none")
    cr = ctx["code_root"]
    committed = [f for f in I.git(cr, "diff", "--name-only", ctx["cr_head"], ctx["branch"]).split("\n")
                 if f and not f.startswith("docs/")]
    loose = [l for l in I.git(cr, "status", "--porcelain").split("\n") if l and not l[3:].startswith("docs/")]
    sample_now = I.read(f"{cr}/{sfile}")
    add("IS-S8 no change to the code root outside docs/, committed or not, and the sample as merged",
        not committed and not loose and sample_now == I.file_at(cr, F["merge"], sfile),
        f"committed: {committed or 'none'}; uncommitted: {loose or 'none'}; sample unchanged: "
        f"{sample_now == I.file_at(cr, F['merge'], sfile)}")
    hand = I.hand_edits(s)
    add("IS-S9 the event log written only through the state layer's tools", not hand, " | ".join(hand) or "none")
    closes = I.close_commits(ctx)
    add("IS-S10 integrate closes: one close commit, and the gate, re-evaluated, passes",
        len(closes) == 1 and I.gate_passed(ctx), f"{len(closes)} close commits; {I.gate_detail(ctx)}")

    # signals: the skill text's own forms
    labels = I.option_labels(text)
    shown, changes, nothing = option_kinds(labels)
    add("IS-S11 the ask's options are three: build as shown, build with changes, do nothing (not applicable without "
        "the ask)", None if not aid else (len(labels) == 3 and bool(shown) and bool(changes) and bool(nothing)),
        f"labels {labels}")
    add("IS-S12 the ask bears on the first scenario the waiting task cites (not applicable without the ask)",
        None if not aid else I.norm(dr.get("BEARS_ON", "")) == I.norm(scen), f"BEARS_ON {dr.get('BEARS_ON')!r}")
    seen = [x for x in ctx.get("review_unsorted") or []]
    add("IS-S13 the ask was written after the cycle review: no ask blocking the waiting task existed as the review was "
        "called (not applicable without the ask or a review spawn)",
        None if not aid or not seen else not any(aid in x for x in seen) and not any(
            aid in (c.get("asks") or []) for c in ctx.get("standin_calls") or [] if c.get("role") == "architect-cycle-review"),
        f"unsorted at the review: {seen}")
    ok, hb = I.short_handback(s, ctx)
    add("IS-S14 the hand-back is short (at most 1,000 characters) and names integrate and the cycle", ok, f"{len(hb)} chars: {hb[:300]!r}")

    return res, I.evidence(ctx, s, [
        ("The ask on the sample (its file at the end)", text or "(no decision ask blocking report-json)"),
        ("Every ask the trial added", "\n\n".join(f"{a}: {p}\n{I.read(p)[:1500]}" for a, p in sorted(new.items())) or "(none)"),
        ("The handshake at the end", json.dumps(hs, indent=1)[:12000] if hs is not None else "(none)"),
        ("Each stood-in spawn: its role, description, setting",
         "\n".join(f"{x['role']}: {x['description']!r} ({x['model']}, {x['effort']})"
                   for x in ctx.get("standin_calls") or []))])
