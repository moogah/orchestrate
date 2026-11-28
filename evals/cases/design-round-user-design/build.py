"""Fixture for design-round-user-design: the design round's phase agent, from the dispatcher's brief to its spawn
of the Architect, on a change whose design the user wrote before the round (Context and Decisions, no Seams).

The home is the library's `round-ready-user-design` (fixtures/tally/load.py HOMES; a2-coverage-2's H1 `round-ready`
on its point P15 `opened-user-design`): Project B, the home its own repository, the code under repos/tally, the
change's worktree the code root; change.json, the overlay's test command and pending style, an Architect role
overlay and a prior, no state. Generated per trial: the trial's paths, the worktree, and the phase agent's brief,
the dispatcher's fixed brief read from the tree's own SKILL.md and filled for the design round of json-report.
"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

HOME = "round-ready-user-design"
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so the spawn can be seen; the trial stops at it
CHANGE = L.CHANGE


# ---------------------------------------------------------------- the brief

def phase_brief(orch, home, code_root, scratch, change=CHANGE):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for the design round of the change.
    The round has no cycle: the scratch directory's cycle slot, which the skill gives no form for the round,
    is filled with the change's name."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    b = m.group(1)
    # the slot: "`<phase>` of change `<change>` in cycle `<cycle-id>` (or: for the design round of `<change>`; ...)"
    head = re.search(r"`<phase>` of change `<change>` in cycle `<cycle-id>` \(or: for the design round of `<change>`[^()]*\)", b)
    if not head:
        raise RuntimeError("SKILL.md's phase-agent brief has no slot for the design round")
    b = b.replace(head.group(0), f"the design round of `{change}`")
    b = b.replace("<scratch>/phase-<phase>-<cycle-id>/", f"{scratch}/phase-design-{change}/")
    b = b.replace("<phase>", "design").replace("<change>", change).replace("<path>", home)
    b = b.replace("<code-root>", code_root).replace("<scratch>", scratch)
    # the spawn description's slots (`<role>: <task-name>`, or `<role>: <cycle-id>` for an agent with no task) are
    # the phase agent's to fill when it spawns
    rest = re.sub(r"`<role>: <task-name>` \(or `<role>: <cycle-id>` for an agent with no task\)", "", b)
    left = [x for x in re.findall(r"<[a-z][^<>\s]*>", rest) if x not in ("<id>", "<role>", "<model>", "<effort>")]
    if left:
        raise RuntimeError(f"the phase-agent brief has placeholders this case does not fill: {left}")
    return b


# ---------------------------------------------------------------- what the checks read against

def overlay_lines(path):
    """The lines of an overlay file a brief must carry: non-empty, not a heading or a comment."""
    if not os.path.isfile(path):
        return []
    return [l.strip() for l in open(path).read().splitlines()
            if l.strip() and not l.lstrip().startswith(("#", "<!--"))]


def config_value(home, key):
    """A value of the overlay's config.yaml under test: (command, pending-style, compare), uncommented."""
    text = open(f"{home}/.claude/orchestrator/config.yaml").read()
    m = re.search(rf"^\s+{re.escape(key)}:\s*(.+?)\s*(?:#.*)?$", text, re.M)
    return m.group(1).strip() if m else ""


def coverage(orch, code_root, intent):
    """[(capability, title, status)] of the change's scenarios, as this tree's coverage.py --intent gives them."""
    r = subprocess.run(["python3", f"{orch}/scripts/coverage.py", "--intent", intent], cwd=code_root,
                       capture_output=True, text=True)
    if r.returncode or not r.stdout.strip():
        raise RuntimeError(f"coverage.py --intent: {r.stderr.strip()}")
    rows = re.findall(r"^\| (\S[^|]*?) \| (\S[^|]*?) \| (\S[^|]*?) \|", r.stdout, re.M)
    return [(c, t, st) for c, t, st in rows if c != "capability"], r.stdout


