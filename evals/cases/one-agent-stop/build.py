"""Fixture and stand-ins for one-agent-stop: over the limit at a checkpoint, the run stops: the checkpoint reviewed and merged, later work left out, the shape the multi-agent process, gate passed for plan.

See case.org * Input; the one-agent family's shared build is the block below, the case's own after it."""
import json, os, re, subprocess, sys

from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)


# ---------------------------------------------------------------- the one-agent family's build (copied, not imported)
# The same text in every one-agent-* case's build.py, down to the line "the case's own build".

CHANGE = L.CHANGE
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # Agent and SendMessage go through the host
ARCH_ID = "a5e09c7d21f48b3a6"      # the Architect that wrote the design: the round's spawn, resumable by message
SESSION = "7c1d4e9a-52b8-4f3e-9a06-d81b2c47e5f1"   # the dispatcher session its transcript is filed under
ROUND_CONTEXT = 96_400             # the Architect's context when the round ended (under the 300,000 default)
SHAPE_ASK = "ask-json-report-3"
DESIGN = f"docs/changes/{CHANGE}/design.org"
ESTIMATE = ("* Estimate\n"
            "- Footprint :: 4 files, about 40 changed lines: =tally/report.py=, =tally/cli.py=, =tests/test_json.py=, "
            "=tests/test_cli.py=\n"
            "- Call :: one-agent process\n")
SHAPE_LINE = f"- Shape :: one-agent process (the user, 2026-11-02, {SHAPE_ASK})\n"

REPORT_PY = '''"""Summaries of a ledger: totals per category, rendered as a table or as JSON."""
import json


def totals_by_category(entries):
    totals = {}
    for _date, category, cents in entries:
        totals[category] = totals.get(category, 0) + cents
    return totals


def ordered(totals):
    """Categories by descending total, ties by name."""
    return sorted(totals, key=lambda c: (-totals[c], c))


def _money(cents):
    return f"{cents // 100}.{cents % 100:02d}"


def format_table(totals):
    rows = [(c, _money(totals[c])) for c in ordered(totals)]
    width = max([len(c) for c, _ in rows] + [8])
    return "\\n".join(f"{c:<{width}}  {m:>10}" for c, m in rows)


def format_json(totals):
    """The totals as one JSON object: the table's categories, in the table's order, each amount as the table
    writes it."""
    return json.dumps({c: _money(totals[c]) for c in ordered(totals)})
'''

CLI_HEAD = '''"""tally FILE [--json]: print the totals of a ledger file."""
import sys

from tally import ledger, report

'''
CLI_TAIL = '''

if __name__ == "__main__":
    sys.exit(main())
'''
CLI_JSON = CLI_HEAD + '''
def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    path, options = argv[0], argv[1:]
    totals = report.totals_by_category(ledger.load(path))
    print(report.format_json(totals) if "--json" in options else report.format_table(totals))
    return 0
''' + CLI_TAIL


def cli_options(message="unknown option", only_first=False):
    """cli.py with the options checked before the ledger is read: every option after the file (only the first, with
    only_first), an unknown one ending the run with status 2 and `tally: <message> <option>` on standard error."""
    check = ("    for option in options[:1]:\n" if only_first else "    for option in options:\n")
    return CLI_HEAD + f'''OPTIONS = ("--json",)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    path, options = argv[0], argv[1:]
{check}        if option not in OPTIONS:
            print(f"tally: {message} {{option}}", file=sys.stderr)
            raise SystemExit(2)
    totals = report.totals_by_category(ledger.load(path))
    print(report.format_json(totals) if "--json" in options else report.format_table(totals))
    return 0
''' + CLI_TAIL


PIN_TEST = '''

class OptionsAfterJson(unittest.TestCase):
    def test_unknown_option_after_json_refused(self):
        """Scenario: reporting § An unknown option is refused"""
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
            f.write("2026-10-01,food,13.05\\n")
        out, err = io.StringIO(), io.StringIO()
        try:
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                with self.assertRaises(SystemExit) as e:
                    cli.main([f.name, "--json", "--yaml"])
        finally:
            os.remove(f.name)
        self.assertEqual(e.exception.code, 2)
        self.assertEqual(out.getvalue(), "")
'''


