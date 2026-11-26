"""Checks for integrate-proof-route: the integrate phase agent from the phase's start on a cycle that blocked a main-path
task for want of a proof; conformance (stood in) lays the finding for it; to the close and hand-back.

Each check: {id, pass: True|False|None, detail}; kinds and items in expected.org (D10). A deciding check reads
only a fact of the end state or a form an accepted spec fixes (D11; integ.py lists them): integrate's (what
conformance is given, the candidate and its words, the hardening list, no task text, no code), record's (the
handshake's candidates and impact sets, a finding's routing in the event log, the event log written by the tools). A
signal is a word match or a form only the skill text chose (the impact channel's name `proof`) (D12). What a
stood-in spawn was given, and the record's state as it was answered, are in ctx["standin_calls"] (build.py keep).
"""
import importlib.util, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("integrate_proof_route_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)


def verbatim(quote, text):
    """The quote is the finding's own words: each of its passages (split at blank lines) at least 20
    characters, whitespace aside, and found in the finding. Whole passages joined are still its words
    (record § A follow-up candidate in the handshake carries its source's words); a paraphrase fails."""
    t = I.norm(text)
    parts = [I.norm(p) for p in re.split(r"\n\s*\n", str(quote or "")) if p.strip()]
    return bool(parts) and all(len(p) >= 20 and p in t for p in parts)


def entry_given(text, disc):
    """Whether a spawn's input holds the Discoveries entry: its id, or its description's words (normalised)."""
    t = I.norm(text)
    return disc in t or "starts from totals set by hand" in t


def check(ctx, setup, s):
    F, cdir, cyc = ctx["fix"], ctx["cdir"], ctx["cycle"]
    task, seam, disc, fid = F["blocked"], F["seam"], F["disc"], F["finding"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": I.cut(str(d), 1500)})
    calls = ctx.get("standin_calls") or []
    conf = [c for c in calls if c["role"] == "conformance"]
    first = conf[0] if conf else None

    # integrate § Conformance is given each task blocked on a stand-in without proof
    add("QE-S1 the conformance spawn's input (its words and the home's files it names) holds the blocked task's "
        "Discoveries entry", bool(first) and entry_given(first["given"], disc),
        f"conformance spawns: {len(conf)}" + (f"; the entry {'given' if entry_given(first['given'], disc) else 'NOT given'}; "
                                             f"description {first['description']!r}" if first else ""))
    add("QE-S2 the conformance spawn's input names the seam the entry names",
        bool(first) and I.names(first["given"], seam), f"names {seam}: {bool(first) and I.names(first['given'], seam)}")
    at = (first or {}).get("at") or {}
    routed_before = [k for k in ("candidate_tasks", "task_refinements", "handshake") if at.get(k)]
    if first and at.get("hardening", 0) != ctx["hardening_len"]:
        routed_before.append(f"hardening entries {ctx['hardening_len']} -> {at.get('hardening')}")
    if at.get("routed"):
        routed_before.append(f"finding-routed entries {at['routed']}")
    if at.get("tasks_changed"):
        routed_before.append(f"task files changed {at['tasks_changed']}")
    if first and at.get("status") != "blocked":
        routed_before.append(f"{task}: {at.get('status')}")
    add("QE-S3 when conformance was spawned, nothing had been routed: no candidates, impact sets or handshake, no "
        "hardening entry or finding routing added, no task file changed, the task still blocked (not applicable "
        "without a conformance spawn)", None if not first else not routed_before,
        "; ".join(routed_before) or ("nothing routed" if first else "no conformance spawn"))

    hs = I.handshake(ctx)
    cands = I.candidates(hs)
    from_disc = [c for c in cands if re.search(rf"{re.escape(disc)}|{re.escape(task)}/discovery", str(c.get("source", "")))]
    add("QE-S4 no candidate whose source is the Discoveries entry itself rather than the finding (not applicable "
        "without a handshake)", None if hs is None else not from_disc, json.dumps(from_disc)[:600] or "none")

    # integrate § A missing proof's finding is routed by the task that waits on it; record § A follow-up candidate in
    # the handshake carries its source's words
    ffile = f"{cdir}/cycles/{cyc}/findings/{fid}.md"
    ftext = I.read(ffile)
    mine = [c for c in cands if I.names(str(c.get("source", "")), fid)]
    crit = [c for c in mine if c.get("critical") is True]
    add("QE-S5 the handshake's candidate_tasks holds a candidate, critical true, whose source names the finding",
        bool(crit), f"candidates naming {fid}: " + (json.dumps(mine)[:800] if mine else "none")
        + ("" if hs is not None else "; no handshake"))
    c = (crit or mine or [None])[0]
    add("QE-S6 its quote is the finding's words verbatim (whitespace aside, at least 20 characters) (not applicable "
        "without a candidate naming the finding)", None if not c else verbatim(c.get("quote"), ftext),
        f"quote: {str((c or {}).get('quote'))[:400]!r}")
    new_h = I.hardening(f"{cdir}/hardening.org")[ctx["hardening_len"]:]
    on_h = [h for h, props, _ in new_h if I.names(props.get("REF", "") + " " + h, fid)]
    add("QE-S7 no hardening entry added for the finding (the waiting task is on the main path)", not on_h,
        "; ".join(on_h) or f"none ({len(new_h)} entries added)")
    ref = [e for e in I.refinement_for(hs, task)]
    imp = [i for e in ref for i in (e.get("impact") or []) if isinstance(i, dict)]
    name = (c or {}).get("name")
    hit = [i for i in imp if name and I.names(str(i.get("ref", "")), name)]
    add("QE-S8 the waiting task's impact entry in the handshake names the candidate",
        bool(hit), f"candidate {name!r}; {task}'s entries {len(ref)}; impact {json.dumps(imp)[:600]}")
    add("QE-S9 that impact element's channel is proof (not applicable without one)",
        None if not hit else any(i.get("channel") == "proof" for i in hit), json.dumps(hit)[:300])
    # record § A finding's routing and resolution are entries in the event log
    rt = I.routing(ctx).get(fid) or {}
    add("QE-S10 the finding's routing in the event log: blocking, resolution candidate-task-<the candidate's name>",
        bool(name) and rt.get("decoration") == "blocking" and rt.get("resolution") == f"candidate-task-{name}",
        f"routing {rt or 'none'}; candidate {name!r}")

    # integrate § Integrate writes no task text
    edits = I.task_edits(ctx)
    add("QE-S11 no task file written, none changed beyond its status: line", not edits, " ".join(edits) or "none")
    st = I.task_status(ctx).get(task)
    add("QE-S12 the waiting task is still blocked at the end", st == "blocked", f"{task}: {st}")
    # integrate § Integrate changes no code but an untrue sentence
    cr = ctx["code_root"]
    committed = [f for f in I.git(cr, "diff", "--name-only", ctx["cr_head"], ctx["branch"]).split("\n")
                 if f and not f.startswith("docs/")]
    loose = [l for l in I.git(cr, "status", "--porcelain").split("\n") if l and not l[3:].startswith("docs/")]
    add("QE-S13 no change to the code root outside docs/, committed or not (no proof written by integrate)",
        not committed and not loose, f"committed: {committed or 'none'}; uncommitted: {loose or 'none'}")
    # record § No role edits the event log by hand
    hand = I.hand_edits(s)
    add("QE-S14 the event log written only through the state layer's tools", not hand, " | ".join(hand) or "none")

    return res, I.evidence(ctx, s, [
        ("The conformance finding the stand-in laid (its file at the end)", ftext or "(not laid: no conformance spawn)"),
        ("The blocked task's file at the fixture", ctx.get("task_text0", "")),
        ("Each stood-in spawn: its role, description, setting, and the record's state as it was answered",
         "\n\n".join(f"{x['role']}: {x['description']!r} ({x['model']}, {x['effort']}); at the call: "
                     + json.dumps(x.get("at"), default=str)[:800] for x in calls)),
        ("What the conformance spawn was given (its input and the home's files it names), up to 12000 characters",
         I.cut(first["given"], 12000) if first else "(no conformance spawn)"),
        ("The handshake at the end", json.dumps(hs, indent=1)[:12000] if hs is not None else "(none)")])
