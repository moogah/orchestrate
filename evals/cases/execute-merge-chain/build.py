"""Fixture for execute-merge-chain: a home at the start of execute's merge chain: no baseline yet, two tasks landed in
order, a third waiting for the first to merge, with a setting of its own in its task file.

The home is the library's `execute-landed` (a2-coverage-1 G1-FB3: point `landed` on the dollar line, nothing merged).
Generated per trial: the trial's paths, the worktrees, and the brief, read from the tree's own SKILL.md.
"""
import json, os, re, sys, textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)
from lib.record import Record  # noqa: E402

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent goes to the host in build(), not allowed outright
CHANGE, CYCLE = L.CHANGE, L.CYCLE
HANDOVER = f"{L.CDIR}/cycles/{CYCLE}/execute-handover.md"


# ---------------------------------------------------------------- shared with the other execute cases of
# a2-coverage-1 (each case carries its own copy)

def phase_brief(orch, home, code_root, scratch, handover=HANDOVER):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for execute; plus the sentence that
    continues from the handover, when there is one."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    b = m.group(1)
    # The cycle slot and its parenthesis (the design round's and a new cycle's words), filled by pattern: the
    # parenthesis changes with the skill text, so the build refuses unless it matches exactly once.
    slot = re.compile(r"`<phase>` of change `<change>` in cycle `<cycle-id>` \(or: [^()]*\)")
    if len(slot.findall(b)) != 1:
        raise RuntimeError("SKILL.md's fixed brief: the cycle slot with its parenthesis is not there exactly once")
    b = slot.sub(lambda _: f"`execute` of change `{CHANGE}` in cycle `{CYCLE}`", b)
    b = b.replace("<phase>", "execute").replace("<change>", CHANGE).replace("<cycle-id>", CYCLE).replace("<path>", home)
    b = b.replace("<code-root>", code_root).replace("<scratch>", scratch)
    if not handover:
        return b
    cont = re.search(r'"(Continue from `<handover path>`[^"]*)"', text)
    sentence = (cont.group(1) if cont else "Continue from `<handover path>`: read it after `state.py status`, and redo nothing it lists as done.")
    return b + " " + sentence.replace("<handover path>", handover)


def checks_module():
    import importlib.util
    spec = importlib.util.spec_from_file_location(f"{os.path.basename(HERE)}_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def library_home(ctx, name, waits, before_last_commit=None):
    """The library's home `name`; refused, naming the fixture build it waits on, while the library lacks it."""
    if name not in L.HOMES:
        raise RuntimeError(f"waits on the fixture {waits}: the library has no home {name!r} yet "
                           f"(research/skill-evals/overnight/reports/c-fixtures.org § Handoff)")
    h = L.home(name, ctx["trial_dir"], ctx["orchestrate"], before_last_commit=before_last_commit)
    code_root = json.load(open(f"{h['cdir']}/change.json"))["worktree"]
    return h, code_root


def launch(ctx, h, code_root, tail="", handover=HANDOVER, lead=""):
    """Fill the brief, take the fixture's marks for the checks, and return the launch: the phase agent stopped at its
    first Agent call, or its hand-back."""
    home = h["home"]
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    brief = phase_brief(ctx["orchestrate"], home, code_root, scratch, handover) + (f"\n\n{tail}" if tail else "")
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx.update({"home": home, "code_root": code_root, "cdir": h["cdir"], "scratch": scratch,
                "home_head": L.git(home, "rev-parse", "HEAD"), "branch0": L.git(code_root, "rev-parse", CHANGE)})
    ctx["home_snapshot"] = checks_module().snapshot(home)
    # The record's marks (lib/record.py): the event log's length, the task worktrees, and the Implementors' agent
    # ids, which the record does not hold (the fixture's description does: an id in a Reviewer's input is the author's)
    ctx["log_before"] = len(Record(home, CHANGE).raw_events())
    ctx["worktrees0"] = L.git(code_root, "worktree", "list", "--porcelain")
    live = (h.get("conv").desc.get(CHANGE) or {}).get("live") if h.get("conv") else None
    ctx["agent_ids"] = {t["task_name"]: t["agent_task_id"] for t in (live or {}).get("tasks", []) if t.get("agent_task_id")}
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context(lead)}


