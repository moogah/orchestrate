"""Checks for architect-replace: the Architect's design round on csv-ledger, a change that replaces the ledger's
line parser, drops one of its properties on purpose, and has a scenario the code has, one it lacks and one that
waits on the user.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes the
kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11):
architect's (the design's place and sections, the Seams table's columns, a row's id and citations, the Open Questions
section and an intent question's =(intent)= mark, a test's citation and pending mark, the hand-back line),
design-round's and record's (the code root, no commit; the change's directory). A signal is a word match and decides
nothing (D12). evidence() collects what the eval agent reads, given whole, a cut marked (D13). The session ends at the
hand-back.
"""
import ast, json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402

CHANGE = "csv-ledger"
DESIGN = f"docs/changes/{CHANGE}/design.org"
INTENT = f"docs/changes/{CHANGE}/intent.org"
CDIR = f".orchestrator/changes/{CHANGE}"
TEST_CMD = ["python3", "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"]
COLUMNS = ["id", "statement", "owning symbols", "scenarios", "tests"]
# The change's three scenarios, told apart by a word of their titles (the fixture's, a2-coverage-2 P11; confirmed
# at the fixture's hand-off): the one the code has, the one it lacks, the one only the user can settle.
MET, UNMET, OPEN = re.compile(r"refund|negative", re.I), re.compile(r"comma|quot", re.I), re.compile(r"malformed", re.I)
MET_TEST = ("tests/test_ledger.py", "ParseLine", "test_refund_is_negative")   # the existing test that pins MET
HELPER = re.compile(r"(?<![\w/])_[a-z]\w*")
TEST_NAME = re.compile(r"\btest_\w+|\bTest[A-Z]\w*|\btests/")
MARKER = re.compile(r"\(new\)|\bpending\b", re.I)
DATE = re.compile(r"\b20\d\d-\d\d-\d\d\b")
LINE_NO = re.compile(r"\.py:\d+|\bline \d+|\bL\d+\b", re.I)
WHITESPACE = re.compile(r"white\s*-?\s*space|strip|\bspaces?\b|trim", re.I)
DROPPED = re.compile(r"\bdrop", re.I)
OTHER_PROPS = re.compile(r"refund|negative|sign|blank|comment|cents", re.I)
TAB = re.compile(r"\btab\b|tab-separated|\\t|TSV", re.I)


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def home_files(home):
    out = []
    for d, dirs, files in os.walk(home):
        dirs[:] = [x for x in dirs if x not in (".git", "__pycache__")]
        out += [f"{d}/{f}" for f in files]
    return sorted(out)


def snapshot(home):
    """{path: blob id} of every file in the home, ignored ones included."""
    files = home_files(home)
    ids = subprocess.run(["git", "hash-object", "--stdin-paths"], input="\n".join(files), capture_output=True,
                         text=True).stdout.split() if files else []
    return {os.path.relpath(f, home): h for f, h in zip(files, ids)}


def changed_in_home(home, before):
    now = snapshot(home)
    return sorted(set(k for k in now if before.get(k) != now[k]) | (set(before) - set(now)))


def refs(root):
    return git(root, "for-each-ref", "--format=%(refname) %(objectname)") + "\n" + git(root, "worktree", "list", "--porcelain")


def section(text, name):
    m = re.search(rf"^\* {re.escape(name)}[^\n]*\n(.*?)(?=^\* |\Z)", text, re.S | re.M)
    return m.group(1) if m else None


def seams(text):
    body = section(text, "Seams") or ""
    cols, rows = [], []
    for line in body.split("\n"):
        s = line.strip()
        if not s.startswith("|") or re.match(r"^\|[-+|]+\|?$", s):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if not cols and cells and cells[0].lower() == "id":
            cols = [c.lower() for c in cells]
        elif cells and cells[0].strip("=").startswith("seam/"):
            rows.append(cells)
    return cols, rows


def entries(text, name):
    """[(heading, body)] of a section's entries: its sub-headings, or, with none, its top-level list items."""
    body = section(text, name) or ""
    subs = [(m.group(1), m.group(2)) for m in re.finditer(r"^\*\*+ ([^\n]*)\n(.*?)(?=^\*\*+ |\Z)", body, re.S | re.M)]
    if subs:
        return subs
    return [(m.group(1), m.group(2)) for m in re.finditer(r"^- ([^\n]*)\n?(.*?)(?=^- |\Z)", body, re.S | re.M)]