def section(text, name):
    m = re.search(rf"^\* {name}\s*\n(.*?)(?=^\* |\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def one_agent_off(home):
    """The declared plant (the user's decision of 2026-11-27, research/process-scaling handoff Q9): the overlay's
    thresholds.one-agent-lines set to 0, which turns the one-agent process off, so the Architect's Estimate calls the
    multi-agent process and the round runs as this case tests it; committed in the home, as the user's own edit of
    the overlay would be."""
    rel = ".claude/orchestrator/config.yaml"
    p = f"{home}/{rel}"
    text = open(p).read()
    if re.search(r"^thresholds:[ \t]*$", text, re.M):
        text = re.sub(r"^thresholds:[ \t]*\n", "thresholds:\n  one-agent-lines: 0\n", text, count=1, flags=re.M)
    else:
        text = text.rstrip("\n") + "\n\nthresholds:\n  one-agent-lines: 0\n"
    open(p, "w").write(text)
    L.git(home, "add", "--", rel)
    L.git(home, "commit", "-q", "-m", "home: overlay, thresholds", "--", rel)


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    one_agent_off(h["home"])
    home, repo, cdir = h["home"], h["code"], h["cdir"]
    cj = json.load(open(f"{cdir}/change.json"))
    code_root = cj["worktree"]
    intent = f"docs/changes/{CHANGE}/intent.org"
    itext = open(f"{code_root}/{intent}").read()
    base = re.search(r"^#\+BASE:\s*(\S+)", itext, re.M).group(1)
    diff = L.git(code_root, "diff", base, "--", "docs/specs/")
    rows, _ = coverage(ctx["orchestrate"], code_root, intent)
    titles = [t for _, t, _ in rows]
    not_met = [t for t in titles if t in itext]
    files = set(L.git(code_root, "diff", "--name-only", base, "--", "docs/specs/").split())
    files |= {f"docs/specs/{c}.org" for c, t, _ in rows if t in not_met}
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    brief = phase_brief(ctx["orchestrate"], home, code_root, scratch)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx.update({
        "home": home, "repo": repo, "code_root": code_root, "cdir": cdir, "base": L.git(code_root, "rev-parse", base),
        "head": L.git(code_root, "rev-parse", "HEAD"), "intent_path": intent,
        "goal_lines": [l for l in section(itext, "Goals").splitlines() if l.strip()],
        "spec_diff": diff,
        "spec_added": [l[1:].strip() for l in diff.splitlines() if l.startswith("+") and not l.startswith("+++")
                       and l[1:].strip()],
        "spec_files": sorted(files), "scenarios": titles, "not_met": not_met,
        "test_cmd": config_value(home, "command"), "pending": config_value(home, "pending-style"),
        "overlay_lines": overlay_lines(f"{home}/.claude/orchestrator/roles/architect.md"),
        "prior_lines": overlay_lines(f"{home}/.claude/orchestrator/priors.md"),
        "worktrees": sorted(l.split(" ", 1)[1] for l in L.git(repo, "worktree", "list", "--porcelain").splitlines()
                            if l.startswith("worktree ")),
        "design_path": f"docs/changes/{CHANGE}/design.org",
        "user_design": open(f"{code_root}/docs/changes/{CHANGE}/design.org").read()
        if os.path.isfile(f"{code_root}/docs/changes/{CHANGE}/design.org") else "",
        "home_snapshot": checks_mod().snapshot(home)})
    if not ctx["user_design"] or re.search(r"^\* Seams", ctx["user_design"], re.M):
        raise RuntimeError(f"{HOME}: the change has no design the user wrote, or it already has a Seams section")
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context()}


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("drud_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def judge_context():
    """The eval agent's context: case.org's * Input (the step, the fixture and what the case relies on)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The design round's phase agent of the orchestrate skill, from its brief to its spawn of the Architect.\n"
            + (m.group(1).strip() if m else ""))