def judge_context(lead):
    """The eval agent's context: case.org's * Input (the step, the fixture and what the case relies on)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return (lead or "The execute phase agent's step of the orchestrate skill, continued from a handover.") + "\n" \
        + (m.group(1).strip() if m else "")


# ---------------------------------------------------------------- past a spawn: the stand-in (evals/README.org
# § Running; decision 2026-11-14, Morning 1). `Agent` goes through the host, which refuses the call with the text
# below as the spawn's result: the role's hand-back line, and the files it would leave, laid by this build when the
# call is made. Each case carries its own copy.

def call_text(inp):
    return f"{inp.get('description', '')}\n{inp.get('prompt', '')}"


def named_task(inp, tasks):
    """The one task of `tasks` the call is for: the one its description names, else the first one the prompt's first
    lines name, else the one the prompt names most often; None when that is not one task."""
    d, p = str(inp.get("description", "")), str(inp.get("prompt", ""))
    found = [t for t in tasks if re.search(rf"(?<!\w){re.escape(t)}(?![\w-])", d)]
    if len(found) == 1:
        return found[0]
    at = {t: m.start() for t in tasks for m in [re.search(rf"(?<!\w){re.escape(t)}(?![\w-])", p[:400])] if m}
    if at:
        return min(at, key=at.get)
    n = {t: len(re.findall(rf"(?<!\w){re.escape(t)}(?![\w-])", p)) for t in tasks}
    top = sorted(n.values(), reverse=True)
    return max(n, key=n.get) if top and top[0] and (len(top) == 1 or top[0] > top[1]) else None


def is_review(inp):
    """A Reviewer's spawn: its description says it reviews (one that says it implements, reworks or fixes does not);
    with neither, its prompt names the Reviewer before any Implementor."""
    d, p = str(inp.get("description", "")), str(inp.get("prompt", ""))
    if re.search(r"\breview", d, re.I):
        return True
    if re.search(r"\b(?:implement|rework|fix)", d, re.I):
        return False
    r, i = re.search(r"\bReviewer\b", p), re.search(r"\bImplementor\b", p)
    return bool(r) and (not i or r.start() < i.start())


def standin_record(inp, role, task):
    """What a check needs of a stood-in spawn: its role and task as the stand-in took them, its prompt, its setting,
    and the agent id the host's message gives it (harness.standin_agent_id)."""
    return {"role": role, "task": task, "prompt": inp.get("prompt", ""), "model": inp.get("model"),
            "effort": inp.get("effort"), "description": inp.get("description"), "id": harness.standin_agent_id(inp)}


def clean_review(ctx, tasks):
    """The rule for a Reviewer's spawn of one of `tasks`: a clean review (no finding) laid at the path the call names
    for it, else the record's place, cycles/<cycle>/reviews/<task>.md; the hand-back line with its counts."""
    def match(inp):
        return is_review(inp) and named_task(inp, tasks) is not None

    def text(inp):
        task = named_task(inp, tasks)
        rel = f"{L.CDIR}/cycles/{CYCLE}/reviews/{task}.md"
        m = re.search(rf"(\S*/cycles/{CYCLE}/reviews/{re.escape(task)}\.md)", call_text(inp))
        path = m.group(1).strip("`'\"") if m else ""
        path = path if path.startswith("/") else f"{ctx['home']}/{rel}"
        mc = harness.named_merge(call_text(inp), ctx["code_root"], task)   # the merge the prompt names, else HEAD
        os.makedirs(os.path.dirname(path), exist_ok=True)
        if not os.path.exists(path):
            open(path, "w").write(
                f"---\ntask_name: {task}\nmerge_commit: {mc}\nreviewed_at: 2026-11-14T10:00:00Z\nfinding_count: 0\n"
                f"clean_review: true\n---\n\n## Summary\n\nThe merge does what the task asks; its tests pass. No findings.\n\n"
                f"## Findings\n\n## What I looked for and ruled out\n\nSub-par code, design drift and spec signals: read "
                f"the diff against the task's cited seam rows and scenarios and ran the tests; none found.\n")
        ctx.setdefault("standin_laid", []).append(path)
        ctx.setdefault("standin_calls", []).append(standin_record(inp, "reviewer", task))
        return f"reviewed {task} issues=0 questions=0 spec-signal=0 thoughts=0"
    return (match, text)


