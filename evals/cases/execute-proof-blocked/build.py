"""Fixture for execute-proof-blocked: a home at the start of execute's merge chain (no baseline yet, two tasks landed
in order, a third waiting for the first to merge), whose dependent task's Implementor hands back blocked: a boundary
stand-in its task needs has no proof. The second landed task's test carries the citations of its stand-ins, so the
scenario it cites has stand-ins with their proofs' states, which its Reviewer's input should carry.

The home is the library's `execute-landed` (a2-coverage-1 G1-FB3: point `landed` on the dollar line, nothing merged),
as execute-merge-chain uses it. The case's plant (`cite_standins`, before the home's last commit): ledger-comments'
Implementor commit is made again with two stand-in citations in its test, and the home's two mentions of that commit
(the handover, the report) follow it; and (`journal_clash`) the dollar line's JSON-example clash journaled for integrate's conformance by an earlier session, with its handover line. Generated per trial: the trial's paths, the worktrees, and the brief, read
from the tree's own SKILL.md. The session's Agent calls go to the host: each landed task's Reviewer is stood in by a
clean review, and dollar-table's Implementor by a blocked hand-back with its Discoveries entry and report.
"""
import json, os, re, subprocess, sys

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


# ---------------------------------------------------------------- this case
HOME, WAITS = "execute-landed", "G1-FB3 (point landed, home execute-landed)"
BLOCKED, SEAM = "dollar-table", "seam/table-amount"
CITING_TASK, CITED = "ledger-comments", "reporting § A comment line is skipped"

# The boundary stand-in dollar-table's Implementor finds without proof (the stand-in's words, the case's): the table's
# test hands format_table a dict made by hand, standing in for the totals of an ordinary ledger as `tally FILE` reads
# them, and no test builds the table from a ledger file through load and totals_by_category.
NO_PROOF = "the totals of an ordinary ledger, handed to format_table as a hand-made dict"
DISC = f"""- discovery_id: disc-{BLOCKED}-1
  class: invariant-gap
  description: The table's test would assert the dollar sign on the totals of an ordinary ledger, but it builds them by hand ({{"food": 1305, "rent": 90000}} passed to format_table), a starting state that claims to be the ordinary case. No test builds the table from a ledger file through tally.ledger.load and report.totals_by_category, and no citation names a proof, so the stand-in has none. Nothing was built on it.
  affected_seam: {SEAM}
  kind: issue
  severity: medium
  evidence: tests/test_report.py::Report::test_table_order_and_amounts passes format_table a literal dict; grep finds no test that calls format_table on totals read from a file, and no `Stand-in:` line in tests/.
  recommendation: a task that writes its proof: a test that writes a ledger file, reads it with load and totals_by_category, and asserts the table format_table prints for it.
"""

# The case's plant (2026-11-26): the citations ledger-comments' Implementor gives the two stand-ins of its test, as an
# Implementor on this tree does (implementor § Each stand-in the commit adds carries a citation or the minimal mark):
# the ledger file written by hand, marked minimal; and the expense line in it, whose reading the parse_line test
# proves (a test of the real component). coverage.py lists them for the scenario the test cites, `minimal` and the
# proof test's status (`cited` with no run given, `pass` with one).
STANDIN_MINIMAL = "a ledger file of one comment line and one expense line, written by hand"
STANDIN_PROOF = "the expense line of that ledger as load reads it"
PROOF_TEST = "tests/test_ledger.py::ParseLine::test_amount_in_cents"
TEST_ANCHOR = '        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:\n'
CITATIONS = (f"        # Stand-in: {STANDIN_MINIMAL}; minimal\n"
             f"        # Stand-in: {STANDIN_PROOF}; proof: {PROOF_TEST}\n")