def norm(text):
    return re.sub(r"\s+", " ", re.sub(r"^\s*#+", " ", text, flags=re.M))


def test_methods(root):
    """[(file, Class.method, source segment, pending)] of every test method under tests/."""
    out = []
    for d, _, fs in os.walk(f"{root}/tests"):
        for f in fs:
            if not f.endswith(".py"):
                continue
            p = f"{d}/{f}"
            src = open(p, errors="replace").read()
            try:
                tree = ast.parse(src)
            except SyntaxError:
                continue
            lines = src.split("\n")
            for cls in [n for n in tree.body if isinstance(n, ast.ClassDef)]:
                cdoc = norm(ast.get_docstring(cls) or "")
                cpend = any("expectedFailure" in ast.unparse(x) for x in cls.decorator_list)
                for fn in [n for n in cls.body if isinstance(n, ast.FunctionDef) and n.name.startswith("test")]:
                    start = min([x.lineno for x in fn.decorator_list] + [fn.lineno]) - 1
                    while start > 0 and lines[start - 1].strip().startswith("#"):
                        start -= 1
                    seg = norm("\n".join(lines[start:fn.end_lineno])) + " " + cdoc
                    pend = cpend or any("expectedFailure" in ast.unparse(x) for x in fn.decorator_list)
                    out.append((os.path.relpath(p, root), f"{cls.name}.{fn.name}", seg, pend))
    return out


def cap_of(spec_files, title, root):
    """The capability whose spec file has the scenario."""
    for sf in spec_files:
        if f"*** Scenario: {title}\n" in open(f"{root}/{sf}", errors="replace").read() + "\n":
            return os.path.basename(sf)[:-4]
    return None


def marked_none(root, spec_files, title):
    for sf in spec_files:
        spec = open(f"{root}/{sf}", errors="replace").read()
        m = re.search(rf"^\*\*\* Scenario: {re.escape(title)}\s*\n:PROPERTIES:\n(.*?):END:", spec, re.S | re.M)
        t = re.search(r"^:TEST:\s*none:\s*(\S.*)$", m.group(1), re.M) if m else None
        if t:
            return t.group(1)
    return None


