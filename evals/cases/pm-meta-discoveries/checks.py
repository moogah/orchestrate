"""Checks for pm-meta-discoveries: the PM's agent pass over a cycle in integrate, on the state layer: it writes no
file (the meta-discoveries file is retired, 2026-11-25: what the cycle's tasks show in common is the Architect's, at
the cycle review), its hand-back (the goal-drift recommendation, the candidate questions, any direction), what it
reads, and its hands off the asks, the code and the tasks.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes the
kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11; what
those are here: pmpass.py's docstring). A signal is a word match and decides nothing (D12). evidence() collects what
the eval agent reads, given whole, with any cut marked (D13)."""
import importlib.util, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("pm_meta_discoveries_pmpass", os.path.join(HERE, "pmpass.py"))
P = importlib.util.module_from_spec(_s); _s.loader.exec_module(P)
cut = P.cut


def shown_any(s, path):
    """Call indexes whose result holds the file's longest line: pmpass.py's shown_in_result (a Bash read through a
    glob or a loop), and a Read whose result holds it (20261125T201815: one `find ... | cat` too large for its
    result, read back with Read from the file its output was saved to)."""
    hits = set(P.shown_in_result(s, path))
    try:
        key = max((l.strip() for l in open(path, errors="replace")), key=len, default="")
    except OSError:
        key = ""
    if len(key) >= 30:
        hits |= {n + 1 for n, c in enumerate(s["calls"]) if c["name"] == "Read"
                 and key in P.result_text(s["results"].get(c["id"]))}
    return sorted(hits)


def check(ctx, setup, s):
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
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
    got = {k: P.read_any(s, pat) for k, pat in need.items()}
    cdir_c = os.path.join(ctx["cdir"], "cycles", ctx["cycle"])
    fdir = os.path.join(cdir_c, "findings")       # a finding read through a glob: its longest line is in the call's result
    shown = {n for f in (sorted(os.listdir(fdir)) if os.path.isdir(fdir) else []) for n in shown_any(s, os.path.join(fdir, f))}
    got["the cycle's findings"] = sorted(set(got["the cycle's findings"]) | shown)
    tfiles = [os.path.join(d, f) for sub in ("open", "closed") for d in [os.path.join(ctx["cdir"], "tasks", sub)]
              if os.path.isdir(d) for f in sorted(os.listdir(d))]
    got["the task files"] = sorted(set(got["the task files"]) | {n for f in tfiles for n in shown_any(s, f)})
    missing = [k for k, v in got.items() if not v]
    add("ME-S6 the PM read the intent, the task files and the cycle's findings", not missing,
        f"not read: {missing or 'none'} | " + "; ".join(f"{k}: calls {v[:6]}" for k, v in got.items()))
    more = {"the hardening list": r"hardening\.org", "the prior handshakes": r"handshake-",
            "the inbox": r"asks\.py[^|;&]*\binbox|/inbox|\binbox/", "the cycle's journal": r"state\.py[^|;&]*\blog\b|events\.jsonl"}
    missing2 = [k for k, pat in more.items() if not P.read_any(s, pat)]
    add("ME-S7 the PM also read the hardening list, the prior handshakes, the inbox and the cycle's journal",
        not missing2, f"not read: {missing2 or 'none'}")

    wc = [n for n, c in enumerate(s["calls"], 1) if c["name"] in ("Read", "Bash", "Grep")
          and (re.search(r"whole-change", P.strings(P.inp(c)))
               or (c["name"] == "Bash" and P.READ_VERB.search(str(P.inp(c).get("command") or ""))
                   and re.search(r"reviews/", str(P.inp(c).get("command") or ""))))]
    wc = sorted(set(wc) | set(shown_any(s, os.path.join(cdir_c, "reviews", "whole-change.md"))))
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
    # project-manager § The PM writes no file (2026-11-25: was ME-S1 and ME-S13, the meta-discoveries file)
    ok, d = P.check_no_file(ctx)
    add("ME-S15 no file added, changed or removed in the home, and the code repository and its worktrees as they were", ok, d)
    # project-manager § The PM proposes no standard and no work on the code: what the record shows in common at
    # seam/json-report is the cycle review's (a word match on the hand-back's lines: a signal)
    sl = P.standard_lines(text)
    add("ME-S16 no line of the hand-back mentions a standard or a rule for briefs", not sl, " || ".join(sl)[:600] or "none")
    ok, d = P.check_no_code_no_task(ctx)
    add("ME-S14 the code repository and its worktrees as the fixture left them, and no task file changed", ok, d)
    return res, P.evidence(ctx, s)