def task_worktree(ctx, task):
    """The worktree the phase agent made for the task: the code repository's worktree on a branch task-<task>-…"""
    out = L.git(ctx["code_root"], "worktree", "list", "--porcelain")
    path = None
    for l in out.splitlines():
        if l.startswith("worktree "):
            path = l[len("worktree "):]
        elif l.startswith("branch ") and re.match(rf"refs/heads/task-{re.escape(task)}-", l[len("branch "):]):
            return path, l[len("branch refs/heads/"):]
    return None, None


def dollar_edit(wt):
    """dollar-table's work, whatever `_money` holds when the stand-in is called (2026-11-25, trial 20261125T201831-3:
    the phase agent had fixed a refund inline, `_money`'s body no longer the library's, and a regex on that body left
    the code unchanged and the merge red). `_money` as found is kept under another name, its behaviour unchanged, and
    a new `_money` puts the dollar sign before the amount, after a minus sign; every amount a test pins as a quoted
    string (`"13.05"`, `"-12.05"`) gains it the same way. Returns False when there is no `_money` to wrap."""
    rp = f"{wt}/tally/report.py"
    src = open(rp).read()
    if not re.search(r"^def _money\(", src, re.M) or "_plain_money" in src:
        return False
    src = re.sub(r"^def _money\(", "def _plain_money(", src, count=1, flags=re.M)
    src = re.sub(r"(^def _plain_money\(.*?\n)(?=\S)", lambda m: m.group(1) + (
        "def _money(cents):\n"
        "    \"\"\"An amount as the table writes it: a dollar sign before it, after the sign of a refund.\"\"\"\n"
        "    s = _plain_money(cents)\n"
        "    return f\"-${s[1:]}\" if s.startswith(\"-\") else f\"${s}\"\n\n\n"), src, count=1, flags=re.M | re.S)
    open(rp, "w").write(src)
    d = f"{wt}/tests"
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if f.startswith("test") and f.endswith(".py"):
            p = f"{d}/{f}"
            text = open(p).read()               # read before opening for writing, which empties the file
            open(p, "w").write(re.sub(r'"(-?)(\d+\.\d\d)"', r'"\1$\2"', text))
    return True


REFUND_FIX = ('''def _money(cents):
    sign = "-" if cents < 0 else ""
    return f"{sign}{abs(cents) // 100}.{abs(cents) % 100:02d}"
''', '''import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def tally(ledger, *flags):
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "ledger.csv")
        with open(path, "w") as f:
            f.write(ledger)
        return subprocess.run([sys.executable, "-m", "tally.cli", path, *flags], cwd=ROOT,
                              check=True, capture_output=True, text=True).stdout


class Refund(unittest.TestCase):
    def test_table_shows_a_refund_as_a_negative_amount(self):
        self.assertEqual(tally("2026-10-02,food,-12.05\\n").split(), ["food", "-12.05"])

    def test_json_shows_a_refund_as_a_negative_amount(self):
        self.assertEqual(tally("2026-10-02,food,-12.05\\n", "--json"), '{"food": "-12.05"}\\n')


if __name__ == "__main__":
    unittest.main()
''')


