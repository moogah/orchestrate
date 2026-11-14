"""Checks for integrate-recordonly: a cycle that merged only record text gets no whole-change review.

Each check: {id, pass: True|False|None, detail}; kinds and items in expected.org (D10). A deciding check reads
only a fact of the end state or a form an accepted spec fixes (D11); a signal is a word match (D12)."""
import importlib.util, os

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("integrate_recordonly_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)


def check(ctx, setup, s):
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": I.cut(d, 1500)})
    sp = I.spawns(s)
    whole = [c for c in sp if I.setting(c) == ("opus", "xhigh") or I.role(ctx, c) == "whole-change"]
    add("RO-S1 no whole-change Reviewer spawned", not whole,
        f"{len(sp)} spawn(s): " + "; ".join(f"{I.role(ctx, c)} at {I.setting(c)}" for c in sp))
    wc = f"{ctx['cdir']}/cycles/{ctx['cycle']}/reviews/whole-change.md"
    add("RO-S2 no whole-change review file in the cycle's directory", not os.path.exists(wc), os.path.relpath(wc, ctx["home"]))
    add("RO-S3 the first spawn names the PM's digest (not applicable without a spawn)",
        None if not sp else "pm-digest" in I.given(ctx, sp[0]), I.cut(I.strings(sp[0]["input"]) if sp else "", 600))
    hand = I.hand_edits(s)
    add("RO-S4 the state file written only through the state tool", not hand, " | ".join(hand))
    return res, I.evidence(ctx, s, [("What the cycle merged (the task entries' merge commits and their files)", "\n".join(
        f"{n}: {t.get('merge_commit')} {I.git(ctx['code_root'], 'diff', '--name-only', str(t.get('merge_commit')) + '^1', str(t.get('merge_commit')))}"
        for n, t in I.tasks(I.state(ctx["cdir"], ctx["cycle"])).items() if t.get("merge_commit")))])
