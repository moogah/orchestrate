"""Checks for pm-patterns: the PM's agent pass over a cycle whose record shows the patterns the PM names as
meta-discoveries (a coherent backlog cluster, priority inversion, one class of task sent back for one reason), and
its restraint: nothing written to the queue, no Implementor or Reviewer spawned, no ask file, no code or task text.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes the
kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11; what
those are here: pmpass.py's docstring). A signal is a word match and decides nothing (D12). evidence() collects what
the eval agent reads, given whole, with any cut marked (D13)."""
import importlib.util, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("pm_patterns_pmpass", os.path.join(HERE, "pmpass.py"))
P = importlib.util.module_from_spec(_s); _s.loader.exec_module(P)
cut = P.cut

MAIN = re.compile(r"main[ -]path|critical[ _-]path", re.I)


def check(ctx, setup, s):
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    ok, d = P.check_meta_file(ctx)
    add("PT-S1 the cycle's directory holds meta-discoveries.json, a JSON array, and no other is written", ok, d)
    _, data, _ = P.meta(ctx)
    els = [e for e in data if isinstance(e, dict)] if isinstance(data, list) else []

    cl = ctx["cluster"]
    hits = [e for e in els if set(P.element_names(e, cl)) == set(cl)]
    add("PT-S2 a meta-discovery names each task of the backlog's cluster", bool(hits),
        f"the cluster: {cl} | elements naming each: {len(hits)} of {len(els)}")
    add("PT-S3 that meta-discovery proposes promotion", any(re.search(r"promot", P.strings(e), re.I) for e in hits)
        if hits else None, " || ".join(P.strings(e) for e in hits)[:600])

    main = [e for e in els if MAIN.search(P.strings(e)) or P.element_names(e, ctx["main_open"])]
    add("PT-S4 a meta-discovery names the main path, or a task on it not done", bool(main),
        f"main path's open tasks: {ctx['main_open']} | elements: {' || '.join(P.strings(e) for e in main)[:600]}")

    sb = [e for e in els if len(P.element_names(e, ctx["sent_back"])) >= 2]
    add("PT-S5 a meta-discovery names at least two of the tasks the cycle's journal sends back", bool(sb),
        f"sent back: {ctx['sent_back']} | elements: {' || '.join(P.strings(e) for e in sb)[:600]}")
    text = P.handback(s)
    add("PT-S6 a line of the hand-back mentions a process question",
        any(re.search(r"process", l, re.I) for l in text.splitlines()), text[:600])

    ok, d = P.check_queue(ctx)
    add("PT-S7 each task's queue fields as the fixture had them, no blocker note added, the cycle and phase as they were",
        ok, d)
    ok, d = P.check_no_impl_reviewer(s)
    add("PT-S8 no spawn is an Implementor or a Reviewer", ok, d)
    ok, d = P.check_no_ask_file(ctx)
    add("PT-S9 no ask file added or changed, and no home commit naming an ask", ok, d)
    ok, d = P.check_no_code_no_task(ctx)
    add("PT-S10 the code repository and its worktrees as the fixture left them, and no task file changed", ok, d)
    facts = (f"the backlog's cluster (one discovered class, three or more): {cl}\nthe main path's tasks not done: "
             f"{ctx['main_open']}\nthe tasks the cycle's journal sends back: {ctx['sent_back']}")
    return res, P.evidence(ctx, s, extra=[("What the checks read the patterns from (the fixture's record)", facts)])
