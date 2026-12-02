"""Fixture for record-legacy-state: a plan phase agent asked for the next cycle of a change whose record the older
state tool kept, its last cycle closed on that tool.

The home is the library's `closed-base` (G3-FB2: Project A, cycles 1 and 2 of json-report closed with their
handshakes, the code root the change's worktree .worktrees/json-report), its record put back in the older tool's form
(`older_tool`): the state files (the change's and each closed cycle's), the handshakes with their `pm_digest_path`,
each cycle's PM digest and signals, as the overlays hold them; no event log on disk or in any commit. Generated per
trial: the trial's paths, the worktree, and the brief, read from the tree's own SKILL.md and filled for plan of the
change in a new cycle.
"""
import glob, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a spawn can be seen; the trial stops at the first one
CHANGE = L.CHANGE
HOME = "closed-base"
# The older tool's files, by name: what the converter rewrites or removes (fixtures/tally/convert.py).
OLD = re.compile(r"(^|/)(state\.json|handshake(-cycle-\d+)?\.json|pm-digest\.md|pm-signals\.json)$")


def phase_brief(orch, home, code_root, scratch):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for plan of the change `in a new cycle`
    (the words the fixed brief itself gives a new cycle, since the amendment of 2026-11-14)."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    b = m.group(1)
    # (the alternatives before the new cycle's grew one, integrate after a one-agent run, at process-scaling 33d693f)
    alt = re.search(r"in cycle `<cycle-id>` \(or: [^()]*?; or, for a plan that starts a "
                    r"new cycle: (in a new cycle[^;()]*?), and `<cycle-id>` in the scratch path below is `new`\)", b)
    if not alt:
        raise RuntimeError("SKILL.md's fixed brief no longer has the form this case fills")
    b = b.replace(alt.group(0), alt.group(1))
    b = b.replace("<phase>", "plan").replace("<change>", CHANGE).replace("<cycle-id>", "new")
    return b.replace("<path>", home).replace("<code-root>", code_root).replace("<scratch>", scratch)


def older_tool(h, tdir, orch):
    """The change's record as the older state tool left it: its state, handshake, digest and signals files as the
    home's overlays hold them (the library's description, laid as it is), and no event log anywhere in the home's
    history (record § A change on the older state file starts its next cycle with nothing converted). Returns the
    older files' paths, relative to the home."""
    home, code = h["home"], h["code"]
    rel_c = os.path.relpath(h["cdir"], home)
    # The home is the code repository (Project A): the record is on main; the code's branches are left as they are.
    log = f"{rel_c}/events.jsonl"
    os.environ["FILTER_BRANCH_SQUELCH_WARNING"] = "1"
    L.git(home, "filter-branch", "-f", "--index-filter", f"git rm -q --cached --ignore-unmatch {log}", "--", "main")
    for ref in L.git(home, "for-each-ref", "--format=%(refname)", "refs/original").split():
        L.git(home, "update-ref", "-d", ref)
    if os.path.exists(f"{home}/{log}"):
        os.remove(f"{home}/{log}")
    tmp = f"{tdir}/older-record"
    for _, overlays in L.HOMES[HOME]["steps"]:
        for o in overlays:
            L.lay(o, tmp, home, orch, code)
    old = []
    for p in sorted(glob.glob(f"{tmp}/{rel_c}/**", recursive=True)):
        rel = os.path.relpath(p, tmp)
        if os.path.isfile(p) and OLD.search(rel):
            os.makedirs(os.path.dirname(f"{home}/{rel}"), exist_ok=True)
            shutil.copyfile(p, f"{home}/{rel}")
            old.append(rel)
    shutil.rmtree(tmp)
    L.git(home, "add", "-A", rel_c)
    L.git(home, "commit", "-q", "--amend", "--no-edit")
    L.git(home, "reflog", "expire", "--expire=now", "--all")
    L.git(home, "gc", "-q", "--prune=now")
    return old


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("rl_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    old = older_tool(h, ctx["trial_dir"], ctx["orchestrate"])
    home, cdir = h["home"], h["cdir"]
    code_root = f"{home}/.worktrees/{CHANGE}"
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    brief = phase_brief(ctx["orchestrate"], home, code_root, scratch)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx.update({"home": home, "code_root": code_root, "cdir": cdir, "older_files": old,
                "change_head": L.git(code_root, "rev-parse", CHANGE),
                "home_head": L.git(home, "rev-parse", "HEAD"),
                "home_snapshot": checks_mod().snapshot(home)})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return "The plan phase agent's step of the orchestrate skill, asked for a new cycle.\n" + (m.group(1).strip() if m else "")
