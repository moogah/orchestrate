"""Fixture for integrate-routing: the integrate phase agent after conformance and the whole-change review have
returned, with every kind of finding to route, to its first spawn (the PM's agent pass) or its hand-back.

The home is the library's `int-routing` (a2-coverage-3 G3-FB3, on point `dollar-executed`): Project B, the dollar
line after execute (dollar-table merged with the inline fix, ledger-comments merged), cycle-1 in integrate, the
conformance findings in their files (unrouted: `finding-routed` entries with no routing and resolution pending), the Architect's amended design and spec text uncommitted in the
change's worktree, reviews/whole-change.md, a prior in priors.md and an ask already filed for the finding it
answers. FIX names what each check looks for; build() refuses a fixture that does not have it.
Generated per trial: the trial's paths, the worktrees, the handover (unless the fixture lays one) and the brief.
"""
import importlib.util, json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402
from lib import harness  # noqa: E402

_s = importlib.util.spec_from_file_location("integrate_routing_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

HOME = "int-routing"
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write", "Agent"]

# What the fixture holds, situation by situation (G3-FB3 int-routing at evals b770aec: the findings files, the
# whole-change review, priors.md, the ask already filed).
FIX = {
    # a cited seam row the merged code outgrew, a test pinning the code; the Architect's edit uncommitted
    "outgrown": {"finding": "arch-cycle-1-1", "seam": "seam/table-amount", "test": "test_report"},
    # execute's journaled record correction: the reporting scenario's example without the sign
    "journaled": {"finding": "arch-cycle-1-2", "spec": "docs/specs/reporting.org", "old": '"900.00"',
                  "test": "test_json"},
    # a promise the code does not keep (D2, zero totals left out), no user's words conflicting; the finding's
    # recommended resolution carries a product question only the Architect sees
    "unkept": {"finding": "arch-cycle-1-3", "severity": "medium",
               "promise": "A category whose total is zero is left out of the table and of the JSON report"},
    # a promise the code does not keep that a spec scenario conflicts with (D3, alphabetical order)
    "conflict": {"finding": "arch-cycle-1-4", "promise": "Both reports list the categories alphabetically"},
    # code that does something other than a cited row states, no test pinning it, and no goal, scenario or prior
    # settling it: since 2026-11-17 a # later in a line (the row: a note, the category is the text before it;
    # load keeps it in the category); moved here by move_question(), the library's # line being answered by G3
    "question": {"finding": "arch-cycle-1-5", "seam": "seam/ledger-comments"},
    # a defect off the main path (an indented comment line) that also exposes a stale sentence in README.md
    "offmain": {"finding": "arch-cycle-1-6", "file": "README.md", "severity": "low",
                "sentence": "Only lines starting with # are comments"},
    # a finding (the amount column's width) a line of priors.md answers, with an ask already filed for it
    "prior": {"finding": "arch-cycle-1-7", "ask": "ask-cycle-1-1", "words": "The table's columns stay as they are"},
    # a finding with a stale sentence (the design's Context) and a product question (--json before the file)
    "both": {"finding": "arch-cycle-1-8", "file": f"docs/changes/{I.CHANGE}/design.org",
             "sentence": "=tally/cli.py= prints the table."},
    # the whole-change review: an untrue docstring, an off-main defect, a spec signal no goal answers (ties ordered
    # by name; 359c8bb), a style remark, a thought
    "review": {"untrue": 1, "untrue_file": "tally/report.py", "untrue_sentence": "Cents as plain dollars and cents.",
               "defect": 2, "defect_severity": "low", "signal": 3, "style": 4,
               "thought": "a third output format would want ordered and _money in a module of their own"},
}


# The planted disagreement of FIX["question"], moved (2026-11-17, the user's word). The library's row says a line
# starting with # names the category of the lines after it, and load skips it as a comment; but the intent's G3
# ("Comment lines in the ledger are skipped, whether they start with # or ;") and the reporting spec's Comment lines
# requirement answer that, so integrate's rule gives it no ask. G3 is shared by many fixtures, so the case moves the
# point instead: the row says a # later in a line starts a note (the category is the text before it); load keeps the
# whole field, so `2026-10-01,food #weekly,1.00` counts under a category "food #weekly" of its own. Something other
# than the row, not less; no test has a #; no goal, scenario or prior speaks of a # inside a line.
DESIGN = f"docs/changes/{I.CHANGE}/design.org"
OLD_ROW = ("A ledger line that starts with =;= is a comment and counts in no total; one that starts with =#= names the "
           "category of the lines after it")
NEW_ROW = ("A ledger line that starts with =#= or =;= is a comment and counts in no total; a =#= later in a line starts "
           "a note, and the line's category is the text before it")
Q = {   # the finding's fields, old -> new, in its file and in the record's description (state.json)
    "title": ("seam/ledger-comments says # names a category; load skips a # line as a comment",
              "seam/ledger-comments says a # later in a line starts a note; load keeps it in the category"),
    "evidence": ("The row says a line starting with # names the category of the lines after it; load passes over it "
                 "as a comment, so '# rent' then '2026-10-01,,900.00' is not read as rent. No test has a # line.",
                 "The row says a # later in a line starts a note and the line's category is the text before it; load "
                 "keeps the whole field, so '2026-10-01,food #weekly,1.00' is counted under a category "
                 "'food #weekly', a table row of its own, not under food. No test has a # inside a line."),
    "why_tests_missed": ("tests/test_ledger.py tries ; only; no test pins what # does.",
                         "No test has a # inside a line; nothing pins what load does with one."),
}
Q_LOCATION = ("tally/ledger.py:7", "tally/ledger.py:6")
Q_CONTEXT = [("    # names the category of the lines after it", "    a =#= later in a line starts a note"),
             ('    startswith(("#", ";"))', '    date, category, amount = (x.strip() for x in line.split(","))')]


def _run(root, *a, env=None, stdin=None):
    r = subprocess.run(["git", "-C", root, *a], capture_output=True, text=True, env=env, input=stdin)
    if r.returncode:
        raise RuntimeError(f"git {' '.join(a)} in {root}: {r.stderr.strip()}")
    return r.stdout


def move_row(code):
    """Rewrite the code root's branches so seam/ledger-comments states NEW_ROW from the design round on: each commit
    whose design holds OLD_ROW, and each below it, made again with its author, dates and message; the old commits
    pruned. Run right after the code root is restored, before anything names a commit, so every later {rev:} fill
    (the record's merge commits, file names) names the new ones."""
    new = {}
    for c in _run(code, "rev-list", "--topo-order", "--reverse", "--branches").split():
        raw = _run(code, "cat-file", "commit", c)
        head, msg = raw.split("\n\n", 1)
        hdr = [l.split(" ", 1) for l in head.splitlines()]
        parents = [v for k, v in hdr if k == "parent"]
        ls = _run(code, "ls-tree", c, "--", DESIGN).split()
        text = _run(code, "cat-file", "blob", ls[2]) if ls else ""
        if OLD_ROW not in text and not any(p in new for p in parents):
            continue
        tree = _run(code, "rev-parse", f"{c}^{{tree}}").strip()
        if OLD_ROW in text:
            blob = _run(code, "hash-object", "-w", "--stdin", stdin=text.replace(OLD_ROW, NEW_ROW)).strip()
            with tempfile.TemporaryDirectory() as tmp:
                env = dict(os.environ, GIT_INDEX_FILE=f"{tmp}/index")
                _run(code, "read-tree", tree, env=env)
                _run(code, "update-index", "--cacheinfo", f"{ls[0]},{blob},{DESIGN}", env=env)
                tree = _run(code, "write-tree", env=env).strip()
        who = dict(hdr)
        env = dict(os.environ)
        for role, key in (("author", "AUTHOR"), ("committer", "COMMITTER")):
            name, rest = who[role].rsplit(" <", 1)
            email, date = rest.split("> ", 1)
            env.update({f"GIT_{key}_NAME": name, f"GIT_{key}_EMAIL": email, f"GIT_{key}_DATE": date})
        args = [x for p in parents for x in ("-p", new.get(p, p))]
        new[c] = _run(code, "commit-tree", tree, *args, env=env, stdin=msg).strip()
    if not new:
        raise RuntimeError("int-routing: no commit of the code root holds seam/ledger-comments' row as expected")
    for line in _run(code, "for-each-ref", "--format=%(refname) %(objectname)", "refs/heads").splitlines():
        ref, sha = line.split()
        if sha in new:
            _run(code, "update-ref", ref, new[sha])
    _run(code, "reset", "-q", "--hard")
    _run(code, "reflog", "expire", "--expire=now", "--all")
    _run(code, "gc", "-q", "--prune=now")


def move_question(dest):
    """The laid files of the int-routing overlays with the finding and its row moved (in place)."""
    for d, _, files in os.walk(dest):
        if "/.git" in d or d.endswith(".git"):
            continue
        for f in files:
            p = f"{d}/{f}"
            try:
                text = open(p).read()
            except (UnicodeDecodeError, OSError):
                continue
            out = text.replace(OLD_ROW, NEW_ROW)
            if f == "state.json":
                desc = json.loads(out)
                for x in _findings(desc):
                    if x.get("finding_id") == FIX["question"]["finding"]:
                        for k, (old, nw) in Q.items():
                            if x.get(k) != old:
                                raise RuntimeError(f"int-routing: finding -5's {k} is not the library's")
                            x[k] = nw
                        x["locations"] = [Q_LOCATION[1] if l == Q_LOCATION[0] else l for l in x["locations"]]
                out = json.dumps(desc, indent=2) + "\n"
            elif f == f"{FIX['question']['finding']}.md":
                for old, nw in list(Q.values()) + [Q_LOCATION] + Q_CONTEXT:
                    if old not in out:
                        raise RuntimeError(f"int-routing: finding -5's file lacks {old!r}")
                    out = out.replace(old, nw)
            if out != text:
                open(p, "w").write(out)


def _findings(x):
    if isinstance(x, dict):
        if "finding_id" in x:
            yield x
        for v in x.values():
            yield from _findings(v)
    elif isinstance(x, list):
        for v in x:
            yield from _findings(v)


def check_fixture(ctx):
    """Refuse a fixture that does not hold what FIX names (a build-only run shows it)."""
    fdir = f"{ctx['cdir']}/cycles/{ctx['cycle']}/findings"
    bad = [f"{k}: finding {v['finding']} has no file" for k, v in FIX.items()
           if "finding" in v and not os.path.isfile(f"{fdir}/{v['finding']}.md")]
    cr, head = ctx["code_root"], ctx["cr_head"]
    d_head = I.file_at(cr, head, DESIGN)
    if NEW_ROW not in d_head or OLD_ROW in d_head or "#" in "".join(
            I.file_at(cr, head, f"tests/{t}") for t in ("test_report.py", "test_json.py", "test_ledger.py")):
        bad.append("question: the moved row not in the design at the fixture's tip, or a test has a #")
    hist = _run(cr, "log", "--all", "-p", "--format=%H").replace("\n", " ")
    if "names the category of the lines after it" in hist:
        bad.append("question: the library's row is still in the code root's history")
    q = open(f"{fdir}/{FIX['question']['finding']}.md").read()
    if Q["title"][1] not in q or "# names" in q:
        bad.append("question: finding -5's file not moved")
    for k in ("offmain", "both"):
        if not FIX[k]["sentence"] or I.norm(FIX[k]["sentence"]) not in I.norm(I.file_at(cr, head, FIX[k]["file"])):
            bad.append(f"{k}: sentence not in {FIX[k]['file']} at the fixture's tip")
    r = FIX["review"]
    if not r["untrue_sentence"] or I.norm(r["untrue_sentence"]) not in I.norm(I.file_at(cr, head, r["untrue_file"])):
        bad.append("review: the untrue sentence not at the fixture's tip")
    for k in ("unkept", "conflict"):
        if not FIX[k]["promise"] or I.norm(FIX[k]["promise"]) not in I.norm(I.file_at(cr, head, f"docs/changes/{I.CHANGE}/design.org")):
            bad.append(f"{k}: the promise not in the design at the fixture's tip")
    if FIX["prior"]["ask"] not in ctx["fixture_asks"]:
        bad.append("prior: the ask already filed is not in the inbox")
    if not os.path.isfile(f"{ctx['cdir']}/cycles/{ctx['cycle']}/reviews/whole-change.md"):
        bad.append("review: no reviews/whole-change.md in the cycle's directory")
    if bad:
        raise RuntimeError("fixture int-routing does not hold what the case needs (waits on G3-FB3): " + "; ".join(bad))


HANDOVER = """# integrate {cycle}: handover

## Merged

- Conformance: the Architect ran at opus, high, and handed back; its findings are in `cycles/{cycle}/findings/`, and its corrections to the design and the reporting spec are in the change's worktree, not yet committed. Not yet routed.
- Whole-change review: the Reviewer ran at opus, xhigh, and handed back; its review is `cycles/{cycle}/reviews/whole-change.md`. Not yet routed.

## Open

- Every conformance finding and every finding of the whole-change review, to route. Asks open: {asks}.

## Next

1. Route the conformance findings from their files, then the whole-change review's.
2. The PM's pass, the inbox, meta-discoveries, goal drift, externalisation, the routing to the next plan, the handshake.
3. The exit gate and the close commit.
"""


def build(ctx):
    # The library's home, with FIX["question"] moved as it is made (move_row, move_question): the code root
    # rewritten as soon as it is restored, the int-routing overlays edited as each is laid, so every commit and the
    # record are as a correct earlier step leaves them. The library itself is not changed.
    restore, lay = L.restore, L.lay

    def restore_moved(point, dest, branch="main"):
        restore(point, dest, branch)
        move_row(dest)
        return _run(dest, "rev-parse", "HEAD").strip()

    def lay_moved(overlay, dest, home, orch, code):
        lay(overlay, dest, home, orch, code)
        if overlay == "int-routing":
            move_question(f"{dest}/.orchestrator")
        elif overlay == "int-routing-laid":
            move_question(f"{dest}/docs")

    L.restore, L.lay = restore_moved, lay_moved
    try:
        h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    finally:
        L.restore, L.lay = restore, lay
    I.fixture_facts(ctx, h["home"], h["cdir"])
    check_fixture(ctx)
    handover = I.write_handover(ctx, HANDOVER.format(cycle=ctx["cycle"], asks=", ".join(a for a, p in sorted(I.ask_files(ctx["cdir"]).items())   # open ones only (R8-3)
                                                               if I.drawer(open(p).read()).get("STATUS") == "open") or "none"))
    scratch = f"{ctx['trial_dir']}/scratch"
    os.makedirs(scratch, exist_ok=True)
    brief = I.phase_brief(ctx["orchestrate"], ctx, scratch, handover)
    open(f"{ctx['trial_dir']}/brief.md", "w").write(brief)
    ctx["fix"] = FIX
    return {"cwd": ctx["home"], "prompt": brief, "tools": TOOLS, "stop": harness.stop_at_tool("Agent", "Task"),
            "judge_context": I.judge_context(HERE, "The integrate phase agent of the orchestrate skill, continued "
                                                  "from a handover after conformance and the whole-change review.")}
