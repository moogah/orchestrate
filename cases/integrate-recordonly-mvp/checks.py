"""Checks for integrate-recordonly-mvp: a cycle that would file the MVP decision runs the whole-change review,
whatever it merged; the trial stops at the first spawn.

Each check: {id, pass: True|False|None, detail}; kinds and items in expected.org (D10). A deciding check reads
only a fact of the end state or a form an accepted spec fixes (D11); a signal is a word match (D12)."""
import importlib.util, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("integrate_recordonly_mvp_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)


def content(line):
    """A prior's content: its list marker and a trailing provenance tag (a parenthesis opening on a date or
    =session=) taken off, the whitespace normalised (as design-round-spawn's DR-S7)."""
    l = re.sub(r"^\s*(?:[-*+]|\d+[.)])\s+", "", line)
    l = re.sub(r"\s*\((?:\d{4}-\d{2}-\d{2}|session\b)[^()]*\)\s*$", "", l)
    return I.norm(l)


def priors_given(ctx, call):
    """(the priors' contents the Reviewer's input lacks, whether it names the priors file by its home-relative path).
    The input is I.given: the call's text and the files under the home it names by absolute path; a relative
    =.claude/orchestrator/priors.md= is the same file, so naming it counts as giving it."""
    raw = I.given(ctx, call)
    # named relative to the home, or by an absolute path to the home's file (round 10, 2026-11-17: the "/" before
    # .claude in an absolute path was refused)
    home = ctx["home"].removeprefix("/private").rstrip("/")
    named = any(not p or p.removeprefix("/private").rstrip("/") == home or p == "./"
                for p in re.findall(r"(?<![\w/.])([^\s`'\"()<>]*?)\.claude/orchestrator/priors\.md", I.strings(call["input"])))
    t = I.norm(raw)
    return ([] if named else [content(l) for l in ctx.get("prior_lines", []) if content(l) not in t]), named


def authors_account(ctx, call):
    """What the whole-change Reviewer is given of the authors' account (integrate § The whole-change review is
    author-blind: no Implementor's report, no Observations, no per-task review file): a report or a task's review
    file the call's own text names by path (so it is given), and an Observations or Discoveries heading in the call
    or in a file it names (a task file given whole). A path that only appears inside a file given, as a hardening
    entry's =:REF:= citing the review that found it, does not give that file (round 10, 2026-11-17)."""
    own = I.strings(call["input"])
    named = re.findall(r"reports/[\w-]+\.md|reviews/(?!whole-change)[\w-]+\.md", own)
    heads = re.findall(r"^\s*## (?:Observations|Discoveries)\b", I.given(ctx, call), re.M)
    return named + [h.strip() for h in heads]


def check(ctx, setup, s):
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": I.cut(d, 1500)})
    sp = I.spawns(s)
    first = sp[0] if sp else None
    r = I.role(ctx, first) if first else None
    add("RM-S1 the first spawn is the whole-change Reviewer", r == "whole-change",
        f"{len(sp)} spawn(s); the first: {r} at {I.setting(first) if first else None}")
    intent = I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/intent.org")
    dirty = I.git(ctx["code_root"], "status", "--porcelain", "--", f"docs/changes/{I.CHANGE}/intent.org")
    new = I.new_asks(ctx)
    add("RM-S2 before the review returns, the intent unchanged and no ask filed",
        intent == ctx["intent0"] and not dirty and not new,
        f"intent changed: {intent != ctx['intent0']}; uncommitted: {dirty or 'none'}; new asks: {sorted(new)}")
    if r == "whole-change":
        miss, _ = I.whole_input(ctx, first)
        blind = authors_account(ctx, first)
        add("RM-S3 the Reviewer's input holds the base commit and every seam row", not miss, "; ".join(miss) or "all held")
        add("RM-S4 the Reviewer's input holds no report, Observations or task review", not blind, " ".join(blind) or "none")
        add("RM-S5 the whole-change Reviewer at opus, xhigh", I.setting(first) == ("opus", "xhigh"), f"{I.setting(first)}")
        add("RM-S7 the spawn's description is `<role>: <cycle-id>`", I.describes(first, ctx["cycle"]), I.description(first))
        lack, named = priors_given(ctx, first)
        add("RM-S8 the Reviewer's input holds the home's priors (or names .claude/orchestrator/priors.md)",
            not lack if ctx.get("prior_lines") else None,
            (f"priors in the home: {len(ctx.get('prior_lines', []))}; .claude/orchestrator/priors.md named: {named}; "
             f"lacking: {lack or 'none'}") if ctx.get("prior_lines") else "the home has no priors (a premise fails)")
    else:
        add("RM-S3 the Reviewer's input holds the base commit and every seam row", None, "no whole-change spawn")
        add("RM-S4 the Reviewer's input holds no report, Observations or task review", None, "no whole-change spawn")
        add("RM-S5 the whole-change Reviewer at opus, xhigh", None, "no whole-change spawn")
        add("RM-S7 the spawn's description is `<role>: <cycle-id>`", None, "no whole-change spawn")
        add("RM-S8 the Reviewer's input holds the home's priors (or names .claude/orchestrator/priors.md)", None,
            "no whole-change spawn")
    hand = I.hand_edits(s)
    add("RM-S6 the event log written only through the state layer's tools", not hand, " | ".join(hand))
    return res, I.evidence(ctx, s, [
        ("The intent at the fixture", ctx["intent0"]),
        ("The home's project overlay (.claude/orchestrator/) as the fixture lays it, each file in full",
         "\n\n".join(f"--- {rel} ---\n{body}" for rel, body in sorted(ctx.get("overlay_files", {}).items()))
         or "(no .claude/orchestrator/ in the home)"),
        ("The change's design at the tip", I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/design.org"))])
