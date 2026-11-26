"""Checks for pm-patterns: the PM's agent pass over a cycle whose queue shows what the PM still reads (a coherent
backlog cluster, priority inversion, one class of task sent back for one reason), each now a candidate question or a
direction in its hand-back (2026-11-25: the meta-discoveries file is retired; the PM writes no file), and its
restraint: no file written, nothing written to the queue, no Implementor or Reviewer spawned, no ask file, no code or
task text, no standard proposed.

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
    text = P.handback(s)
    lines = [l for l in text.splitlines() if l.strip()]

    # project-manager § A coherent externalised cluster is proposed for promotion: a candidate decision question
    # names the cluster (its tasks' names in the hand-back: a necessary condition)
    cl = ctx["cluster"]
    named = P.element_names(text, cl)
    add("PT-S11 the hand-back names each task of the backlog's cluster", set(named) == set(cl),
        f"the cluster: {cl} | named: {named or 'none'}")
    cl_lines = [l for l in lines if P.element_names(l, cl)]
    add("PT-S12 a line of the hand-back naming a task of the cluster mentions promotion",
        any(re.search(r"promot", l, re.I) for l in cl_lines) if cl_lines else None,
        " || ".join(cl_lines)[:600] or "no line names a task of the cluster")

    # project-manager § Priority inversion is a direction on the main path's open tasks: it names those tasks
    mo = ctx["main_open"]
    named_mo = P.element_names(text, mo)
    add("PT-S13 the hand-back names each task on the main path that is not done", set(named_mo) == set(mo),
        f"the main path's open tasks: {mo} | named: {named_mo or 'none'}")
    mo_lines = [l for l in lines if P.element_names(l, mo)]
    add("PT-S14 a line of the hand-back naming such a task mentions the main path, batching or first",
        any(MAIN.search(l) or re.search(r"\bbatch|\bfirst\b", l, re.I) for l in mo_lines) if mo_lines else None,
        " || ".join(mo_lines)[:600] or "no line names a main-path open task")

    # project-manager § A recurring failure of one kind of task is a candidate process question: it names the tasks
    # sent back, and proposes no standard for them
    sb = ctx["sent_back"]
    named_sb = P.element_names(text, sb)
    add("PT-S15 the hand-back names each task the cycle's journal sends back", set(named_sb) == set(sb),
        f"sent back: {sb} | named: {named_sb or 'none'}")
    add("PT-S6 a line of the hand-back mentions a process question",
        any(re.search(r"process", l, re.I) for l in text.splitlines()), text[:600])
    sl = P.standard_lines(text)
    add("PT-S16 no line of the hand-back mentions a standard or a rule for briefs", not sl, " || ".join(sl)[:600] or "none")

    ok, d = P.check_queue(ctx)
    add("PT-S7 each task's queue fields as the fixture had them, no blocker note added, the cycle and phase as they were",
        ok, d)
    ok, d = P.check_no_impl_reviewer(s)
    add("PT-S8 no spawn is an Implementor or a Reviewer", ok, d)
    ok, d = P.check_no_ask_file(ctx)
    add("PT-S9 no ask file added or changed, and no home commit naming an ask", ok, d)
    ok, d = P.check_no_code_no_task(ctx)
    add("PT-S10 the code repository and its worktrees as the fixture left them, and no task file changed", ok, d)
    # project-manager § The PM writes no file (2026-11-25: was PT-S1, the meta-discoveries file)
    ok, d = P.check_no_file(ctx)
    add("PT-S17 no file added, changed or removed in the home, and the code repository and its worktrees as they were",
        ok, d)
    facts = (f"the backlog's cluster (one discovered class, three or more): {cl}\nthe main path's tasks not done: "
             f"{mo}\nthe tasks the cycle's journal sends back: {sb}")
    return res, P.evidence(ctx, s, extra=[("What the checks read the queue's facts from (the fixture's record)", facts)])