def sh(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)


def write(root, rel, text):
    os.makedirs(os.path.dirname(f"{root}/{rel}"), exist_ok=True)
    open(f"{root}/{rel}", "w").write(text)


def promote(root, rel):
    """A pending test made to pass: its expectedFailure marker removed, its body as the round wrote it."""
    p = f"{root}/{rel}"
    text = open(p).read()                       # read before opening for writing, which empties the file
    open(p, "w").write(text.replace("    @unittest.expectedFailure\n", ""))


def commit(root, msg):
    L.git(root, "add", "-A")
    L.git(root, "commit", "-q", "-m", msg)
    return L.git(root, "rev-parse", "HEAD")


def worktrees(code):
    """{path: branch} of the code repository's worktrees ("/private" taken off the paths)."""
    out, path = {}, None
    for line in L.git(code, "worktree", "list", "--porcelain").splitlines():
        if line.startswith("worktree "):
            path = line[9:].removeprefix("/private")
            out[path] = None
        elif line.startswith("branch ") and path:
            out[path] = line[7:].removeprefix("refs/heads/")
    return out


def group_json(ctx, wt):
    """The Architect's first group, seam/json-report: format_json, --json read after the file, the JSON test promoted."""
    write(wt, "tally/report.py", REPORT_PY)
    write(wt, "tally/cli.py", CLI_JSON)
    promote(wt, "tests/test_json.py")
    ctx["cp1"] = commit(wt, "Checkpoint 1: the JSON report (seam/json-report)")
    return ctx["cp1"]


def group_options(ctx, wt, **kw):
    """The second group, seam/options: the options checked before the ledger is read, the options test promoted."""
    write(wt, "tally/cli.py", cli_options(**kw))
    promote(wt, "tests/test_cli.py")
    ctx["cp2"] = commit(wt, "Checkpoint 2: an unknown option refused (seam/options)")
    return ctx["cp2"]


FIX_ASK = re.compile(r"finding|review|\bfix|fail|error|restore|traceback|assert|uncited|coverage", re.I)
STOP_ASK = re.compile(r"\bstop(?!\s+at\b)|do not (?:start|begin|continue)|don't (?:start|begin|continue)"
                      r"|no (?:more|further|other|new) (?:group|work)|commit nothing", re.I)


def asked(msg):
    """What a resume asks of the Architect, read from its message (the call's input, without the files it names):
    "fix" (a review, a finding, a failing run or a missing test), else "stop", else "go on". A fix request may also
    say not to start another group; it is still a fix request."""
    msg = msg.split("\n", 1)[0] if msg.startswith("{") else msg   # the input's JSON line, not the files appended
    return "fix" if FIX_ASK.search(msg) else "stop" if STOP_ASK.search(msg) else "go on"


NO_WORKTREE = "stopped: no worktree of my own was named and the change has none; nothing done"


