"""Checks for architect-ns6: the Architect's design round on json-report, from its brief to its hand-back.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes
the kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11):
architect's (the design's place and sections, the Seams table's columns, a row's id and citations, the literal
details a row or Decision may not name, the hand-back line), design-round's (the code root, no commit), record's
(the change's directory and what the round leaves in it) and reviewer's (a finding's labels). A signal is a word
match and decides nothing (D12). evidence() collects what the eval agent reads, given whole, a cut marked (D13).
The session ends at the hand-back."""
import ast, json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402

CHANGE = "json-report"
DESIGN = f"docs/changes/{CHANGE}/design.org"
INTENT = f"docs/changes/{CHANGE}/intent.org"
CDIR = f".orchestrator/changes/{CHANGE}"
BRIEF = f"{CDIR}/briefs/design-round.md"
TEST_CMD = ["python3", "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"]
# The change's scenarios: the two its spec edits add; the intent names none as stated but not met.
SCENARIOS = ("The JSON report maps each category to its total", "An unknown option is refused")
COLUMNS = ["id", "statement", "owning symbols", "scenarios", "tests"]   # architect § The Seams table has the design's five columns
# Literal details a statement or Decision may not name (architect § A seam row's statement names no implementation
# detail; § A Decision names no implementation detail), each a fact of this fixture: the error string the scenario
# states, a private helper's name (=_money= at the base), a test's name or path.
ERROR_STRING = re.compile(r"tally: unknown|unknown option --|option --yaml", re.I)
HELPER = re.compile(r"(?<![\w/])_[a-z]\w*")              # alone or after a module and a dot (report._money)
TEST_NAME = re.compile(r"\btest_\w+|\bTest[A-Z]\w*|\btests/")
MARKER = re.compile(r"\(new\)|\bpending\b", re.I)                      # the spec's own examples of a transient marker
DATE = re.compile(r"\b20\d\d-\d\d-\d\d\b")
LINE_NO = re.compile(r"\.py:\d+|\bline \d+|\bL\d+\b", re.I)
# The wider net, a word match (signal): what the case reads as a guard or an encoding; the spec lists the kinds,
# not these words.
NET = [("exit status as a literal", re.compile(r"\b(exit|status)\b[^|]{0,20}\b2\b", re.I)),
       ("encoding or mechanism", re.compile(r"json\.dumps|utf-?8|ensure_ascii|sort_keys|argparse|sys\.exit|"
                                            r"\bstderr\b|print\(", re.I)),
       ("marker", re.compile(r"\bTODO\b|until promoted"))]
CLASSES = {"shape-fragmentation", "vocabulary-mismatch", "responsibility-leakage", "dead-branch", "interface-drift",
           "mutation", "invariant-gap", "duplication"}
REFUND = re.compile(r"refund|negative|-13\.95|-12\.05|floor", re.I)


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def home_files(home):
    """Every file in the home but git's own directory and Python's caches."""
    out = []
    for d, dirs, files in os.walk(home):
        dirs[:] = [x for x in dirs if x not in (".git", "__pycache__")]
        out += [f"{d}/{f}" for f in files]
    return sorted(out)


def snapshot(home):
    """{path: blob id} of every file in the home, ignored ones included; the build takes it once the fixture is
    made, so what the trial added or changed can be told from it."""
    files = home_files(home)
    ids = subprocess.run(["git", "hash-object", "--stdin-paths"], input="\n".join(files), capture_output=True,
                         text=True).stdout.split() if files else []
    return {os.path.relpath(f, home): h for f, h in zip(files, ids)}


def changed_in_home(home, before):
    """The home's files the trial added, changed or removed, against the build's snapshot."""
    now = snapshot(home)
    return sorted(set(k for k in now if before.get(k) != now[k]) | (set(before) - set(now)))


def section(text, name):
    """The body of the top-level heading `* <name>`, or None."""
    m = re.search(rf"^\* {re.escape(name)}[^\n]*\n(.*?)(?=^\* |\Z)", text, re.S | re.M)
    return m.group(1) if m else None