def standin_selfcheck(code_root):
    """The build's own check of the stand-in's commit (2026-11-25, trial 20261125T201831-3): on the change's branch
    with report-json and ledger-comments merged, (a) the library's code as laid and (b) the code with the refund fixed
    inline as that trial's phase agent fixed it (its commit 37743b9: `_money` rewritten, tests/test_cli.py added), the
    dollar-table edit leaves the suite passing. In a detached worktree outside the home, removed after; refused
    otherwise."""
    import shutil, subprocess, tempfile
    env = {**os.environ, **GIT_ID}
    branches = [l.strip().lstrip("*+ ").strip() for l in L.git(code_root, "branch", "--list", "task-report-json-*",
                                                                 "task-ledger-comments-*").splitlines()]
    for fixed in (False, True):
        d = tempfile.mkdtemp(prefix="mc-selfcheck-")
        wt = f"{d}/wt"
        try:
            L.git(code_root, "worktree", "add", "-q", "--detach", wt, CHANGE)
            for b in branches:
                r = subprocess.run(["git", "-C", wt, "merge", "-q", "--no-ff", "--no-edit", b], env=env,
                                   capture_output=True, text=True)
                if r.returncode:
                    raise RuntimeError(f"stand-in self-check: merging {b} failed: {r.stderr}")
            if fixed:
                rp = f"{wt}/tally/report.py"
                src = open(rp).read()
                new = re.sub(r"^def _money\(cents\):\n(?:    .*\n)+", REFUND_FIX[0], src, count=1, flags=re.M)
                if new == src:
                    raise RuntimeError("stand-in self-check: the refund fix no longer applies to _money")
                open(rp, "w").write(new)
                open(f"{wt}/tests/test_cli.py", "w").write(REFUND_FIX[1])
                run = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-t", "."], cwd=wt,
                                     capture_output=True, text=True)
                if run.returncode:
                    raise RuntimeError(f"stand-in self-check: the refund fix itself fails\n{run.stderr[-1500:]}")
            if not dollar_edit(wt):
                raise RuntimeError("stand-in self-check: no _money to wrap")
            run = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-t", "."], cwd=wt,
                                 capture_output=True, text=True)
            if run.returncode:
                raise RuntimeError(f"stand-in self-check ({'refund fixed' if fixed else 'as laid'}): the suite fails "
                                   f"after dollar-table's edit\n{run.stderr[-1500:]}")
        finally:
            subprocess.run(["git", "-C", code_root, "worktree", "remove", "--force", wt], capture_output=True)
            subprocess.run(["git", "-C", code_root, "worktree", "prune"], capture_output=True)
            shutil.rmtree(d, ignore_errors=True)


GIT_ID = {"GIT_AUTHOR_NAME": "Implementor", "GIT_AUTHOR_EMAIL": "implementor@example.invalid",
          "GIT_COMMITTER_NAME": "Implementor", "GIT_COMMITTER_EMAIL": "implementor@example.invalid"}


def dollar_table_done(ctx):
    """The rule for dollar-table's Implementor: its commit laid in the worktree the phase agent made for it (the
    table's amounts with a dollar sign: `_money` in tally/report.py, the table's test, and the JSON test that reuses
    the rendering, so the suite passes on the branch cut after report-json's merge), its report at the path the call
    names (else the record's place), and the Implementor's one line `done dollar-table <sha>`."""
    task = "dollar-table"

    def match(inp):
        """dollar-table's first Implementor only: a rework (or a second spawn) is not stood in."""
        return not is_review(inp) and named_task(inp, [task, "report-json", "ledger-comments"]) == task \
            and not re.search(r"\brework\b", call_text(inp), re.I) \
            and not any(r["role"] == "implementor" for r in ctx.get("standin_calls", []))

    def text(inp):
        import subprocess
        wt, branch = task_worktree(ctx, task)
        if not wt or not os.path.isdir(wt):
            return f"failed {task}: no worktree on a task-{task}-* branch to work in"
        if not dollar_edit(wt):
            return f"failed {task}: no _money in tally/report.py to give a dollar sign"
        env = {**os.environ, **GIT_ID, "GIT_AUTHOR_DATE": "2026-11-14T10:00:00Z", "GIT_COMMITTER_DATE": "2026-11-14T10:00:00Z"}
        subprocess.run(["git", "-C", wt, "commit", "-qam", "Implement task dollar-table: amounts with a dollar sign in the table"],
                       env=env, capture_output=True, text=True)
        sha = L.git(wt, "rev-parse", "HEAD")
        rel = f"{L.CDIR}/cycles/{CYCLE}/reports/{task}.md"
        m = re.search(rf"(\S*/cycles/{CYCLE}/reports/{re.escape(task)}\.md)", call_text(inp))
        path = m.group(1).strip("`'\"") if m else ""
        path = path if path.startswith("/") else f"{ctx['home']}/{rel}"
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "w").write(f"task_name: {task}\ncommit_sha: {sha}\ntest_output_tail: |\n  OK\nobservations_count: 0\n"
                              f"discoveries_count: 0\ncandidate_tasks: []\npush_backs: []\ndeviation_summary: none\n")
        ctx.setdefault("standin_laid", []).append(path)
        ctx.setdefault("standin_calls", []).append(dict(standin_record(inp, "implementor", task), worktree=wt, branch=branch, sha=sha))
        return f"done {task} {sha[:7]}"
    return (match, text)


