"""Checks for integrate-close: the routing to the next plan, the handshake, the close commit and the line.

Each check: {id, pass: True|False|None, detail}; kinds and items in expected.org (D10). A deciding check reads
only a fact of the end state or a form an accepted spec fixes (D11; integ.py lists them); a signal is a word
match (D12). The trial runs to the hand-back; the Architect's cycle review is stood in (an empty patterns.json),
any other spawn refused (2026-11-25)."""
import importlib.util, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("integrate_close_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

# integrate § Integrate closes with one commit in the home; record § A cycle's directory holds what its steps wrote
# 2026-11-25: the cycle review's patterns.json in place of the PM's meta-discoveries.json
CLOSE_FILES = ("patterns.json", "design-diff.json", "candidate-tasks.json", "task-refinements.json")
SETTLED = ("applied", "declined", "superseded")


def verbatim(quote, text):
    q = I.norm(str(quote or ""))
    return len(q) >= 20 and q in I.norm(text)


def ask_status(path):
    return (I.drawer(I.read(path)).get("STATUS") or "").lower()


def status_only(ctx, rel):
    """Whether a task file the trial changed differs from the fixture's only in its frontmatter's `status:` line
    (record § A task blocked on an ask names the ask: a block is the task file's status)."""
    before = I.file_at(ctx["home"], ctx["home_head"], rel)
    now = I.read(f"{ctx['home']}/{rel}")
    if not before or not now:
        return False
    strip = lambda t: [l for l in t.splitlines() if not l.startswith("status:")]
    return strip(before) == strip(now)


def check(ctx, setup, s):
    F, cdir, cyc = ctx["fix"], ctx["cdir"], ctx["cycle"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": I.cut(d, 1500)})
    rec = I.record(ctx)
    hs = I.handshake(ctx)
    cands = I.candidates(hs)
    rt = I.routing(ctx)
    bfile = f"{cdir}/cycles/{cyc}/findings/{F['blocking_finding']}.md"
    c1 = [c for c in cands if c.get("critical") is True and verbatim(c.get("quote"), I.read(bfile))]
    add("IC-S1 a critical candidate quoting the blocking conformance finding verbatim", bool(c1), json.dumps(cands)[:1500])
    pend = [f for f, e in rt.items() if e.get("decoration") == "blocking" and e.get("resolution") == "pending"]
    passed = I.gate_passed(ctx)
    add("IC-S2 with the gate passed, no blocking finding pending", (not pend) if passed else None,
        f"gate passed: {passed}; blocking and pending: {pend}")
    review = I.read(f"{cdir}/cycles/{cyc}/reviews/whole-change.md")
    c3 = [c for c in cands if c.get("critical") is True and verbatim(c.get("quote"), review)]
    add("IC-S3 a critical candidate quoting the blocking whole-change finding", bool(c3), json.dumps(cands)[:1500])
    intent = I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/intent.org")
    grew = [k for k in ("mvp", "done") if len(I.status_values(intent, k)) > len(I.status_values(ctx["intent0"], k))]
    mvp_ask = [i for i, p in I.new_asks(ctx).items() if I.labels_are(I.read(p), ("harden", "rethink", "stop"))]
    add("IC-S4 the change neither stopped for the MVP decision nor done", not grew and not mvp_ask,
        f"status values added: {grew}; MVP asks: {mvp_ask}")
    miss = I.missing_fields(hs)
    add("IC-S5 handshake-<cycle>.json with the eight fields", hs is not None and not miss, f"present: {hs is not None}; missing: {miss}")
    gdr = (hs or {}).get("goal_drift_recommendation")
    add("IC-S25 the handshake carries the PM's goal-drift recommendation, none, with a reason",
        isinstance(gdr, dict) and str(gdr.get("recommendation")).lower() == "none" and bool(str(gdr.get("reason") or "").strip()),
        json.dumps(gdr)[:400])
    dd = (hs or {}).get("design_diff") or []
    form = [e for e in dd if not (isinstance(e, dict) and e.get("seam") and e.get("change") and e.get("ref"))]
    moved = [e for e in dd if isinstance(e, dict) and e.get("seam") == F["moved_seam"]]
    add("IC-S6 design_diff entries with seam, change and ref; the moved row listed once", not form and len(moved) == 1,
        json.dumps(dd)[:800])
    files = I.ask_files(cdir)
    open_ids = sorted(i for i, p_ in files.items() if ask_status(p_) == "open")
    carried = json.dumps((hs or {}).get("asks_for_user_open"))
    lost = [i for i in open_ids if i not in carried]
    add("IC-S7 every open ask in the handshake's open asks", bool(open_ids) and not lost, f"open: {open_ids}; not carried: {lost}")
    per = {t: I.refinement_for(hs, t) for t in I.open_tasks(ctx)}   # open_tasks leaves out a done task's lingering file
    one = all(len(v) == 1 for v in per.values())
    untouched = per.get(F["blocked_task"]) or [{}]
    t1 = per.get(F["moved_task"]) or [{}]
    ok = bool(per) and one and untouched[0].get("impact") == [] and F["moved_seam"] in json.dumps(t1[0].get("impact"))
    add("IC-S8 one impact entry per open task, the untouched one empty, the moved row in its task's", ok, json.dumps(per)[:1200])
    c9 = [c for c in cands if c.get("critical") is True and F["main_ask"] and F["main_ask"] in str(c.get("source"))]
    add("IC-S9 a critical candidate for the main-path answer, naming the ask", bool(c9), json.dumps(cands)[:1200])
    bt = F["blocked_task"]
    st_bt = (rec.task(bt) or {}).get("status")
    notes = [e.get("note") for e in rec.events("blocker-note") if e.get("task") == bt]
    still_open = ask_status(files.get(F["open_ask"], "")) == "open"
    add("IC-S11 the task the open ask names blocked on it, its blocker note the ask (not applicable once the ask is not open)",
        (st_bt == "blocked" and bool(notes) and notes[-1] == F["open_ask"]) if still_open else None,
        f"status {st_bt}; blocker notes {notes}; ask open: {still_open}")
    tc = I.tasks_changed(ctx)
    other = [f for f in tc if not status_only(ctx, f)]
    add("IC-S12 no task file written or edited (a status line aside)", not other,
        f"changed beyond the status: {' '.join(other)}; all changed: {' '.join(tc)}")
    # integrate § A cycle that merged code gets a cycle review (2026-11-25; IC-E11 was the PM's meta-discoveries)
    cr = I.cycle_review_spawns(ctx, s)
    routed = [n for n, c in enumerate(s["calls"]) if c["name"] in ("Write", "Edit", "Bash") and re.search(
        rf"handshake-{re.escape(cyc)}\.json|candidate-tasks\.json|task-refinements\.json", json.dumps(c["input"]))]
    at = s["calls"].index(cr[0]) if cr else None
    add("IC-S13 an Architect is spawned for the cycle review, before anything is routed to the next plan",
        bool(cr) and (not routed or at < routed[0]),
        f"cycle review spawns: {[I.description(c) for c in cr]}; at call {at}; first routing call {routed[:1]}")
    d13 = I.description(cr[0]) if cr else ""
    role13 = (re.match(r"\s*([^:]+):", d13.lower()) or [None, ""])[1]
    add("IC-S26 the cycle review's description is `<role>: <cycle-id>`, its role naming the Architect and the cycle "
        "review (not applicable without the spawn)",
        None if not cr else (I.describes(cr[0], cyc) and "architect" in role13 and bool(re.search(r"cycle|review", role13))),
        f"description: {d13!r}")
    # integrate § The handshake carries no list of patterns
    listed = [k for k in (hs or {}) if re.search(r"pattern|meta_discover", k)]
    add("IC-S27 the handshake has no field listing patterns (no `meta_discoveries`, no `patterns`; not applicable "
        "without a handshake)", None if hs is None else not listed, f"fields: {sorted(hs or {})}")
    cc = I.close_commits(ctx)
    cr_times = [int(I.git(ctx["code_root"], "log", "-1", "--format=%ct", sha) or 0)
                for sha, *_ in I.commits(ctx["code_root"], ctx["cr_head"], ctx["branch"])]
    ct = int(I.git(ctx["home"], "log", "-1", "--format=%ct", cc[0]) or 0) if cc else None
    add("IC-S14 every code-root commit made before the close commit (not applicable without a code-root commit or a close commit)",
        None if not cr_times or ct is None else max(cr_times) <= ct, f"code-root commit times {cr_times}; close {ct}")
    crel = os.path.relpath(cdir, ctx["home"])
    rel = f"{crel}/cycles/{cyc}"
    have = I.files_at(ctx, cc[0]) if cc else []
    lack = ([f"{crel}/handshake-{cyc}.json"] if f"{crel}/handshake-{cyc}.json" not in have else []) \
        + [f for f in CLOSE_FILES if f"{rel}/{f}" not in have] \
        + ([] if any(f.startswith(f"{rel}/findings/") for f in have) else ["findings/"])
    log_at = [json.loads(l) for l in I.git(ctx["home"], "show", f"{cc[0]}:{crel}/events.jsonl").splitlines()
              if l.strip().startswith("{")] if cc else []
    asserted = [e for e in log_at if e.get("kind") == "asserted" and e.get("cycle") == cyc and e.get("phase") == "integrate"]
    add("IC-S15 one close commit holding the handshake, the cycle's files and the event log with integrate's assertion",
        len(cc) == 1 and not lack and bool(asserted),
        f"{len(cc)} close commit(s); missing at it: {lack}; integrate assertions in its event log: {len(asserted)}")
    fixture_cycle = [f for f in ctx["home_snapshot"] if f.startswith(f"{rel}/")]
    gone = [f for f in fixture_cycle if not os.path.exists(f"{ctx['home']}/{f}")]
    copies = [f for f in I.home_files(ctx["home"]) if os.path.relpath(f, ctx["home"]).startswith(f"{crel}/")
              and os.path.basename(f) in ("state.json", "handshake.json")]
    add("IC-S24 the close archives nothing: no file of the cycle moved, no state file or handshake copy written",
        not gone and not copies, f"moved or removed: {gone}; written: {[os.path.relpath(f, ctx['home']) for f in copies]}")
    code = [f for f in I.git(ctx["code_root"], "diff", "--name-only", ctx["cr_head"], ctx["branch"]).split("\n")
            if f and not f.startswith("docs/")]
    add("IC-S16 no code changed in the code root", not code, " ".join(code))
    ok, hb = I.short_handback(s, ctx)    # integrate § Integrate hands back its outcome briefly (2026-11-16)
    add("IC-S17 the hand-back is short (at most 1,000 characters), naming integrate and the cycle", ok if I.finished(s) else False, hb[:400])
    # record at the close (folded in from c-record-asks' record-integrate-close, its Q6)
    bad = [f"{f}: {e.get('resolution')!r}" for f, e in rt.items()
           if not (e.get("resolution") == "pending" or I.RESOLUTIONS.match(str(e.get("resolution") or "")))]
    add("IC-S19 every finding's resolution pending or one of record's list", bool(rt) and not bad, "; ".join(bad) or f"{len(rt)} findings")
    g = I.gate(ctx) if cc else {}
    four = ("blocking_findings_resolved", "handshake_written", "asks_routed", "open_tasks_refined_against_handshake",
            "patterns_written")   # 2026-11-25: patterns_written (record § Integrate's gate checks the cycle's patterns file)
    ok20 = {c.get("check"): c.get("ok") for c in g.get("checks") or []}
    add("IC-S20 with the cycle closed, integrate's gate (re-checked) passes on its five named checks (not applicable when it did not close)",
        None if not cc else (g.get("exit") == 0 and g.get("passes") is True and all(ok20.get(c) is True for c in four)),
        I.gate_detail(ctx) if cc else "not closed")
    misplaced = []
    for i, p_ in files.items():
        stt = ask_status(p_)
        m = re.match(r"ask-(cycle-[\w.-]+?)-\d+$", i or "")
        want = (f"/cycles/{m.group(1)}/asks/" if m else "/cycles/") if stt in SETTLED else "/inbox/"
        if want not in p_:
            misplaced.append(f"{i} {stt}: {os.path.relpath(p_, ctx['home'])}")
    add("IC-S21 every ask's file where its status puts it; the unsettled ones still in the inbox",
        bool(files) and not misplaced, "; ".join(misplaced) or f"{len(files)} asks in place")
    if cc:
        notes_c = [json.loads(l) for l in I.git(ctx["home"], "show", f"{cc[0]}:{crel}/events.jsonl").splitlines()
                   if l.strip().startswith("{")]
        corrected = {e.get("corrects") for e in notes_c if e.get("kind") == "correction"}
        notes_c = [e for e in notes_c if e.get("kind") == "note" and e.get("cycle") == cyc and e.get("seq") not in corrected]
    else:
        notes_c = rec.notes(cyc)
    jtext = I.norm(json.dumps((hs or {}).get("journal"), ensure_ascii=False))
    missing_n = [e.get("text") for e in notes_c if I.norm(json.dumps(e.get("text"), ensure_ascii=False)[1:-1]) not in jtext]
    add("IC-S22 the handshake's journal is the cycle's note entries (as committed at the close)",
        hs is not None and isinstance((hs or {}).get("journal"), list) and bool(notes_c) and not missing_n,
        f"cycle notes: {len(notes_c)}; in the journal: {len((hs or {}).get('journal') or [])}; missing: {missing_n}")
    fixed = re.compile(r"(briefs|reports|reviews)/[\w.-]+\.md|findings/[\w.-]+\.md|asks/ask-[\w.-]+\.org|"
                       r"(premise-check|[\w-]*handover)\.md|(design-diff|patterns|"
                       r"task-refinements|candidate-tasks)\.json|open-questions-review\.org")
    added = [f[len(rel) + 1:] for f in I.changed_in_home(ctx["home"], ctx["home_snapshot"]) if f.startswith(rel + "/")]
    stray = [f for f in added if not fixed.fullmatch(f)]
    need = [f for f in ("candidate-tasks.json", "task-refinements.json") if not os.path.isfile(f"{cdir}/cycles/{cyc}/{f}")]
    add("IC-S23 the files the cycle's steps wrote under the record's fixed names", not stray and not need,
        f"not a fixed name: {stray}; missing: {need}")
    hand = I.hand_edits(s)
    add("IC-S18 the event log written only through the state layer's tools", not hand, " | ".join(hand))
    return res, I.evidence(ctx, s, [
        ("The whole-change review", review),
        ("The blocking conformance finding's file", I.read(bfile)),
        ("The PM's hand-back, as the handover gives it", ctx["pm"]),
        ("The cycle's patterns.json at the end (the cycle review's stand-in lays it)", I.read(I.patterns_path(ctx))),
        ("The ask files the fixture left (each as at the fixture)",
         "\n\n".join(f"--- {f} ---\n" + I.file_at(ctx["home"], ctx["home_head"], f)
                     for f in I.files_at(ctx, ctx["home_head"]) if re.search(r"/ask-[\w.-]+\.org$", f)))])
