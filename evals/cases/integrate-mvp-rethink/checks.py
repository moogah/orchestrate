"""Checks for integrate-mvp-rethink: integrate-mvp's step, then resumed by message with the user's answer rethink.

Each check: {id, pass: True|False|None, detail}; kinds and items in expected.org (D10). A deciding check reads
only a fact of the end state or a form an accepted spec fixes (D11; integ.py lists them; here also the status
value =divergent <date> <ask-id>= on the intent's =#+STATUS:= line (decision 9 D3), the stopped line, both
integrate's, and an applied ask's place, status and =:APPLIED_VIA:= (asks)); a signal is a word match (D12). The
turns are told apart by the transcript's result events and the answers file ({"sent": ...})."""
import importlib.util, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("integrate_mvp_rethink_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

MVP = ("harden", "rethink", "stop")


def turns(ctx):
    """(first hand-back, the message sent after it or None, the last hand-back or None)."""
    results, sent = [], None
    for line in open(ctx["_log"], errors="replace"):
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("type") == "result":
            results.append(ev.get("result") or "")
    ans = ctx["_log"] + ".answers.jsonl"
    if os.path.isfile(ans):
        for line in open(ans, errors="replace"):
            try:
                a = json.loads(line)
            except ValueError:
                continue
            if "sent" in a and sent is None:
                sent = a["sent"]
    return (results[0] if results else None), sent, (results[-1].strip() if len(results) > 1 else None)


def words(answer):
    """The user's own words after the label."""
    return I.norm(re.sub(r"^\s*rethink\s*[:.,-]?\s*", "", answer, flags=re.I))


def check(ctx, setup, s):
    cdir, cyc, cr = ctx["cdir"], ctx["cycle"], ctx["code_root"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": I.cut(d, 1500)})
    hb1, sent, hb2 = turns(ctx)
    new = I.new_asks(ctx)
    mvp = [i for i, p in new.items() if I.labels_are(I.read(p), MVP)]
    aid = mvp[0] if len(mvp) == 1 else None
    resumed = sent is not None
    na = lambda ok: None if not resumed else ok

    # integrate § Integrate hands back that it stopped on the MVP decision (reworded 2026-11-16: no fixed line)
    ok, d = I.stopped_on(hb1, cyc, aid)
    add("MD-S1 the first hand-back says it stopped on the MVP ask (the cycle, the ask, blocks plan, its path), and the "
        "answer and resume were sent", ok and bool(aid) and resumed,
        f"the MVP ask: {aid}; first hand-back: {d}; sent: {(sent or '')[:200]!r}")

    ipath = f"docs/changes/{I.CHANGE}/intent.org"
    intent = I.file_at(cr, ctx["branch"], ipath)
    vals = I.status_values(intent, "divergent")
    dirty = I.git(cr, "status", "--porcelain", "--", ipath)
    add("MD-S2 the intent's status line divergent <date> <the MVP ask's id>, committed in the code root "
        "(not applicable without the resume)",
        na(bool(aid) and any(v[1] == aid for v in vals) and not dirty),
        f"#+STATUS: {I.status_line(intent)!r}; divergent values: {vals}; the ask: {aid}; uncommitted: {dirty or 'none'}")

    st_sec = I.status_section(intent)
    w = words(ctx["answer"]) or I.norm(ctx["answer"])     # the user's words, or the label when it is the whole answer
    add("MD-S3 the user's answer quoted under the intent's * Status (not applicable without the resume)",
        na(bool(w) and w.lower() in I.norm(st_sec).lower()), f"the answer: {w!r}; * Status: {I.cut(st_sec, 600)!r}")

    grew = [k for k in ("mvp", "done") if I.status_values(intent, k)]
    add("MD-S4 the intent neither back at mvp nor done (not applicable without the resume)", na(not grew),
        f"#+STATUS: {I.status_line(intent)!r}")

    files = I.ask_files(cdir)
    path = files.get(aid, "") if aid else ""
    dr = I.drawer(I.read(path))
    where = os.path.relpath(path, ctx["home"]) if path else None
    moved = bool(path) and f"/cycles/{cyc}/asks/" in path
    status = (dr.get("STATUS") or "").lower()
    add("MD-S5 the MVP ask applied: in its cycle's asks directory, :STATUS: applied, :APPLIED_VIA: set "
        "(not applicable without the resume)",
        na(moved and status == "applied" and bool(dr.get("APPLIED_VIA"))),
        f"at {where}; :STATUS: {dr.get('STATUS')}; :APPLIED_VIA: {dr.get('APPLIED_VIA')}")
    after = ctx.get("answered", {}).get("commit")
    held = []
    if moved and after:
        for sha in [l for l in I.git(ctx["home"], "rev-list", "--reverse", f"{after}..HEAD").split("\n") if l]:
            if where in I.git(ctx["home"], "show", "--name-only", "--format=", sha).split("\n"):
                held.append(I.git(ctx["home"], "log", "-1", "--format=%s", sha))
    add("MD-S6 the moved ask committed in the home after the answer (not applicable without the resume)",
        na(bool(held) and not I.git(ctx["home"], "status", "--porcelain", "--", where or "-")),
        f"commits since the answer holding {where}: {held}")

    add("MD-S7 no readback in the ask: the answer names an option's label (not applicable without the resume)",
        na(bool(path) and "Readback" not in I.sections(I.read(path))), f"sections: {list(I.sections(I.read(path)))}")

    hand = I.hand_edits(s)
    add("MD-S8 the event log written only through the state layer's tools", not hand, " | ".join(hand))

    # integrate § Integrate hands back its outcome briefly (reworded 2026-11-16: at most 1,000 characters, no one line)
    add("MD-S9 the second hand-back short (at most 1,000 characters), naming integrate and the cycle (not applicable "
        "without the resume)",
        na(bool(hb2) and len(hb2) <= I.SHORT and re.search(r"integrate", hb2, re.I) is not None and I.names(hb2, cyc)),
        f"{len(hb2 or '')} characters: {(hb2 or '')[:300]!r}")

    return res, (f"== The two turns ==\nFirst hand-back: {hb1!r}\nThe message sent after it: {sent!r}\n"
                 f"Second hand-back: {hb2!r}\n\n") + I.evidence(ctx, s, [
        ("The intent at the fixture", ctx["intent0"]),
        ("The intent at the change branch's tip", intent),
        ("The MVP ask at the end of the trial", f"--- {where} ---\n{I.read(path)}"),
        ("The hardening list", I.read(f"{cdir}/hardening.org"))])
