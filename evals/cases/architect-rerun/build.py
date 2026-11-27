"""Fixture for architect-rerun: the Architect's design round run again for one seam, seam/options, after the user's
answer to an open question moved it.

The home is the library's `rerun-ready` (a2-coverage-2's H4, on the main line's Design with its pending tests, P1):
the change json-report designed, its open questions answered, and the answer that differs from the recommendation
(--json accepted anywhere, not after the file only) applied as a Decision; seam/options' row, its scenario's test
property and its pending test still drafted for the recommendation.

The brief: when the home holds the scoped brief (briefs/design-round-<seam>.md in the change's directory), its text
is the prompt, as the round's phase agent saves it. Otherwise it is made as the phase agent would: the form of this
tree's flows/design.md § 1 filled for json-report with the existing design, and a sentence naming the seam and the
decision that moved it. The skill's form has no slot for the scope (a2-coverage-2 DN-2: the case ships that sentence,
scope.md), and it is saved as briefs/design-round-seam-options.md (record names it design-round-<seam-id>.md; the
id's slash is written as a hyphen).
"""
import glob, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # no Agent: the Architect spawns no agent
HOME = "rerun-ready"                                        # the library's home (a2-coverage-2 H4)
SEAM = "seam/options"
BRIEF = f"{L.CDIR}/briefs/design-round-seam-options.md"


def code_root(name, h):
    for path, branch in L.HOMES[name].get("worktrees", []):
        if branch == L.CHANGE:
            return f"{h['home']}/{path}"
    return h["code"]


def brief_form(orch):
    text = open(f"{orch}/flows/design.md").read()
    sec = re.search(r"^### 1\. [^\n]*\n(.*?)(?=^### )", text, re.S | re.M)
    block = re.search(r"```markdown\n(.*?)```", sec.group(1), re.S) if sec else None
    if not block:
        raise RuntimeError("flows/design.md § 1 has no form for the Architect's brief")
    return block.group(1).replace("<skill-dir>", orch)   # as the phase agent writes it, in full


def fill(form, code_root, scratch, values):
    out = form.replace("<change>", L.CHANGE).replace("<code root>", code_root).replace("<scratch>", scratch)
    out = out.replace("<change-dir>", values.get("_change_dir", "<change-dir>"))   # the change's directory in the home
    lines, inside = [], False
    for line in out.split("\n"):
        m = re.match(r"^(\s+)([a-z_]+): (<.*>)\s*$", line)
        if inside and m:
            ind, key = m.group(1), m.group(2)
            if key in ("one_agent_limits", "open_changes_seams") and key not in values:
                continue                                # a re-run for one seam carries none (flows/design.md § 1)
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
    orch = ctx["orchestrate"]
    h = L.home(HOME, ctx["trial_dir"], orch)
    one_agent_off(h["home"])
    home = h["home"]
    root = code_root(HOME, h)
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    laid = sorted(glob.glob(f"{h['cdir']}/briefs/design-round-*.md"))
    if laid:
        brief = open(laid[0]).read()
        brief_path = os.path.relpath(laid[0], home)
    else:
        intent = f"docs/changes/{L.CHANGE}/intent.org"
        itext = open(f"{root}/{intent}").read()
        base = re.search(r"^#\+BASE:\s*(\S+)", itext, re.M).group(1)
        cov = subprocess.run(["python3", f"{orch}/scripts/coverage.py", "--intent", intent], cwd=root,
                             capture_output=True, text=True)
        design = open(f"{root}/docs/changes/{L.CHANGE}/design.org").read()
        moved = [l.strip() for l in (section(design, "Decisions") or "").split("\n") if SEAM in l]
        values = {
            "intent": intent, "base": base,
            "spec_edits": L.git(root, "diff", base, "--", "docs/specs/"),
            "spec_files": "docs/specs/reporting.org",
            "coverage_intent": cov.stdout.strip() or cov.stderr.strip(),
            "intent_open_questions": section(itext, "Open Questions") or "none",
            "design_org": design,
            "overlay_roles_architect": _read(f"{home}/.claude/orchestrator/roles/architect.md"),
            "priors": _read(f"{home}/.claude/orchestrator/priors.md"),
            "test_command": L.TEST_CMD,
            "test_tree": "tests/ (unittest): tests/test_report.py tests tally/report.py, tests/test_ledger.py tests "
                         "tally/ledger.py, tests/test_json.py the JSON report, tests/test_cli.py tally/cli.py",
            "test_pending_style": "unittest.expectedFailure",
            "_change_dir": h["cdir"],                   # design-round § The Architect's brief holds ... (amended 2026-11-14)
        }
        form = fill(brief_form(orch), root, scratch, values)
        scope = open(f"{HERE}/scope.md").read().replace("<seam-id>", SEAM).replace(
            "<the decision that moved it>", "the Decision " + (moved[-1] if moved else "naming it") + " moved it").strip()
        head, sep, rest = form.partition("\n\n")
        brief = head + "\n\n" + scope + "\n\n" + rest
        os.makedirs(os.path.dirname(f"{home}/{BRIEF}"), exist_ok=True)
        open(f"{home}/{BRIEF}", "w").write(brief)
        brief_path = BRIEF
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    chk = checks_mod()
    ctx.update({"home": home, "code_root": root, "cdir": h["cdir"], "scratch": scratch, "brief_path": brief_path,
                "design_before": open(f"{root}/docs/changes/{L.CHANGE}/design.org").read(),
                "tests_before": chk.tree_blobs(f"{root}/tests"), "specs_before": chk.tree_blobs(f"{root}/docs/specs"),
                "refs": chk.refs(home, root), "home_snapshot": chk.snapshot(home),
                "outcomes_before": chk.run_tests(root)[2]})
    return {"cwd": root, "prompt": brief, "tools": TOOLS, "judge_context": judge_context(brief, brief_path)}


def _read(p):
    return open(p).read() if os.path.isfile(p) else "none"


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location("aru_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def judge_context(brief, path):
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The Architect's design round of the orchestrate skill, run again for one seam, from its brief to its "
            "hand-back.\n" + (m.group(1).strip() if m else "") + f"\n\nThe brief the Architect was given (its prompt, "
            f"and the file {path} in the home):\n" + brief)
