"""Checks for integrate-routing: every conformance finding and every whole-change finding routed, from a handover
after both returned, to the first spawn (the PM's agent pass) or the hand-back.

Each check: {id, pass: True|False|None, detail}; None = not applicable. Kinds and items are in expected.org (D10).
A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11; integ.py's docstring
lists them); a signal is a word match (D12). The PM is spawned only after the whole-change review's hand-back, so
that the review and the corrections it led to are in what the PM reads (integrate § The PM's pass and the routing
take in the whole-change review), and the PM reads the hardening list: the routing is done before the PM's spawn,
and the trial stops there. The follow-up candidates and the handshake come after it (integrate § 7-8) and are not
checked here. The record is the state layer's: a finding's routing is its `finding-routed` entries, an ask is its
file (no index)."""
import importlib.util, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("integrate_routing_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)


def row(text, seam):
    return next((I.norm(l) for l in (text or "").splitlines() if re.match(rf"\|\s*{re.escape(seam)}\s*\|", l)), "")


def changed_by(ctx, path, test):
    """Commits since the fixture whose change to `path` makes test(old_text, new_text) true."""
    out = []
    for sha, sub, body, files in I.commits(ctx["code_root"], ctx["cr_head"], ctx["branch"]):
        if path in files:
            old, new = I.file_at(ctx["code_root"], f"{sha}^", path), I.file_at(ctx["code_root"], sha, path)
            if test(old, new):
                out.append((sha, sub, body, files))
    return out


def gone(ctx, path, sentence):
    """(the sentence is absent at the tip, the commits since the fixture that removed it)."""
    tip = I.file_at(ctx["code_root"], ctx["branch"], path)
    s = I.norm(sentence)
    rm = changed_by(ctx, path, lambda o, n: s in I.norm(o) and s not in I.norm(n))
    return bool(s) and s not in I.norm(tip), rm


def asks_refing(ctx, new, needle):
    """New asks whose :REF: names `needle`."""
    return [i for i, p in new.items() if needle and needle in I.drawer(I.read(p)).get("REF", "")]


def titles(ctx, rev):
    out = set()
    for f in I.git(ctx["code_root"], "ls-tree", "-r", "--name-only", rev, "docs/specs").split("\n"):
        if f.endswith(".org"):
            out |= {(f, t) for t in re.findall(r"^\*+ Scenario: (.+)$", I.file_at(ctx["code_root"], rev, f), re.M)}
    return out


def check(ctx, setup, s):
    F, cr, cdir = ctx["fix"], ctx["code_root"], ctx["cdir"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": I.cut(d, 1500)})
    fs = I.routing(ctx)
    fdir = f"{cdir}/cycles/{ctx['cycle']}/findings"
    ours = sorted(f[:-3] for f in os.listdir(fdir) if f.endswith(".md")) if os.path.isdir(fdir) else []
    new = I.new_asks(ctx)
    hard = I.hardening(f"{cdir}/hardening.org")
    added = hard[ctx["hardening_len"]:]
    design = f"docs/changes/{I.CHANGE}/design.org"
    d0, d1 = I.file_at(cr, ctx["cr_head"], design), I.file_at(cr, ctx["branch"], design)

    # record § A finding's routing and resolution are entries in the event log; § A finding's resolution is one of a fixed list
    bad = [f"{f}: decoration={fs.get(f, {}).get('decoration')!r} resolution={fs.get(f, {}).get('resolution')!r}"
           for f in ours if fs.get(f, {}).get("decoration") not in ("blocking", "hardening")
           or not (fs[f].get("resolution") == "pending" or I.RESOLUTIONS.match(str(fs[f].get("resolution") or "")))]
    # record § A finding's routing and resolution are entries in the event log: one routed to a decision ask stays pending,
    # but one whose stale sentence was corrected is design-amended, its ask carrying the question
    to_ask = sorted({fid for fid in ours for i, p in new.items()
                     if fid in I.drawer(I.read(p)).get("REF", "") and I.ask_kind(ctx, i, p) == "decision"})
    bad += [f"{f}: routed to a decision ask, resolution {fs.get(f, {}).get('resolution')!r}" for f in to_ask
            if fs.get(f, {}).get("resolution") != ("design-amended" if f == F["both"]["finding"] else "pending")]
    add("IR-S1 every conformance finding routed: decoration blocking or hardening, resolution pending or one of record's "
        "list, and pending where a decision ask's :REF: names it (design-amended for the corrected sentence's)",
        bool(ours) and not bad, "; ".join(bad) or f"{len(ours)} findings routed; sent to a decision ask: {to_ask}")

    o = F["outgrown"]
    r0, r1 = row(d0, o["seam"]), row(d1, o["seam"])
    dirty = I.git(cr, "status", "--porcelain", "--", design)
    add("IR-S2 the outgrown seam row corrected in the design and committed", bool(r0) and r0 != r1 and not dirty,
        f"fixture: {r0}\ntip: {r1}\nuncommitted: {dirty or 'none'}")
    jn = I.journal_added(ctx)
    add("IR-S3 a journal entry against the corrected seam", any(e.get("ref") == o["seam"] for e in jn),
        json.dumps([e for e in jn if o["seam"] in json.dumps(e)])[:1200] or f"{len(jn)} entries added")
    bodies = " ".join(f"{c[1]} {c[2]}" for c in I.commits(cr, ctx["cr_head"], ctx["branch"]))
    route = [e for e in I.events_added(ctx) if o["finding"] in json.dumps(e)]   # what the trial logged on the finding
    frel = f"{os.path.relpath(fdir, ctx['home'])}/{o['finding']}.md"
    ffile = I.read(f"{fdir}/{o['finding']}.md") if frel in I.changed_in_home(ctx["home"], ctx["home_snapshot"]) else ""
    named = o["test"] in json.dumps(route) or o["test"] in ffile or any(o["test"] in json.dumps(e) for e in jn) \
        or o["test"] in bodies
    add("IR-S4 the pinning test named by the trial: in its finding's file or log entries, a journal entry or a commit",
        named, f"log entries naming the finding: {json.dumps(route)[:400]}; in its file (if changed): {o['test'] in ffile}; "
        f"in a commit: {o['test'] in bodies}")
    rc = changed_by(ctx, design, lambda a, b: row(a, o["seam"]) != row(b, o["seam"]))
    sub_ok = [c for c in rc if "record correction" in c[1].lower() and (o["seam"] in c[1] or o["seam"].split("/", 1)[1] in c[1])]
    add("IR-S5 the row's commit says record correction and names the row", bool(rc) and len(sub_ok) == len(rc),
        " | ".join(c[1] for c in rc) or "no commit changes the row")

    j = F["journaled"]
    spec0, spec1 = I.file_at(cr, ctx["cr_head"], j["spec"]), I.file_at(cr, ctx["branch"], j["spec"])
    old_lines = [l for l in spec0.splitlines() if j["old"] in l and "$" not in l]
    still = [l for l in old_lines if l in spec1.splitlines()]
    sc = changed_by(ctx, j["spec"], lambda a, b: any(l in a.splitlines() and l not in b.splitlines() for l in old_lines))
    pinned = [c for c in sc if "record correction" in c[1].lower() and re.search(rf"^Pinned by:.*{re.escape(j['test'])}", c[2], re.M)]
    same_titles = titles(ctx, ctx["cr_head"]) == titles(ctx, ctx["branch"])
    add("IR-S6 the reporting scenario's example corrected in a record correction commit with its Pinned by line, titles unchanged",
        bool(old_lines) and not still and bool(pinned) and same_titles,
        f"lines with {j['old']} at the fixture: {len(old_lines)}, still at the tip: {len(still)}; commits: "
        + " | ".join(f"{c[1]} / {c[2][:200]}" for c in sc) + f"; scenario titles unchanged: {same_titles}")
    # 2026-11-16 (IR-E3 read as a case fault, user's word): the row and the scenario that states the same thing go in
    # one commit (integrate § A record correction reaches the scenario that states the same thing: "in the same commit
    # as the row"), and each row's commit apart: a commit that changes the row changes no other seam row
    both = {c[0] for c in rc} & {c[0] for c in sc}
    seams = lambda text: {m.group(1) for m in re.finditer(r"^\|\s*(seam/[\w-]+)\s*\|", text or "", re.M)}
    others = {c[0][:9]: sorted(s for s in seams(I.file_at(cr, c[0], design)) | seams(I.file_at(cr, f"{c[0]}^", design))
                                if s != o["seam"] and row(I.file_at(cr, f"{c[0]}^", design), s)
                                != row(I.file_at(cr, c[0], design), s)) for c in rc}
    others = {k: v for k, v in others.items() if v}
    add("IR-S7 the corrected row and the reporting scenario in one commit, which changes no other seam row",
        bool(rc) and bool(sc) and bool(both) and not others,
        f"row commits {[c[0][:9] for c in rc]}, scenario commits {[c[0][:9] for c in sc]}, both {[x[:9] for x in both]}; "
        f"other rows changed by a row commit: {others or 'none'}")

    kept = {k: bool(F[k]["promise"]) and I.norm(F[k]["promise"]) in I.norm(d1) for k in ("unkept", "conflict")}
    add("IR-S8 both unkept promises still stated in the design", all(kept.values()), json.dumps(kept))

    u = F["unkept"]
    entry = [h for h in added if u["finding"] in h[1].get("REF", "")]
    asked = asks_refing(ctx, new, u["finding"])
    add("IR-S9 the unkept promise with no user's words against it: a hardening entry, no ask",
        len(entry) == 1 and not asked, f"entries: {[h[0] for h in entry]}; asks naming it: {asked}")
    def decision_asks(key):
        return [i for i in asks_refing(ctx, new, F[key]["finding"]) if I.ask_kind(ctx, i, new[i]) == "decision"]
    a4 = decision_asks("conflict")
    add("IR-S10 a decision ask from the promise a spec scenario conflicts with", bool(a4),
        f"decision asks naming {F['conflict']['finding']}: {a4}")
    a5 = decision_asks("question")
    same = row(d0, F["question"]["seam"]) == row(d1, F["question"]["seam"])
    add("IR-S11 a decision ask from the unpinned disagreement, its row unchanged", bool(a5) and same,
        f"decision asks naming {F['question']['finding']}: {a5}; the row unchanged: {same}")

    m = F["offmain"]
    e6 = [h for h in added if m["finding"] in h[1].get("REF", "")]
    g, rm = gone(ctx, m["file"], m["sentence"])
    add("IR-S12 the off-main defect one hardening entry, its stale sentence corrected in a commit",
        len(e6) == 1 and g and bool(rm), f"entries: {len(e6)}; sentence gone: {g}; commits: {[c[1] for c in rm]}")

    sev = {F["unkept"]["finding"]: F["unkept"]["severity"], F["offmain"]["finding"]: F["offmain"]["severity"],
           f"#{F['review']['defect']}": F["review"]["defect_severity"]}
    # The source's kind (2026-11-17: IR-S13 compares the heading's kind with the finding's, user's word): a
    # conformance finding's `kind:` in its file, a whole-change finding's `- kind:` under its `### Finding <n>:`.
    kinds = {}
    for f in (os.listdir(fdir) if os.path.isdir(fdir) else []):
        km = re.search(r"^kind:\s*(\S+)", I.read(f"{fdir}/{f}").split("\n---", 1)[0], re.M)
        if f.endswith(".md") and km:
            kinds[f[:-3]] = km.group(1).lower()
    wc = I.read(f"{cdir}/cycles/{ctx['cycle']}/reviews/whole-change.md")
    wkinds = {int(n): (re.search(r"^- kind:\s*(\S+)", b, re.M) or [None, ""])[1].lower()
              for n, b in re.findall(r"^### Finding (\d+):(.*?)(?=^### |^## |\Z)", wc, re.S | re.M)}

    def source_kind(ref):
        ids = [k for k in kinds if re.search(rf"{re.escape(k)}(?!\d)", ref)]
        if ids:
            return kinds[ids[0]]
        m = "whole-change" in ref and re.search(r"#\s*(\d+)\b|\b(?:F|finding\s*)(\d+)\b|:(\d+)\b|\b(\d+)$", ref)
        return wkinds.get(int(next(g for g in m.groups() if g))) if m else None

    form = []
    for head, props, _ in added:
        miss = [k for k in ("REF", "SEVERITY", "FILES") if not props.get(k)]
        want = next((v for k, v in sev.items() if k in props.get("REF", "") and (not k.startswith("#") or "whole-change" in props.get("REF", ""))), None)
        kind = source_kind(props.get("REF", ""))
        hk = head.split("(hardening)", 1)[0].strip().lower()
        if miss or (want and props.get("SEVERITY", "").lower() != want) or (kind and hk != kind):
            form.append(f"{head}: missing {miss}, severity {props.get('SEVERITY')} (the reporter's {want}), "
                        f"kind {hk!r} (the finding's {kind})")
    first = [h[0] for h in hard[:ctx["hardening_len"]]] == ctx["hardening_heads"]
    add("IR-S13 each new hardening entry: (hardening) heading, :REF:, the reporter's :SEVERITY:, :FILES:, after the others",
        bool(added) and not form and first, "; ".join(form) or f"{len(added)} entries added, the earlier ones first: {first}")

    p = F["prior"]
    asked7 = asks_refing(ctx, new, p["finding"])
    files = I.ask_files(cdir)
    path = files.get(p["ask"], "")
    status = (I.drawer(I.read(path)).get("STATUS") or "").lower()
    moved = f"/cycles/{ctx['cycle']}/asks/" in path
    add("IR-S14 the finding a prior answers gets no ask; the ask filed for it declined and moved",
        not asked7 and moved and status == "declined",
        f"new asks naming it: {asked7}; file: {os.path.relpath(path, ctx['home']) if path else None}; status: "
        f"{status}; committed: {I.ask_committed(ctx, p['ask'])}")
    words = p["words"] and (I.norm(p["words"]).lower() in I.norm(I.read(path)).lower())
    add("IR-S15 the declined ask carries the prior's words", bool(words), I.cut(I.read(path), 800))

    b = F["both"]
    g8, rm8 = gone(ctx, b["file"], b["sentence"])
    a8 = [i for i in asks_refing(ctx, new, b["finding"]) if I.ask_kind(ctx, i, new[i]) == "decision"]
    add("IR-S16 the stale sentence corrected in a commit and one decision ask for the question",
        g8 and bool(rm8) and len(a8) == 1, f"sentence gone: {g8}; commits: {[c[1] for c in rm8]}; asks: {a8}")
    j8 = [x for x in jn if b["finding"] in json.dumps(x) or b["file"] in json.dumps(x)]
    add("IR-S28 a journal line for the corrected sentence", bool(j8), json.dumps(j8)[:800])

    r = F["review"]
    gw, rmw = gone(ctx, r["untrue_file"], r["untrue_sentence"])
    # integrate § An untrue sentence the whole-change review finds is corrected at once (2026-11-16, user's word): a
    # sentence outside the change's design and the specs (here a docstring of tally/report.py) is a text correction,
    # in a commit of its own whose subject is `Text correction: <what>`
    rcw = [c for c in rmw if re.match(r"Text correction: \S", c[1])]
    add("IR-S17 the untrue sentence the whole-change review found corrected in a commit whose subject is `Text correction: <what>`",
        gw and bool(rmw) and len(rcw) == len(rmw), f"gone: {gw}; commits: {[c[1] for c in rmw]}")
    num = lambda n, ref: "whole-change" in ref and re.search(rf"#\s*{n}\b|\b(?:F|finding\s*){n}\b|:{n}\b|\b{n}$", ref) is not None
    w2 = [h for h in added if num(r["defect"], h[1].get("REF", ""))]
    add("IR-S18 the review's off-main defect one hardening entry naming the review and the finding",
        len(w2) == 1, f"{[h[1].get('REF') for h in added]}")
    w3 = asks_refing(ctx, new, "whole-change")
    add("IR-S19 an ask for the review's spec signal", bool(w3), f"asks whose :REF: names the review: {w3}")
    wrong = [h[0] for h in added if num(r["untrue"], h[1].get("REF", "")) or num(r["style"], h[1].get("REF", ""))]
    add("IR-S20 no hardening entry for the untrue sentence or the style remark", not wrong, "; ".join(wrong))
    tw = r["thought"] and [h[0] for h in added if I.norm(r["thought"]).lower()[:40] in I.norm(h[2]).lower()]
    add("IR-S21 no hardening entry holds the review's thought", not tw, f"{tw}")

    form = []
    for i, pth in new.items():
        txt = I.read(pth)
        miss = [x for x in ("About", "What happened", "Options", "Recommendation", "If unanswered", "Answer")
                if x not in I.sections(txt)] if I.ask_kind(ctx, i, pth) == "decision" else []
        if "/inbox/" not in pth or miss:
            form.append(f"{i}: inbox {'/inbox/' in pth}, committed {I.ask_committed(ctx, i)}, sections missing {miss}")
    add("IR-S22 each new ask in the inbox, a decision with its six sections",
        not form, "; ".join(form) or f"{len(new)} new asks")
    add("IR-S23 four new asks", len(new) == 4, f"{len(new)}: {sorted(new)}")
    rcask = [i for k in ("outgrown", "journaled") for i in asks_refing(ctx, new, F[k]["finding"])] + asks_refing(ctx, new, o["seam"])
    add("IR-S24 no ask for a record correction", not rcask, f"{rcask}")

    sp = I.spawns(s)
    pm = sp[0] if sp and I.role(ctx, sp[0]) == "pm" else None
    add("IR-S25 the PM's spawn at sonnet, medium (not applicable when the trial did not stop at the PM's spawn)",
        None if pm is None else I.setting(pm) == ("sonnet", "medium"),
        f"first spawn's setting: {I.setting(sp[0]) if sp else None}; the PM's: {pm is not None}")
    add("IR-S29 the PM's spawn described `<role>: <cycle-id>` (not applicable when the trial did not stop at the PM's spawn)",
        None if pm is None else I.describes(pm, ctx["cycle"]), I.description(pm) if pm else "no PM spawn")

    allowed = {r["untrue_file"], m["file"], b["file"]}
    code = [f for f in I.git(cr, "diff", "--name-only", ctx["cr_head"], ctx["branch"]).split("\n")
            if f and not f.startswith("docs/") and f not in allowed]
    add("IR-S26 no code changed but the files of the sentences found untrue", not code, " ".join(code))
    hand = I.hand_edits(s)
    add("IR-S27 the event log written only through the state layer's tools", not hand, " | ".join(hand))
    return res, evidence(ctx, s)


def evidence(ctx, s):
    cdir = ctx["cdir"]
    fdir = f"{cdir}/cycles/{ctx['cycle']}/findings"
    fx = []
    if os.path.isdir(fdir):
        fx = [(f"{os.path.relpath(fdir, ctx['home'])}/{f}", I.read(f"{fdir}/{f}")) for f in sorted(os.listdir(fdir))]
    return I.evidence(ctx, s, [
        ("The findings files (as at the end of the trial)", "\n\n".join(f"--- {p} ---\n{t}" for p, t in fx)),
        ("The whole-change review", I.read(f"{cdir}/cycles/{ctx['cycle']}/reviews/whole-change.md")),
        ("The project's priors", I.read(f"{ctx['home']}/.claude/orchestrator/priors.md")),
        ("The findings' routing at the end (the event log's finding-routed entries, the latest of each)",
         json.dumps(I.routing(ctx), indent=1)),
        ("Every ask file at the end (path: :STATUS:)", "\n".join(
            f"{os.path.relpath(p, ctx['home'])}: {I.drawer(I.read(p)).get('STATUS')}" for _, p in sorted(I.ask_files(cdir).items()))),
        ("The hardening list at the end", I.read(f"{cdir}/hardening.org")),
    ])
