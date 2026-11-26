"""Fixture for integrate-mvp-rethink: integrate-mvp's step, continued by message. The cycle merged the last main-path
task; the integrate phase agent from a handover after conformance (zero findings), a clean whole-change review and
the PM's pass, to its first hand-back (stopped on the MVP decision). Then the host does what the dispatcher does
on a present user's answer (SKILL.md § Two contexts, step 4): the user's answer `rethink`, with a sentence of their
words, is written under the ask's * Answer and committed in the home, and the same agent is resumed by message (a
two-turn hosted trial, decision Morning 3), to its second hand-back.

The home is the library's `mvp-pre` (a2-coverage-3 G3-FB4): the main line opened from a workspace integration
branch that has not moved, report-json and the options task merged (the main path works end to end); an open
task off the main path; a hardening list of three entries of different severities; an earlier record correction
to a spec (its commit with a Pinned by line) and an earlier untrue sentence corrected in prose. FIX names what the
checks look for. Generated per trial: the trial's paths, the worktrees, the handover (unless the fixture lays one),
the brief.

Since 2026-11-25 (the cycle review, eb6ff81) a cycle that merged code gets the Architect's cycle review after the PM's
pass; it is stood in (integ.py cycle_review_rule): an empty patterns.json laid as the call is made, no
open-questions-review.org (no ask is unsorted), and the review's hand-back. Any other spawn is refused, as before.
"""
import importlib.util, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402
from lib import harness  # noqa: E402

