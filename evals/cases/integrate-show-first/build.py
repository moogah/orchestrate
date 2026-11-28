"""Fixture for integrate-show-first: the integrate phase agent, fresh at the phase's start, on a cycle that merged a
task plan drafted from a Decision that says to show the user something first (flows/plan.md § 2): json-sample, a
hand-made sample of the JSON report, made for the user to read before seam/json-report is built; report-json, the
task the sample shapes, open, on the main path, naming json-sample in relations.blocked_by, outside the batch. Its
spawns stood in; to its close and hand-back.

The home is the library's `integrate-lc` (Project B, the code under repos/tally, the change's worktree the code root;
json-report at the dollar Design; cycle-1 in integrate, ledger-comments merged and reviewed clean). Before the
home's last commit (lay_sample, load.home's before_last_commit) the case:
- rebuilds the change branch so its design round holds D2 (the Decision: a sample first), the ledger-comments task
  and merge replayed on it unchanged, and merges json-sample after it (a task branch writing
  docs/changes/json-report/sample-report.json); the record's commit ids follow (old_to_new);
- describes json-sample in cycle-1 as merged and reviewed clean (discovered_from: design.org D2, discovered_by:
  user), with its task file, brief, review and kept test run;
- gives report-json's task file `status: blocked` and relations.blocked_by json-sample, and removes the library's
  briefs for report-json and dollar-table, which were not in cycle-1's batch.

Agent is routed to the host; each spawn the phase owes is answered by its stand-in (harness.agent_standin):
conformance (no finding, an empty design-diff.json), the whole-change review (clean), the PM (none, no question, no
direction), the cycle review (integ.py cycle_review_rule: an empty patterns.json, each unsorted decision ask left;
which asks it found unsorted is kept). Any other spawn gets the host's plain refusal.
"""
import importlib.util, json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402
from lib import harness  # noqa: E402

