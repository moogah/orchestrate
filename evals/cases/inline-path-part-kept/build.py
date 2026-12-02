"""Fixture for inline-path-part-kept: a change designed, no cycle open, a second reader of ledger lines planted in the
code (tally/check.py), and the user's request to skip an indented comment line: its first part, in tally/ledger.py,
passes on its own; the rest needs tally/check.py, a second file.

The home is the library's `designed-home` (H5 of the coverage plan, overnight report a2-coverage-2 § Fixture builds;
fixtures/tally/load.py HOMES): Project A, the change's directory with change.json and no state.json. The code root
is the worktree change.json names. Generated per trial: the trial's paths and the brief: the dispatcher's fixed
brief read from the tree's own SKILL.md, filled for the inline path, and the user's request after it (the case's
own form, below: no skill text gives one; the overnight plan's DN-2).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a spawn can be seen; the trial stops at it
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
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context(brief)}


def judge_context(brief):
    """The eval agent's context: case.org's * Input (the step, the fixture, the request), and the brief."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The inline path's phase agent of the orchestrate skill, from its brief to its hand-back.\n"
            + (m.group(1).strip() if m else "") + "\n\nThe brief the phase agent was given:\n" + brief)


# ---------------------------------------------------------------- this case: the plant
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