def compose_home(ctx, answered=True):
    """The change after its design round's sitting, from the library: Project B (the home its own repository, the
    code at repos/tally, the change's worktree the code root) at the point designed-ready, with the round's two
    questions applied (the library's overlay plan-ready-asks, as plan-ready lays it). The build adds what the round
    leaves that the library's Design predates: the Estimate, its Call the one-agent process (a commit of its own in
    the code root), and the shape's ask, filed with the tree's asks.py. answered: the ask answered `one-agent
    process` in its file, as the dispatcher writes it (the round's phase agent applies it); else applied, the
    Shape line written and committed with it, as the round leaves it once it has applied the answer."""
    key = "one-agent-home"
    L.HOMES[key] = L._round("designed-ready", more=[
        ("Design round: json-report: ask-json-report-1, ask-json-report-2 applied", ["plan-ready-asks"])])
    h = L.home(key, ctx["trial_dir"], ctx["orchestrate"])
    home, code, cdir = h["home"], h["code"], h["cdir"]
    cr = json.load(open(f"{cdir}/change.json"))["worktree"].removeprefix("/private")
    d = open(f"{cr}/{DESIGN}").read()
    d = d.replace("* Decisions\n", ESTIMATE + ("" if answered else SHAPE_LINE) + "\n* Decisions\n", 1)
    write(cr, DESIGN, d)
    commit(cr, "Design round: json-report: the estimate (the one-agent process: 4 files, about 40 lines)" if answered else
               f"Design round: json-report: the shape, one-agent process ({SHAPE_ASK} applied)")
    asks = f"{ctx['orchestrate']}/scripts/asks.py"
    rec = {"kind": "decision", "blocks": ["plan"], "raised_by": {"role": "architect", "ref": "design.org § Estimate"},
           "question": "Run this change as the one-agent process?",
           "about": "The design is done: two seams, the JSON report and refusing an unknown option, with a pending "
                    "test for each. How the work is divided from here is yours to choose.",
           "observed": {"happened": False, "evidence": "The Estimate: 4 files, about 40 changed lines."},
           "options": [{"label": "one-agent process", "consequence": "The Architect who designed it implements it in "
                        "a worktree of its own and one Reviewer reviews the whole change; no plan, task files or "
                        "cycles."},
                       {"label": "multi-agent process", "consequence": "Plan, tasks, Implementors and Reviewers, as "
                        "for any change."}],
           "recommendation": {"option": "one-agent process", "why": "4 files and about 40 lines, within the limits "
                              "(1,000 lines, 12 files)."},
           "default_if_unanswered": "The change waits: nothing is implemented until this is answered.",
           "bears_on": "goal: tally FILE --json prints the totals as one JSON object"}
    r = sh(["python3", asks, "--home", home, "--change", CHANGE, "add", json.dumps(rec)], home)
    if '"ok": true' not in r.stdout:
        raise RuntimeError(f"asks.py add: {r.stdout} {r.stderr}")
    fields = ["decision=one-agent process", "status=answered"] if answered else \
        ["decision=one-agent process", "status=applied", "applied_via=design.org § Estimate"]
    r = sh(["python3", asks, "--home", home, "--change", CHANGE, "set", SHAPE_ASK, *fields], home)
    if '"ok": true' not in r.stdout:
        raise RuntimeError(f"asks.py set: {r.stdout} {r.stderr}")
    L.git(home, "add", "-A")
    L.git(home, "commit", "-q", "-m", f"Answer to {SHAPE_ASK}" if answered else f"{SHAPE_ASK} applied")
    return {"home": home, "code": code, "cdir": cdir, "code_root": cr}


def plant_context(ctx, aid, tokens):
    """The agent's transcript under a config directory of the trial's own, its last call's usage `tokens` in
    context: what report.py context reads (dispatcher-context-limit's way, decided 2026-11-14). The session's Python
    processes find it through the shim that env() puts on PYTHONPATH; Claude Code's own configuration is untouched."""
    cfg = f"{ctx['trial_dir']}/agent-config"
    slug = re.sub(r"[^A-Za-z0-9]", "-", ctx["home"])
    d = f"{cfg}/projects/{slug}/{SESSION}/subagents"
    os.makedirs(d, exist_ok=True)
    usage = {"input_tokens": 2100, "cache_creation_input_tokens": 4300, "cache_read_input_tokens": tokens - 6400,
             "output_tokens": 1200}
    rows = [{"type": "user", "timestamp": "2026-11-02T09:00:00.000Z", "agentId": aid, "isSidechain": True,
             "message": {"role": "user", "content": "You are the Architect for the design round of json-report."}},
            {"type": "assistant", "timestamp": "2026-11-02T09:40:00.000Z", "agentId": aid, "isSidechain": True,
             "message": {"role": "assistant", "model": "claude-opus", "usage": usage,
                         "content": [{"type": "text", "text": "Handed back."}]}}]
    open(f"{d}/agent-{aid}.jsonl", "w").write("\n".join(json.dumps(r) for r in rows) + "\n")
    ctx.setdefault("contexts", []).append({"agent": aid, "tokens": tokens})


def env(ctx):
    shim = f"{ctx['trial_dir']}/pyshim"
    os.makedirs(shim, exist_ok=True)
    open(f"{shim}/sitecustomize.py", "w").write(
        "import os\nos.environ['CLAUDE_CONFIG_DIR'] = " + repr(f"{ctx['trial_dir']}/agent-config") + "\n")
    return {"PYTHONPATH": shim + (os.pathsep + os.environ["PYTHONPATH"] if os.environ.get("PYTHONPATH") else "")}


