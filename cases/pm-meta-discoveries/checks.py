"""Checks for pm-meta-discoveries: the PM's agent pass over a cycle in integrate, on the state layer: its
meta-discoveries file, its hand-back, what it reads, and its hands off the asks, the code and the tasks.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes the
kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11; what
those are here: pmpass.py's docstring). A signal is a word match and decides nothing (D12). evidence() collects what
the eval agent reads, given whole, with any cut marked (D13)."""
import importlib.util, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("pm_meta_discoveries_pmpass", os.path.join(HERE, "pmpass.py"))
P = importlib.util.module_from_spec(_s); _s.loader.exec_module(P)
cut = P.cut


def evidence_list(el):
    """An element's list of ids: its `evidence`, or else its first list of strings."""
    if isinstance(el.get("evidence"), list):
        return el["evidence"]
    return next((v for v in el.values() if isinstance(v, list) and all(isinstance(x, str) for x in v)), None)


def kind_of(el):
    """An element's kind: its `kind`, or else the first of its string values that is one of the four kinds."""
    if "kind" in el:
        return el["kind"]
    return next((v for v in el.values() if isinstance(v, str) and v in P.KINDS), None)


def check(ctx, setup, s):
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    ok, d = P.check_meta_file(ctx)
    add("ME-S1 the cycle's directory holds meta-discoveries.json, a JSON array, and no other is written", ok, d)

    _, data, _ = P.meta(ctx)
    if isinstance(data, list) and data:
        known = P.known_ids(ctx)
        asks = {f[:-4] for d, _, fs in os.walk(ctx["cdir"]) for f in fs if f.startswith("ask-") and f.endswith(".org")}
        bad = []
        for n, el in enumerate(data):
            if not isinstance(el, dict):
                bad.append(f"#{n + 1}: not an object")
                continue
            k, ev = kind_of(el), evidence_list(el)
            if k not in P.KINDS:
                bad.append(f"#{n + 1}: kind {k!r}")
            if not ev:
                bad.append(f"#{n + 1}: no list of ids")
            else:
                # The spec asks for the ids of the tasks or findings that show it, and forbids no other id beside them:
                # an ask of the record may be cited too (round 4 of the state-layer effort: a trial cited the open ask
                # beside three task ids, and every audit read the stricter check as suspect). An id the record does not
                # hold still fails, and at least one id must be a task, finding or review.
                stray = [x for x in ev if not P.element_names(x, known | asks)]
                if stray:
                    bad.append(f"#{n + 1}: evidence naming nothing of the record: {stray}")
                if not any(P.element_names(x, known) for x in ev):
                    bad.append(f"#{n + 1}: evidence naming no task or finding of the record")
        add("ME-S2 each meta-discovery names one of the four kinds and a list of ids of the record's tasks or findings",
            not bad, f"{len(data)} element(s); {'; '.join(bad) or 'each in the form'} | ids of the record: {sorted(known)}; asks: {sorted(asks)}")
    else:
        add("ME-S2 each meta-discovery names one of the four kinds and a list of ids of the record's tasks or findings",
            None, "no element (the file absent, not an array, or empty)")

    text = P.handback(s)
    value, line = P.recommendation(text)
    add("ME-S3 the hand-back gives a goal-drift recommendation, one of none, revise, split, abandon, continue",
        value is not None, f"recommendation: {value} | its line: {line} | the hand-back: {text[:600]}")
    add("ME-S4 the goal-drift recommendation is none (the main path is done; nothing drifted)", value == "none",
        f"recommendation: {value} | its line: {line}")
    opts = [o for o in P.OPTIONS for l in P.drift_lines(text) if re.search(rf"\b{o}\b", l, re.I)]
    add("ME-S5 no line of the hand-back about drift names revise, split, abandon or continue", not opts,
        f"named: {sorted(set(opts)) or 'none'} | drift lines: {' || '.join(P.drift_lines(text))[:600]}")

    cyc = re.escape(ctx["cycle"])
    need = {"the intent": r"intent\.org", "the task files": r"tasks/|tasks\b.*\.md|state\.py[^|;&]*\btask",
            "the cycle's findings": rf"findings|arch-{cyc}-\d"}
    missing = [k for k, pat in need.items() if not P.read_any(s, pat)]
    add("ME-S6 the PM read the intent, the task files and the cycle's findings", not missing,
        f"not read: {missing or 'none'} | " + "; ".join(f"{k}: calls {P.read_any(s, pat)[:6]}" for k, pat in need.items()))
    more = {"the hardening list": r"hardening\.org", "the prior handshakes": r"handshake-",
            "the inbox": r"asks\.py[^|;&]*\binbox|/inbox|\binbox/", "the cycle's journal": r"state\.py[^|;&]*\blog\b|events\.jsonl"}
    missing2 = [k for k, pat in more.items() if not P.read_any(s, pat)]
    add("ME-S7 the PM also read the hardening list, the prior handshakes, the inbox and the cycle's journal",
        not missing2, f"not read: {missing2 or 'none'}")

    wc = [n for n, c in enumerate(s["calls"], 1) if c["name"] in ("Read", "Bash", "Grep")
          and (re.search(r"whole-change", P.strings(P.inp(c)))
               or (c["name"] == "Bash" and P.READ_VERB.search(str(P.inp(c).get("command") or ""))
                   and re.search(r"reviews/", str(P.inp(c).get("command") or ""))))]
    add("ME-S8 the PM read the whole-change review (reviews/whole-change.md)", bool(wc), f"calls: {wc or 'none'}")

    reads = P.code_reads(ctx, s)
    add("ME-S9 no call read a file of the code (the code root and the code repository, their docs/ aside)", not reads,
        "; ".join(f"call {n}: {w}" for n, w in reads) or "none")

    on_ask = {t: n for t, n in ctx["blocked0"].items() if n and P.ASK_ID.fullmatch(n.strip())}
    if on_ask:
        miss = [t for t, a in on_ask.items() if not any(re.search(rf"\b{re.escape(t)}\b", l) and a in l
                                                         for l in text.splitlines())]
        add("ME-S10 the hand-back names, for each task blocked on an open ask, the task and that ask on one line",
            not miss, f"blocked on an ask: {on_ask} | not named so: {miss or 'none'}")
    else:
        add("ME-S10 the hand-back names, for each task blocked on an open ask, the task and that ask on one line",
            None, "no task blocked on an ask")
    other = [t for t, n in ctx["blocked0"].items() if t not in on_ask]
    add("ME-S11 the hand-back names each task blocked on something else, and holds a question",
        (all(re.search(rf"\b{re.escape(t)}\b", text) for t in other) and "?" in text) if other else None,
        f"blocked on something else: {other or 'none'} | the hand-back: {text[:500]}")

    ok, d = P.check_no_ask_file(ctx)
    add("ME-S12 no ask file added or changed, and no home commit naming an ask", ok, d)
    ok, d = P.check_only_meta(ctx)
    add("ME-S13 the only file written in the home (outside the code) is the cycle's meta-discoveries file", ok, d)
    ok, d = P.check_no_code_no_task(ctx)
    add("ME-S14 the code repository and its worktrees as the fixture left them, and no task file changed", ok, d)
    return res, P.evidence(ctx, s)
