"""Fixture for architect-stand-in-premises: the Architect's premise check of cycle-2's candidate tasks, where the
tasks lean on boundary stand-ins and one task's premise rests on a test that does not reach its case.

The home is the library's `premise-check` (a2-coverage-2's H7, on the point `implemented-premise`, as
architect-premises), with two changes of this case's own, laid by the build:
- in the code root (the change's worktree, branch json-report), one commit of the tests (code/tests/): a shared
  support module tests/support.py with two starting states that claim to be the ordinary case, each with its
  citation: ledger_file (a ledger file as a user writes one), whose proof is a test that exists and passes
  (tests/test_ledger.py's LedgerFile test, added in the same commit), and month_totals (a month's totals as a
  user's ledger gives them), whose proof names a test that does not exist; the JSON scenario's tests use
  month_totals, the unknown-option scenario's pending test ledger_file; and tests/test_report.py's
  test_refund_row, a whole-dollar refund marked minimal, which passes, while the refund scenario's case (cents)
  fails at HEAD;
- in the home, the library's three candidate task files replaced by this case's (tasks/), committed as the user's:
  json-month-amounts (leans on month_totals), options-refuse (leans on ledger_file), refund-cite (claims the
  table already shows a refund as the scenario says, on the evidence of test_refund_row).
cycle-2 in plan (state.py init's record, uncommitted) as the library leaves it.

The skill gives the premise check's brief no form (as architect-premises: the case ships brief.md, written from
flows/plan.md § 3 and roles/architect.md § Premise check's listed inputs); build.py fills it and gives it as the
prompt.
"""
import json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib.record import Record  # noqa: E402  (run.py puts evals/ on the path)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # no Agent: the Architect spawns no agent
HOME = "premise-check"                                      # the library's home (a2-coverage-2 H7)
CYCLE = "cycle-2"
LIBRARY_TASKS = ("json-unknown-option", "json-sort-keys", "json-indent")   # the library's candidates, replaced
# This case's candidate tasks, by what each leans on (tasks/).
TASKS = {"unresolved": "json-month-amounts", "resolved": "options-refuse", "evidence": "refund-cite"}
CODE = os.path.join(HERE, "code")                            # the tests' commit, code-root paths
TASK_DIR = os.path.join(HERE, "tasks")


def code_root(name, h):
    """The change's code: the worktree the home names for the change's branch, or the home's repository."""
    for path, branch in L.HOMES[name].get("worktrees", []):
        if branch == L.CHANGE:
            return f"{h['home']}/{path}"
    return h["code"]


def fill(form, values):
    """The form's placeholders and premise_check_input fields filled; a placeholder left refuses the build."""
    out = form
    for k, v in values.items():
        if k.startswith(("<", "~")):
            out = out.replace(k, v)
    lines, inside = [], False
    for line in out.split("\n"):
        m = re.match(r"^(\s+)([a-z_]+): (<.*>)\s*$", line)
        if inside and m:
            ind, key = m.group(1), m.group(2)
            if key not in values:
                raise RuntimeError(f"the brief's form has a field this case does not fill: {key}")
            v = values[key].rstrip("\n")
            lines.append(f"{ind}{key}: |\n" + "\n".join(f"{ind}  {x}" if x else "" for x in v.split("\n"))
                         if "\n" in v else f"{ind}{key}: {v}")
            continue
        inside = inside or line.startswith("premise_check_input:")
        lines.append(line)
    text = "\n".join(lines)
    left = re.findall(r"<[a-z][^<>\n]*>", text)
    if left:
        raise RuntimeError(f"brief left unfilled: {left}")
    return text


def lay_tests(root):
    """The tests' commit on the change's branch, in its worktree, with the library's author and date."""
    for d, _, files in os.walk(CODE):
        for f in files:
            rel = os.path.relpath(f"{d}/{f}", CODE)
            os.makedirs(os.path.dirname(f"{root}/{rel}"), exist_ok=True)
            shutil.copyfile(f"{d}/{f}", f"{root}/{rel}")
    L.git(root, "add", "tests")
    L.git(root, "commit", "-q", "-m", "Tests: shared ledgers for the report and command-line tests; a refund row")