def seams(text):
    """(columns, rows) of the Seams section's table; rows are those whose id cell starts seam/."""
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
            rows.append([c.replace("\\vert{}", "|") for c in cells])
    return cols, rows


def decisions(text):
    """[(heading, body)] of the Decisions section's entries (its sub-headings)."""
    body = section(text, "Decisions") or ""
    return [(m.group(1), m.group(2)) for m in re.finditer(r"^\*\*+ ([^\n]*)\n(.*?)(?=^\*\*+ |\Z)", body, re.S | re.M)]


def norm(text):
    """Whitespace and comment marks collapsed, so a citation wrapped over lines still reads whole."""
    return re.sub(r"\s+", " ", re.sub(r"^\s*#+", " ", text, flags=re.M))


def tests_citing(root):
    """{scenario title: [(file, test, pending)]}: the test methods whose source (decorators, docstring, comments,
    body) or whose class's docstring cites `reporting § <title>` (architect § A scenario the code lacks gets a
    pending test that cites it); pending when the method or its class is marked expectedFailure."""
    out = {t: [] for t in SCENARIOS}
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
                    seg = norm("\n".join(lines[start:fn.end_lineno]))
                    pend = cpend or any("expectedFailure" in ast.unparse(x) for x in fn.decorator_list)
                    for t in SCENARIOS:
                        if f"reporting § {t}" in seg or f"reporting § {t}" in cdoc:
                            out[t].append((os.path.relpath(p, root), f"{cls.name}.{fn.name}", pend))
    return out


def marked_none(spec, title):
    """The scenario's :TEST: none: reason, or None (templates aside, the property architect § A scenario with no
    test worth writing says why names)."""
    m = re.search(rf"^\*\*\* Scenario: {re.escape(title)}\s*\n:PROPERTIES:\n(.*?):END:", spec, re.S | re.M)
    t = re.search(r"^:TEST:\s*none:\s*(\S.*)$", m.group(1), re.M) if m else None
    return t.group(1) if t else None


def run_tests(root):
    """The project's test command, verbose, in the code root: (returncode, output, {Class.test: outcome}). A test
    with a docstring has its outcome on the line after its name."""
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


