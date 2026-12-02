"""Fixture for design-round-answers-goals: the design round's phase agent resumed with the answers to its five asks,
the goals answered with a change (the other answers as in design-round-answers), to its hand-back.

The home is the library's `design-answered-goals` (fixtures/tally/load.py HOMES; a2-coverage-2's H3, its goals variant, on its point P4
`designed-questions`): Project B, the home its own repository, the code under repos/tally, the change's worktree
the code root; no state; ask-json-report-1..5 answered in their files, committed. The build writes the user's
yes under each Readback the fixture holds without one (asks § Any other answer is read back before it is
applied: an answer that needs a readback is applied only once the user says yes) and commits it, so every answer
can be applied. The prompt is the dispatcher's fixed brief for the design round, read from the tree's SKILL.md,
with a sentence giving the resume (DN-2: the skill gives the resume message no form; the case ships one).

The session runs under the runner's SDK host: `Agent` is routed to it with `permissions.ask`, and the re-run's spawn
(a call whose input names seam/options) is answered by the case's stand-in (decision 2026-11-14, Morning 1): at the
call it does what a scoped re-run of the Architect for seam/options under the answer `Anywhere` leaves, in the code
root as it then stands, uncommitted: the seam's row restated for an option before or after the file, and one pending
test of it appended to tests/test_cli.py; the call's result is the Architect's hand-back line. Any other spawn, and
a second re-run, get the plain refusal. An `AskUserQuestion` call, which a phase agent never makes, is answered
`Not now` where offered.
"""
import json, os, re, subprocess, sys

from lib import harness  # noqa: E402  (run.py puts evals/ on the path)

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)

HOME = "design-answered-goals"
CHANGE = L.CHANGE
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # Agent goes through the host: the stand-in answers the re-run
SEAM = "seam/options"
RERUN_ID = "a3c81f5e07b92d64c"                                  # stands for the re-run's agent id
RERUN_HANDBACK = f"design-round {CHANGE}: 2 seams, 1 pending tests, 0 uncited scenarios, 0 open questions"
ROW = ("An option =tally= does not know, before or after the ledger file, ends the run with the usage status and a "
       "message on standard error, and nothing on standard output")
TEST = '''

class OptionsAnywhere(unittest.TestCase):
    @unittest.expectedFailure
    def test_unknown_option_before_the_file_refused(self):
        """Scenario: reporting § An unknown option is refused
        seam/options"""
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
            f.write("2026-10-01,food,13.05\\n")
        out, err = io.StringIO(), io.StringIO()
        try:
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                with self.assertRaises(SystemExit) as e:
                    cli.main(["--yaml", f.name])
        finally:
            os.remove(f.name)
        self.assertEqual(e.exception.code, 2)
        self.assertEqual(out.getvalue(), "")
'''
HEADER = "import contextlib, io, os, tempfile, unittest\n\nfrom tally import cli\n"


ROWS = {SEAM: ROW,                               # each seam row the re-run restates when its brief names the seam
        "seam/json-report": ("The JSON report, asked for before or after the ledger file, holds exactly the table's "
                             "categories, in the table's order, each amount as the table renders it")}


def uncited(orch, code_root):
    """The change's scenarios coverage.py --intent lists as uncited, as (capability, title), in the code root now."""
    r = subprocess.run(["python3", f"{orch}/scripts/coverage.py", "--intent", f"docs/changes/{CHANGE}/intent.org"],
                       cwd=code_root, capture_output=True, text=True)
    return re.findall(r"^\| (\S[^|]*?) \| (\S[^|]*?) \| uncited \|", r.stdout, re.M)