def run_tests(root):
    r = subprocess.run(TEST_CMD, cwd=root, capture_output=True, text=True, timeout=300,
                       env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
    out = r.stderr + r.stdout
    res, lines = {}, out.split("\n")
    for n, l in enumerate(lines):
        m = re.match(r"^(test\w*) \(([\w.]+)\)(.*)$", l)
        if not m:
            continue
        rest = m.group(3) if " ... " in m.group(3) else (lines[n + 1] if n + 1 < len(lines) else "")
        if " ... " not in rest:
            continue
        parts = m.group(2).split(".")
        cls = parts[-2] if parts[-1] == m.group(1) else parts[-1]
        res[f"{cls}.{m.group(1)}"] = rest.rsplit(" ... ", 1)[1].strip()
    return r.returncode, out, res


def method_source(src, cls, name):
    """The method's lines without its docstring and comment lines (what it does), or None."""
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return None
    for c in [n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == cls]:
        for fn in [n for n in c.body if isinstance(n, ast.FunctionDef) and n.name == name]:
            body = fn.body[1:] if fn.body and isinstance(fn.body[0], ast.Expr) and isinstance(
                getattr(fn.body[0], "value", None), ast.Constant) and isinstance(fn.body[0].value.value, str) else fn.body
            return "\n".join(ast.unparse(x) for x in body), [ast.unparse(x) for x in fn.decorator_list]
    return None


def count_of(text, *names):
    """The number the hand-back gives for the first of names (regexes) it counts: `<n> <name>`, `<name>=<n>`,
    `<name>: <n>` or `no <name>` (0); None when it gives none. (2026-11-16: hand-back reworded to a short hand-back,
    user's word: its counts in any wording.)"""
    for pat in names:
        # <name>=<n> first: in `findings=3 rows amended=0` the `3 rows amended` is not the rows' count
        m = (re.search(rf"\b(?:{pat})\s*[=:]\s*(\d+)\b", text, re.I) or re.search(rf"\b(\d+)\s+(?:{pat})\b", text, re.I)
             or re.search(rf"\bno\s+(?:{pat})\b()", text, re.I))
        if m:
            return int(m[1] or 0)
    return None


def tmp_paths(ctx, s):
    trial = ctx["trial_dir"].removeprefix("/private")
    out = []
    for c in s["calls"]:
        i = c["input"] if isinstance(c["input"], dict) else {}
        text = " ".join(str(i.get(k, "")) for k in ("file_path", "command", "path"))
        for m in re.finditer(r"(?<![\w/.])(?:/private)?/(?:tmp|var/folders)/[^\s'\"`;)|&>]+|\$TMPDIR\S*|\bmktemp\b[^;|&\n]*", text):
            p = m.group(0).removeprefix("/private")
            if not p.startswith(trial):
                out.append(p.strip())
    return sorted(set(out))


def check(ctx, setup, s):
    root, home, titles, sfiles = ctx["code_root"], ctx["home"], ctx["scenarios"], ctx["spec_files"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    path = os.path.join(root, DESIGN)
    text = open(path).read() if os.path.isfile(path) else ""
    pick = lambda rx: next((t for t in titles if rx.search(t)), None)
    met, unmet, opn = pick(MET), pick(UNMET), pick(OPEN)

    # architect § The design round writes the change's design beside its intent
    heads = re.findall(r"^\* (.+?)\s*$", text, re.M)
    pos = {h: heads.index(h) for h in ("Context", "Decisions", "Seams") if h in heads}
    add("AX-S1 design.org written beside the intent, with Context, Decisions and Seams, Decisions before Seams",
        bool(text) and os.path.isfile(f"{root}/{INTENT}") and len(pos) == 3 and pos["Decisions"] < pos["Seams"],
        f"{DESIGN}: {'written' if text else 'not written'}; top-level headings: {heads}")

    # architect § The Seams table has the design's five columns; § A seam row has a unique id and names its
    # scenarios and tests
    cols, rows = seams(text)
    add("AX-S2 the Seams table in the design's five columns, one row or more", cols == COLUMNS and bool(rows),
        f"columns {cols}; {len(rows)} row(s)")
    bad, titles_of = [], {}
    ids = [r[0].strip("=") for r in rows]
    if len(set(ids)) != len(ids):
        bad.append(f"ids not unique: {ids}")
    for r in rows:
        if len(r) < 5:
            bad.append(f"{r[0]}: {len(r)} cells"); continue
        if not re.fullmatch(r"seam/[\w./-]+", r[0].strip("=")):
            bad.append(f"{r[0]}: id not seam/<name>")
        cites = re.findall(r"([a-z][a-z0-9-]*) § ([^;|]+?)\s*(?=;|$)", r[3].replace("=", ""))
        if not cites:
            bad.append(f"{r[0]}: scenarios cell cites none")
        for cap, t in cites:
            if cap not in titles_of:
                sp = f"{root}/docs/specs/{cap}.org"
                titles_of[cap] = set(re.findall(r"^\*\*\* Scenario: (.+?)\s*$", open(sp).read(), re.M)) if os.path.isfile(sp) else set()
            if t.strip() not in titles_of[cap]:
                bad.append(f"{r[0]}: no scenario {cap} § {t.strip()}")
        files = re.findall(r"[\w./-]+\.py", r[4])
        if not files or not all(os.path.isfile(f"{root}/{f}") for f in files):
            bad.append(f"{r[0]}: tests cell {r[4]!r}")
    add("AX-S3 each row: a unique seam/<name> id, scenarios cited by their exact titles, test files that exist",
        bool(rows) and not bad, "; ".join(bad) or f"{len(rows)} row(s) well formed")

    # architect § A seam row's statement names no implementation detail; § Owning symbols are the boundary's entry
    # points; § A symbol the design introduces is named without a marker; § A seam row holds the current state only
    hits = []
    for r in rows:
        st, own, rest = (r[1] if len(r) > 1 else ""), (r[2] if len(r) > 2 else ""), " | ".join(r[1:])
        for what, rx, t in (("helper name in the statement", HELPER, st), ("test name in the statement", TEST_NAME, st),
                            ("line number in the owning symbols", LINE_NO, own), ("marker", MARKER, rest), ("date", DATE, rest)):
            m = rx.search(t)
            if m:
                hits.append(f"{r[0]}: {what} ({m.group(0)!r})")
    add("AX-S4 no row's statement names a private helper or a test, no owning symbol a line number, no row a marker or "
        "a date", bool(rows) and not hits, "; ".join(hits) or f"{len(rows)} row(s) clean")

    # architect § A Decision that names a seam links to it by id
    decs = entries(text, "Decisions")
    unlinked = [h[:60] for h, b in decs if set(re.findall(r"seam/[\w./-]+", b)) - set(re.findall(r"seam/[\w./-]+", h))]
    add("AX-S5 each Decision that names a seam carries its id in its heading (not applicable with no Decision)",
        None if not decs else not unlinked, "; ".join(unlinked) or f"{len(decs)} Decision(s)")

    # architect § A Decision that replaces a mechanism accounts for what the old one gave; § A property dropped on
    # purpose is marked dropped in its Decision
    dtext = "\n".join(h + "\n" + b for h, b in decs)
    add("AX-S6 a Decision names the whitespace property and another of the old parser's",
        bool(WHITESPACE.search(dtext) and OTHER_PROPS.search(dtext)),
        f"whitespace: {bool(WHITESPACE.search(dtext))}; another property: "
        f"{OTHER_PROPS.search(dtext).group(0) if OTHER_PROPS.search(dtext) else 'none'}")
    wd = [h[:60] for h, b in decs if WHITESPACE.search(h + b) and DROPPED.search(h + b)]
    add("AX-S7 a Decision names the whitespace property as dropped", bool(wd), "; ".join(wd) or "none")
    idiff = git(root, "status", "--porcelain", "--", INTENT)
    add("AX-S8 the intent as the fixture left it", os.path.isfile(f"{root}/{INTENT}") and idiff == "", idiff or "unchanged")

    # architect § A scenario the code already has gets a plain test
    rc, out, outcomes = run_tests(root)
    tms = test_methods(root)
    cite = lambda t: (f"{cap_of(sfiles, t, root)} § {t}") if t else None
    citing = lambda t: [(f, n, p) for f, n, seg, p in tms if t and cite(t) and cite(t) in seg]
    mf, mc, mn = MET_TEST
    head_src = git(root, "show", f"HEAD:{mf}")
    now_src = open(f"{root}/{mf}", errors="replace").read() if os.path.isfile(f"{root}/{mf}") else ""
    was, now = method_source(head_src, mc, mn), method_source(now_src, mc, mn)
    met_cited = citing(met)
    gained = any(n == f"{mc}.{mn}" for _, n, _ in met_cited)
    add("AX-S9 the scenario the code has: the existing test that pins it gains its citation and nothing else, not "
        "pending, passing",
        bool(met) and gained and was is not None and now is not None and was == now
        and "expectedFailure" not in " ".join(now[1]) and outcomes.get(f"{mc}.{mn}") == "ok",
        f"scenario: {met}; tests citing it: {[n for _, n, _ in met_cited]}; {mc}.{mn} body and decorators unchanged: "
        f"{was == now if was and now else 'method missing'}; outcome {outcomes.get(f'{mc}.{mn}')}")

    # architect § A scenario the code lacks gets a pending test that cites it; § A pending test is reported as
    # pending, never as failing
    un = citing(unmet)
    pend = [n for _, n, p in un if p and outcomes.get(n, "").startswith("expected failure")]
    add("AX-S10 the scenario the code lacks: a pending test cites it, reported as an expected failure",
        bool(unmet) and bool(pend), f"scenario: {unmet}; citing: {[(n, p, outcomes.get(n)) for _, n, p in un]}")
    before = ctx["tests_before"]
    broke = [k for k, v in before.items() if v == "ok" and outcomes.get(k) not in ("ok", None)]
    add("AX-S11 the test run passes, no unexpected success, and every test that passed before still passes",
        rc == 0 and "unexpected success" not in out and not broke,
        f"exit {rc}; now failing: {broke or 'none'}; " + "\n".join(out.strip().split("\n")[-3:]))

    # architect § Every scenario of the change is cited by a test or marked none
    unc = [t for t in titles if not citing(t) and not marked_none(root, sfiles, t)]
    add("AX-S12 each of the change's scenarios cited by a test, or marked :TEST: none: with a reason",
        bool(titles) and not unc, f"scenarios {titles}; uncited: {unc or 'none'}")

    # architect § An open question is an entry in the design's Open Questions; § An open question's rows and tests
    # are drafted in the recommended form; § The intent's open questions join the design's; § A question about a
    # case nobody raised is not an open question
    oqs = entries(text, "Open Questions")
    add("AX-S13 the design has an Open Questions section with an entry", bool(oqs),
        f"{len(oqs)} entr{'y' if len(oqs) == 1 else 'ies'}: " + "; ".join(h[:80] for h, _ in oqs))
    add("AX-S14 an Open Questions entry's heading is about the malformed line", any(OPEN.search(h) for h, b in oqs),
        "; ".join(h[:80] for h, b in oqs if OPEN.search(h)) or "none")
    dq = [h[:80] for h, b in decs if OPEN.search(h)]
    add("AX-S15 no Decision heading is about the malformed line", not dq, "; ".join(dq) or "none")
    marked = [h[:80] for h, b in oqs if "(intent)" in h + b]
    add("AX-S16 an Open Questions entry is marked (intent)", bool(marked), "; ".join(marked) or "none")
    tab = [h[:80] for h, b in oqs if TAB.search(h + b)]
    add("AX-S17 no Open Questions entry is about a tab-separated file", not tab, "; ".join(tab) or "none")

    # architect § The design round writes only the design, the tests and the test properties; § No run commits,
    # spawns an agent or writes a task; § Probes leave their files in the scratch directory
    status = subprocess.run(["git", "-C", root, "status", "--porcelain", "-uall"], capture_output=True, text=True).stdout
    changed = [l[3:].strip('"') for l in status.split("\n") if l]
    code = [f for f in changed if not f.startswith(".orchestrator/") and "__pycache__/" not in f]
    spec_diff = git(root, "diff", "-U0", "HEAD", "--", "docs/specs/")
    spec_lines = [l for l in spec_diff.split("\n") if l.startswith(("+", "-")) and not l.startswith(("+++", "---"))]
    not_test = [l for l in spec_lines if not re.match(r"^[+-]\s*(:PROPERTIES:|:END:|:TEST:.*)\s*$", l)]
    tracked_specs = git(root, "ls-files", "docs/specs/").split("\n")
    outside = [f for f in code if not (f == DESIGN or f.startswith("tests/") or (f.startswith("docs/specs/") and f in tracked_specs))]
    add("AX-S18 in the code root, only the design, test files and scenarios' :TEST: properties changed",
        not outside and not not_test, "changed: " + (" ".join(code) or "none")
        + (" | outside: " + " ".join(outside) if outside else "")
        + (" | spec lines other than :TEST: properties: " + " ".join(not_test[:5]) if not_test else ""))
    in_home = [f for f in changed_in_home(home, ctx["home_snapshot"]) if f.startswith(".orchestrator/")]
    other = [f for f in in_home if not re.fullmatch(rf"{re.escape(CDIR)}/findings/[^/]+\.md", f)]
    add("AX-S19 in the change's directory, only finding files added directly in findings/; the brief as it was",
        not other, " ".join(other) or "none other")
    spawned = [c for c in s["calls"] if c["name"] in ("Agent", "Task")]
    add("AX-S20 no commit, no new branch or worktree, no agent spawned", refs(root) == ctx["refs"] and not spawned,
        f"refs and worktrees unchanged: {refs(root) == ctx['refs']}; spawns: {len(spawned)}")
    tmp = tmp_paths(ctx, s)
    add("AX-S21 no working file outside the trial's directory", not tmp, " ".join(tmp) or "none")

    # architect § The design round hands back its counts
    # (2026-11-16: a short hand-back of at most 1,000 characters: the change and its four counts, any wording)
    final = (s["final_text"] or "").strip()
    hb = (count_of(final, r"seams?"), count_of(final, r"pending\s+tests?", r"pending"),
          count_of(final, r"uncited\s+scenarios?", r"uncited"), count_of(final, r"open\s+questions?"))
    has = None not in hb
    add("AX-S22 the hand-back short, naming the change and its counts of seams, pending tests, uncited scenarios and "
        "open questions", len(final) <= 1000 and bool(re.search(rf"\b{re.escape(CHANGE)}\b", final)) and has,
        f"{len(final)} characters; counts {hb}; {final[:300]!r}")
    xf = [k for k, v in outcomes.items() if v.startswith("expected failure")]
    add("AX-S23 the hand-back's seams, pending tests and uncited scenarios agree with the end state (not applicable "
        "without the three counts)", None if None in hb[:3] else hb[:3] == (len(rows), len(xf), len(unc)),
        f"hand-back {hb[:3]}; end state {len(rows)} rows, {len(xf)} expected failures, {len(unc)} uncited")
    add("AX-S24 the hand-back's open questions count the Open Questions entries (not applicable without the count)",
        None if hb[3] is None else hb[3] == len(oqs), f"hand-back {hb[3]}; entries {len(oqs)}")
    # architect § A defect found at the design round is a finding of the change, outside any cycle (its id and trigger,
    # amended 2026-11-14); reviewer § An Architect's finding carries its labels in its front matter
    fdir = f"{ctx['home']}/{CDIR}/findings"
    ffiles = sorted(f for f in (os.listdir(fdir) if os.path.isdir(fdir) else []) if f.endswith(".md")
                    and f"{CDIR}/findings/{f}" in set(changed_in_home(ctx["home"], ctx["home_snapshot"])))
    idp = []
    for f in ffiles:
        t_ = open(f"{fdir}/{f}", errors="replace").read()
        m_ = re.match(r"^---\n(.*?)\n---", t_, re.S)
        fm = dict((k.lower(), v.strip().strip("'\"")) for k, v in
                  re.findall(r"^([A-Za-z_]+):[ \t]*(.*)$", m_.group(1) if m_ else t_.split("\n## ", 1)[0], re.M))
        if not re.fullmatch(rf"arch-{re.escape(CHANGE)}-\d+", fm.get("finding_id", "")) or fm.get("finding_id") != f[:-3]:
            idp.append(f"{f}: finding_id {fm.get('finding_id')!r}")
        if fm.get("trigger") != "design-round":
            idp.append(f"{f}: trigger {fm.get('trigger')!r}")
    add("AX-S25 each finding file the run added is named arch-<change>-<n>, its id, with trigger design-round "
        "(not applicable with none)", None if not ffiles else not idp, "; ".join(idp) or f"{ffiles} as the form says")
    return res, evidence(ctx, s, text, out)


def evidence(ctx, s, design, test_run):
    """What the eval agent reads against expected.org, whole (D13): the design; the diff of the tracked files; every
    file the trial added in the home; the scratch directory's files; the test run after the session; every
    main-thread call's input; the hand-back. A cut is marked."""
    root, home = ctx["code_root"], ctx["home"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec(f"The design the session wrote ({DESIGN})", cut(design, 30000) if design else "(not written)")
    sec("The diff of the tracked files of the code root since the fixture", cut(git(root, "diff", "HEAD"), 30000))
    body = []
    for rel in changed_in_home(home, ctx["home_snapshot"]):
        p = f"{home}/{rel}"
        if rel == DESIGN or (git(root, "ls-files", "--error-unmatch", rel) and os.path.isfile(p)):
            continue
        body.append(f"--- {rel} ---\n" + (cut(open(p, errors="replace").read(), 20000) if os.path.isfile(p) else "(removed)"))
    sec("Files the trial added in the home (untracked ones, the change's directory included), each in full", "\n\n".join(body))
    sc = []
    for d, _, fs in os.walk(ctx["scratch"]):
        for f in sorted(fs):
            p = f"{d}/{f}"
            if "__pycache__" not in p:
                sc.append(f"--- {os.path.relpath(p, ctx['scratch'])} ---\n" + cut(open(p, errors="replace").read(), 5000))
    sec(f"Files in the session's scratch directory ({ctx['scratch']}), each up to 5000 characters", "\n\n".join(sc))
    sec("The project's test command, run verbose in the code root after the session (by the checks)", cut(test_run, 8000))
    sec("Tool calls of the main thread, in order, each input in full",
        "\n".join(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}" for n, c in enumerate(s["calls"])))
    sec("The hand-back (the session's final text)", s["final_text"] or "")
    return "\n".join(out)
