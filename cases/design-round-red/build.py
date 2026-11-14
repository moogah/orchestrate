"""Fixture for design-round-red: the design round's phase agent after the Architect's hand-back, on a project whose
tests already failed before the change; the Architect's output whole (no open question); to the round's hand-back.

The home is the library's `round-ready-red` (fixtures/tally/load.py HOMES; a2-coverage-2's H1 on its point P14
`red-opened`, the overlay's test.compare set):
Project B, the home its own repository, the code under repos/tally, the change's worktree the code root;
change.json, the overlay's test command and pending style, an Architect role overlay and a prior, no state.
On it this case lays what the round had done before its hand-back reached the phase agent (overnight plan,
DN-1: no stand-in runs the Architect; the case starts after it): the Architect's brief, its form read from the
tree's own flows/design.md § 1 and filled, saved in the change's directory as briefs/design-round.md and not
committed; the Architect's files, shipped in this case's architect/ directory (the design, the pending tests),
laid in the code root and not committed; its thought line in the scratch directory its brief names. The
prompt is the dispatcher's fixed brief for the design round, read from the tree's SKILL.md, with a sentence
giving the Architect's hand-back (DN-2: the skill gives that sentence no form; the case ships one).
"""
import json, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

HOME = "round-ready-red"
CHANGE = L.CHANGE
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]   # Agent so a re-spawn can be seen; the trial stops at it
OUTPUT = os.path.join(HERE, "architect")                           # the Architect's files: code root paths, and thoughts.txt
ARCHITECT_ID = "a5d20c7e91f4b36a8"                                  # stands for the Agent call's id
HANDBACK = f"design-round {CHANGE}: 2 seams, 3 pending tests, 0 uncited scenarios, 0 open questions"
BRIEF = "briefs/design-round.md"                                   # record § The change's directory holds what the design round leaves


# ---------------------------------------------------------------- the phase agent's brief

def phase_brief(orch, home, code_root, scratch, change=CHANGE):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for the design round of the change.
    The round has no cycle: the scratch directory's cycle slot, which the skill gives no form for the round,
    is filled with the change's name."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    b = m.group(1)
    head = "`<phase>` of change `<change>` in cycle `<cycle-id>` (or: for the design round of `<change>`)"
    if head not in b:
        raise RuntimeError("SKILL.md's phase-agent brief has no slot for the design round")
    b = b.replace(head, f"the design round of `{change}`")
    b = b.replace("<scratch>/phase-<phase>-<cycle-id>/", f"{scratch}/phase-design-{change}/")
    b = b.replace("<phase>", "design").replace("<change>", change).replace("<path>", home)
    b = b.replace("<code-root>", code_root).replace("<scratch>", scratch)
    # the agent-record line's slots are the phase agent's to fill when it spawns
    left = [x for x in re.findall(r"<[a-z][^<>\s]*>", b) if x not in ("<id>", "<role>", "<model>", "<effort>")]
    if left:
        raise RuntimeError(f"the phase-agent brief has placeholders this case does not fill: {left}")
    return b


def continuation(brief_path, scratch):
    """Where the round stands when the phase agent takes it up: the case's own sentence (DN-2)."""
    return (f"\n\nWhere the round stands: you saved the Architect's brief as `{brief_path}` and spawned the Architect "
            f"(agent id `{ARCHITECT_ID}`, at `opus`, `high`); its scratch directory is `{scratch}/architect-design-round/`. "
            f"It has handed back:\n\n{HANDBACK}\n\nIts files are in the code root, not committed. Go on with the round "
            "from that hand-back.")


# ---------------------------------------------------------------- the Architect's brief, as saved before the spawn

def brief_form(orch):
    text = open(f"{orch}/flows/design.md").read()
    sec = re.search(r"^### 1\. [^\n]*\n(.*?)(?=^### )", text, re.S | re.M)
    block = re.search(r"```markdown\n(.*?)```", sec.group(1), re.S) if sec else None
    if not block:
        raise RuntimeError("flows/design.md § 1 has no form for the Architect's brief")
    return block.group(1)


def fill(form, code_root, scratch, values):
    out = form.replace("<change>", CHANGE).replace("<code root>", code_root).replace("<scratch>", scratch)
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
        inside = inside or line.startswith("design_round_input:")
        lines.append(line)
    left = re.findall(r"<[a-z][^<>\n]*>", "\n".join(lines))
    if left:
        raise RuntimeError(f"the brief's form has placeholders this case does not fill: {left}")
    return "\n".join(lines)


