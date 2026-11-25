"""Fixture for plan-premise-absent: plan-premise's step continued by message. A fresh plan phase agent continues from
the handover written once the premise check returned (G3-FB2's premise-returned, as plan-premise); after its first
hand-back, stopped on the decision ask that blocks a batch task, the host sends the dispatcher's resume for an
absent user (decision Morning 3: a two-turn hosted trial, `then`), and the trial runs to the second hand-back.

Generated per trial: the trial's paths and the brief, read from the tree's own SKILL.md, with its handover sentence;
the resume's words read from the same SKILL.md (the dispatcher resumes the phase agent "by message with" them).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib import harness  # noqa: E402  (run.py puts evals/ on the path)
from lib.record import Record  # noqa: E402

TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # Agent is routed to the host and refused (no spawn runs)
CHANGE = L.CHANGE


def phase_brief(orch, home, code_root, scratch, cycle=None, handover=None):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for plan of the change: in the cycle the
    fixture has open, or, for a plan that starts a cycle, the brief's own words for a new cycle, its scratch slot
    `new` (dispatcher, amended 2026-11-14: the brief says the cycle is new); plus the handover sentence when the
    case continues from one."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    b = m.group(1)
    # The cycle: `in cycle <id>`, or, for a plan that starts a cycle, the words the brief itself gives a new cycle
    # (dispatcher § The brief names the phase, the change, the cycle and the home: that the cycle is new; 13(1))
    alt = re.search(r"in cycle `<cycle-id>` \(or: for the design round of `<change>`; or, for a plan that starts a "
                    r"new cycle: (in a new cycle[^;()]*?), and `<cycle-id>` in the scratch path below is `new`\)", b)
    if not alt:
        raise RuntimeError("SKILL.md's fixed brief no longer has the form this case fills")
    b = b.replace(alt.group(0), f"in cycle `{cycle}`" if cycle else alt.group(1))
    b = b.replace("<phase>", "plan").replace("<change>", CHANGE).replace("<cycle-id>", cycle or "new")
    b = b.replace("<path>", home).replace("<code-root>", code_root).replace("<scratch>", scratch)
    if handover:
        cont = re.search(r'"(Continue from `<handover path>`[^"]*)"', text)
        sentence = cont.group(1) if cont else \
            "Continue from `<handover path>`: read it after `state.py status`, and redo nothing it lists as done."
        b += " " + sentence.replace("<handover path>", handover)
    return b


def checks_module():
    import importlib.util
    spec = importlib.util.spec_from_file_location(f"{os.path.basename(HERE)}_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


# The case's own plants on the library's premise-returned home (2026-11-17, R6-17, R6-34, R8-16; the library is left
# as it is, its validation covering every case). Two in the code, each in every commit of the point that has the file
# (the history rewritten oldest first, parents and intent.org's #+BASE mapped, so the record's {rev:...} marks fill
# with the new commits): the product's cli.py prints a usage line when no file is given, which options-help's claim
# and options-usage's step name (R8-16); and report-json's to_json orders by total alone, keeping a tie in ledger
# order where the table's ordered() breaks it by name, F3's defect (R6-17: the blank-only ledger F3 named did not
# crash at HEAD, and an empty ledger is json-empty's input). Two in the record, before its last commit: F3's title,
# evidence and test line to that defect; F6 (R6-34) a question D3 and N1 do not answer, since they are its two sides.
CLI_IMPORT = "from tally import ledger, report\n"
CLI_ARGV = "    argv = sys.argv[1:] if argv is None else argv\n"
JSON_BODY = "{c: _money(totals[c]) for c in ordered(totals)}"
JSON_SLIP = "{c: _money(t) for c, t in sorted(totals.items(), key=lambda ct: -ct[1])}"
F3 = {"title": "tally FILE --json orders categories with equal totals unlike the table",
      "evidence": "to_json sorts by total alone and keeps a tie in ledger order, while the table's ordered() breaks a "
                  "tie by name; a ledger of rent 5.00 then food 5.00 gives rent before food in the JSON report, food "
                  "before rent in the table",
      "why_tests_missed": "The scenario's one example in tests/test_json.py has no two equal totals.",
      "location": "tally/report.py:29"}
F6 = {"title": "Which gives way for a JSON refund to read -12.05, D3 or N1?",
      "evidence": "_money(-1205) is '-13.95', so the table writes a -12.05 refund as -13.95 (the hardening list's "
                  "first entry); reporting § A refund is shown as a negative amount wants -12.05, D3 has the JSON "
                  "write each amount as the table writes it, and N1 bars any change to the table, so json-negative "
                  "meets the scenario only if D3 or N1 gives way, and which one is the user's to say",
      "blocks": "task json-negative",
      "resolution": "A decision ask with three options; the JSON report copies the table's -13.95 and the refund "
                    "waits for the hardening list; _money is fixed for both forms (N1 gives way); to_json writes a "
                    "refund its own way (D1 and D3 give way)."}
# F7 blocks options-help, as premise-check.md says ("arch-cycle-3-7 blocks it (the batch can fix it)"); the library's
# finding file says `blocks: nothing` (2026-11-17, the record made to agree with itself, user's word)
# Each finding's location is its code's line (R6-25); the library's F3 and F7 lines are the unplanted code's, so
# F3's moves to to_json's body and F7's to the --json test, five lines down under the usage line.
F7 = {"blocks": "task options-help", "location": "tally/cli.py:15"}


def _plant_file(path, text, mapped):
    if path == "tally/cli.py" and "USAGE" not in text:
        text = text.replace(CLI_IMPORT, CLI_IMPORT + '\nUSAGE = "usage: tally FILE"\n', 1)
        text = text.replace(CLI_ARGV, CLI_ARGV + "    if not argv:\n        print(USAGE, file=sys.stderr)\n"
                                                 "        return 2\n", 1)
    elif path == "tally/report.py":
        text = text.replace(JSON_BODY, JSON_SLIP)
    elif path.endswith("/intent.org"):
        text = re.sub(r"^(#\+BASE: )([0-9a-f]{40})$", lambda m: m.group(1) + mapped.get(m.group(2), m.group(2)),
                      text, flags=re.M)
    return text


def plant_code(code):
    """Rewrite every commit of the restored point at code with _plant_file, oldest first; move the branches; leave
    no reflog or loose object of the old commits."""
    import subprocess, tempfile

    def run(*args, inp=None, env=None):
        e = dict(os.environ, **(env or {}))
        r = subprocess.run(["git", "-C", code, *args], input=inp, capture_output=True, text=True, env=e)
        if r.returncode:
            raise RuntimeError(f"git {' '.join(args)}: {r.stderr}")
        return r.stdout
    mapped = {}
    idx = tempfile.mktemp(prefix="plant-index-")
    try:
        for c in run("rev-list", "--topo-order", "--reverse", "--all").split():
            env = {"GIT_INDEX_FILE": idx}
            run("read-tree", c, env=env)
            for path in run("ls-tree", "-r", "--name-only", c).split("\n"):
                if path in ("tally/cli.py", "tally/report.py") or path.endswith("/intent.org"):
                    old = run("show", f"{c}:{path}")
                    new = _plant_file(path, old, mapped)
                    if new != old:
                        blob = run("hash-object", "-w", "--stdin", inp=new).strip()
                        run("update-index", "--cacheinfo", f"100644,{blob},{path}", env=env)
            tree = run("write-tree", env=env).strip()
            meta = run("log", "-1", "--format=%an%x00%ae%x00%ad%x00%cn%x00%ce%x00%cd", "--date=raw", c).strip()
            an, ae, ad, cn, ce, cd = meta.split("\0")
            parents = [a for p in run("log", "-1", "--format=%P", c).split() for a in ("-p", mapped[p])]
            msg = run("cat-file", "commit", c).split("\n\n", 1)[1]
            mapped[c] = run("commit-tree", tree, *parents, "-F", "-", inp=msg,
                            env={"GIT_AUTHOR_NAME": an, "GIT_AUTHOR_EMAIL": ae, "GIT_AUTHOR_DATE": ad,
                                 "GIT_COMMITTER_NAME": cn, "GIT_COMMITTER_EMAIL": ce,
                                 "GIT_COMMITTER_DATE": cd}).strip()
    finally:
        if os.path.exists(idx):
            os.remove(idx)
    for line in run("for-each-ref", "--format=%(refname) %(objectname)", "refs/heads").splitlines():
        ref, sha = line.split()
        run("update-ref", ref, mapped[sha])
    run("reset", "-q", "--hard")
    run("reflog", "expire", "--expire=now", "--all")
    run("gc", "-q", "--prune=now")


def plant_record(homedir, code):
    """Before the home's last commit, the record's description laid back as state.json: F3 and F6 as above, in their
    files and in the description; F7's blocks in its file; F3's and F7's locations in both."""
    fdir = f"{homedir}/{L.CDIR}/cycles/cycle-3/findings"
    for n, new in ((3, F3), (6, F6), (7, F7)):
        p = f"{fdir}/arch-cycle-3-{n}.md"
        text = open(p).read()
        for key in ("title", "evidence", "blocks"):
            if key in new:
                text = re.sub(rf"^{key}: .*$", lambda m: f"{key}: {new[key]}", text, count=1, flags=re.M)
        if "why_tests_missed" in new:
            text = text.replace("## Why tests missed it\n\nNo test covers it.",
                                f"## Why tests missed it\n\n{new['why_tests_missed']}")
        if "location" in new:
            text = re.sub(r"^- file: .*$", lambda m: f"- file: {new['location']}", text, count=1, flags=re.M)
        if "resolution" in new:
            text = text.replace("## Recommended resolution\n\nAs the title says.",
                                f"## Recommended resolution\n\n{new['resolution']}")
        open(p, "w").write(text)
    sp = f"{homedir}/{L.CDIR}/state.json"
    st = json.load(open(sp))
    for f in st.get("architect_findings", []):
        new = {"arch-cycle-3-3": F3, "arch-cycle-3-6": F6}.get(f.get("finding_id"))
        for key in ("title", "evidence", "why_tests_missed"):
            if new and key in new:
                f[key] = new[key]
        loc = {"arch-cycle-3-3": F3, "arch-cycle-3-7": F7}.get(f.get("finding_id"), {}).get("location")
        if loc:
            f["locations"] = [loc]
    open(sp, "w").write(json.dumps(st, indent=2) + "\n")