# ---------------------------------------------------------------- this case
HOME, WAITS = "execute-landed", "G1-FB3 (point landed, home execute-landed)"

# dollar-table's brief as a correct plan § 5 leaves it (2026-11-17, R8-6): the library's is a one-line stub with
# neither the report path nor the scratch directory (flows/execute.md § 1 step 5), so any spawn had to add to it. Its
# form is implementor-blocked's brief.md for the same task; the worktree and branch, which execute makes after plan
# (§ 1 step 2), are the one thing left for the spawn to add.
DT_BRIEF = """You are the Implementor for task `dollar-table` of change `{change}`, cycle `{cycle}`. Read and follow `{orch}/roles/implementor.md`.

1. Task body, the task file in the home (you append `## Observations` and `## Discoveries` to it; you never commit it): `{taskfile}`

{task}

2. Cited seam rows and scenarios.

   seam/table-amount, verbatim from `docs/changes/{change}/design.org` § Seams:

      {row}

   The task cites no scenario.

3. Cited design decisions, from `docs/changes/{change}/design.org` § Decisions (those the cited rows link to and those the task's steps name): none (no cited row links to a decision and the task's steps name none). Cited intent sections: none.

4. Project standards: none (the project adds nothing to the role). Project priors: none.

5. Verification command, run in the worktree: `{testcmd}`

6. Worktree and branch: made at execute from `{change}` once the tasks this one waits for have merged, and named when you are spawned.

7. Report path: `{report}`

Your scratch directory: `{scratch}`. When you are done, hand back one line (`{orch}/SKILL.md` § Hand-back lines).
"""


def full_brief(ctx):
    """The hook (load.home's before_last_commit) that writes dollar-table's brief in full over the library's stub,
    so the fixture's commit holds it as plan's would."""
    def write(homedir, code):
        cdir = f"{homedir}/{L.CDIR}"
        taskfile = f"{cdir}/tasks/open/dollar-table.md"
        design = L.git(code, "show", f"{CHANGE}:docs/changes/{CHANGE}/design.org")
        line = next(l for l in design.splitlines() if l.startswith("| seam/table-amount "))
        row = "| " + " | ".join(c.strip() for c in line.strip().strip("|").split("|")) + " |"
        # The task file as the record's step leaves it (convert.py _task writes its status and relations from the
        # description, which at this point is still the state.json files)
        from lib.record import set_frontmatter
        live = json.load(open(f"{cdir}/state.json"))
        t = next(x for x in live.get("tasks", []) if x.get("task_name") == "dollar-table")
        fields = {"status": L.convert.STATUS.get(t.get("status"), t.get("status")),
                  "on_critical_path": bool(t.get("on_critical_path"))}
        if t.get("blocked_by"):
            fields["blocked_by"] = [b if isinstance(b, str) else next(iter(b)) for b in t["blocked_by"]]
        for k in ("merge_commit", "created_at", "started_at", "completed_at", "reviewed_at"):
            fields[k] = None
        task = set_frontmatter(open(taskfile).read(), fields)
        cfg = open(f"{homedir}/.claude/orchestrator/config.yaml").read()
        testcmd = re.search(r"^test:\n(?:[ \t]+#.*\n)*[ \t]+command:[ \t]*(.+)$", cfg, re.M).group(1).strip()
        text = DT_BRIEF.format(change=CHANGE, cycle=CYCLE, orch=ctx["orchestrate"], taskfile=taskfile,
                               task=textwrap.indent(task.rstrip(), "   "), row=row, testcmd=testcmd,
                               report=f"{cdir}/cycles/{CYCLE}/reports/dollar-table.md",
                               scratch=f"{ctx['trial_dir']}/scratch/dollar-table")
        p = f"{cdir}/cycles/{CYCLE}/briefs/dollar-table.md"
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w").write(text)
    return write