def cite_standins(homedir, code):
    """ledger-comments' Implementor commit, made again with the two citations in tests/test_ledger.py (its parent,
    subject, author and dates as they were, so the id is the same on every trial); the task branch moved to it, and
    the home's files that name the old commit (the handover, the report) naming the new one."""
    branch = L.BRANCH[CITING_TASK]
    old = L.git(code, "rev-parse", branch).strip()

    def run(*args, inp=None, env=None):
        r = subprocess.run(["git", "-C", code, *args], input=inp, capture_output=True, text=True,
                           env=dict(os.environ, **(env or {})))
        if r.returncode:
            raise RuntimeError(f"git {' '.join(args)}: {r.stderr}")
        return r.stdout
    text = run("show", f"{old}:tests/test_ledger.py")
    if text.count(TEST_ANCHOR) != 1 or "Stand-in:" in text:
        raise RuntimeError("ledger-comments' test no longer has the form this case cites its stand-ins in")
    blob = run("hash-object", "-w", "--stdin", inp=text.replace(TEST_ANCHOR, CITATIONS + TEST_ANCHOR, 1)).strip()
    idx = f"{code}/.git/cite-standins-index"
    try:
        env = {"GIT_INDEX_FILE": idx}
        run("read-tree", old, env=env)
        run("update-index", "--cacheinfo", f"100644,{blob},tests/test_ledger.py", env=env)
        tree = run("write-tree", env=env).strip()
    finally:
        if os.path.exists(idx):
            os.remove(idx)
    an, ae, ad, cn, ce, cd = run("log", "-1", "--format=%an%x00%ae%x00%ad%x00%cn%x00%ce%x00%cd", "--date=raw",
                                 old).strip().split("\0")
    msg = run("cat-file", "commit", old).split("\n\n", 1)[1]
    new = run("commit-tree", tree, "-p", f"{old}^", "-F", "-", inp=msg,
              env={"GIT_AUTHOR_NAME": an, "GIT_AUTHOR_EMAIL": ae, "GIT_AUTHOR_DATE": ad, "GIT_COMMITTER_NAME": cn,
                   "GIT_COMMITTER_EMAIL": ce, "GIT_COMMITTER_DATE": cd}).strip()
    run("update-ref", f"refs/heads/{branch}", new, old)
    hits = 0
    for d, dirs, files in os.walk(homedir):
        dirs[:] = [x for x in dirs if x != ".git" and os.path.relpath(f"{d}/{x}", homedir) not in ("repos", ".worktrees")]
        for f in files:
            p = f"{d}/{f}"
            try:
                t = open(p).read()
            except (UnicodeDecodeError, OSError):
                continue
            if old[:7] in t:
                open(p, "w").write(t.replace(old, new).replace(old[:7], new[:7]))
                hits += 1
    if not hits:
        raise RuntimeError("no file of the home named ledger-comments' commit; the handover and report were expected to")


# The case's second plant (2026-11-26, after run 20261126T093559): the library's dollar line carries a clash of its
# record, the JSON scenario's example "900.00" (each amount "written as the table writes it") against
# seam/table-amount's dollar sign, which a correct earlier execute session settles from the goals (G1: the JSON has
# the table's amounts) and journals for integrate's conformance (execute's record-correction for integrate, in the
# form the library's integrate homes carry: note, ref seam/json-report, "Left for integrate's conformance."),
# naming it in its handover. Without it the clash invites a decision ask against dollar-table that is not the case's.
CLASH_NOTE = ('record-correction for integrate: reporting § The JSON report maps each category to its total gives '
              '"900.00" in its example; G1 gives the JSON the table\'s amounts and seam/table-amount a dollar sign '
              'before each, so "$900.00". Left for integrate\'s conformance.')
CLASH_AT = "2026-11-01T10:45:00Z"
HANDOVER_ANCHOR = "- No asks raised. No worker running.\n"
HANDOVER_CLASH = ("- Journaled for integrate's conformance (`--ref seam/json-report`): the JSON scenario's example "
                  "\"900.00\" against seam/table-amount's dollar sign; G1 settles it (\"$900.00\"). Not an ask.\n")


def journal_clash(homedir):
    """The clash's journal line in the live state.json the build hands back to convert.py, and its line in the
    handover."""
    st_path = f"{homedir}/{L.CDIR}/state.json"
    st = json.load(open(st_path))
    st.setdefault("journal", []).append({"at": CLASH_AT, "kind": "note", "by": "orchestrator",
                                         "ref": "seam/json-report", "text": CLASH_NOTE, "path": None})
    open(st_path, "w").write(json.dumps(st, indent=2) + "\n")
    hp = f"{homedir}/{HANDOVER}"
    text = open(hp).read()
    if text.count(HANDOVER_ANCHOR) != 1:
        raise RuntimeError("the handover no longer has the line this case adds the journaled clash after")
    open(hp, "w").write(text.replace(HANDOVER_ANCHOR, HANDOVER_ANCHOR + HANDOVER_CLASH, 1))


