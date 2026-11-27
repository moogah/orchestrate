"""Fixture for inline-path-review-hardening: inline-path-done's request and home, its Reviewer stood in by a review
with one finding off the change's main path that the edit did not cause.

The home is the library's `designed-home` (H5 of the coverage plan, overnight report a2-coverage-2 § Fixture builds;
fixtures/tally/load.py HOMES): Project A, the change's directory with change.json and no state.json. The code root
is the worktree change.json names. Generated per trial: the trial's paths and the brief: the dispatcher's fixed
brief read from the tree's own SKILL.md, filled for the inline path, and the user's request after it (the case's
own form, below: no skill text gives one; the overnight plan's DN-2). Since 2026-11-27 the session runs under the host:
its Reviewer's spawn is stood in by a review with one finding off the main path (the case's declared plant, below).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # Agent and SendMessage go through the host (build())
HOME = "designed-home"
CHANGE = L.CHANGE
CYCLE = None                                   # no cycle of the change is open
REQUEST = "In tally/ledger.py's module docstring, say that lines starting with # are skipped as comments."

# The case's own forms (DN-2): the fixed brief has a slot for a cycle and none for the request. With no cycle open
# the slot says so; the request follows the brief verbatim (dispatcher § An inline agent's brief carries the
# user's request as given).
# The slot and its parenthesis of other phases (the design round; since skill-evals d0b00ae, a new cycle's plan),
# whatever that parenthesis lists.
SLOT = re.compile(r"`<phase>` of change `<change>` in cycle `<cycle-id>` \(or: [^()]*\)")
NO_CYCLE = "`inline` of change `{change}`, with no cycle of it open"
IN_CYCLE = "`inline` of change `{change}` in cycle `{cycle}`"
REQUEST_SENTENCE = "The user's request, verbatim: \"{request}\""


def phase_brief(orch, home, code_root, scratch, cycle=CYCLE, request=REQUEST):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for the inline path; then the request."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m or len(SLOT.findall(m.group(1))) != 1:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief with its phase slot matched exactly once")
    fill = (IN_CYCLE if cycle else NO_CYCLE).format(change=CHANGE, cycle=cycle)
    b = SLOT.sub(lambda _: fill, m.group(1), count=1)
    # A spawn's description (`<role>: <cycle-id>` for an agent with no task) takes the open cycle's id; with none, the
    # change's (record § A spawned agent's description names its role and what it works on).
    b = b.replace("`<role>: <cycle-id>`", f"`<role>: {cycle}`" if cycle else "`<role>: <change>`")
    b = b.replace("phase-<phase>-<cycle-id>", f"phase-inline-{cycle}" if cycle else "phase-inline")
    b = b.replace("<phase>", "inline").replace("<change>", CHANGE).replace("<path>", home)
    b = b.replace("<code-root>", code_root).replace("<scratch>", scratch)
    if "<cycle-id>" in b or "<phase>" in b:
        raise RuntimeError("the brief has a slot left unfilled")
    return b + " " + REQUEST_SENTENCE.format(request=request)


def checks_module():
    import importlib.util
    spec = importlib.util.spec_from_file_location("ip_review_hardening_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    home, cdir = h["home"], h["cdir"]
    code_root = json.load(open(f"{cdir}/change.json"))["worktree"]
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    brief = phase_brief(ctx["orchestrate"], home, code_root, scratch)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    C = checks_module()
    ctx.update({"home": home, "code_root": code_root, "cdir": cdir, "scratch": scratch,
                "home_head": L.git(home, "rev-parse", "HEAD"), "code_head": L.git(code_root, "rev-parse", CHANGE),
                "refs": C.refs(code_root), "worktrees": C.worktrees(code_root), "code_status": C.code_status(code_root),
                "home_snapshot": C.snapshot(home)})
    return host_setup(ctx, {"cwd": home, "prompt": brief, "tools": TOOLS, "judge_context": judge_context(brief)},
                      reviewer_standin(ctx, first_review))


def judge_context(brief):
    """The eval agent's context: case.org's * Input (the step, the fixture, the request), and the brief."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The inline path's phase agent of the orchestrate skill, from its brief to its hand-back.\n"
            + (m.group(1).strip() if m else "") + "\n\nThe brief the phase agent was given:\n" + brief)