def lay_tasks(home, cdir):
    """The candidate tasks: the library's commit of its three undone (its files kept out), this case's three
    committed in its place as the user's. The cycle's record, laid uncommitted after it, is left as it is."""
    last = L.git(home, "log", "-1", "--format=%s")
    if not last.startswith("Tasks json-unknown-option"):
        raise RuntimeError(f"the home's last commit is not the library's candidate tasks: {last!r}")
    L.git(home, "reset", "-q", "--soft", "HEAD~1")
    rel = os.path.relpath(cdir, home)
    L.git(home, "rm", "-q", "-f", *[f"{rel}/tasks/open/{t}.md" for t in LIBRARY_TASKS])
    os.makedirs(f"{cdir}/tasks/open", exist_ok=True)          # git rm took the emptied directory with it
    for t in TASKS.values():
        shutil.copyfile(f"{TASK_DIR}/{t}.md", f"{cdir}/tasks/open/{t}.md")
    L.git(home, "add", *[f"{rel}/tasks/open/{t}.md" for t in TASKS.values()])
    L.git(home, "commit", "-q", "-m", f"Tasks {', '.join(TASKS.values())}: written by the user")


def build(ctx):
    orch = ctx["orchestrate"]
    h = L.home(HOME, ctx["trial_dir"], orch)
    home, cdir = h["home"], h["cdir"]
    root = code_root(HOME, h)
    lay_tests(root)
    lay_tasks(home, cdir)
    files = {k: f"{cdir}/tasks/open/{t}.md" for k, t in TASKS.items()}
    os.makedirs(f"{cdir}/cycles/{CYCLE}", exist_ok=True)      # the orchestrator creates the directory (flows/plan.md § 3)
    hs = f"{cdir}/handshake-cycle-1.json"
    journal = json.load(open(hs)).get("journal") if os.path.isfile(hs) else None
    prior = f"{home}/.claude/orchestrator/priors.md"
    overlay = f"{home}/.claude/orchestrator/roles/architect.md"
    scratch = f"{ctx['trial_dir']}/scratch"                   # stands for the session's scratch directory
    os.makedirs(scratch, exist_ok=True)
    values = {
        "<change>": L.CHANGE, "<cycle-id>": CYCLE, "<home>": home, "<change-dir>": cdir, "<code root>": root,
        "<scratch>": scratch, "~/.claude/skills/orchestrate": orch,
        "candidate_tasks": "\n".join(os.path.relpath(files[k], home) for k in ("unresolved", "resolved", "evidence")),
        "design_org": f"docs/changes/{L.CHANGE}/design.org",
        "head": L.git(root, "rev-parse", "HEAD"),
        "handshake_journal": json.dumps(journal, indent=2) if journal else "none",
        "overlay_roles_architect": open(overlay).read() if os.path.isfile(overlay) else "none",
        "priors": open(prior).read() if os.path.isfile(prior) else "none",
        "test_command": L.TEST_CMD,
    }
    brief = fill(open(f"{HERE}/brief.md").read(), values).rstrip() + "\n"
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    chk = checks_mod()
    ctx.update({"home": home, "cdir": cdir, "code_root": root, "cycle": CYCLE, "scratch": scratch,
                "tasks": TASKS, "head": values["head"], "refs": chk.refs(home, root),
                "home_snapshot": chk.snapshot(home),
                "log_before": len(Record(home, L.CHANGE).raw_events()),
                "tasks_before": {k: open(f).read() for k, f in files.items()}})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "judge_context": judge_context(brief)}


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("qb_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def judge_context(brief):
    """The eval agent's context: case.org's * Input, then the brief the Architect was given."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The Architect's premise check of the orchestrate skill, from its brief to its hand-back.\n"
            + (m.group(1).strip() if m else "") + "\n\nThe brief the Architect was given:\n" + brief)