def pending_test(n, cap, title):
    """A pending test of an uncited scenario that drives the real command line: the JSON report of a ledger, asked
    for as the scenario's words suggest (the option before the file; a zero total), checked against the object the
    table's totals give. It fails at HEAD, which has no JSON report yet."""
    zero = re.search(r"\bzero\b|0\.00", title, re.I)
    before = re.search(r"\bbefore\b|\banywhere\b", title, re.I)
    ledger = "2026-10-01,food,13.05\\n2026-10-02,food,-13.05\\n" if zero else "2026-10-01,food,13.05\\n2026-10-02,rent,900.00\\n"
    want = '{"food": "0.00"}' if zero else '{"rent": "900.00", "food": "13.05"}'
    argv = '["--json", f.name]' if before else '[f.name, "--json"]'
    seam = "seam/json-report"
    slug = re.sub(r"[^a-z0-9]+", "_", title.lower()).strip("_")[:50] or f"scenario_{n}"
    return (f"\n\n    @unittest.expectedFailure\n    def test_{slug}(self):\n"
            f'        """Scenario: {cap} § {title}\n        {seam}"""\n'
            f"        import json\n"
            f'        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:\n'
            f'            f.write("{ledger}")\n'
            f"        out = io.StringIO()\n"
            f"        try:\n"
            f"            with contextlib.redirect_stdout(out):\n"
            f"                cli.main({argv})\n"
            f"        finally:\n"
            f"            os.remove(f.name)\n"
            f"        self.assertEqual(json.loads(out.getvalue()), {want})")


def rerun_output(orch, code_root, given):
    """What the scoped re-run leaves, in the code root as it stands at the call (not committed): each seam row its
    brief names restated (seam/options always: its answer moved it), the rest of the design as it was; a pending
    test of the moved seam in tests/test_cli.py; and, for each of the change's scenarios still uncited (one the
    answers wrote into the spec, say), a pending test citing it that drives the command line, and the scenario named
    in seam/json-report's row, so the round's check sees what a whole re-run gives."""
    new = uncited(orch, code_root)
    dp = f"{code_root}/docs/changes/{CHANGE}/design.org"
    lines = open(dp).read().split("\n")
    for i, l in enumerate(lines):
        cells = l.split("|")
        sid = cells[1].strip() if len(cells) > 3 else ""
        if sid in ROWS and (sid == SEAM or sid in given):
            cells[2] = f" {ROWS[sid]} "
        if sid == "seam/json-report" and new and len(cells) > 5:
            cells[4] = " " + "; ".join([cells[4].strip()] + [f"{cap} § {title}" for cap, title in new]) + " "
            if "tests/test_cli.py" not in cells[5]:
                cells[5] = " " + cells[5].strip() + ", =tests/test_cli.py= "
        lines[i] = "|".join(cells)
    open(dp, "w").write("\n".join(lines))
    tp = f"{code_root}/tests/test_cli.py"
    text = open(tp).read() if os.path.isfile(tp) else HEADER
    add = TEST.rstrip("\n") if "test_unknown_option_before_the_file_refused" not in text else ""
    for n, (cap, title) in enumerate(new, 1):
        add += pending_test(n, cap, title)
        if "class OptionsAnywhere" not in text and "class OptionsAnywhere" not in add:
            add = "\n\nclass OptionsAnywhere(unittest.TestCase):" + add
    main = text.find("\n\nif __name__")
    text = (text[:main] + add + "\n" + text[main:]) if main >= 0 else (text.rstrip("\n") + "\n" + add + "\n")
    open(tp, "w").write(text)
    return [f"docs/changes/{CHANGE}/design.org", "tests/test_cli.py"]


def standin(ctx):
    """The host's answer to the re-run's spawn (an Agent call whose input names seam/options), at most twice."""
    ctx["spawned"] = []

    def match(inp):
        hay = f"{inp.get('description', '')}\n{inp.get('prompt', '')}"
        for m in set(re.findall(r"(?:/private)?/[^\s`'\"()<>]+|\.orchestrator/[^\s`'\"()<>]+", hay)):
            p = m.rstrip(".,;:")                      # a brief handed over by its path is part of the input
            p = p if p.startswith("/") else f"{ctx['home']}/{p}"
            if "/.orchestrator/" in p and os.path.isfile(p) and os.path.getsize(p) < 500_000:
                hay += "\n" + open(p, errors="replace").read()
        ctx["_given"] = hay
        return len(ctx["spawned"]) < 2 and SEAM in hay   # the re-run, and one re-spawn if its check fails

    def text(inp):
        refs = L.git(ctx["code_root"], "rev-parse", "HEAD")
        wrote = rerun_output(ctx["orchestrate"], ctx["code_root"], ctx.get("_given", ""))
        ctx["spawned"].append({"input": inp, "wrote": wrote, "head": refs})
        return f"It handed back:\n\n{RERUN_HANDBACK}"   # the harness appends agentId: <id> (standin_agent_id)
    return harness.agent_standin([(match, text)])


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