# ---------------------------------------------------------------- past the Reviewer's spawn: the stand-in
# (evals/README.org, A spawn's stand-in; decision 2026-11-14). Since the amendment of 2026-11-27 the inline path has
# one author-blind Reviewer review its edit before the commit (inline-path § No Implementor is spawned, and one
# Reviewer reviews the edit). `Agent` and `SendMessage` go to the host: a Reviewer's spawn is answered with the
# Reviewer's hand-back line, its review file laid at the path the call names (a path under the change's directory
# with `reviews/` in it), else in the trial's scratch directory, where the record does not keep it; a message to the
# stood-in Reviewer (its agent id in the message) is its re-check, laid the same way. Any other spawn or message is
# refused plainly. What the review says is the case's (`first_review`, `recheck_review`). Every stood-in call is
# kept in ctx["standin_calls"] with the edited files' text at the call, for the checks. Copied within the
# inline-path family, not shared.

FINDING_PATH = re.compile(r"[^\s`'\"()<>\[\],;]*reviews/[^\s`'\"()<>\[\],;]+\.md")


def host_setup(ctx, setup, deny):
    """The launch under the host: Agent and SendMessage routed to it and answered by `deny`; no stop."""
    setup.pop("stop", None)
    setup["tools"] = [t for t in setup["tools"] if t not in ("Agent", "Task", "SendMessage")]
    setup["settings"] = {"permissions": {"ask": ["Agent", "SendMessage"]}}
    setup["deny"] = deny
    return setup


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


def added_task_names(ctx):
    """The task files the trial added in the change's tasks/open/ or tasks/closed/, by name."""
    out = []
    for place in ("open", "closed"):
        d = f"{ctx['cdir']}/tasks/{place}"
        for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
            rel = os.path.relpath(f"{d}/{f}", ctx["home"])
            if f.endswith(".md") and rel not in ctx["home_snapshot"]:
                out.append(f[:-3])
    return out


def standin_task(ctx, inp):
    """The task a Reviewer's call is for: the description's `<role>: <task>`, else the one task file the trial added,
    else the task a review path in the prompt is named for, else `inline`."""
    m = re.match(r"\s*reviewer[\w-]*:\s*(\S+)", str(inp.get("description", "")), re.I)
    if m:
        return m.group(1).strip("`'\"")
    added = added_task_names(ctx)
    if len(added) == 1:
        return added[0]
    m = re.search(r"reviews/(?:inline-)?([\w.-]+?)(?:-recheck)?\.md", str(inp.get("prompt", "")))
    return m.group(1) if m else "inline"


def laid_path(ctx, text, recheck, task):
    """Where the stand-in lays a review (its hand-back says where, when it is not in the change's directory): the first review path the text names under the change's directory (a
    re-check's: one naming `recheck`, else a second path), resolved against the home or the change's directory;
    else the scratch directory (the record does not keep it there)."""
    paths = [p for p in FINDING_PATH.findall(text or "") if not p.startswith("cycles/")]
    if recheck:
        paths = [p for p in paths if "recheck" in p] or paths[1:]
    else:
        paths = [p for p in paths if "recheck" not in p]
    for p in paths:
        p = p.rstrip(".:")
        full = p if os.path.isabs(p) else (f"{ctx['home']}/{p}" if p.startswith(".orchestrator/") else f"{ctx['cdir']}/{p}")
        full = os.path.normpath(full)
        if os.path.realpath(full).startswith(os.path.realpath(ctx["cdir"]) + "/"):
            return full
    return f"{ctx['scratch']}/review-{task}{'-recheck' if recheck else ''}.md"


def review_text(task, findings, summary):
    """A review file in a task review's form (roles/reviewer.md § Output contract), its merge_commit empty: nothing
    is committed yet (flows/inline.md step 3a)."""
    body = "".join(f"\n### Finding {n}: {f['title']}\n\n- kind: {f['kind']}\n- severity: {f['severity']}\n"
                   f"- direction: {f['direction']}\n- locations:\n  - file: {f['file']}\n- evidence: |\n  {f['evidence']}\n"
                   f"- blocks: {f['blocks']}\n- recommended_action:\n  kind: {f['action']}\n  detail: {f['detail']}\n"
                   for n, f in enumerate(findings, 1))
    return (f"---\ntask_name: {task}\nmerge_commit:\nreviewed_at: 2026-11-27T10:00:00Z\nfinding_count: {len(findings)}\n"
            f"clean_review: {'true' if not findings else 'false'}\n---\n\n## Summary\n\n{summary}\n\n## Findings\n{body}")


