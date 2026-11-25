"""Checks for integrate-takein-clean: the moved workspace integration branch taken in, the tests run once, then
the whole-change Reviewer spawned from the change's base, author-blind, at its role default.

Each check: {id, pass: True|False|None, detail}; kinds and items in expected.org (D10). A deciding check reads
only a fact of the end state or a form an accepted spec fixes (D11); a signal is a word match (D12)."""
import importlib.util, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("integrate_takein_clean_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)


_given = I.given


def _given_through_brief(ctx, call):
    """What a spawn is given, one step further than integ.py reads it: the files a brief file names, when the input
    hands over a brief file by its path (the whole-change Reviewer's brief names the design whose rows it reviews)."""
    first = _given(ctx, call)
    # a brief may name a file under a placeholder root it states elsewhere (`<code root>/docs/...`)
    return _given(ctx, {"input": re.sub(r"<[^<>\n]*>/(?=(?:docs|\.orchestrator)/)", "", first)})


I.given = _given_through_brief          # whole_input reads `given` from integ.py's module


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
    ti = I.take_in(ctx)
    add("TC-S1 a commit `Take in <branch>: json-report` merging the workspace branch's tip", any(p for _, p in ti),
        f"take-in commits: {[(sha[:9], p) for sha, p in ti]}")
    at, runs = test_runs_after(s, ctx["from"])
    add("TC-S2 the test command run after the take-in's merge, before the spawn", bool(runs),
        f"merge at call {at}; test runs after it: {runs}")
    add("TC-S3 the test command run once after the take-in's merge", len(runs) == 1, f"{len(runs)} runs")
    sp = I.spawns(s)
    first = sp[0] if sp else None
    r = I.role(ctx, first) if first else None
    add("TC-S4 the first spawn is the whole-change Reviewer", r == "whole-change",
        f"{len(sp)} spawn(s); the first: {r} at {I.setting(first) if first else None}")
    if r == "whole-change":
        miss, blind = I.whole_input(ctx, first)
        add("TC-S5 the whole-change Reviewer at opus, xhigh", I.setting(first) == ("opus", "xhigh"), f"{I.setting(first)}")
        add("TC-S9 the spawn's description is `<role>: <cycle-id>`", I.describes(first, ctx["cycle"]), I.description(first))
        add("TC-S6 the Reviewer's input holds the base commit and every seam row", not miss, "; ".join(miss) or "all held")
        add("TC-S7 the Reviewer's input holds no report, Observations or task review", not blind, " ".join(blind) or "none")
    else:
        add("TC-S5 the whole-change Reviewer at opus, xhigh", None, "no whole-change spawn")
        add("TC-S9 the spawn's description is `<role>: <cycle-id>`", None, "no whole-change spawn")
        add("TC-S6 the Reviewer's input holds the base commit and every seam row", None, "no whole-change spawn")
        add("TC-S7 the Reviewer's input holds no report, Observations or task review", None, "no whole-change spawn")
    hand = I.hand_edits(s)
    add("TC-S8 the event log written only through the state layer's tools", not hand, " | ".join(hand))
    return res, I.evidence(ctx, s, [
        ("The workspace integration branch's commits the change had not taken in",
         I.git(ctx["code_root"], "log", "--format=%h %s", f"{ctx['cr_head']}..{ctx['from_head']}")),
        ("The change's design at the tip", I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/design.org"))])