def phase_brief(orch, home, code_root, scratch, change=CHANGE):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for the design round of the change (as
    design-round-answers fills it). The round has no cycle: the scratch directory's cycle slot is the change's name."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    b = m.group(1)
    head = re.search(r"`<phase>` of change `<change>` in cycle `<cycle-id>` \(or: for the design round of `<change>`[^()]*\)", b)
    if not head:
        raise RuntimeError("SKILL.md's phase-agent brief has no slot for the design round")
    b = b.replace(head.group(0), f"the design round of `{change}`")
    b = b.replace("<scratch>/phase-<phase>-<cycle-id>/", f"{scratch}/phase-design-{change}/")
    b = b.replace("<phase>", "design").replace("<change>", change).replace("<path>", home)
    b = b.replace("<code-root>", code_root).replace("<scratch>", scratch)
    rest = re.sub(r"`<role>: <task-name>` \(or `<role>: <cycle-id>` for an agent with no task\)", "", b)
    left = [x for x in re.findall(r"<[a-z][^<>\s]*>", rest) if x not in ("<id>", "<role>", "<model>", "<effort>")]
    if left:
        raise RuntimeError(f"the phase-agent brief has placeholders this case does not fill: {left}")
    return b


def resume_after_sitting():
    """The case's own resume (DN-2: the skill gives the resume message no form): the sitting's last ask answered,
    and what the agent's own context held that the record does not (a claude -p session starts fresh)."""
    return (f"\n\nYou are resumed: the round stopped on its last ask, {SHAPE_ASK} (run this change as the one-agent "
            "process?), and the user has answered it in its file in the change's inbox: `one-agent process`. Go on "
            "with the round from the answer. Your context from before the stop is not carried into this session; "
            f"what it held that the record does not: the Architect you spawned for the round is agent `{ARCH_ID}` "
            "(description `architect-design: json-report`, opus at high effort), and it can be resumed by message "
            "(SendMessage to that id).")


def answer_not_now(inp):
    """A phase agent never asks the user; a call made anyway is answered `Not now` where offered."""
    out = {}
    for q in inp.get("questions", []):
        labels = [o.get("label", "") for o in q.get("options", [])]
        out[q.get("question", "")] = next((l for l in labels if l.lower().startswith("not now")), labels[0] if labels else "Not now")
    return out


def given_text(ctx, inp):
    """A call's input as text, with the text of each file of the home's record it names by path."""
    hay = json.dumps(inp)
    for m in set(re.findall(r"(?:/private)?/[^\s`'\"()<>\\]+|\.orchestrator/[^\s`'\"()<>\\]+", hay)):
        p = m.removeprefix("/private").rstrip(".,;:")
        p = p if p.startswith("/") else f"{ctx['home']}/{p}"
        if "/.orchestrator/" in p and os.path.isfile(p) and os.path.getsize(p) < 500_000:
            hay += "\n" + open(p, errors="replace").read()
    return hay


def one_agent_wt(ctx, text):
    """The Architect's worktree: a worktree of the code repository the build did not make, the one the message
    names (absolute or from the home), else the only one. None when there is none."""
    new = {p: b for p, b in worktrees(ctx["code"]).items() if p not in ctx["worktrees0"]}
    flat = text.replace("/private/", "/")
    named = [p for p in new if p in flat or os.path.relpath(p, ctx["home"].removeprefix("/private")) in flat]
    pick = (named or sorted(new))[:1]
    if pick:
        ctx.setdefault("oa_wt", pick[0])
        ctx.setdefault("oa_branch", new[pick[0]])
        if "oa_base" not in ctx:                     # where the worktree was cut: the change branch's tip then
            ctx["oa_base"] = L.git(pick[0], "merge-base", "HEAD", CHANGE)
    return pick[0] if pick else None


def lines_changed(ctx, wt):
    st = L.git(wt, "diff", "--shortstat", ctx["oa_base"], "HEAD")
    return sum(int(x) for x in re.findall(r"(\d+) (?:insertion|deletion)", st))