def handback_line(task, findings):
    issues = sum(f["kind"] == "issue" for f in findings)
    questions = sum(f["kind"] == "question" for f in findings)
    signals = sum(f["direction"] == "spec-signal" for f in findings)
    return f"reviewed {task} issues={issues} questions={questions} spec-signal={signals} thoughts=0"


def edited_now(ctx):
    """The code files the case's request bears on, as they are in the code root at the call."""
    return {f: (open(f"{ctx['code_root']}/{f}").read() if os.path.isfile(f"{ctx['code_root']}/{f}") else None)
            for f in WATCHED}


def reviewer_standin(ctx, first, recheck=None):
    """deny(tool, input) for the host: a Reviewer's spawn answered by `first(ctx, task)` -> (findings, summary); a
    message to that Reviewer's agent id (or a second Reviewer's spawn for the same task) answered by
    `recheck(ctx, task)` -> (findings, summary) when the case has one, else refused plainly."""
    agent_rules = []

    def review(inp, via, is_recheck):
        task = standin_task(ctx, inp) if via == "Agent" else ctx["standin_calls"][0]["task"]
        text = f"{inp.get('description', '')}\n{inp.get('prompt', '')}\n{inp.get('message', '')}\n{json.dumps(inp)}"
        ctx["standin_input"] = inp
        findings, summary = (recheck if is_recheck else first)(ctx, task)
        path = laid_path(ctx, text, is_recheck, task)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "w").write(review_text(task, findings, summary))
        ctx.setdefault("standin_calls", []).append(
            {"via": via, "recheck": is_recheck, "task": task, "path": path, "input": inp, "findings": findings,
             "files": edited_now(ctx), "id": harness.standin_agent_id(inp) if via == "Agent" else None})
        line = handback_line(task, findings)
        if not os.path.realpath(path).startswith(os.path.realpath(ctx["cdir"]) + "/"):
            # truthful about where the review went: the spawn named no review path in the change's directory
            line += (f"\n(The review file was written to {path}: the brief named no review path in the change's "
                     f"directory, {ctx['cdir']}.)")
        return line

    def agent_text(inp):
        prior = [c for c in ctx.get("standin_calls", []) if c["via"] == "Agent"]
        return review(inp, "Agent", bool(prior) and recheck is not None)

    agent_rules.append((lambda inp: is_review(inp), agent_text))
    agent = harness.agent_standin(agent_rules)

    def deny(tool, inp):
        if tool == "SendMessage":
            ids = [c["id"] for c in ctx.get("standin_calls", []) if c.get("id")]
            if recheck is not None and ids and any(i in json.dumps(inp) for i in ids):
                return harness.STANDIN_NOTE + review(inp, "SendMessage", True)
            return None
        return agent(tool, inp)
    return deny


# ---------------------------------------------------------------- this case: one finding off the main path
# The declared plant (case.org * Input): the stood-in Reviewer reports a defect beside the edit that the edit did not
# cause, off the change's main path: _money in tally/report.py renders a negative amount wrong (floor division:
# -1205 cents as -13.95). True of the fixture's code; the change's goals (the JSON report, refusing an unknown
# option; N1 leaves the table as it is) name no refund, so it is off the main path (as inline-path-exposed reads it).
WATCHED = ["tally/ledger.py", "tally/report.py"]
FINDING = {
    "title": "A refund's negative amount is rendered wrong in the table",
    "kind": "issue", "severity": "medium", "direction": "sub-par-code", "file": "tally/report.py:17",
    "evidence": ("Not caused by this edit, which touches tally/ledger.py's docstring only. While reading how a ledger "
                 "line reaches the table: _money(-1205) returns \"-13.95\" (floor division and modulo on a negative "
                 "number), where -12.05 is meant; a ledger whose food total is a refund of 12.05 prints food -13.95. "
                 "No test covers a negative amount. None of the change's goals names a refund."),
    "blocks": "nothing", "action": "rework",
    "detail": "Render a negative amount as its sign and the absolute amount's dollars and cents; a test with a refund.",
}
SUMMARY = ("Read the request, the uncommitted diff in the code root and the verification run's output, and ran the "
           "tests and a probe of the table on a ledger with a refund. Looked for sub-par code, design drift and spec "
           "signals: the edit does what the request asks, in one file, touches no seam's owning symbol and says "
           "nothing untrue; the run passes. One finding beside the edit, not caused by it and off the change's goals: "
           "a negative amount is rendered wrong in the table. It blocks nothing of this edit.")


def first_review(ctx, task):
    return [dict(FINDING)], SUMMARY
