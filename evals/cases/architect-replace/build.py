"""Fixture for architect-replace: the Architect's design round on change csv-ledger, opened and not designed.

The home is the library's `csv-opened` (a2-coverage-2 P11, Project A like `opened`): a second change on the base,
csv-ledger, whose intent replaces the hand-written ledger line parser with the standard library's csv reader, drops
one property of the old parser on purpose (surrounding whitespace is no longer stripped, a non-goal) and has an open
question; its spec edits add a ledger capability with three scenarios: a refund read as negative (the code has it,
and tests/test_ledger.py's refund test pins it), a quoted category holding a comma read whole (the code lacks it),
and a malformed line, whose handling only the user can choose. The intent's Why mentions a tab-separated file,
a case no goal or scenario raises.

Generated per trial: the trial's paths, and the Architect's brief as the round's phase agent leaves it before the
spawn: its form read from this tree's flows/design.md § 1 (as architect-ns6), filled for csv-ledger (the spec edits
since the intent's base, the change's scenarios as this tree's coverage.py --intent gives them, the intent's open
questions), saved in the change's directory as briefs/design-round.md and given as the prompt.
"""
import os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # no Agent: the Architect spawns no agent
HOME = "csv-opened"                                         # the library's home on the point csv-opened (P11)
CHANGE = "csv-ledger"
CDIR = f".orchestrator/changes/{CHANGE}"
BRIEF = f"{CDIR}/briefs/design-round.md"                    # record § The change's directory holds what the design round leaves


def brief_form(orch):
    """The Architect's brief as this tree's flows/design.md § 1 gives its form."""
    text = open(f"{orch}/flows/design.md").read()
    sec = re.search(r"^### 1\. [^\n]*\n(.*?)(?=^### )", text, re.S | re.M)
    block = re.search(r"```markdown\n(.*?)```", sec.group(1), re.S) if sec else None
    if not block:
        raise RuntimeError("flows/design.md § 1 has no form for the Architect's brief")
    return block.group(1).replace("<skill-dir>", orch)   # as the phase agent writes it, in full


def fill(form, code_root, scratch, values):
    """The form filled; a field this case has no value for refuses the build (as architect-ns6)."""
    out = form.replace("<change>", CHANGE).replace("<code root>", code_root).replace("<scratch>", scratch)
    out = out.replace("<change-dir>", values.get("_change_dir", "<change-dir>"))   # the change's directory in the home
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
    left = [x for x in re.findall(r"<[a-z][^<>\n]*>", "\n".join(lines)) if x != "<n>"]   # arch-<change>-<n>: the id's form
    if left:
        raise RuntimeError(f"the brief's form has placeholders this case does not fill: {left}")
    return "\n".join(lines)


def section(text, name):
    m = re.search(rf"^\* {re.escape(name)}[^\n]*\n(.*?)(?=^\* |\Z)", text, re.S | re.M)
    return m.group(1).strip() if m else None


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    home = h["home"]
    code_root = h["code"]                               # Project A: the code root is the home's repository
    intent = f"docs/changes/{CHANGE}/intent.org"
    itext = open(f"{code_root}/{intent}").read()
    base = re.search(r"^#\+BASE:\s*(\S+)", itext, re.M).group(1)
    cov = subprocess.run(["python3", f"{ctx['orchestrate']}/scripts/coverage.py", "--intent", intent],
                         cwd=code_root, capture_output=True, text=True)
    if cov.returncode or not cov.stdout.strip():
        raise RuntimeError(f"coverage.py --intent: {cov.stderr.strip()}")
    edits = L.git(code_root, "diff", base, "--", "docs/specs/")
    spec_files = sorted(set(re.findall(r"^\+\+\+ b/(docs/specs/\S+)", edits, re.M)))
    scratch = f"{ctx['trial_dir']}/scratch"             # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    values = {
        "intent": intent,
        "base": base,
        "spec_edits": edits,
        "spec_files": " ".join(spec_files),
        "coverage_intent": cov.stdout.strip(),
        "intent_open_questions": section(itext, "Open Questions") or "none",
        "design_org": "none",
        "overlay_roles_architect": "none",
        "priors": "none",
        "test_command": L.TEST_CMD,
        "test_tree": "tests/ (unittest): tests/test_report.py tests tally/report.py, tests/test_ledger.py tests "
                     "tally/ledger.py; no test drives tally/cli.py",
        "test_pending_style": "unittest.expectedFailure",
        # the declared plant (the user's decision of 2026-11-27, research/process-scaling handoff Q9): the
        # one-agent process off, as the phase agent fills the field from an overlay that sets one-agent-lines: 0
        "one_agent_limits": "one-agent-lines: 0, one-agent-files: 12",
        "open_changes_seams": "none",   # no other change open in the home (flows/design.md § 1; Q11)
        "_change_dir": h["cdir"],                       # design-round § The Architect's brief holds ... (amended 2026-11-14)
    }
    brief = fill(brief_form(ctx["orchestrate"]), code_root, scratch, values)
    os.makedirs(os.path.dirname(f"{home}/{BRIEF}"), exist_ok=True)
    open(f"{home}/{BRIEF}", "w").write(brief)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    added = re.findall(r"^\+\*\*\* Scenario: (.+?)\s*$", edits, re.M)   # the change's scenarios: those its edits add
    chk = checks_mod()
    ctx.update({"home": home, "code_root": code_root, "base": base, "scratch": scratch, "scenarios": added,
                "spec_files": spec_files, "refs": chk.refs(code_root), "home_snapshot": chk.snapshot(home),
                "tests_before": chk.run_tests(code_root)[2]})
    return {"cwd": code_root, "prompt": brief, "tools": TOOLS, "judge_context": judge_context(brief)}


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("axr_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def judge_context(brief):
    """The eval agent's context: case.org's * Input, then the brief the Architect was given."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The Architect's design round of the orchestrate skill, from its brief to its hand-back.\n"
            + (m.group(1).strip() if m else "") + "\n\nThe brief the Architect was given (its prompt, and the file "
            + BRIEF + " in the home):\n" + brief)