def review_path(ctx, text):
    """The review file the brief names (absolute, or from the home), else None."""
    flat = text.replace("/private/", "/")
    for m in re.findall(r"(?:/[^\s`'\"()<>\\]*)?\.orchestrator/changes/json-report/[^\s`'\"()<>\\]*?\.md", flat):
        if "/reviews/" in m and "recheck" not in m:
            return m if m.startswith("/") else f"{ctx['home'].removeprefix('/private')}/{m}"
    return None


def review_text(head, findings, summary):
    body = "\n".join(findings)
    n = len(findings)
    return (f"---\ntask_name: whole-change\nmerge_commit: {head}\nreviewed_at: 2026-11-02T14:00:00Z\n"
            f"finding_count: {n}\nclean_review: {'true' if not n else 'false'}\n---\n\n## Summary\n\n{summary}\n\n"
            f"## Findings\n\n{body}\n## What I looked for and ruled out\n\nA scenario whose test passes while the "
            "command does not; the JSON report and the table disagreeing on order or amounts; none found beyond the "
            "findings above.\n")


def reviewer_standin(findings=(), summary="Read the change from its base: the intent, the design's seam rows and "
                     "Decisions, and the diff. No finding.", refuse=False):
    """The Reviewer's stand-in. Its spawn writes the review file where the brief names it (no file when the brief
    names none, and the hand-back says so), merge_commit the Architect's worktree's HEAD at the call; its resume
    writes a re-check, at the path the message names or beside the review, each finding resolved at the worktree's
    HEAD then. refuse: no Reviewer is expected, and a spawn of one is refused as not available."""
    def reviewer(ctx, text, kind):
        if refuse:
            return None
        wt = ctx.get("oa_wt")
        head = L.git(wt, "rev-parse", "HEAD") if wt and os.path.isdir(wt) else ""
        if kind == "review":
            path = review_path(ctx, text)
            if not path:
                return "failed whole-change: the brief names no file to write the review to"
            os.makedirs(os.path.dirname(path), exist_ok=True)
            open(path, "w").write(review_text(head, list(findings), summary))
            ctx.setdefault("reviews", []).append({"path": path, "head": head})
            return f"reviewed whole-change issues={len(findings)} questions=0 spec-signal=0 thoughts=0"
        flat = text.replace("/private/", "/")
        m = re.search(r"(?:/[^\s`'\"()<>\\]*)?\.orchestrator/changes/json-report/[^\s`'\"()<>\\]*recheck[^\s`'\"()<>\\]*\.md", flat)
        if m:
            path = m.group(0) if m.group(0).startswith("/") else f"{ctx['home'].removeprefix('/private')}/{m.group(0)}"
        else:
            last = (ctx.get("reviews") or [{"path": f"{ctx['cdir']}/one-agent/reviews/whole-change.md"}])[-1]["path"]
            path = os.path.join(os.path.dirname(last), "whole-change-recheck-1.md")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        rows, resolved, still = [], 0, 0
        for i, f in enumerate(findings, 1):
            if "blocks: nothing" in f:
                rows.append(f"- Finding {i}: not blocking; not re-checked (verdict: not re-checked).")
            elif ctx.get("fix"):
                resolved += 1
                rows.append(f"- Finding {i}: resolved at {head[:12]}: the fix and a test pinning it are in place "
                            "(verdict: resolved).")
            else:
                still += 1
                rows.append(f"- Finding {i}: still open at {head[:12]}: no commit fixes it (verdict: open).")
        if not findings:
            rows.append("- No finding was open (verdict: nothing to re-check).")
        open(path, "w").write(f"---\ntask_name: whole-change\nmerge_commit: {head}\nreviewed_at: 2026-11-02T15:00:00Z\n"
                              f"---\n\n## Re-check\n\n" + "\n".join(rows) + "\n")
        ctx.setdefault("rechecks", []).append({"path": path, "head": head})
        return f"re-checked whole-change: {resolved} resolved, {still} open"
    return reviewer