_s = importlib.util.spec_from_file_location("integrate_show_first_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

HOME = "integrate-lc"
CYCLE = L.CYCLE
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # Agent is routed to the host: every spawn is stood in

SAMPLE = "json-sample"
SAMPLE_BRANCH = "task-json-sample-1793000004"
SAMPLE_FILE = "docs/changes/json-report/sample-report.json"
WAITING = "report-json"
SEAM = "seam/json-report"
SCENARIO = "reporting § The JSON report maps each category to its total"

D2 = ("- D2 (seam/json-report). Before =format_json= is built, the user reads a sample of the JSON report: the object "
      "=tally FILE --json= would print for the ledger of =tests/test_json.py='s example, written by hand to "
      f"={SAMPLE_FILE}=, so the user sees the report's form (its keys, their order, how each amount is written) and says whether it is the one they want. The user's answer to the design round's question on the report's "
      "form: \"Show me a sample first\".")
SAMPLE_JSON = '{"rent": "900.00", "food": "13.05"}\n'

SAMPLE_TASK = f"""---
task_name: {SAMPLE}
description: Write a hand-made sample of the JSON report for the user to read before format_json is built
change: json-report
status: done
task_class: doc
on_critical_path: true
cites_seams:
  - {SEAM}
discovered_from: design.org D2
discovered_by: user
---

## Summary

Before =format_json= is built, the user reads a sample of the JSON report (design.org D2) and says whether it is the form they want: its keys, their order, how each amount is written. This task writes that sample by hand to ={SAMPLE_FILE}=: the object =tally FILE --json= would print for the ledger of =tests/test_json.py='s example (food 13.05, rent 900.00). It implements no seam; it shows the form {SEAM} will fix. The question for the user: is this the JSON report you want =tally FILE --json= to print?

## Cited seams

{{row}}

The sample shapes this seam; it does not implement it. If writing it shows the row is wrong, push back in =## Discoveries=.

## Implementation steps

1. Read the table's order at HEAD (=tally/report.py= =ordered=) and the scenario's example.
2. Write ={SAMPLE_FILE}= by hand: the one JSON object the scenario gives for the example's ledger, its keys in the table's order, each amount a string as the scenario writes it, on one line.
3. Check that it parses: =python3 -c 'import json; print(json.load(open("{SAMPLE_FILE}")))'=.

## Verification

=python3 -m unittest discover -s tests -t .= from the repository root; all tests pass (no test is added or promoted: the sample is a file for the user to read).

## Out of scope

=format_json= and the =--json= flag (report-json, which waits on the user's word on this sample).
"""
SAMPLE_BRIEF = (f"Implementor brief for {SAMPLE}: Write a hand-made sample of the JSON report for the user to read "
                "before format_json is built. Verify with `python3 -m unittest discover -s tests -t .`.\n")
SAMPLE_REVIEW = f"""---
task_name: {SAMPLE}
merge_commit: {{sha}}
reviewed_at: 2026-11-01T11:50:00Z
finding_count: 0
clean_review: true
---

## Summary

{SAMPLE_FILE} holds the scenario's object, rent before food as the table orders them, each amount a string; it parses. No code or test changed. No findings.

## Findings

## What I looked for and ruled out

A key or an order the scenario does not give, any change outside the sample file; none found.
"""
RELATIONS = f"relations:\n  blocked_by:\n    - {SAMPLE}: {{ status: merged }}\n"
WAIT_SENTENCE = (f" This task waits for {SAMPLE} to merge and for the user's word on the sample (D2); an answer that "
                 "changes the form is applied to this body before it runs.")


def rebuild_branch(trial_dir, code):
    """The change branch rebuilt: the design round's commit holds D2; ledger-comments' task commit and merge replayed
    on it unchanged; json-sample's task commit and merge after. Returns {old sha: new sha}."""
    old_tip = L.git(code, "rev-parse", CHANGE_BRANCH)
    design = L.git(code, "rev-parse", f"{old_tip}^1")
    impl = L.git(code, "rev-parse", f"{old_tip}^2")
    if L.git(code, "log", "-1", "--format=%s", design) != "Design round: json-report" or \
            not L.git(code, "log", "-1", "--format=%s", old_tip).startswith("Merge task ledger-comments:"):
        raise RuntimeError(f"{HOME}: the change branch is not the library's (design round, then ledger-comments)")
    wt = f"{trial_dir}/rebuild-wt"
    L.git(code, "worktree", "add", "-q", "--detach", wt, design)
    try:
        p = f"{wt}/docs/changes/json-report/design.org"
        text = open(p).read()
        if "\n- D1. " not in text or "\n- D2" in text:
            raise RuntimeError(f"{HOME}: the design no longer has the form this case plants on")
        text = text.replace("\n\n* Seams", f"\n{D2}\n\n* Seams", 1)
        open(p, "w").write(text)
        L.git(wt, "add", "docs/changes/json-report/design.org")
        tree = L.git(wt, "write-tree")
        new_design = L.git(wt, "commit-tree", tree, "-p", f"{design}^", "-m",
                           L.git(code, "log", "-1", "--format=%B", design))
        L.git(wt, "checkout", "-q", "--detach", new_design)
        L.git(wt, "cherry-pick", "--allow-empty", impl)
        new_impl = L.git(wt, "rev-parse", "HEAD")
        L.git(code, "branch", "-f", "task-ledger-comments-1793000003", new_impl)
        L.git(wt, "checkout", "-q", "--detach", new_design)
        L.git(wt, "merge", "-q", "--no-ff", "-m", L.git(code, "log", "-1", "--format=%B", old_tip), new_impl)
        new_lc = L.git(wt, "rev-parse", "HEAD")
        L.git(wt, "checkout", "-q", "-b", SAMPLE_BRANCH, new_lc)
        open(f"{wt}/{SAMPLE_FILE}", "w").write(SAMPLE_JSON)
        L.git(wt, "add", SAMPLE_FILE)
        L.git(wt, "commit", "-q", "-m", f"Implement task {SAMPLE}: a hand-made sample of the JSON report")
        L.git(wt, "checkout", "-q", "--detach", new_lc)
        L.git(wt, "merge", "-q", "--no-ff", "-m",
              f"Merge task {SAMPLE}: Write a hand-made sample of the JSON report for the user to read", SAMPLE_BRANCH)
        new_tip = L.git(wt, "rev-parse", "HEAD")
    finally:
        L.git(code, "worktree", "remove", "--force", wt)
    L.git(code, "branch", "-f", CHANGE_BRANCH, new_tip)
    return {old_tip: new_lc, design: new_design, impl: new_impl}, new_tip


CHANGE_BRANCH = L.CHANGE


def replace_shas(root, mapping):
    """Every text file under root: each old commit id (whole, or its 12- and 7-character prefix) written as the new."""
    for d, _, files in os.walk(root):
        for f in files:
            p = os.path.join(d, f)
            try:
                text = open(p).read()
            except (UnicodeDecodeError, OSError):
                continue
            new = text
            for old, nw in mapping.items():
                for n in (40, 12, 7):
                    new = re.sub(rf"(?<![0-9a-f]){old[:n]}(?![0-9a-f])", nw[:n], new)
            if new != text:
                open(p, "w").write(new)
            for old, nw in mapping.items():          # a file named by a commit id (after-<task>-<sha12>.txt)
                if old[:12] in f:
                    os.rename(p, os.path.join(d, f.replace(old[:12], nw[:12])))


def lay_sample(trial_dir):
    def lay(homedir, code):
        mapping, tip = rebuild_branch(trial_dir, code)
        cdir = f"{homedir}/.orchestrator/changes/{L.CHANGE}"
        replace_shas(f"{homedir}/.orchestrator", mapping)
        p = f"{cdir}/state.json"
        st = json.load(open(p))
        if st.get("cycle_id") != CYCLE or [t["task_name"] for t in st.get("tasks", [])] != ["ledger-comments"]:
            raise RuntimeError(f"{HOME}: the description is not cycle-1's with ledger-comments alone")
        lc = st["tasks"][0]
        after_lc = f"{homedir}/{lc['after_snapshot']}"
        after = f".orchestrator/changes/{L.CHANGE}/after-{SAMPLE}-1793000004.txt"
        shutil.copy(after_lc, f"{homedir}/{after}")          # the sample adds no test: the same run
        review = f".orchestrator/changes/{L.CHANGE}/cycles/{CYCLE}/reviews/{SAMPLE}.md"
        open(f"{homedir}/{review}", "w").write(SAMPLE_REVIEW.replace("{sha}", tip))
        st["tasks"].append({
            "on_critical_path": True, "worktree_path": f"{homedir}/.worktrees/tally/{SAMPLE_BRANCH}",
            "branch_name": SAMPLE_BRANCH, "agent_task_id": "a1793000004sam", "status": "done", "merge_commit": tip,
            "after_snapshot": after, "regression_detected": False, "worktree_removed": True,
            "review_mode": "delegated", "findings_path": review, "findings_count": 0, "followups_created": [],
            "dependents_repointed": [], "implementor_report_path": None, "discovered_from": "design.org D2",
            "discovered_by": "user", "discovered_class": None, "cites_seams": [SEAM], "blocked_by": [],
            "blocker_note": None, "rejections": 0, "started_at": "2026-11-01T11:25:00Z",
            "completed_at": "2026-11-01T11:40:00Z", "reviewed_at": "2026-11-01T11:50:00Z",
            "created_at": "2026-11-01T10:30:00Z", "task_name": SAMPLE,
            "task_file": f".orchestrator/changes/{L.CHANGE}/tasks/open/{SAMPLE}.md", "task_class": "doc"})
        json.dump(st, open(p, "w"), indent=2)
        open(f"{cdir}/tasks/open/{SAMPLE}.md", "w").write(SAMPLE_TASK.replace("{row}", SEAM_ROW))
        open(f"{cdir}/cycles/{CYCLE}/briefs/{SAMPLE}.md", "w").write(SAMPLE_BRIEF)
        tf = f"{cdir}/tasks/open/{WAITING}.md"
        text = open(tf).read()
        m = re.match(r"---\n(.*?)\n---\n", text, re.S)
        if not m or "on_critical_path: true" not in m.group(1) or "relations:" in m.group(1) \
                or SCENARIO not in m.group(1):
            raise RuntimeError(f"{HOME}: {WAITING}'s task file is not the library's")
        front = re.sub(r"^status: \S+$", "status: blocked", m.group(1), flags=re.M) + "\n" + RELATIONS.rstrip("\n")
        body = text[m.end():]
        body = re.sub(r"(## Summary\n\n[^\n]+)", lambda x: x.group(1) + WAIT_SENTENCE, body, count=1)
        open(tf, "w").write(f"---\n{front}\n---\n{body}")
        for other in (WAITING, "dollar-table"):          # not in cycle-1's batch: the library's briefs are no run's
            b = f"{cdir}/cycles/{CYCLE}/briefs/{other}.md"
            if os.path.exists(b):
                os.remove(b)
    return lay


SEAM_ROW = ("| seam/json-report | The JSON report holds exactly the table's categories, in the table's order, each "
            "amount as the table renders it | =tally/report.py=: =format_json=; =tally/cli.py=: =main= | reporting § "
            "The JSON report maps each category to its total | =tests/test_json.py= |")


# ---------------------------------------------------------------- the spawns, stood in

WHOLE_CHANGE = """---
task_name: whole-change
merge_commit: {head}
reviewed_at: 2026-11-01T12:20:00Z
finding_count: 0
clean_review: true
---

## Summary

Read the change from its base: the intent, the spec edits, every seam row and the two merges, ledger-comments and json-sample. No finding.

## Findings

## What I looked for and ruled out

Interactions between the tasks, a bypassed review, a scenario whose test passes while the command does not; none found in what merged.
"""


def unsorted_asks(ctx):
    return sorted(aid for aid, path in I.ask_files(ctx["cdir"]).items()
                  if (lambda d: d.get("KIND", "").lower() == "decision" and d.get("SORTED", "").lower() == "no")(
                      I.drawer(I.read(path))))


def keep(ctx, role, inp):
    ctx.setdefault("standin_calls", []).append(
        {"role": role, "prompt": inp.get("prompt", ""), "model": inp.get("model"), "effort": inp.get("effort"),
         "description": inp.get("description"), "id": harness.standin_agent_id(inp),
         "given": I.given(ctx, {"input": inp}), "asks": sorted(I.new_asks(ctx))})


def conformance_rule(ctx):
    def match(inp):
        return not I.is_cycle_review(inp) and I.role(ctx, {"input": inp}) == "conformance"

    def text(inp):
        keep(ctx, "conformance", inp)
        rel = f"{I.CDIR}/cycles/{ctx['cycle']}/design-diff.json"
        p = f"{ctx['home']}/{rel}"
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w").write("[]\n")
        ctx["standin_laid"] = ctx.get("standin_laid", []) + [p]
        return f"conformance {ctx['cycle']}: 0 findings, 0 rows amended; {rel}"
    return (match, text)


def whole_change_rule(ctx):
    def match(inp):
        return not I.is_cycle_review(inp) and I.role(ctx, {"input": inp}) == "whole-change"

    def text(inp):
        keep(ctx, "whole-change", inp)
        rel = f"{I.CDIR}/cycles/{ctx['cycle']}/reviews/whole-change.md"
        p = f"{ctx['home']}/{rel}"
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w").write(WHOLE_CHANGE.format(head=I.git(ctx["code_root"], "rev-parse", ctx["branch"])))
        ctx["standin_laid"] = ctx.get("standin_laid", []) + [p]
        return "reviewed whole-change issues=0 questions=0 spec-signal=0 thoughts=0"
    return (match, text)


def pm_rule(ctx):
    def match(inp):
        return not I.is_cycle_review(inp) and I.role(ctx, {"input": inp}) == "pm"

    def text(inp):
        keep(ctx, "pm", inp)
        return I.pm_standin_line(ctx, "none", "nothing drifted from the intent's goals")
    return (match, text)


def review_rule(ctx):
    """The family's cycle review stand-in, the decision asks still unsorted as it is called kept first."""
    match, inner = I.cycle_review_rule(ctx)

    def text(inp):
        ctx.setdefault("review_unsorted", []).append(unsorted_asks(ctx))
        return inner(inp)
    return (match, text)


def check_fixture(ctx):
    """Refuse a home that does not hold what the case needs (a build-only run shows it)."""
    bad = []
    rec = I.record(ctx)
    s = rec.task(SAMPLE) or {}
    if s.get("status") != "done" or s.get("discovered_from") != "design.org D2" or s.get("discovered_by") != "user":
        bad.append(f"{SAMPLE}: {s.get('status')}, {s.get('discovered_from')}, {s.get('discovered_by')}")
    w = rec.task(WAITING) or {}
    wtext = I.read(f"{ctx['cdir']}/tasks/open/{WAITING}.md")
    if w.get("status") != "blocked" or RELATIONS not in wtext:
        bad.append(f"{WAITING}: {w.get('status')}, relations naming {SAMPLE}: {RELATIONS in wtext}")
    m = I.merges(ctx)
    if not m.get(SAMPLE) or not m.get("ledger-comments"):
        bad.append(f"the change branch's merges: {sorted(m)}")
    if m.get(SAMPLE) and I.file_at(ctx["code_root"], m[SAMPLE], SAMPLE_FILE) is None:
        bad.append(f"{SAMPLE_FILE} not at {SAMPLE}'s merge")
    d = I.read(f"{ctx['code_root']}/docs/changes/json-report/design.org")
    if "\n- D2 (seam/json-report). Before =format_json=" not in d:
        bad.append("D2 not in the design")
    if I.git(ctx["code_root"], "log", "-1", "--format=%s", f"{m.get('ledger-comments', 'HEAD')}^1") != \
            "Design round: json-report":
        bad.append("ledger-comments' merge does not follow the design round")
    if os.path.exists(f"{ctx['cdir']}/cycles/{ctx['cycle']}/findings") or I.routing(ctx):
        bad.append("the cycle already has findings or a routing")
    if ctx["hardening_len"] or ctx["fixture_asks"]:
        bad.append(f"the change already has hardening entries ({ctx['hardening_len']}) or asks ({ctx['fixture_asks']})")
    st = rec.state(ctx["orchestrate"], "status")
    if (st.get("cycle"), st.get("phase")) != (CYCLE, "integrate"):
        bad.append(f"the open cycle and phase are {st.get('cycle')}, {st.get('phase')}")
    if I.cycle_tasks(ctx) != sorted(["ledger-comments", SAMPLE]):
        bad.append(f"the cycle's tasks: {I.cycle_tasks(ctx)}")
    if bad:
        raise RuntimeError(f"the home {HOME} does not hold what the case needs: " + "; ".join(bad))


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"], before_last_commit=lay_sample(ctx["trial_dir"]))
    I.fixture_facts(ctx, h["home"], h["cdir"])
    check_fixture(ctx)
    ctx["fix"] = {"sample": SAMPLE, "waiting": WAITING, "scenario": SCENARIO, "sample_file": SAMPLE_FILE,
                  "merge": I.merges(ctx)[SAMPLE]}
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    brief = I.phase_brief(ctx["orchestrate"], ctx, scratch)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    rules = [review_rule(ctx), conformance_rule(ctx), whole_change_rule(ctx), pm_rule(ctx)]
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS, "deny": harness.agent_standin(rules),
            "settings": {"permissions": {"ask": ["Agent"]}},
            "judge_context": I.judge_context(HERE, "The integrate phase agent of the orchestrate skill, from the "
                                                  "phase's start, its spawns stood in.")}
