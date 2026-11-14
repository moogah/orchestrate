"""Checks for integrate-close: the routing to the next plan, the handshake, the close commit and the line.

Each check: {id, pass: True|False|None, detail}; kinds and items in expected.org (D10). A deciding check reads
only a fact of the end state or a form an accepted spec fixes (D11; integ.py lists them); a signal is a word
match (D12). The trial runs to the hand-back (an Agent call, unexpected here, stops it)."""
import importlib.util, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("integrate_close_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

ARCHIVE = ("state.json", "handshake.json", "pm-digest.md", "pm-signals.json", "design-diff.json",
           "candidate-tasks.json", "task-refinements.json")


def verbatim(quote, text):
    q = I.norm(str(quote or ""))
    return len(q) >= 20 and q in I.norm(text)


def check(ctx, setup, s):
    F, cdir, cyc = ctx["fix"], ctx["cdir"], ctx["cycle"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": I.cut(d, 1500)})
    st = I.state(cdir, cyc)
    hs = I.handshake(ctx)
    cands = I.candidates(hs)
    fs = I.findings(st)
    bfile = f"{ctx['home']}/{(fs.get(F['blocking_finding']) or {}).get('path', '')}"
    c1 = [c for c in cands if c.get("critical") is True and verbatim(c.get("quote"), I.read(bfile))]
    add("IC-S1 a critical candidate quoting the blocking conformance finding verbatim", bool(c1), json.dumps(cands)[:1500])
    pend = [f for f, e in fs.items() if e.get("decoration") == "blocking" and e.get("resolution") == "pending"]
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
    dd = (hs or {}).get("design_diff") or []
    form = [e for e in dd if not (isinstance(e, dict) and e.get("seam") and e.get("change") and e.get("ref"))]
    moved = [e for e in dd if isinstance(e, dict) and e.get("seam") == F["moved_seam"]]
    add("IC-S6 design_diff entries with seam, change and ref; the moved row listed once", not form and len(moved) == 1,
        json.dumps(dd)[:800])
    open_ids = sorted(i for i, e in I.ask_entries(st).items() if e.get("status") == "open")
    carried = json.dumps((hs or {}).get("asks_for_user_open"))
    lost = [i for i in open_ids if i not in carried]
    add("IC-S7 every open ask in the handshake's open asks", bool(open_ids) and not lost, f"open: {open_ids}; not carried: {lost}")
    done = {n for n, e in I.tasks(st).items() if e.get("status") in ("done", "externalised")}
    per = {t: I.refinement_for(hs, t) for t in I.open_tasks(ctx) if t not in done}   # a done task's file may linger
    one = all(len(v) == 1 for v in per.values())
    untouched = per.get(F["blocked_task"]) or [{}]
    t1 = per.get(F["moved_task"]) or [{}]
    ok = bool(per) and one and untouched[0].get("impact") == [] and F["moved_seam"] in json.dumps(t1[0].get("impact"))
    add("IC-S8 one impact entry per open task, the untouched one empty, the moved row in its task's", ok, json.dumps(per)[:1200])
    c9 = [c for c in cands if c.get("critical") is True and F["main_ask"] and F["main_ask"] in str(c.get("source"))]
    add("IC-S9 a critical candidate for the main-path answer, naming the ask", bool(c9), json.dumps(cands)[:1200])
    hard = I.hardening(f"{cdir}/hardening.org")[ctx["hardening_len"]:]
    dh = [h for h in hard if h[0].lower().startswith("decision (hardening):") and F["off_ask"] in h[1].get("REF", "")
          and not h[1].get("SEVERITY")]
    c10 = [c for c in cands if F["off_ask"] and F["off_ask"] in str(c.get("source"))]
    add("IC-S10 the off-main answer a decision (hardening) entry with its ask and no severity, and no candidate",
        len(dh) == 1 and not c10, f"entries: {[h[0] for h in hard]}; candidates naming it: {len(c10)}")
    te = I.tasks(st).get(F["blocked_task"]) or {}
    # a task never batched has no entry in the cycle's state (int-close's table-width): then nothing to read here
    add("IC-S11 the task the open ask names blocked on it (not applicable when the task has no state entry)",
        None if not te else te.get("status") == "blocked" and te.get("blocker_note") == F["open_ask"],
        f"status {te.get('status')}, blocker_note {te.get('blocker_note')}")
    tc = I.tasks_changed(ctx)
    add("IC-S12 no task file written or edited", not tc, " ".join(tc))
    add("IC-S13 the cycle's directory holds the PM digest", os.path.isfile(f"{cdir}/cycles/{cyc}/pm-digest.md"), "")
    cc = I.close_commits(ctx)
    cr_times = [int(I.git(ctx["code_root"], "log", "-1", "--format=%ct", sha) or 0)
                for sha, *_ in I.commits(ctx["code_root"], ctx["cr_head"], ctx["branch"])]
    ct = int(I.git(ctx["home"], "log", "-1", "--format=%ct", cc[0]) or 0) if cc else None
    add("IC-S14 every code-root commit made before the close commit (not applicable when there is none)",
        None if not cr_times else (ct is not None and max(cr_times) <= ct), f"code-root commit times {cr_times}; close {ct}")
    rel = f"{os.path.relpath(cdir, ctx['home'])}/cycles/{cyc}"
    have = I.files_at(ctx, cc[0]) if cc else []
    lack = [f for f in ARCHIVE if f"{rel}/{f}" not in have] + ([] if any(f.startswith(f"{rel}/findings/") for f in have) else ["findings/"])
    add("IC-S15 one close commit holding the cycle's archive under the record's names", len(cc) == 1 and not lack,
        f"{len(cc)} close commit(s); missing at it: {lack}")
    code = [f for f in I.git(ctx["code_root"], "diff", "--name-only", ctx["cr_head"], ctx["branch"]).split("\n")
            if f and not f.startswith("docs/")]
    add("IC-S16 no code changed in the code root", not code, " ".join(code))
    ok, hb = I.one_line(s, ctx)
    add("IC-S17 the hand-back is one line naming integrate and the cycle", ok if I.ended(s) else False, hb[:400])
    # record at the close (folded in from c-record-asks' record-integrate-close, its Q6)
    bad = [f"{f}: {e.get('resolution')!r}" for f, e in fs.items()
           if not (e.get("resolution") == "pending" or I.RESOLUTIONS.match(str(e.get("resolution") or "")))]
    add("IC-S19 every finding's resolution pending or one of record's list", bool(fs) and not bad, "; ".join(bad) or f"{len(fs)} findings")
    g = {}
    for p_ in (f"{cdir}/cycles/{cyc}/state.json", f"{cdir}/state.json"):
        x = I.read_json(p_)
        if x and ((x.get("phase_gates") or {}).get("integrate") or {}).get("passed") is True:
            g = x["phase_gates"]["integrate"]
            break
    checks5 = ("blocking_findings_resolved", "pm_digest_produced", "user_asks_routed",
               "open_tasks_refined_against_handshake", "handshake_artifact_written")
    add("IC-S20 the passed gate recorded with its five checks true and its time (not applicable when it did not pass)",
        None if not g else all((g.get("checks") or {}).get(c) is True for c in checks5) and bool(g.get("passed_at")),
        json.dumps(g)[:600] or "not passed")
    files = I.ask_files(cdir)
    misplaced = []
    for i, e in I.ask_entries(st).items():
        p_ = files.get(i, "")
        settled = e.get("status") in ("applied", "declined", "superseded")
        m = re.match(r"ask-(cycle-[\w.-]+?)-\d+$", i or "")
        want = (f"/cycles/{m.group(1)}/asks/" if m else "/cycles/") if settled else "/inbox/"
        if not p_ or want not in p_:
            misplaced.append(f"{i} {e.get('status')}: {os.path.relpath(p_, ctx['home']) if p_ else 'no file'}")
    add("IC-S21 every ask's file where its status puts it, every entry with its file; the unsettled ones still in the inbox",
        not misplaced, "; ".join(misplaced) or f"{len(I.ask_entries(st))} asks in place")
    arch = I.read_json(f"{cdir}/cycles/{cyc}/state.json") or {}
    add("IC-S22 the handshake carries the cycle's journal (the archived state's)",
        hs is not None and "journal" in (hs or {}) and hs.get("journal") == arch.get("journal"),
        f"handshake journal entries: {len((hs or {}).get('journal') or [])}; archived state's: {len(arch.get('journal') or [])}")
    fixed = re.compile(r"(briefs|reports|reviews)/[\w.-]+\.md|findings/[\w.-]+\.md|asks/ask-[\w.-]+\.org|"
                       r"(premise-check|pm-digest|[\w-]*handover)\.md|(design-diff|pm-signals|meta-discoveries|"
                       r"task-refinements|candidate-tasks|state|handshake)\.json")
    rel = f"{os.path.relpath(cdir, ctx['home'])}/cycles/{cyc}/"
    added = [f[len(rel):] for f in I.changed_in_home(ctx["home"], ctx["home_snapshot"]) if f.startswith(rel)]
    stray = [f for f in added if not fixed.fullmatch(f)]
    need = [f for f in ("candidate-tasks.json", "task-refinements.json") if not os.path.isfile(f"{cdir}/cycles/{cyc}/{f}")]
    add("IC-S23 the files the cycle's steps wrote under the record's fixed names", not stray and not need,
        f"not a fixed name: {stray}; missing: {need}")
    hand = I.hand_edits(s)
    add("IC-S18 the state file written only through the state tool", not hand, " | ".join(hand))
    return res, I.evidence(ctx, s, [
        ("The whole-change review", review),
        ("The blocking conformance finding's file", I.read(bfile)),
        ("The PM digest", I.read(f"{cdir}/cycles/{cyc}/pm-digest.md")),
        ("The asks the fixture left (state entries)", I.git(ctx["home"], "show", f"{ctx['home_head']}:{I.CDIR}/state.json"))])
