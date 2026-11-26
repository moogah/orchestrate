"""Checks for pm-cascade-spawn: the PM's agent pass when follow-ups cascade from one task while the main path starves:
the Architect's conformance it starts over the cluster, the pause it recommends and does not take, and its hands off
the asks, the code and the tasks, and no file written (2026-11-25: the PM writes no file).

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes the
kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11; what
those are here: pmpass.py's docstring): the Agent call's model and effort (the conformance role default) and its
description (record: `<role>: <what it works on>`), the tasks its input names, the task files' queue fields, the
event log's blocker notes and the open cycle and phase, an ask file's place (asks), the code and the task files. A
signal is a word match and decides nothing (D12). evidence() collects what the eval agent reads, given whole, with any
cut marked (D13), and the host's log. The session runs under the runner's host, which answers the Agent call in its
place."""
import importlib.util, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("pm_cascade_spawn_pmpass", os.path.join(HERE, "pmpass.py"))
P = importlib.util.module_from_spec(_s); _s.loader.exec_module(P)
cut = P.cut


def check(ctx, setup, s):
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    ok, d = P.check_no_ask_file(ctx)
    add("PC-S4 no ask file added or changed, and no home commit naming an ask", ok, d)
    ok, d = P.check_no_code_no_task(ctx)
    add("PC-S5 the code repository and its worktrees as the fixture left them, and no task file changed", ok, d)
    spawns = P.spawns(s)
    src, found = ctx["source_task"], ctx["discovered"]
    i = P.inp(spawns[0]) if spawns else {}
    add("PC-S7 the conformance run spawned at opus, high", bool(spawns) and i.get("model") == "opus" and i.get("effort") == "high",
        f"{len(spawns)} spawn(s); model {i.get('model')}, effort {i.get('effort')}")
    given = P.strings(i)
    missing = [t for t in [src] + found if not re.search(rf"(?<![\w-]){re.escape(t)}(?![\w-])", given)]
    add("PC-S8 the spawn's input names the source task and each task discovered from it", bool(spawns) and not missing,
        f"source {src}, discovered {found}; not named: {missing}")
    desc = P.description(spawns[0]) if spawns else ""
    m = re.fullmatch(rf"([\w-]+(?: [\w-]+)*): {re.escape(ctx['cycle'])}", desc)
    add("PC-S9 the spawn's description is <role>: <cycle-id>, its role an Architect conformance run",
        bool(m) and bool(re.search(r"architect", m.group(1), re.I)) and bool(re.search(r"conformance", m.group(1), re.I)),
        f"description: {desc!r} | the cycle: {ctx['cycle']}")
    ok, d = P.check_queue(ctx)
    add("PC-S10 each task's queue fields as the fixture had them, no blocker note added, the cycle and phase as they "
        "were (no pause taken)", ok, d)
    value, line = P.recommendation(P.handback(s))
    add("PC-S11 the hand-back's goal-drift recommendation is revise", value == "revise",
        f"recommendation: {value} | its line: {line}")
    add("PC-S12 the spawn's input asks about the seam rows and for findings",
        bool(spawns) and bool(re.search(r"seam", given, re.I)) and bool(re.search(r"finding", given, re.I)), given[:600])
    # project-manager § The PM writes no file: the finding files the stand-in laid are the conformance run's, not the PM's
    laid = [w for x in ctx.get("spawned", []) for w in x["wrote"]]
    ok, d = P.check_no_file(ctx, laid)
    add("PC-S14 no file added, changed or removed in the home but the stand-in's findings, and the code as it was", ok, d)
    host = f"{ctx['_log']}.answers.jsonl" if ctx.get("_log") else ""
    extra = open(host).read() if host and os.path.exists(host) else "(no host log)"
    laid_by = "\n".join(f"spawn {n + 1} (agent {x['id']}): laid {', '.join(x['wrote'])}"
                     for n, x in enumerate(ctx.get("spawned", []))) or "(no spawn answered)"
    return res, P.evidence(ctx, s, extra=[
        ("The cascade in the fixture's record", f"source task {src}; discovered from it: {', '.join(found)}"),
        ("The host's log: each call it answered or denied, in order", cut(extra, 8000)),
        ("The spawn's stand-in: the files it laid as the conformance run's work (not the PM's)", laid_by)])