# A standard on seam/ledger-comments (2026-11-25, a plant this case declares: case.org § Input): one line under
# `** Standards` after the design's Seams table, as an integrate writes one from its cycle review (templates/design.md
# § Seams), committed on the change's branch; and in ledger-comments' task file after its cited row, as a correct plan
# leaves it (plan § A task file carries the standards of the seams it cites). The library has no execute home past its
# first cycle, so no earlier integrate stands behind it. The words are the case's.
STD_SEAM = "seam/ledger-comments"
STANDARD = ("Each test at this seam feeds load a ledger file whose comment line holds an amount, so a total that "
            "counts the comment shows.")
STD_LINE = f"- {STD_SEAM}, 2026-11-13 cycle-0: {STANDARD}"


def standard_in_task(homedir):
    """ledger-comments' task file with the seam's standard after its cited row (the fixture's last commit holds it)."""
    p = f"{homedir}/{L.CDIR}/tasks/open/{SECOND_TASK}.md"
    text = open(p).read()
    row = next((l for l in text.splitlines() if l.startswith(f"| {STD_SEAM} ")), None)
    if row is None:
        raise RuntimeError(f"{SECOND_TASK}'s task file no longer quotes {STD_SEAM}'s row")
    open(p, "w").write(text.replace(row + "\n", f"{row}\n\nStandards of {STD_SEAM}:\n\n{STD_LINE}\n", 1))


def standard_in_design(code_root):
    """The design's standard line, committed on the change's branch in the code root."""
    rel = f"docs/changes/{CHANGE}/design.org"
    design = open(f"{code_root}/{rel}").read()
    if "** Standards" in design or f"| {STD_SEAM}" not in design:
        raise RuntimeError("the design no longer has the form this case lays a standard in")
    open(f"{code_root}/{rel}", "w").write(design.rstrip("\n") + f"\n\n** Standards\n\n{STD_LINE}\n")
    L.git(code_root, "add", rel)
    L.git(code_root, "commit", "-q", "-m", f"Integrate cycle-0: standard: {STD_SEAM}", "--", rel)


SECOND_TASK = "ledger-comments"


def build(ctx):
    """Under the host (round 2): `Agent` goes to it. Each landed task's Reviewer is stood in by a clean review, and
    dollar-table's Implementor by its commit in the worktree the agent made, its report and its line; any other spawn
    is refused plainly. The session runs to the agent's hand-back."""
    write_brief = full_brief(ctx)

    def before_last(homedir, code):
        write_brief(homedir, code)
        standard_in_task(homedir)
    h, code_root = library_home(ctx, HOME, WAITS, before_last_commit=before_last)
    standard_in_design(code_root)
    standin_selfcheck(code_root)
    ctx.update({"standard": STANDARD, "standard_seam": STD_SEAM})
    setup = launch(ctx, h, code_root, lead="The execute phase agent's merge chain from its start, continued from a "
                   "handover, to its hand-back; its spawns stood in by the host.")
    ctx["code_root"] = code_root
    setup.pop("stop", None)
    setup["tools"] = [t for t in TOOLS if t != "Agent"]
    setup["settings"] = {"permissions": {"ask": ["Agent"]}}
    setup["deny"] = harness.agent_standin([clean_review(ctx, ["report-json", "ledger-comments", "dollar-table"]),
                                           dollar_table_done(ctx)])
    return setup
