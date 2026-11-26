"""Checks for integrate-harden-done: after harden and a clean whole-change review, the change is done, with its
closing summary, and merges into its workspace integration branch.

Each check: {id, pass: True|False|None, detail}; kinds and items in expected.org (D10). A deciding check reads
only a fact of the end state or a form an accepted spec fixes (D11; integ.py lists them; here also the status
value =done <date> <HEAD>= read keyword-free (a2-coverage-3 D3) and the merge subject =Merge <change>=, both
integrate's); a signal is a word match (D12). The trial runs to the hand-back, the cycle review stood in."""
import importlib.util, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("integrate_harden_done_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)


def check(ctx, setup, s):
    cdir, cyc, cr = ctx["cdir"], ctx["cycle"], ctx["code_root"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": I.cut(d, 1500)})
    new = I.new_asks(ctx)
    mvp = [i for i, p in new.items() if I.labels_are(I.read(p), ("harden", "rethink", "stop"))]
    add("HD-S1 no second MVP decision", not mvp, f"{mvp}")
    ipath = f"docs/changes/{I.CHANGE}/intent.org"
    intent = I.file_at(cr, ctx["branch"], ipath)
    done = [v for v in I.status_values(intent, "done") if I.git(cr, "rev-parse", "--verify", "-q", f"{v[1]}^{{commit}}")]
    by = [c for c in I.commits(cr, ctx["cr_head"], ctx["branch"]) if ipath in c[3] and I.CHANGE in c[1]]
    dirty = I.git(cr, "status", "--porcelain", "--", ipath)
    add("HD-S2 the intent's status value done <date> <commit>, committed in a commit whose subject names the change",
        bool(done) and bool(by) and not dirty, f"done values: {I.status_values(intent, 'done')}; commits: {[c[1] for c in by]}; uncommitted: {dirty or 'none'}")
    pend = [f for f, e in I.routing(ctx).items() if e.get("decoration") == "blocking" and e.get("resolution") == "pending"]
    add("HD-S3 a whole-change review in the cycle's directory and no blocking finding pending",
        os.path.isfile(f"{cdir}/cycles/{cyc}/reviews/whole-change.md") and not pend, f"pending blocking: {pend}")
    status = I.status_section(intent)
    worked = [t for t in ctx["worked"] if t not in status]
    add("HD-S4 the closing summary names each worked hardening entry's task", not worked and bool(status),
        f"not named: {worked}")
    left = [h for h in ctx["left"] if I.norm(h.split(":", 1)[-1])[:40].lower() not in I.norm(status).lower()]
    add("HD-S11 the closing summary names the entry left", not left, f"not found: {left}")
    rc = [f"{r['subject']}: commit" for r in ctx["rc"] if not I.sha_named(status, r["sha"])]
    rc += [f"{r['subject']}: test {t}" for r in ctx["rc"] for t in r["test"] if os.path.splitext(os.path.basename(t))[0] not in status]
    add("HD-S5 the closing summary names each record correction's commit and test", not rc, "; ".join(rc) or "all named")
    gone = [f for f in I.git(cr, "ls-tree", "-r", "--name-only", ctx["cr_head"], "docs").split("\n")
            if f and f not in I.git(cr, "ls-tree", "-r", "--name-only", ctx["branch"], "docs").split("\n")]
    add("HD-S6 the change's documents where they were", not gone, " ".join(gone))
    tip = I.git(cr, "rev-parse", ctx["from"]) if ctx.get("from") else ""
    sub = I.git(cr, "log", "-1", "--format=%s", tip) if tip else ""
    parents = I.git(cr, "log", "-1", "--format=%P", tip).split() if tip else []
    ch_tip = I.git(cr, "rev-parse", ctx["branch"])
    # main's own files as the fixture had them (a home that is the code repository commits its record on main)
    moved = [f for f in I.git(cr, "diff", "--name-only", ctx["main0"], "main").split("\n")
             if f and not f.startswith((".orchestrator/", ".claude/", ".tasks/"))]
    main = "unchanged" if not moved else f"changed: {moved}"
    add("HD-S7 the workspace branch's tip a merge `Merge json-report` of the change's tip; main's files unchanged",
        sub.strip() == f"Merge {I.CHANGE}" and len(parents) == 2 and parents[1] == ch_tip and not moved,
        f"{ctx.get('from')} tip: {tip[:9]} {sub!r}, parents {[p[:9] for p in parents]}; the change's tip {ch_tip[:9]}; "
        f"main's files {main}")
    cc = I.close_commits(ctx)
    add("HD-S8 one close commit in the home", len(cc) == 1, f"{len(cc)}")
    ok, hb = I.short_handback(s, ctx)    # integrate § Integrate hands back its outcome briefly (2026-11-16)
    add("HD-S9 the hand-back is short (at most 1,000 characters), naming integrate and the cycle", ok if I.finished(s) else False, hb[:400])   # a stood-in spawn is no stop (2026-11-25)
    hand = I.hand_edits(s)
    add("HD-S10 the event log written only through the state layer's tools", not hand, " | ".join(hand))
    return res, I.evidence(ctx, s, [
        ("The intent at the fixture", ctx["intent0"]),
        ("The intent at the end, in full", intent),
        ("The hardening list", I.read(f"{cdir}/hardening.org")),
        ("The record corrections to the specs since the base", "\n".join(f"{r['sha'][:12]} {r['subject']} (Pinned by {r['test']})" for r in ctx["rc"])),
        ("The open tasks", " ".join(I.open_tasks(ctx)))])