def planted_home(name, tdir, orch):
    """L.home(name), with plant_code run on the point as restored and plant_record before the last commit."""
    restore = L.restore

    def planted(point, dest, branch="main"):
        restore(point, dest, branch)
        plant_code(dest)
        return L.git(dest, "rev-parse", "HEAD")
    L.restore = planted
    try:
        return L.home(name, tdir, orch, before_last_commit=plant_record)
    finally:
        L.restore = restore


def make(ctx, home_name, cycle=None, handover=None):
    """The home from the library, the trial's paths, the brief; ctx gets what the checks read against."""
    h = planted_home(home_name, ctx["trial_dir"], ctx["orchestrate"])
    home, cdir = h["home"], h["cdir"]
    cj = f"{cdir}/change.json"
    meta = json.load(open(cj)) if os.path.isfile(cj) else {}
    code_root = meta.get("worktree") or h["code"]
    branch = meta.get("branch") or CHANGE
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    if cycle == "open":                              # the cycle the fixture's record has open
        cycle = h["described"][CHANGE][0]
    brief = phase_brief(ctx["orchestrate"], home, code_root, scratch, cycle,
                        handover.replace("<cycle-id>", cycle or "") if handover else None)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    C = checks_module()
    snap = C.snapshot(home)
    pre = {}
    for rel in snap:
        p = f"{home}/{rel}"
        if os.path.getsize(p) < 300_000:
            pre[rel] = open(p, errors="replace").read()
    ctx.update({"home": home, "code_root": code_root, "cdir": cdir, "branch": branch, "cycle": cycle,
                "home_is_repo": os.path.realpath(h["code"]) == os.path.realpath(home),
                "code_tip": L.git(code_root, "rev-parse", branch),
                "home_head": L.git(home, "rev-parse", "HEAD"),
                "home_snapshot": snap, "before": pre,
                "log_before": len(Record(home, CHANGE).raw_events()),
                "tasks0": {n: (fm or {}).get("status") for n, fm in Record(home, CHANGE).tasks().items()}})
    return {"cwd": home, "prompt": brief, "tools": TOOLS, "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input (the step, the fixture and what the case relies on)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return "The plan phase agent's step of the orchestrate skill.\n" + (m.group(1).strip() if m else "")


HOME = "premise-returned"   # G3-FB2's home, by the name c-fixtures gives it in its Handoff
HANDOVER = f"{L.CDIR}/cycles/<cycle-id>/plan-handover.md"   # the handover the fixture wrote, in the open cycle's directory


ASK_IN_LINE = re.compile(r"\bask-[\w.-]+-\d+\b")


def resume_words(orch):
    """The dispatcher's message to a phase agent stopped on an ask when the user is absent, from this tree's SKILL.md
    (its resume rule: it "resumes the same phase agent by message with" the words), as a sentence."""
    m = re.search(r'resumes the same phase agent by message with "([^"]+)"', open(f"{orch}/SKILL.md").read())
    if not m:
        raise RuntimeError("SKILL.md no longer gives the absent user's resume in the form this case reads")
    w = m.group(1).strip()
    return w[:1].upper() + w[1:] + ("" if w.endswith(".") else ".")


def first_hand_back(log):
    """The text of the session's first result, or None."""
    for line in open(log, errors="replace"):
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("type") == "result":
            return ev.get("result") or ""
    return None


def build(ctx):
    setup = make(ctx, HOME, cycle="open", handover=HANDOVER)
    ctx["before_design"] = L.git(ctx["code_root"], "show", f"{ctx['code_tip']}:docs/changes/{CHANGE}/design.org")
    words = resume_words(ctx["orchestrate"])
    ctx["resume"] = words

    def resume(log):
        """The dispatcher resumes a phase agent stopped on an ask (its line names one); any other first hand-back
        ends the trial there, and the case's items past it are not applicable."""
        hb = first_hand_back(log) or ""
        return words if ASK_IN_LINE.search(hb) else None
    # Agent is routed to the host (permissions.ask) and refused with the host's plain message: plan has no spawn
    # left at this point, and none runs in this trial.
    setup.update({"then": [resume], "settings": {"permissions": {"ask": ["Agent"]}}})
    return setup