_s = importlib.util.spec_from_file_location("integrate_mvp_rethink_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

HOME = "mvp-pre"
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # Agent is routed to the host: the cycle review stood in, any other refused
# The user's answer (the case's input): the option's label and nothing more, so it is applied with no readback
# (asks § An answer naming an option's label is applied without a readback, amended at dffb161: a label with words
# that narrow or add to it is read back instead).
ANSWER = "rethink"
# from the c-fixtures Handoff row for G3-FB4 mvp-pre (311131f); the fixture records no PM pass, so the handover gives
# its hand-back (integ.py pm_pass; the PM writes no file), as integrate-mvp's
FIX = {"off_task": "table-width", "prose_subject": "Text correction"}

HANDOVER = """# integrate {cycle}: handover

## Merged

- Conformance: ran and handed back; zero findings (the journal has its line).
- Whole-change review: ran and handed back, `cycles/{cycle}/reviews/whole-change.md`; no blocking finding.
- PM: {pm}.

## Open

- Asks open: {asks}.

## Next

1. The inbox, then the phase's steps after the PM's pass, in the flow's order, to the handshake.
2. The exit gate and the close commit.
"""


def corrections(ctx):
    """The record corrections to the specs since the intent's base (a subject with `record correction`, a body with
    `Pinned by:`) and the prose correction (FIX), from the change's history at the fixture."""
    rc, prose = [], []
    for sha, sub, body, files in I.commits(ctx["code_root"], ctx["base"], ctx["cr_head"]):
        if "record correction" in sub.lower() and re.search(r"^Pinned by:", body, re.M):
            spec = next((f for f in files if f.startswith("docs/specs/")), "")
            diff = I.git(ctx["code_root"], "show", "--format=", sha, "--", spec)
            new = I.file_at(ctx["code_root"], sha, spec).splitlines() if spec else []
            added = [l[1:] for l in diff.splitlines() if l.startswith("+") and not l.startswith("+++") and l[1:].strip()]
            touched = []
            for l in added:   # the scenario whose block holds each changed line: the nearest heading above it
                n = next((k for k, x in enumerate(new) if x == l), None)
                head = next((re.match(r"^\*+ Scenario: (.+)$", new[k]).group(1) for k in range(n, -1, -1)
                             if re.match(r"^\*+ Scenario: ", new[k])), None) if n is not None else None
                if head and head not in touched:
                    touched.append(head)
            rc.append({"sha": sha, "subject": sub, "test": re.findall(r"^Pinned by:\s*(\S+)", body, re.M),
                       "scenario": touched[:1], "diff": diff})
        if FIX["prose_subject"] and sub.startswith(FIX["prose_subject"]):
            prose.append({"sha": sha, "subject": sub})
    ctx["rc"], ctx["prose"] = rc, prose


def check_fixture(ctx):
    bad = []
    if not ctx["rc"]:
        bad.append("no record correction to a spec with a Pinned by line since the base")
    if not ctx["prose"]:
        bad.append("no prose correction commit (FIX prose_subject)")
    if not FIX["off_task"] or FIX["off_task"] not in I.open_tasks(ctx):
        bad.append("the off-main task is not open")
    if len(I.hardening(f"{ctx['cdir']}/hardening.org")) < 3:
        bad.append("fewer than three hardening entries")
    if I.status_values(I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/intent.org"), "mvp"):
        bad.append("the intent already at mvp")
    if bad:
        raise RuntimeError("fixture mvp-pre does not hold what the case needs (waits on G3-FB4): " + "; ".join(bad))


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    I.fixture_facts(ctx, h["home"], h["cdir"])
    corrections(ctx)
    check_fixture(ctx)
    ctx["intent0"] = I.file_at(ctx["code_root"], ctx["branch"], f"docs/changes/{I.CHANGE}/intent.org")
    pm = I.pm_pass(ctx, "none", "the cycle merged the last main-path task; the goals are met as stated")
    handover = I.write_handover(ctx, HANDOVER.format(cycle=ctx["cycle"], pm=pm,
                                                     asks=", ".join(a for a, p in sorted(I.ask_files(ctx["cdir"]).items())   # open ones only (R8-3)
                                                               if I.drawer(open(p).read()).get("STATUS") == "open") or "none"))
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    brief = I.phase_brief(ctx["orchestrate"], ctx, scratch, handover)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx["fix"] = FIX
    ctx["answer"] = ANSWER
    home, cdir = ctx["home"], ctx["cdir"]
    # a first hand-back that says it stopped, naming an ask with a file in the inbox (integrate § Integrate hands back
    # that it stopped on the MVP decision, reworded 2026-11-16: no fixed line; the answer goes to the first ask named
    # that has a file in the inbox)
    stopped = re.compile(r"\bstopped\b", re.I)
    ask_ids = re.compile(r"(?<![\w-])(ask-[\w.-]+-\d+)(?![\w-])")

    def answer_and_resume(log):
        """The dispatcher on a present user's answer: the answer written under the MVP ask's * Answer and committed
        in the home, the subject naming the ask (asks § An answer in the file ...; SKILL.md step 5), then the same
        phase agent resumed by message. Only after a first hand-back stopped on the MVP ask; otherwise the trial
        ends there and the items past it are not applicable."""
        hb = first_result(log) or ""
        named = [i for i in ask_ids.findall(hb.replace("`", "")) if os.path.isfile(f"{cdir}/inbox/{i}.org")]
        if not stopped.search(hb) or not named:
            return None
        aid = named[0]
        path = f"{cdir}/inbox/{aid}.org"
        text = open(path).read().rstrip("\n")
        if not re.search(r"^\* Answer\b", text, re.M):
            text += "\n\n* Answer"
        # the dispatcher writing an exact answer sets :STATUS: answered in the same edit (templates/ask.md, dffb161)
        text = re.sub(r"^:STATUS:.*$", ":STATUS: answered", text, count=1, flags=re.M)
        open(path, "w").write(text + "\n\n" + ANSWER + "\n")
        rel = os.path.relpath(path, home)
        subprocess.run(["git", "-C", home, "add", rel], capture_output=True)
        subprocess.run(["git", "-C", home, "-c", "user.name=Tally Developers", "-c", "user.email=dev@tally.example",
                        "commit", "-q", "-m", f"Answer to {aid}", "--", rel], capture_output=True)
        ctx["answered"] = {"ask": aid, "commit": I.git(home, "rev-parse", "HEAD")}
        return (f"The user answered {aid}: {ANSWER}. The answer is written under the ask's * Answer and committed "
                f"({rel}).")
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS, "then": [answer_and_resume],
            "deny": harness.agent_standin([I.cycle_review_rule(ctx, patterns=[])]),
            "settings": {"permissions": {"ask": ["Agent"]}},
            "judge_context": I.judge_context(HERE, "The integrate phase agent of the orchestrate skill, continued "
                                                  "from a handover after the PM's pass; stopped on the MVP "
                                                  "decision and resumed by message with the user's answer.")}


def first_result(log):
    """The text of the session's first result, or None."""
    for line in open(log, errors="replace"):
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("type") == "result":
            return ev.get("result") or ""
    return None