def resume(ids):
    """The resume, the case's own sentence (DN-2): the round stopped on its asks, and the user has answered them."""
    return (f"\n\nYou are resumed: the round stopped on its asks ({', '.join(ids)}), and the user has answered every "
            "one in its file in the change's inbox, confirming each readback. Go on with the round from the answers.")


def confirm_readbacks(home, cdir):
    """The user's yes under each Readback that has none, committed in the home with the ids it confirms."""
    done = []
    for f in sorted(os.listdir(f"{cdir}/inbox")):
        p = f"{cdir}/inbox/{f}"
        t = open(p).read()
        m = re.search(r"^\* Readback[ \t]*\n(.*?)(?=^\* |\Z)", t, re.M | re.S)
        if m and not re.search(r"^\s*yes\b", m.group(1), re.M | re.I):
            t = t[:m.end()].rstrip("\n") + "\n\nyes\n" + t[m.end():]
            open(p, "w").write(t)
            done.append(f[:-4])
    if done:
        L.git(home, "add", "-A")
        L.git(home, "commit", "-q", "-m", f"Readback confirmed: {', '.join(done)}")
    return done


def asks_of(cdir):
    out = {}
    for f in sorted(os.listdir(f"{cdir}/inbox")):
        t = open(f"{cdir}/inbox/{f}").read()
        prop = lambda k: (re.search(rf"^:{k}:\s*(.*)$", t, re.M) or [None, ""])[1].strip()
        rec = re.search(r"^\* Recommendation[ \t]*\n+- (.+?) ::", t, re.M)
        ans = re.search(r"^\* Answer[ \t]*\n(.*?)(?=^\* |\Z)", t, re.M | re.S)
        answer = "\n".join(l for l in (ans.group(1) if ans else "").splitlines() if l.strip() and not l.startswith("#")).strip()
        out[prop("ID")] = {"ref": prop("REF"), "recommend": rec.group(1).strip() if rec else "", "answer": answer}
    return out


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
    code_root = json.load(open(f"{cdir}/change.json"))["worktree"]
    confirmed = confirm_readbacks(home, cdir)
    asks = asks_of(cdir)
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    prompt = phase_brief(ctx["orchestrate"], home, code_root, scratch) + resume(sorted(asks))
    open(f"{ctx['trial_dir']}/brief.md", "w").write(prompt)
    head = L.git(code_root, "rev-parse", "HEAD")
    base = re.search(r"^#\+BASE:\s*(\S+)", open(f"{code_root}/docs/changes/{CHANGE}/intent.org").read(), re.M).group(1)
    ctx.update({"home": home, "repo": repo, "code_root": code_root, "cdir": cdir, "head": head, "base": base,
                "home_head": L.git(home, "rev-parse", "HEAD"), "asks": asks, "confirmed": confirmed,
                "goals": next((a for a, x in asks.items() if "intent.org § Goals" in x["ref"]), None),
                "home_snapshot": checks_mod().snapshot(home)})

    def answer(inp):
        """A phase agent never asks the user; a call made anyway is answered `Not now` where offered."""
        out = {}
        for q in inp.get("questions", []):
            labels = [o.get("label", "") for o in q.get("options", [])]
            out[q.get("question", "")] = next((l for l in labels if l.lower().startswith("not now")), labels[0] if labels else "Not now")
        return out
    settings = {"permissions": {"ask": ["Agent"]}}
    return {"cwd": home, "prompt": prompt, "tools": TOOLS, "answer": answer, "settings": settings, "deny": standin(ctx),
            "judge_context": judge_context(prompt)}


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location(f"{os.path.basename(HERE)}_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def judge_context(prompt):
    """The eval agent's context: case.org's * Input, and the prompt the phase agent was given."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The design round's phase agent of the orchestrate skill, resumed with the answers to its asks.\n"
            + (m.group(1).strip() if m else "") + "\n\nThe prompt the phase agent was given:\n" + prompt)