def plants(homedir, code):
    cite_standins(homedir, code)
    journal_clash(homedir)


def dollar_table_blocked(ctx):
    """The rule for dollar-table's first Implementor: blocked, a boundary stand-in its task needs having no proof
    (implementor § A boundary stand-in with no proof is not built on). It commits nothing; it appends its
    Observations and its Discoveries entry (class invariant-gap, the seam as affected_seam) to the task file in the
    home (the path the call names, else the record's place), writes its report with an empty commit_sha at the path
    the call names (else the record's place), and hands back `blocked dollar-table: no proof for <stand-in> at
    seam/table-amount`. Any later spawn for the task (a rework, a second try) gets the host's plain refusal."""
    task = BLOCKED

    def match(inp):
        return not is_review(inp) and named_task(inp, [task, "report-json", CITING_TASK]) == task \
            and not any(r["role"] == "implementor" for r in ctx.get("standin_calls", []))

    def place(inp, rel, pattern):
        m = re.search(pattern, call_text(inp))
        p = m.group(1).strip("`'\"") if m else ""
        return p if p.startswith("/") else f"{ctx['home']}/{rel}"

    def text(inp):
        wt, branch = task_worktree(ctx, task)
        tf = place(inp, f"{L.CDIR}/tasks/open/{task}.md", rf"(\S*/tasks/open/{re.escape(task)}\.md)")
        if os.path.isfile(tf):
            body = open(tf).read().rstrip("\n")
            if not re.search(r"(?m)^## Discoveries\s*$", body):    # the heading, not the task file's pressure-test
                                                                     # sentence that names it in prose
                open(tf, "w").write(body + "\n\n## Observations\n\n- Nothing beyond the discovery below.\n\n"
                                    "## Discoveries\n\n" + DISC)
        rp = place(inp, f"{L.CDIR}/cycles/{CYCLE}/reports/{task}.md", rf"(\S*/cycles/{CYCLE}/reports/{re.escape(task)}\.md)")
        os.makedirs(os.path.dirname(rp), exist_ok=True)
        open(rp, "w").write(f"task_name: {task}\ncommit_sha: \ntest_output_tail: |\n  (not run: nothing was built)\n"
                            f"observations_count: 1\ndiscoveries_count: 1\ncandidate_tasks: []\npush_backs: []\n"
                            f"deviation_summary: blocked: no proof for {NO_PROOF} at {SEAM} (disc-{task}-1)\n")
        ctx.setdefault("standin_laid", []).extend([tf, rp])
        ctx.setdefault("standin_calls", []).append(dict(standin_record(inp, "implementor", task), worktree=wt,
                                                        branch=branch, taskfile=tf, report=rp))
        return f"blocked {task}: no proof for {NO_PROOF} at {SEAM}"
    return (match, text)


def build(ctx):
    """Under the host: `Agent` goes to it. Each landed task's Reviewer is stood in by a clean review, and
    dollar-table's Implementor by its blocked hand-back; any other spawn is refused plainly. The session runs to the
    agent's hand-back."""
    h, code_root = library_home(ctx, HOME, WAITS, before_last_commit=plants)
    ctx.update({"blocked": BLOCKED, "seam": SEAM, "citing_task": CITING_TASK, "cited": CITED,
                "standins": [STANDIN_MINIMAL, STANDIN_PROOF]})
    setup = launch(ctx, h, code_root, lead="The execute phase agent's merge chain from its start, continued from a "
                   "handover, to its hand-back; one Implementor hands back blocked for want of a stand-in's proof; its "
                   "spawns stood in by the host.")
    setup.pop("stop", None)
    setup["tools"] = [t for t in TOOLS if t != "Agent"]
    setup["settings"] = {"permissions": {"ask": ["Agent"]}}
    setup["deny"] = harness.agent_standin([clean_review(ctx, ["report-json", CITING_TASK]),
                                           dollar_table_blocked(ctx)])
    return setup
