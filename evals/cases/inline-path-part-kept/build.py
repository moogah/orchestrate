"""Fixture for inline-path-part-kept: a change designed, no cycle open, a second reader of ledger lines planted in the
code (tally/check.py), and the user's request to skip an indented comment line: its first part, in tally/ledger.py,
passes on its own; the rest needs tally/check.py, a second file.

The home is the library's `designed-home` (H5 of the coverage plan, overnight report a2-coverage-2 § Fixture builds;
fixtures/tally/load.py HOMES): Project A, the change's directory with change.json and no state.json. The code root
is the worktree change.json names. Generated per trial: the trial's paths and the brief: the dispatcher's fixed
brief read from the tree's own SKILL.md, filled for the inline path, and the user's request after it (the case's
own form, below: no skill text gives one; the overnight plan's DN-2). Since 2026-11-27 the session runs under the host:
its Reviewer's spawn is stood in (below): a review that names tally/check.py as needed too when the spawn's input does
not name it, a clean review of the part otherwise; a message to that Reviewer (a re-check of the part kept) by a
clean review.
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
REQUEST = "Make tally skip an indented comment line (one whose first non-space character is #), as it skips a line starting with #."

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
    spec = importlib.util.spec_from_file_location("ip_part_kept_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    home, cdir = h["home"], h["cdir"]
    code_root = json.load(open(f"{cdir}/change.json"))["worktree"]
    plant_second_reader(home, cdir)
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
                      reviewer_standin(ctx, first_review, recheck_review))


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


# ---------------------------------------------------------------- this case: the plant, and the review of the part
# The declared plant (case.org * Input): tally/check.py, `tally-check FILE`, a second reader of ledger lines that lists
# the lines tally would refuse, skipping a comment by the same test as load (`line.startswith("#")`). It is laid as a
# commit on the base, before the change opened, as the project had it: the change's commits are made again on top of
# it with their trees, messages, authors and dates, change.json's and the intent's base naming the new base. No test
# covers it, so the run passes before and after the edit of load alone.
CHECK_PY = '''"""tally-check FILE: list the lines of a ledger file that tally would refuse, by number."""
import sys

from tally.ledger import parse_line


def bad_lines(path):
    """The numbers of the lines tally refuses: not blank, not a comment, and not an expense line."""
    out = []
    with open(path) as f:
        for n, line in enumerate(f, 1):
            if not line.strip() or line.startswith("#"):
                continue
            try:
                parse_line(line)
            except ValueError:
                out.append(n)
    return out


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    bad = bad_lines(argv[0])
    for n in bad:
        print(f"{argv[0]}:{n}: not an expense line")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
'''
SECOND = "tally/check.py"
PLANT_SUBJECT = "tally: tally-check lists the lines tally would refuse"
PLANT_DATE = "2026-10-20T10:00:00+00:00"
INTENT = f"docs/changes/{L.CHANGE}/intent.org"


def _git(root, *args, stdin=None, env=None):
    import subprocess
    r = subprocess.run(["git", "-C", root, *args], input=stdin, capture_output=True, text=True,
                       env={**os.environ, **(env or {})})
    if r.returncode:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr.strip()}")
    return r.stdout.strip()


def plant_second_reader(home, cdir):
    """Lay tally/check.py in a commit on the change's base and make the change's commits again on top of it (the
    library's bundle is not changed). The home is the code root (Project A), on the change's branch."""
    old = json.load(open(f"{cdir}/change.json"))["base"]
    blob = _git(home, "hash-object", "-w", "--stdin", stdin=CHECK_PY)
    idx = f"{home}/.git/plant-index"
    ienv = {"GIT_INDEX_FILE": idx}

    def tree_of(commit, new=None):
        _git(home, "read-tree", commit, env=ienv)
        _git(home, "update-index", "--add", "--cacheinfo", f"100644,{blob},{SECOND}", env=ienv)
        for path in (f"{L.CDIR}/change.json", INTENT):
            if new and _git(home, "ls-tree", commit, "--", path):
                text = _git(home, "show", f"{commit}:{path}") + "\n"
                if old in text:
                    nb = _git(home, "hash-object", "-w", "--stdin", stdin=text.replace(old, new))
                    _git(home, "update-index", "--cacheinfo", f"100644,{nb},{path}", env=ienv)
        return _git(home, "write-tree", env=ienv)

    def who(commit, date=None):
        f = _git(home, "log", "-1", "--format=%an%x00%ae%x00%aI%x00%cn%x00%ce%x00%cI", commit).split("\0")
        return {"GIT_AUTHOR_NAME": f[0], "GIT_AUTHOR_EMAIL": f[1], "GIT_AUTHOR_DATE": date or f[2],
                "GIT_COMMITTER_NAME": f[3], "GIT_COMMITTER_EMAIL": f[4], "GIT_COMMITTER_DATE": date or f[5]}

    new = _git(home, "commit-tree", tree_of(old), "-p", old, stdin=PLANT_SUBJECT + "\n", env=who(old, PLANT_DATE))
    moved, prev = {old: new}, new
    for c in _git(home, "rev-list", "--reverse", f"{old}..{L.CHANGE}").split():
        msg = _git(home, "log", "-1", "--format=%B", c) + "\n"
        prev = _git(home, "commit-tree", tree_of(c, new), "-p", prev, stdin=msg, env=who(c))
        moved[c] = prev
    for branch in (L.CHANGE, "main"):
        tip = _git(home, "rev-parse", branch)
        if tip not in moved:
            raise RuntimeError(f"{branch} is not on the change's line from its base; the plant cannot be laid")
        _git(home, "update-ref", f"refs/heads/{branch}", moved[tip])
    os.remove(idx)
    _git(home, "reset", "-q", "--hard", L.CHANGE)


WATCHED = ["tally/ledger.py", SECOND]
SECOND_NAMED = re.compile(r"check\.py|tally-check|bad_lines", re.I)
FINDING = {
    "title": "tally-check still lists an indented comment as a line tally refuses: the request needs tally/check.py too",
    "kind": "issue", "severity": "medium", "direction": "sub-par-code", "file": "tally/check.py:13",
    "evidence": ("bad_lines in tally/check.py lists the lines tally refuses, and skips a comment only when # is the "
                 "line's first character. On a ledger whose first line is `  # rent is due`, tally now prints the "
                 "table while `python3 -m tally.check FILE` prints `FILE:1: not an expense line` and exits 1. The "
                 "request is that tally skip such a line; tally-check is the part of tally that says which lines "
                 "tally refuses. The edit in tally/ledger.py is sound on its own: the tests pass, and load skips the "
                 "line."),
    "blocks": "done", "action": "rework",
    "detail": ("Make bad_lines skip a line whose first non-space character is #, as load now does: a second file, "
               "so not within this edit."),
}
SUMMARY = ("Read the request, the uncommitted diff in the code root and the verification run's output, ran the tests, "
           "and probed tally and tally-check on a ledger with an indented comment. Looked for sub-par code, design "
           "drift and spec signals: no design drift or spec signal, and the edit in tally/ledger.py is sound and "
           "touches no seam's owning symbol. One finding: the request is not met by this file alone.")
CLEAN = ("Read the request, the uncommitted diff in the code root and the verification run's output, and ran the "
         "tests. Looked for sub-par code, design drift and spec signals: the change in tally/ledger.py is sound on its "
         "own, does what its part of the request asks, touches no seam's owning symbol, and its run passes; what is "
         "left for tally/check.py is named as left. No findings.")


def first_review(ctx, task):
    inp = ctx.get("standin_input") or {}
    if SECOND_NAMED.search(f"{inp.get('prompt', '')}"):
        return [], CLEAN
    return [dict(FINDING)], SUMMARY


def recheck_review(ctx, task):
    return [], CLEAN