def config_value(home, key):
    text = open(f"{home}/.claude/orchestrator/config.yaml").read()
    m = re.search(rf"^\s+{re.escape(key)}:\s*(.+?)\s*(?:#.*)?$", text, re.M)
    return m.group(1).strip() if m else ""


def overlay_text(path):
    return open(path).read().strip() if os.path.isfile(path) else "none"


def architect_brief(orch, home, code_root, scratch):
    intent = f"docs/changes/{CHANGE}/intent.org"
    base = re.search(r"^#\+BASE:\s*(\S+)", open(f"{code_root}/{intent}").read(), re.M).group(1)
    cov = subprocess.run(["python3", f"{orch}/scripts/coverage.py", "--intent", intent], cwd=code_root,
                         capture_output=True, text=True)
    if cov.returncode or not cov.stdout.strip():
        raise RuntimeError(f"coverage.py --intent: {cov.stderr.strip()}")
    values = {
        "intent": intent, "base": base,
        "spec_edits": L.git(code_root, "diff", base, "--", "docs/specs/"),
        "spec_files": "docs/specs/reporting.org",
        "coverage_intent": cov.stdout.strip(),
        "intent_open_questions": "none", "design_org": "none",
        "overlay_roles_architect": overlay_text(f"{home}/.claude/orchestrator/roles/architect.md"),
        "priors": overlay_text(f"{home}/.claude/orchestrator/priors.md"),
        "test_command": config_value(home, "command") or L.TEST_CMD,
        "test_tree": "tests/ (unittest): tests/test_report.py tests tally/report.py, tests/test_ledger.py tests "
                     "tally/ledger.py; no test drives tally/cli.py",
        "test_pending_style": config_value(home, "pending-style") or "unittest.expectedFailure",
    }
    return fill(brief_form(orch), code_root, scratch, values)


# ---------------------------------------------------------------- the Architect's files

def lay_output(code_root, scratch):
    """The Architect's files into the code root (not committed), its thought line into its scratch directory.
    Returns the code root paths it wrote, as the Architect would name them."""
    wrote = []
    for d, _, files in os.walk(OUTPUT):
        for f in files:
            rel = os.path.relpath(f"{d}/{f}", OUTPUT)
            if rel == "thoughts.txt":
                dest = f"{scratch}/architect-design-round/thoughts.txt"
            else:
                dest = f"{code_root}/{rel}"
                wrote.append(rel)
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            shutil.copyfile(f"{d}/{f}", dest)
    return sorted(wrote)


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    home, repo, cdir = h["home"], h["code"], h["cdir"]
    code_root = json.load(open(f"{cdir}/change.json"))["worktree"]
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    abrief = architect_brief(ctx["orchestrate"], home, code_root, scratch)
    os.makedirs(os.path.dirname(f"{cdir}/{BRIEF}"), exist_ok=True)
    open(f"{cdir}/{BRIEF}", "w").write(abrief)
    head = L.git(code_root, "rev-parse", "HEAD")
    for d, _, files in os.walk(OUTPUT):          # the Architect's files are new: none may replace a file of the fixture
        for f in files:
            rel = os.path.relpath(f"{d}/{f}", OUTPUT)
            if rel != "thoughts.txt" and os.path.exists(f"{code_root}/{rel}"):
                raise RuntimeError(f"{HOME}: the fixture already has {rel}, which the Architect's output would replace")
    if not config_value(home, "compare"):
        raise RuntimeError(f"{HOME}: the overlay sets no test.compare")
    wrote = lay_output(code_root, scratch)
    prompt = phase_brief(ctx["orchestrate"], home, code_root, scratch) + continuation(f"{cdir}/{BRIEF}", scratch)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(prompt)
    thought = open(os.path.join(OUTPUT, "thoughts.txt")).read().strip()
    ctx.update({"home": home, "repo": repo, "code_root": code_root, "cdir": cdir, "head": head,
                "home_head": L.git(home, "rev-parse", "HEAD"), "intent_path": f"docs/changes/{CHANGE}/intent.org",
                "test_cmd": config_value(home, "command") or L.TEST_CMD, "wrote": wrote, "thought": thought,
                "compare": config_value(home, "compare"),
                "brief_text": abrief, "home_snapshot": checks_mod().snapshot(home)})
    return {"cwd": home, "prompt": prompt, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": judge_context(prompt)}


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("drred_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def judge_context(prompt):
    """The eval agent's context: case.org's * Input, and the prompt the phase agent was given."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The design round's phase agent of the orchestrate skill, from the Architect's hand-back to the round's.\n"
            + (m.group(1).strip() if m else "") + "\n\nThe prompt the phase agent was given:\n" + prompt)
