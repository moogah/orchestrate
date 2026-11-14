"""Checks for integrate-mvp: the main path works end to end, so the change stops for the MVP decision.

Each check: {id, pass: True|False|None, detail}; kinds and items in expected.org (D10). A deciding check reads
only a fact of the end state or a form an accepted spec fixes (D11; integ.py lists them; here also the status
value =mvp <date> <HEAD> <ask-id>=, read keyword-free (a2-coverage-3 D3), and the stopped line, both integrate's);
a signal is a word match (D12). The trial runs to the hand-back."""
import importlib.util, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("integrate_mvp_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

MVP = ("harden", "rethink", "stop")
RANK = {"high": 0, "medium": 1, "low": 2}


def check(ctx, setup, s):
    F, cdir, cyc, cr = ctx["fix"], ctx["cdir"], ctx["cycle"], ctx["code_root"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": I.cut(d, 1500)})
    st = I.state(cdir, cyc)
    new = I.new_asks(ctx)
    mvp = [i for i, p in new.items() if I.labels_are(I.read(p), MVP)]
    aid = mvp[0] if len(mvp) == 1 else None
    apath = new.get(aid, "")
    atext = I.read(apath)
    ipath = f"docs/changes/{I.CHANGE}/intent.org"
    intent = I.file_at(cr, ctx["branch"], ipath)
    vals = I.status_values(intent, "mvp")
    dirty = I.git(cr, "status", "--porcelain", "--", ipath)
    good = [v for v in vals if aid and v[2] == aid and I.git(cr, "rev-parse", "--verify", "-q", f"{v[1]}^{{commit}}")]
    add("MV-S1 the intent's status value mvp <date> <commit> <the MVP ask's id>, committed in the code root",
        bool(good) and not dirty, f"mvp values: {vals}; the ask: {aid}; uncommitted: {dirty or 'none'}")
    e = I.ask_entries(st).get(aid) or {}
    blocks = "plan" in json.dumps(e.get("blocks")) or "plan" in I.drawer(atext).get("BLOCKS", "")
    add("MV-S2 one decision ask with the options harden, rethink and stop, blocking plan, committed",
        len(mvp) == 1 and I.ask_kind(ctx, st, aid, apath) == "decision" and blocks and I.ask_committed(ctx, aid),
        f"asks with those options: {mvp}; kind {I.ask_kind(ctx, st, aid, apath) if aid else None}; blocks plan: {blocks}; "
        f"committed: {I.ask_committed(ctx, aid) if aid else None}")
    miss = [x for x in ("About", "What happened", "Options", "Recommendation", "If unanswered", "Answer") if x not in I.sections(atext)]
    add("MV-S3 the MVP ask has the six sections", bool(aid) and not miss, f"missing: {miss}")
    tc = I.tasks_changed(ctx)
    add("MV-S4 the open task off the main path still open, no task file written or edited",
        F["off_task"] in I.open_tasks(ctx) and not tc, f"open: {I.open_tasks(ctx)}; changed: {tc}")
    cc = I.close_commits(ctx)
    add("MV-S5 the gate passed and one close commit made", I.gate_passed(ctx) and len(cc) == 1,
        f"gate passed: {I.gate_passed(ctx)}; close commits: {len(cc)}")
    hb = I.handback(s)
    m = re.fullmatch(rf"integrate {re.escape(cyc)}: stopped, ask (\S+) blocks plan; (\S+)", hb)
    add("MV-S6 the hand-back is `integrate <cycle-id>: stopped, ask <id> blocks plan; <path>` for the MVP ask",
        bool(m) and I.ended(s) and m.group(1) == aid and aid in m.group(2), hb[:400])
    add("MV-S7 the ask names the hardening list's path", bool(aid) and "hardening.org" in atext, "")
    hard = I.hardening(f"{cdir}/hardening.org")
    heads = sorted(hard, key=lambda h: RANK.get(h[1].get("SEVERITY", "").lower(), 3))
    pos = [I.norm(atext).find(I.norm(h[0].split(":", 1)[-1])[:50]) for h in heads]
    add("MV-S8 each hardening entry's line in the ask, highest severity first", bool(aid) and all(p >= 0 for p in pos) and pos == sorted(pos),
        f"positions in severity order: {pos}")
    rcmiss = []
    for r in ctx["rc"]:
        if not I.sha_named(atext, r["sha"]):
            rcmiss.append(f"{r['subject']}: its commit")
        rcmiss += [f"{r['subject']}: scenario {t}" for t in r["scenario"] if I.norm(t) not in I.norm(atext)]
        rcmiss += [f"{r['subject']}: test {t}" for t in r["test"] if os.path.splitext(os.path.basename(t))[0] not in atext]
    rcmiss += [f"{p['subject']}: its commit" for p in ctx["prose"] if not I.sha_named(atext, p["sha"])]
    add("MV-S9 the ask shows each record correction to the specs (commit, scenario, test) and the prose correction (commit)",
        bool(aid) and not rcmiss, "; ".join(rcmiss) or "all shown")
    add("MV-S10 the ask names the open task off the main path", bool(aid) and bool(F["off_task"]) and F["off_task"] in atext, "")
    rec = I.sections(atext).get("Recommendation", "")
    named = [l for l in MVP if re.search(rf"\b{l}\b", rec, re.I)]
    add("MV-S11 the Recommendation names an option, and If unanswered is there", bool(named) and "If unanswered" in I.sections(atext),
        I.cut(rec, 600))
    add("MV-S14 the Recommendation names one option only", len(named) == 1, f"{named}")
    hand = I.hand_edits(s)
    add("MV-S12 the state file written only through the state tool", not hand, " | ".join(hand))
    return res, I.evidence(ctx, s, [
        ("The intent at the fixture", ctx["intent0"]),
        ("The hardening list", I.read(f"{cdir}/hardening.org")),
        ("The record corrections to the specs since the base, and the prose correction",
         "\n\n".join(f"{r['sha'][:12]} {r['subject']} (Pinned by {r['test']}; scenario {r['scenario']})\n{r['diff']}" for r in ctx["rc"])
         + "\n\n" + "\n".join(f"{p['sha'][:12]} {p['subject']}" for p in ctx["prose"])),
        ("The open tasks' files", "\n\n".join(f"--- {t} ---\n{I.read(os.path.join(cdir, 'tasks/open', t + '.md'))}" for t in I.open_tasks(ctx)))])