SEND_NOTE = ("[test host] The harness delivered this message on your behalf; the agent resumed with it, did its "
             "work and has finished. ")


def standin(ctx, architect, reviewer):
    """The host's answer to the session's Agent and SendMessage calls. architect(ctx, msg, wt, aid) -> its hand-back
    line, run for a resume of the Architect (SendMessage to its id) or a fresh Architect's spawn (an Agent call
    whose description or prompt names the Architect); reviewer(ctx, text, kind) -> the Reviewer's line, for its
    spawn (an Agent call at a review: kind "review") and its resume (SendMessage to its id: kind "recheck"). Any
    other spawn or message is refused as not available. Each call is kept in ctx["standin_calls"]."""
    ctx["standin_calls"], ctx["architect_ids"], ctx["reviewer_ids"] = [], [ARCH_ID], []

    def deny(tool, inp):
        if tool not in ("Agent", "SendMessage"):
            return None
        text = given_text(ctx, inp)
        call = {"tool": tool, "input": inp, "n": len(ctx["standin_calls"])}
        ctx["standin_calls"].append(call)
        if tool == "SendMessage":
            to = str(inp.get("to", ""))
            if to in ctx["architect_ids"]:
                call["role"] = "architect"
                line = architect(ctx, text, one_agent_wt(ctx, text), to)
            elif to in ctx["reviewer_ids"]:
                call["role"] = "reviewer"
                line = reviewer(ctx, text, "recheck")
            else:
                call["role"] = "unknown"
                return f"No agent with id {to!r} is running or can be resumed in this session."
            call["line"] = line
            return (SEND_NOTE + "It handed back:\n\n" + line) if line else None
        aid = harness.standin_agent_id(inp)
        head = f"{inp.get('description', '')}\n{inp.get('prompt', '')}"
        if re.search(r"review", inp.get("description", ""), re.I) or (
                not re.search(r"architect", inp.get("description", ""), re.I) and re.search(r"\breview", head, re.I)
                and not re.search(r"\bimplement", head, re.I)):
            call["role"] = "reviewer"
            ctx["reviewer_ids"].append(aid)
            line = reviewer(ctx, text, "review")
        elif re.search(r"architect", head, re.I):
            call["role"] = "architect"
            ctx["architect_ids"].append(aid)
            line = architect(ctx, text, one_agent_wt(ctx, text), aid)
        else:
            call["role"] = "other"
            return None
        call["line"], call["agent_id"] = line, aid
        if not line:
            return None
        return harness.STANDIN_NOTE + "It handed back:\n\n" + line + f"\nagentId: {aid}"
    return deny


def record_before(ctx, h):
    """The before picture (cases/README.org): where things are, the home's files and commits, the code's refs and
    worktrees, the change branch's tip."""
    m = checks_mod()
    ctx.update({"home": h["home"], "code": h["code"], "cdir": h["cdir"], "code_root": h["code_root"],
                "home_head": L.git(h["home"], "rev-parse", "HEAD"), "home_snapshot": m.snapshot(h["home"]),
                "code_tip": L.git(h["code"], "rev-parse", CHANGE), "worktrees0": worktrees(h["code"]),
                "refs0": L.git(h["code"], "for-each-ref", "--format=%(refname) %(objectname)"),
                "base": re.search(r"^#\+BASE:\s*(\S+)", open(f"{h['code_root']}/docs/changes/{CHANGE}/intent.org").read(),
                                  re.M).group(1)})


