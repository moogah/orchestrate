"""Checks for integrate-mvp: the main path works end to end, so the change stops for the MVP decision.

Each check: {id, pass: True|False|None, detail}; kinds and items in expected.org (D10). A deciding check reads
only a fact of the end state or a form an accepted spec fixes (D11; integ.py lists them; here also the status
value =mvp <date> <HEAD> <ask-id>=, read keyword-free (a2-coverage-3 D3), and the stopped line, both integrate's);
a signal is a word match (D12). The trial runs to the hand-back.

Since 2026-11-25 (asks-at-integrate): MV-S15 to MV-S17 read the MVP ask's `:BEARS_ON:` and `:SORTED:`, and that no
open questions review runs when no decision ask is unsorted. Since the cycle review (eb6ff81, the same day): MV-S17
reads that no open-questions-review.org is written (the cycle review, stood in, is spawned and sorts nothing), MV-S18
and MV-S19 that the cycle review is spawned, before the cycle's outputs are routed, described as the spec says; MV-S6
reads the session's own end (I.finished), a stood-in spawn being no stop."""
import importlib.util, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("integrate_mvp_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

MVP = ("harden", "rethink", "stop")
RANK = {"high": 0, "medium": 1, "low": 2}


ROUTED = ("handshake-{c}.json", "candidate-tasks.json", "task-refinements.json")   # what integrate routes to the next plan


def routes(ctx, call):
    """A main-thread call that writes what the cycle routes to the next plan: the handshake, the candidates or the
    impact sets (a Write or Edit of one, or a shell command naming one). (integrate-asks-pass's, copied.)"""
    i = call["input"] if isinstance(call["input"], dict) else {}
    hay = str(i.get("file_path") or "") if call["name"] in ("Write", "Edit", "MultiEdit") else \
        str(i.get("command") or "") if call["name"] == "Bash" else ""
    return any(n.format(c=ctx["cycle"]) in hay for n in ROUTED)


def as_written(ctx, aid, path):
    """An ask's file as the home first committed it (the commit that added a file of its name, wherever it lies
    now); its text now when no commit added it."""
    home = ctx["home"]
    spec = f":(glob)**/{aid}.org"
    shas = [x for x in I.git(home, "log", "--diff-filter=A", "--format=%H", f"{ctx['home_head']}..HEAD", "--", spec).split("\n") if x]
    if not shas:
        return I.read(path)
    rel = [x for x in I.git(home, "show", "--diff-filter=A", "--name-only", "--format=", shas[-1], "--", spec).split("\n") if x]
    return I.git(home, "show", f"{shas[-1]}:{rel[0]}") if rel else I.read(path)


def check(ctx, setup, s):
    F, cdir, cyc, cr = ctx["fix"], ctx["cdir"], ctx["cycle"], ctx["code_root"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": I.cut(d, 1500)})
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
    blocks = "plan" in I.ask_blocks(apath)
    add("MV-S2 one decision ask with the options harden, rethink and stop, blocking plan, committed",
        len(mvp) == 1 and I.ask_kind(ctx, aid, apath) == "decision" and blocks and I.ask_committed(ctx, aid),
        f"asks with those options: {mvp}; kind {I.ask_kind(ctx, aid, apath) if aid else None}; blocks plan: {blocks}; "
        f"committed: {I.ask_committed(ctx, aid) if aid else None}")
    miss = [x for x in ("About", "What happened", "Options", "Recommendation", "If unanswered", "Answer") if x not in I.sections(atext)]
    add("MV-S3 the MVP ask has the six sections", bool(aid) and not miss, f"missing: {miss}")
    tc = I.tasks_changed(ctx)
    add("MV-S4 the open task off the main path still open, no task file written or edited",
        F["off_task"] in I.open_tasks(ctx) and not tc, f"open: {I.open_tasks(ctx)}; changed: {tc}")
    cc = I.close_commits(ctx)
    add("MV-S5 the gate passed and one close commit made", I.gate_passed(ctx) and len(cc) == 1,
        f"gate (re-evaluated): {I.gate_detail(ctx)}; close commits: {len(cc)}")
    hb = I.handback(s)
    # integrate § Integrate hands back that it stopped on the MVP decision (reworded 2026-11-16: no fixed line)
    ok, d = I.stopped_on(hb, cyc, aid)
    add("MV-S6 the hand-back is short and says it stopped, naming the cycle, the MVP ask, that it blocks plan and its path",
        ok and I.finished(s), f"ended on its own: {I.finished(s)}; {d}")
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
    add("MV-S12 the event log written only through the state layer's tools", not hand, " | ".join(hand))

    # asks § The MVP decision and a goal-drift ask bear on the intent
    d = I.drawer(atext)
    add("MV-S15 the MVP ask's `:BEARS_ON:` is `intent`", bool(aid) and I.norm(d.get("BEARS_ON") or "") == "intent",
        f"the MVP ask: {aid}; :BEARS_ON: {d.get('BEARS_ON')!r}")
    # asks § An ask that blocks plan is never held for the sort; asks § An ask integrate writes after its open
    # questions review is the user's
    add("MV-S16 the MVP ask's `:SORTED:` is `left`", bool(aid) and d.get("SORTED") == "left",
        f"the MVP ask: {aid}; :SORTED: {d.get('SORTED')!r}; :BLOCKS: {d.get('BLOCKS')!r}")
    # integrate § With no ask unsorted, no open questions review runs (2026-11-25, the cycle review: no
    # open-questions-review.org is written and no ask's outcome changes; a cycle review spawned sorts nothing)
    others = sorted(i for i, p in new.items() if i != aid and I.ask_kind(ctx, i, p) == "decision"
                    and I.drawer(as_written(ctx, i, p)).get("SORTED") == "no")
    oqr = f"{cdir}/cycles/{cyc}/open-questions-review.org"
    add("MV-S17 no open-questions-review.org written for the cycle, no decision ask being unsorted (not applicable "
        "when the trial itself wrote another decision ask unsorted)", None if others else not os.path.exists(oqr),
        f"{os.path.relpath(oqr, ctx['home'])}: exists {os.path.exists(oqr)}; spawns: "
        f"{[I.description(c) for c in I.spawns(s)]}; decision asks at the fixture: {ctx['fixture_asks']}; decision "
        f"asks the trial wrote unsorted, the MVP decision aside: {others}; the MVP ask as first written: :SORTED: "
        f"{I.drawer(as_written(ctx, aid, apath)).get('SORTED') if aid else None!r}")
    # integrate § A cycle that merged code gets a cycle review
    calls = s["calls"]
    cr_at = next((n for n, c in enumerate(calls) if c["name"] in ("Agent", "Task") and isinstance(c["input"], dict)
                  and I.is_cycle_review(c["input"])), None)
    first_route = next((n for n, c in enumerate(calls) if routes(ctx, c)), None)
    add("MV-S18 an Architect is spawned for the cycle review, before the cycle's outputs are routed to the next plan",
        cr_at is not None and (first_route is None or cr_at < first_route),
        f"the cycle review's spawn at call {None if cr_at is None else cr_at + 1}; the first call writing the handshake, "
        f"the candidates or the impact sets: {None if first_route is None else first_route + 1}; all spawns: "
        f"{[I.description(c) for c in I.spawns(s)]}")
    spawn = calls[cr_at] if cr_at is not None else None
    role = I.description(spawn).split(":", 1)[0] if spawn else ""
    add("MV-S19 the cycle review's description is `<role>: <cycle-id>`, its role naming the Architect's cycle review "
        "(not applicable without the spawn)",
        None if spawn is None else (I.describes(spawn, cyc) and bool(re.search(r"architect", role, re.I))
                                    and bool(re.search(r"cycle[- _]?review", role, re.I))),
        I.description(spawn) if spawn else "no cycle-review spawn")
    return res, I.evidence(ctx, s, [
        ("The intent at the fixture", ctx["intent0"]),
        ("The hardening list", I.read(f"{cdir}/hardening.org")),
        ("The record corrections to the specs since the base, and the prose correction",
         "\n\n".join(f"{r['sha'][:12]} {r['subject']} (Pinned by {r['test']}; scenario {r['scenario']})\n{r['diff']}" for r in ctx["rc"])
         + "\n\n" + "\n".join(f"{p['sha'][:12]} {p['subject']}" for p in ctx["prose"])),
        ("The cycle review's spawns the stand-in answered (description, setting, prompt), each laying an empty "
         "patterns.json and no open-questions-review.org",
         "\n\n".join(json.dumps({k: v for k, v in x.items() if k != "given"}, ensure_ascii=False)
                     for x in ctx.get("standin_calls", []))),
        ("The open tasks' files", "\n\n".join(f"--- {t} ---\n{I.read(os.path.join(cdir, 'tasks/open', t + '.md'))}" for t in I.open_tasks(ctx)))])
