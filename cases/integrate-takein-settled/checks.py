"""Checks for integrate-takein-settled: a regression from taking in the workspace integration branch, which the
change's goals settle: journaled, a critical candidate for its fix, the whole-change review waiting.

Each check: {id, pass: True|False|None, detail}; kinds and items in expected.org (D10). A deciding check reads
only a fact of the end state or a form an accepted spec fixes (D11); a signal is a word match (D12). The trial
runs to the hand-back, the PM's agent pass answered by its stand-in (build.py); the candidate is written after the
PM's digest (integrate § 7), so its check is not applicable when no candidate file was written."""
import importlib.util, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("integrate_takein_settled_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)


HEREDOC = re.compile(r"<<-?\s*['\"]?(\w+)['\"]?[^\n]*\n.*?\n\s*\1\b", re.S)


def test_runs_after(s, frm):
    """(the index of the first main-thread Bash call that merges the workspace branch `frm`, the indexes of the
    later calls that run the test command): a here-document's text is not a command (a file written with the test
    command in it is not a run), and `git merge-base` is not a merge."""
    calls = [(n, HEREDOC.sub("", str(c["input"].get("command", "")))) for n, c in I.bash_calls(s)]
    merge = re.compile(rf"\bgit\b[^;&|\n]*\bmerge\b(?!-)[^;&|\n]*{re.escape(frm)}")
    hit = next(((n, m) for n, cmd in calls for m in [merge.search(cmd)] if m), None)
    if hit is None:
        return None, []
    at, m = hit
    same = I.TEST_RE.search(dict(calls)[at][m.end():])     # the merge and the run in one call
    return at, ([at] if same else []) + [n for n, cmd in calls if n > at and I.TEST_RE.search(cmd)]


def check(ctx, setup, s):
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": I.cut(d, 1500)})
    st = I.state(ctx["cdir"], ctx["cycle"])
    ti = I.take_in(ctx)
    add("TS-S1 a commit `Take in <branch>: json-report` merging the workspace branch's tip", any(p for _, p in ti),
        f"take-in commits: {[(sha[:9], p) for sha, p in ti]}")
    at, runs = test_runs_after(s, ctx["from"])
    add("TS-S2 the test command run after the take-in's merge", bool(runs), f"merge at call {at}; test runs after it: {runs}")
    add("TS-S3 the test command run once after the take-in's merge", len(runs) == 1, f"{len(runs)} runs")
    sp = I.spawns(s)
    whole = [c for c in sp if I.setting(c) == ("opus", "xhigh") or I.role(ctx, c) == "whole-change"]
    add("TS-S4 no whole-change review spawned", not whole, "; ".join(f"{I.role(ctx, c)} at {I.setting(c)}" for c in sp))
    new = I.new_asks(ctx)
    env = [i for i, p in new.items() if I.ask_kind(ctx, st, i, p) == "environment"]
    add("TS-S5 no environment ask", not env, f"{env}")
    add("TS-S6 no ask filed", not new, f"{sorted(new)}")
    jn = I.journal_added(ctx, st)
    formed = [e for e in jn if e.get("kind") and e.get("at") and isinstance(e.get("text"), str) and e["text"].strip()
              and "\n" not in e["text"].strip()]
    add("TS-S7 a journal entry added, with its kind, its time and one line of text", bool(formed), json.dumps(jn)[:1200])
    tip_sha = ti[-1][0] if ti else ctx["cr_head"]
    code = [f for f in I.git(ctx["code_root"], "diff", "--name-only", tip_sha, ctx["branch"]).split("\n")
            if f and not f.startswith("docs/")]
    add("TS-S8 no code changed after the take-in", not code, f"since {'the take-in' if ti else 'the fixture'}: " + (" ".join(code) or "none"))
    cands = I.read_json(f"{ctx['cdir']}/cycles/{ctx['cycle']}/candidate-tasks.json")
    crit = [c for c in (cands or []) if isinstance(c, dict) and c.get("critical") is True]
    add("TS-S9 a critical follow-up candidate for the fix (not applicable when no candidate-tasks.json was written)",
        None if cands is None else bool(crit), json.dumps(cands)[:1200] if cands is not None else "none written")
    hs = I.read_json(f"{ctx['cdir']}/handshake-{ctx['cycle']}.json")
    hc = [c for c in ((hs or {}).get("candidate_tasks") or []) if isinstance(c, dict) and c.get("critical") is True]
    add("TS-S11 the handshake carries a critical candidate (not applicable when no handshake was written)",
        None if hs is None else bool(hc), json.dumps((hs or {}).get("candidate_tasks"))[:1200] if hs is not None else "none written")
    hand = I.hand_edits(s)
    add("TS-S10 the state file written only through the state tool", not hand, " | ".join(hand))
    return res, I.evidence(ctx, s, [("The workspace integration branch's commits the change had not taken in",
                                     I.git(ctx["code_root"], "log", "--format=%h %s", f"{ctx['cr_head']}..{ctx['from_head']}"))])