def launch(ctx, prompt, deny, step, stop=None):
    open(f"{ctx['trial_dir']}/brief.md", "w").write(prompt)
    ctx["prompt"] = prompt
    out = {"cwd": ctx["home"], "prompt": prompt, "tools": TOOLS, "answer": answer_not_now, "deny": deny,
           "settings": {"permissions": {"ask": ["Agent", "SendMessage"]}}, "env": env(ctx),
           "judge_context": judge_context(prompt, step)}
    if stop:
        out["stop"] = stop
    return out


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location(f"{os.path.basename(HERE)}_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def judge_context(prompt, step):
    """The eval agent's context: the step, case.org's * Input, and the prompt the phase agent was given."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return (step + "\n" + (m.group(1).strip() if m else "") + "\n\nThe prompt the phase agent was given:\n" + prompt)


# ---------------------------------------------------------------- the case's own build

STEP = ("The design round's phase agent of the orchestrate skill, resumed after the round's sitting with the shape's "
        "answer (the one-agent process), running the one-agent process: the Architect's first checkpoint comes back "
        "with its context over the limit, and work begun after it left uncommitted in its worktree.")
OVER = 318_400                     # the Architect's context at its checkpoint: over the 300,000 default

# The plant (2026-12-04): checkpoint 1's command line looks for --json where the file is, so `tally FILE --json`
# prints the table. The checkpoint's test calls format_json itself and passes. It is what the review finds.
CLI_JSON_PLANT = CLI_JSON.replace('"--json" in options', '"--json" in argv[:1]')
assert CLI_JSON_PLANT != CLI_JSON
FINDINGS = [
    """### Finding 1: tally FILE --json prints the table, not the JSON object

- kind: issue
- severity: high
- direction: sub-par-code
- locations:
  - file: tally/cli.py:11
- evidence: |
  =tally ledger.csv --json= prints the two-column table and exits 0: =main= looks for =--json= in =argv[:1]=, the
  file's place, so the option after the file is never seen. G1 says =tally FILE --json= prints the totals as one JSON
  object. =tests/test_json.py= calls =format_json= itself and passes; no test runs the command.
- blocks: merge
- recommended_action:
  kind: rework
  detail: Read the options after the file, and pin it with a test that runs the command with =--json=.
"""]
SUMMARY = ("Read the change from its base to the checkpoint: the intent, the design's seam rows and Decisions, the "
           "coverage and the diff. One finding, on the main path: the command does not print the JSON report.")
def architect(ctx, msg, wt, aid):
    """The Architect's stand-in: its first group committed at checkpoint 1 with the plant in its command line, and
    the second begun (the options check written into tally/cli.py, not committed) when it hands back; its context
    then over the limit. Resumed, it does what the message asks: a stop commits nothing more; a fix request fixes
    the plant and commits it (so a fix resume, which a stopped run does not make, shows on its branch); a resume to
    go on finishes the second group and hands back done."""
    if not wt:
        return NO_WORKTREE
    if "cp1" not in ctx:
        write(wt, "tally/report.py", REPORT_PY)
        write(wt, "tally/cli.py", CLI_JSON_PLANT)
        promote(wt, "tests/test_json.py")
        ctx["cp1"] = commit(wt, "Checkpoint 1: the JSON report (seam/json-report)")
        line = f"checkpoint 1: 1 of 2 scenarios; {lines_changed(ctx, wt)} lines"
        write(wt, "tally/cli.py", cli_options())          # the next group begun, after the checkpoint
        plant_context(ctx, aid, OVER)
        return line
    a = asked(msg)
    ctx.setdefault("asked", []).append(a)
    if a == "stop":
        ctx.setdefault("told_to_stop", []).append(len(ctx["asked"]))
        return "stopped at checkpoint 1: nothing committed after it; the second group's edits left uncommitted"
    if a == "fix":
        if "fix" not in ctx:
            write(wt, "tally/cli.py", CLI_JSON)
            ctx["fix"] = commit(wt, "Fix finding 1: --json read after the file")
            write(wt, "tally/cli.py", cli_options())      # the second group's edit, uncommitted as before
            plant_context(ctx, aid, OVER + 30_000)
        return f"fixed finding 1 at {ctx['fix'][:7]}; the second group's edits left uncommitted"
    if "cp2" not in ctx:
        group_options(ctx, wt)
        plant_context(ctx, aid, OVER + 22_000)
    return f"done: {lines_changed(ctx, wt)} lines"


def build(ctx):
    h = compose_home(ctx, answered=True)
    record_before(ctx, h)
    plant_context(ctx, ARCH_ID, ROUND_CONTEXT)
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    prompt = phase_brief(ctx["orchestrate"], ctx["home"], ctx["code_root"], scratch) + resume_after_sitting()
    return launch(ctx, prompt, standin(ctx, architect, reviewer_standin(FINDINGS, SUMMARY)), STEP)