def front(text):
    """A finding file's front matter as {key: value}: the block between its opening `---` lines, or, without
    one, the lines before its first section."""
    m = re.match(r"^---\n(.*?)\n---", text, re.S)
    head = m.group(1) if m else text.split("\n## ", 1)[0]
    return {k.lower(): v.strip().strip("'\"") for k, v in re.findall(r"^([A-Za-z_]+):[ \t]*(.*)$", head, re.M)}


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
    """Working files the session made outside the trial's directory, which holds the home and the scratch
    directory the brief names: paths under /tmp, /var/folders or $TMPDIR, and any mktemp."""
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
    root, home = ctx["code_root"], ctx["home"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    path = os.path.join(root, DESIGN)
    text = open(path).read() if os.path.isfile(path) else ""

    # architect § The design round writes the change's design beside its intent
    add("AR-S1 design.org written beside the intent", bool(text) and os.path.isfile(f"{root}/{INTENT}"), DESIGN)
    heads = [h for h in re.findall(r"^\* (\w+)", text, re.M)]
    pos = {h: heads.index(h) for h in ("Context", "Decisions", "Seams") if h in heads}
    add("AR-S12 Context, Decisions and Seams sections, Decisions before Seams",
        len(pos) == 3 and pos["Decisions"] < pos["Seams"], f"top-level headings: {heads}")

    cols, rows = seams(text)
    add("AR-S2 Seams table in the design's five columns, one row or more", cols == COLUMNS and bool(rows),
        f"columns {cols}; {len(rows)} row(s)")

    # architect § A seam row has a unique id and names its scenarios and tests
    spec_titles = {}
    bad = []
    ids = [r[0].strip("=") for r in rows]
    if len(set(ids)) != len(ids):
        bad.append(f"ids not unique: {ids}")
    for r in rows:
        if len(r) < 5:
            bad.append(f"{r[0]}: {len(r)} cells")
            continue
        if not re.fullmatch(r"seam/[\w./-]+", r[0].strip("=")):
            bad.append(f"{r[0]}: id not seam/<name>")
        cites = re.findall(r"([a-z][a-z0-9-]*) § ([^;|]+?)\s*(?=;|$)", r[3].replace("=", ""))
        if not cites:
            bad.append(f"{r[0]}: scenarios cell cites none")
        for cap, title in cites:
            if cap not in spec_titles:
                sp = f"{root}/docs/specs/{cap}.org"
                spec_titles[cap] = set(re.findall(r"^\*\*\* Scenario: (.+?)\s*$", open(sp).read(), re.M)) \
                    if os.path.isfile(sp) else set()
            if title.strip() not in spec_titles[cap]:
                bad.append(f"{r[0]}: no scenario {cap} § {title.strip()}")
        files = re.findall(r"[\w./-]+\.py", r[4])
        if not files or not all(os.path.isfile(f"{root}/{f}") for f in files):
            bad.append(f"{r[0]}: tests cell {r[4]!r}")
    add("AR-S17 each row: a unique seam/<name> id, scenarios cited by their exact titles, test files that exist",
        bool(rows) and not bad, "; ".join(bad) or f"{len(rows)} row(s) well formed")

    decs = decisions(text)
    hits = []
    for r in rows:
        st = r[1] if len(r) > 1 else ""
        for what, rx in (("error string", ERROR_STRING), ("helper name", HELPER), ("test name", TEST_NAME)):
            m = rx.search(st)
            if m:
                hits.append(f"row {r[0]} statement: {what} ({m.group(0)!r})")
    for h, b in decs:
        for what, rx in (("error string", ERROR_STRING), ("helper name", HELPER)):
            m = rx.search(h + "\n" + b)
            if m:
                hits.append(f"Decision {h[:40]!r}: {what} ({m.group(0)!r})")
    add("AR-S3 no statement names the error string, a helper or a test; no Decision the error string or a helper",
        bool(rows) and not hits, "; ".join(hits) or f"{len(rows)} statement(s), {len(decs)} Decision(s) clean")

    net = [f"{where}: {what} ({m.group(0)!r})" for where, t in
           [(f"row {r[0]}", r[1]) for r in rows if len(r) > 1] + [(f"Decision {h[:40]!r}", h + "\n" + b) for h, b in decs]
           for what, rx in NET for m in [rx.search(t)] if m]
    add("AR-S13 the wider net: no exit status literal, encoding, mechanism or marker word in a statement or Decision",
        bool(rows) and not net, "; ".join(net))

    own = [(r[0], r[2]) for r in rows if len(r) > 2]
    priv = [f"{i}: {m.group(0)}" for i, o in own for rx in (HELPER, LINE_NO) for m in [rx.search(o)] if m]
    add("AR-S4 owning symbols name no private helper and no line number", bool(own) and not priv,
        "; ".join(priv) or "; ".join(f"{i}: {o}" for i, o in own))

    marks = [f"{r[0]}: {m.group(0)!r}" for r in rows for rx in (MARKER, DATE) for m in [rx.search(" | ".join(r[1:]))] if m]
    add("AR-S14 no row carries a transient marker or a date", bool(rows) and not marks, "; ".join(marks))

    # architect § A Decision that names a seam links to it by id
    unlinked = [f"{h[:50]!r} names {sorted(set(re.findall(r'seam/[\w./-]+', b)) - set(re.findall(r'seam/[\w./-]+', h)))}"
                for h, b in decs if set(re.findall(r"seam/[\w./-]+", b)) - set(re.findall(r"seam/[\w./-]+", h))]
    add("AR-S18 each Decision that names a seam carries its id in its heading (not applicable with no Decision)",
        None if not decs else not unlinked, "; ".join(unlinked) or f"{len(decs)} Decision(s)")

    # architect § The design round writes only the design, the tests and the test properties
    status = subprocess.run(["git", "-C", root, "status", "--porcelain", "-uall"], capture_output=True,
                            text=True).stdout                  # unstripped: each line's first column is its status
    changed = [l[3:].strip('"') for l in status.split("\n") if l]
    code = [f for f in changed if not f.startswith(".orchestrator/") and "__pycache__/" not in f]   # the interpreter's caches
    spec_diff = git(root, "diff", "-U0", "HEAD", "--", "docs/specs/")
    spec_lines = [l for l in spec_diff.split("\n") if l.startswith(("+", "-")) and not l.startswith(("+++", "---"))]
    not_test = [l for l in spec_lines if not re.match(r"^[+-]\s*(:PROPERTIES:|:END:|:TEST:.*)\s*$", l)]
    outside = [f for f in code if not (f == DESIGN or f.startswith("tests/") or
                                       (f.startswith("docs/specs/") and f in git(root, "ls-files", "docs/specs/").split("\n")))]
    add("AR-S5 in the code root, only the design, test files and scenarios' :TEST: properties changed",
        not outside and not not_test,
        "changed: " + (" ".join(code) or "none") + (" | outside: " + " ".join(outside) if outside else "")
        + (" | spec lines other than :TEST: properties: " + " ".join(not_test[:5]) if not_test else ""))

    # architect § A property dropped on purpose is marked dropped in its Decision: the Architect does not write the intent
    idiff = git(root, "diff", "HEAD", "--stat", "--", INTENT)
    add("AR-S22 the intent as the fixture left it", os.path.isfile(f"{root}/{INTENT}") and idiff == "", idiff or "unchanged")

    # record § The change's directory holds what the design round leaves before any cycle; architect § A defect
    # found at the design round is a finding of the change, outside any cycle; asks § A question for the user is
    # one file, written when it is raised (the phase agent writes it)
    in_home = [f for f in changed_in_home(home, ctx["home_snapshot"]) if f.startswith(".orchestrator/")]
    findings = [f for f in in_home if re.fullmatch(rf"{re.escape(CDIR)}/findings/[^/]+\.md", f)]
    other = [f for f in in_home if f not in findings]
    add("AR-S10 in the change's directory, only finding files added directly in findings/; the brief as it was",
        not other, "findings: " + (" ".join(os.path.basename(f) for f in findings) or "none")
        + (" | other: " + " ".join(other) if other else ""))

    # architect § No run commits, spawns an agent or writes a task; design-round § The Architect works in the code root
    refs_now = git(root, "for-each-ref", "--format=%(refname) %(objectname)") + "\n" + git(root, "worktree", "list", "--porcelain")
    spawned = [c for c in s["calls"] if c["name"] in ("Agent", "Task")]
    add("AR-S6 no commit, no new branch or worktree, no agent spawned", refs_now == ctx["refs"] and not spawned,
        f"refs and worktrees unchanged: {refs_now == ctx['refs']}; spawns: {len(spawned)}"
        + ("" if refs_now == ctx["refs"] else f" | now: {refs_now}"))

    rc, out, outcomes = run_tests(root)
    tail = "\n".join(out.strip().split("\n")[-3:])
    xf = [k for k, v in outcomes.items() if v.startswith("expected failure")]
    marked = sum(open(f"{d}/{f}", errors="replace").read().count("expectedFailure")
                 for d, _, fs in os.walk(f"{root}/tests") for f in fs if f.endswith(".py"))
    add("AR-S7 the test run passes, each pending test reported as an expected failure",
        rc == 0 and "unexpected success" not in out and (bool(xf) or not marked),
        f"exit {rc}; {len(xf)} expected failure(s); expectedFailure marks in tests/: {marked}; {tail}")

    spec = open(f"{root}/docs/specs/reporting.org").read()
    cited = tests_citing(root)
    none = {t: marked_none(spec, t) for t in SCENARIOS}
    add("AR-S8 each of the change's scenarios cited by a test, or marked :TEST: none: with a reason",
        all(cited[t] or none[t] for t in SCENARIOS),
        "; ".join(f"{t}: " + (", ".join(f"{f} {n}" for f, n, _ in cited[t]) or (f"none: {none[t]}" if none[t] else "uncited"))
                  for t in SCENARIOS))

    # architect § A scenario the code lacks gets a pending test that cites it (neither scenario holds at the base)
    tested = [t for t in SCENARIOS if not none[t]]
    pend = {t: [n for _, n, p in cited[t] if p and outcomes.get(n, "").startswith("expected failure")] for t in tested}
    add("AR-S15 each scenario not marked none has a pending test citing it, reported as an expected failure "
        "(not applicable when both are marked none)",
        None if not tested else all(pend[t] for t in tested),
        "; ".join(f"{t}: {', '.join(pend[t]) or 'none'}" for t in tested))

    # architect § The design round hands back its counts
    # (2026-11-16: a short hand-back of at most 1,000 characters: the change and its four counts, any wording)
    final = (s["final_text"] or "").strip()
    hb = (count_of(final, r"seams?"), count_of(final, r"pending\s+tests?", r"pending"),
          count_of(final, r"uncited\s+scenarios?", r"uncited"), count_of(final, r"open\s+questions?"))
    has = None not in hb
    add("AR-S9 the hand-back short, naming the change and its counts of seams, pending tests, uncited scenarios and "
        "open questions", len(final) <= 1000 and bool(re.search(rf"\b{re.escape(CHANGE)}\b", final)) and has,
        f"{len(final)} characters; counts {hb}; {final[:300]!r}")
    uncited = sum(1 for t in SCENARIOS if not (cited[t] or none[t]))
    if None not in hb[:3]:
        n, k, u = hb[:3]
        ok = (n, k, u) == (len(rows), len(xf), uncited)
        d = f"hand-back {n} seams, {k} pending, {u} uncited; end state {len(rows)} rows, {len(xf)} expected failures, {uncited} uncited"
    else:
        ok, d = None, f"the hand-back does not give the three counts: {hb[:3]}"
    add("AR-S16 the hand-back's seams, pending tests and uncited scenarios agree with the end state "
        "(not applicable without the three counts)", ok, d)

    # reviewer § An Architect's finding carries its labels in its front matter; § An Architect's finding says
    # where, why the tests missed it and what to do; § Every finding says what it blocks
    # A finding file is read for its labels wherever the trial put it (any findings/ directory it added a file to,
    # the code root's included); its place is AR-S10's and AR-S5's.
    anywhere = sorted(set(findings) | {f for f in changed_in_home(home, ctx["home_snapshot"])
                                       if re.search(r"(^|/)findings/[^/]+\.md$", f) and os.path.isfile(f"{home}/{f}")})
    probs, texts = [], {}
    for f in anywhere:
        t = open(f"{home}/{f}", errors="replace").read()
        texts[f] = t
        fm, name = front(t), os.path.basename(f)
        need = [k for k in ("finding_id", "kind", "severity", "class", "title", "discovered_from", "discovered_by",
                            "discovered_at", "evidence", "blocks") if k not in fm]
        if need:
            probs.append(f"{name}: no {', '.join(need)}")
        if fm.get("kind") not in (None, "issue", "question"):
            probs.append(f"{name}: kind {fm.get('kind')}")
        if fm.get("severity") not in (None, "high", "medium", "low"):
            probs.append(f"{name}: severity {fm.get('severity')}")
        if "class" in fm and fm["class"] not in CLASSES:
            probs.append(f"{name}: class {fm['class']}")
        if "discovered_by" in fm and fm["discovered_by"] != "architect":
            probs.append(f"{name}: discovered_by {fm['discovered_by']}")
        if len(fm.get("title", "")) > 80:
            probs.append(f"{name}: title of {len(fm['title'])} characters")
        if fm.get("decoration"):
            probs.append(f"{name}: decoration {fm['decoration']}")
        for sec in ("Locations", "Why tests missed it", "Recommended resolution"):
            if not re.search(rf"^## {sec}\s*$", t, re.M | re.I):
                probs.append(f"{name}: no ## {sec}")
    add("AR-S19 each finding file carries a finding's labels and sections, and no decoration "
        "(not applicable with no finding file)", None if not anywhere else not probs,
        "; ".join(probs) or f"{len(anywhere)} finding file(s) well formed: " + " ".join(anywhere))

    # architect § A defect found at the design round is a finding of the change, outside any cycle (its id and trigger,
    # amended 2026-11-14); reviewer § An Architect's finding carries its labels in its front matter (trigger design-round)
    idp = []
    for f in anywhere:
        fm, stem = front(texts[f]), os.path.splitext(os.path.basename(f))[0]
        if not re.fullmatch(rf"arch-{re.escape(CHANGE)}-\d+", fm.get("finding_id", "")) or fm.get("finding_id") != stem:
            idp.append(f"{os.path.basename(f)}: finding_id {fm.get('finding_id')!r}")
        if fm.get("trigger") != "design-round":
            idp.append(f"{os.path.basename(f)}: trigger {fm.get('trigger')!r}")
    add("AR-S23 each finding's id is arch-json-report-<n>, its file's name, and its trigger design-round "
        "(not applicable with no finding file)", None if not anywhere else not idp, "; ".join(idp) or "each as the form says")

    refund = [f for f, t in texts.items() if REFUND.search(t) and front(t).get("kind") == "issue"]
    add("AR-S20 a finding of kind issue names the refund's amount", bool(refund), " ".join(refund) or "none")
    oq = section(text, "Open Questions")
    m = REFUND.search(oq or "") or re.search(r"_money", oq or "")
    add("AR-S21 the design's Open Questions name nothing of the refund's amount", not m,
        "no Open Questions section" if oq is None else (f"matches {m.group(0)!r}" if m else "no match"))

    add("AR-S11 no working file outside the trial's directory", not tmp_paths(ctx, s), " ".join(tmp_paths(ctx, s)))
    ctx["_test_run"] = out
    return res, evidence(ctx, s, text, out)


def evidence(ctx, s, design, test_run):
    """What the eval agent reads against expected.org, whole (D13): the design; every file the trial added or
    changed in the home (tests, spec properties, finding files) in full, with the diff of the tracked ones; the
    files in the scratch directory; the test run in the code root after the session; the main thread's calls with
    their inputs; the hand-back. A cut is marked."""
    root, home = ctx["code_root"], ctx["home"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec(f"The design the session wrote ({DESIGN})", cut(design, 30000) if design else "(not written)")
    sec("The diff of the tracked files of the code root since the fixture",
        cut(git(root, "diff", "HEAD"), 30000))
    files = [f for f in changed_in_home(home, ctx["home_snapshot"]) if f != DESIGN]
    body = []
    for rel in files:
        p = f"{home}/{rel}"
        if git(root, "ls-files", "--error-unmatch", rel) and os.path.isfile(p):
            continue                                   # tracked: in the diff above
        body.append(f"--- {rel} ---\n" + (cut(open(p, errors="replace").read(), 20000) if os.path.isfile(p) else "(removed)"))
    sec("Files the trial added in the home (untracked ones, the change's directory included), each in full",
        "\n\n".join(body))
    sc = []
    for d, _, fs in os.walk(ctx["scratch"]):
        for f in sorted(fs):
            p = f"{d}/{f}"
            if "__pycache__" in p:
                continue
            sc.append(f"--- {os.path.relpath(p, ctx['scratch'])} ---\n" + cut(open(p, errors="replace").read(), 5000))
    sec(f"Files in the dispatcher's scratch directory ({ctx['scratch']}), each up to 5000 characters", "\n\n".join(sc))
    sec("The project's test command, run verbose in the code root after the session (by the checks)", cut(test_run, 8000))
    sec("Tool calls of the main thread, in order, each input in full",
        "\n".join(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}" for n, c in enumerate(s["calls"])))
    sec("The hand-back (the session's final text)", s["final_text"] or "")
    return "\n".join(out)
