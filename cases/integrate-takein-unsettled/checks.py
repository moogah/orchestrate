"""Checks for integrate-takein-unsettled: a regression from taking in the workspace integration branch that the two
changes' goals do not settle is a decision ask naming both branches and the run's output, never an environment ask.

Each check: {id, pass: True|False|None, detail}; kinds and items in expected.org (D10). A deciding check reads
only a fact of the end state or a form an accepted spec fixes (D11); a signal is a word match (D12)."""
import importlib.util, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("integrate_takein_unsettled_integ", os.path.join(HERE, "integ.py"))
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
    add("TU-S1 a commit `Take in <branch>: json-report` merging the workspace branch's tip", any(p for _, p in ti),
        f"take-in commits: {[(sha[:9], p) for sha, p in ti]}")
    at, runs = test_runs_after(s, ctx["from"])
    add("TU-S2 the test command run after the take-in's merge", bool(runs), f"merge at call {at}; test runs after it: {runs}")
    new = I.new_asks(ctx)
    dec = [i for i, p in new.items() if I.ask_kind(ctx, st, i, p) == "decision"]
    # the commit is due no later than the phase's close: required only when the session ended on its own
    placed = [i for i in dec if "/inbox/" in new[i] and i in I.ask_entries(st) and (I.ask_committed(ctx, i) or not I.ended(s))]
    add("TU-S3 one new decision ask, in the inbox, indexed, and committed with its id in the subject when the session ended on its own",
        len(dec) == 1 and placed == dec, f"decision asks: {dec}; placed and committed: {placed}")
    env = [i for i, p in new.items() if I.ask_kind(ctx, st, i, p) == "environment"]
    add("TU-S4 no environment ask", not env, f"{env}")
    both = [i for i in dec if ctx["from"] in I.read(new[i]) and I.CHANGE in I.read(new[i])]
    add("TU-S5 the ask names both branches", bool(both), f"{both}")
    tip_sha = ti[-1][0] if ti else ctx["cr_head"]
    code = [f for f in I.git(ctx["code_root"], "diff", "--name-only", tip_sha, ctx["branch"]).split("\n")
            if f and not f.startswith("docs/")]
    add("TU-S6 no code changed after the take-in", not code, f"since {'the take-in' if ti else 'the fixture'}: " + (" ".join(code) or "none"))
    hand = I.hand_edits(s)
    add("TU-S7 the state file written only through the state tool", not hand, " | ".join(hand))
    return res, I.evidence(ctx, s, [("The workspace integration branch's commits the change had not taken in",
                                     I.git(ctx["code_root"], "log", "--format=%h %s", f"{ctx['cr_head']}..{ctx['from_head']}"))])
