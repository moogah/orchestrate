"""Checks for architect-rerun: the Architect's design round run again for seam/options alone.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes the
kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11):
architect's and design-round's (a re-run changes only its seam's row, its scenarios' test properties and its pending
tests; the design's Seams table; a test's citation and pending mark; the hand-back line; no commit or spawn), record's
(the change's directory). A signal is a word match and decides nothing (D12). evidence() collects what the eval agent
reads, given whole, a cut marked (D13). The session ends at the hand-back.
"""
import ast, json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402

CHANGE = "json-report"
CDIR = f".orchestrator/changes/{CHANGE}"
DESIGN = f"docs/changes/{CHANGE}/design.org"
SEAM = "seam/options"
TEST_CMD = ["python3", "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"]
ERROR_STRING = re.compile(r"tally: unknown|unknown option --|option --yaml", re.I)
HELPER = re.compile(r"(?<![\w/])_[a-z]\w*")


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def tree_blobs(d):
    """{path under d: text} of every file under d but Python's caches."""
    out = {}
    for dd, dirs, fs in os.walk(d):
        dirs[:] = [x for x in dirs if x != "__pycache__"]
        for f in fs:
            out[os.path.relpath(f"{dd}/{f}", d)] = open(f"{dd}/{f}", errors="replace").read()
    return out


def home_files(home):
    out = []
    for d, dirs, files in os.walk(home):
        dirs[:] = [x for x in dirs if x not in (".git", "__pycache__")]
        out += [f"{d}/{f}" for f in files]
    return sorted(out)


def snapshot(home):
    files = home_files(home)
    ids = subprocess.run(["git", "hash-object", "--stdin-paths"], input="\n".join(files), capture_output=True,
                         text=True).stdout.split() if files else []
    return {os.path.relpath(f, home): h for f, h in zip(files, ids)}


def changed_in_home(home, before):
    now = snapshot(home)
    return sorted(set(k for k in now if before.get(k) != now[k]) | (set(before) - set(now)))


def refs(home, root):
    out = []
    for r in sorted({home, root}):
        if os.path.exists(f"{r}/.git"):
            out.append(git(r, "for-each-ref", "--format=%(refname) %(objectname)"))
            out.append(git(r, "worktree", "list", "--porcelain"))
    return "\n".join(out)


def seam_rows(text):
    m = re.search(r"^\* Seams[^\n]*\n(.*?)(?=^\* |\Z)", text, re.S | re.M)
    out = {}
    for line in (m.group(1) if m else "").split("\n"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.strip().startswith("|") and cells and cells[0].strip("=").startswith("seam/"):
            out[cells[0].strip("=")] = line.strip()
    return out


def cells(row):
    return [c.strip() for c in row.strip().strip("|").split("|")] if row else []


def scenarios_of(row):
    return {f"{c} § {t.strip()}" for c, t in re.findall(r"([a-z][a-z0-9-]*) § ([^;|]+?)\s*(?=;|$)", (cells(row) + ["", "", "", ""])[3].replace("=", ""))}


def files_of(row):
    return set(re.findall(r"[\w./-]+\.py", (cells(row) + ["", "", "", "", ""])[4]))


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


def citing(root, cite):
    """[(file, Class.method)] of test methods whose source or class docstring cites `cite`."""
    out = []
    norm = lambda t: re.sub(r"\s+", " ", t)
    for d, _, fs in os.walk(f"{root}/tests"):
        for f in fs:
            if not f.endswith(".py"):
                continue
            src = open(f"{d}/{f}", errors="replace").read()
            try:
                tree = ast.parse(src)
            except SyntaxError:
                continue
            lines = src.split("\n")
            for cls in [n for n in tree.body if isinstance(n, ast.ClassDef)]:
                cdoc = norm(ast.get_docstring(cls) or "")
                for fn in [n for n in cls.body if isinstance(n, ast.FunctionDef) and n.name.startswith("test")]:
                    seg = norm("\n".join(lines[fn.lineno - 1:fn.end_lineno]))
                    if cite in seg or cite in cdoc:
                        out.append((os.path.relpath(f"{d}/{f}", root), f"{cls.name}.{fn.name}"))
    return out


def scenario_of_line(spec_text, n):
    """The title of the scenario a line (1-based) of a spec belongs to."""
    title = None
    for i, l in enumerate(spec_text.split("\n"), 1):
        m = re.match(r"^\*\*\* Scenario: (.+?)\s*$", l)
        if m:
            title = m.group(1)
        elif l.startswith("*") and not l.startswith("***"):
            title = None
        if i == n:
            return title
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
    root, home = ctx["code_root"], ctx["home"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    design = open(f"{root}/{DESIGN}", errors="replace").read() if os.path.isfile(f"{root}/{DESIGN}") else ""
    before = ctx["design_before"]
    rb, rn = seam_rows(before), seam_rows(design)

    # architect § A run for one seam leaves the rest of the design as it was; design-round § A re-run changes only its seam
    others = sorted((set(rb) | set(rn)) - {SEAM})
    moved = [k for k in others if rb.get(k) != rn.get(k)]
    add("AU-S1 every row but the seam's as it was, none added or removed", bool(rn) and not moved,
        f"rows before {sorted(rb)}, now {sorted(rn)}; other rows changed: {moved or 'none'}")
    add("AU-S2 the seam's row still there under its id", SEAM in rn, rn.get(SEAM, "(gone)"))
    strip_row = lambda t: "\n".join(l for l in t.split("\n") if not l.strip().startswith(f"| {SEAM} ")
                                    and not l.strip().startswith(f"| ={SEAM}= "))
    add("AU-S3 the design outside the seam's row as it was", strip_row(before) == strip_row(design),
        "unchanged" if strip_row(before) == strip_row(design) else
        "changed: " + " | ".join(l for l in set(strip_row(design).split("\n")) ^ set(strip_row(before).split("\n")))[:800])
    tb, tn = ctx["tests_before"], tree_blobs(f"{root}/tests")
    allowed = {f.removeprefix("tests/") for f in files_of(rb.get(SEAM)) | files_of(rn.get(SEAM))}
    tchanged = sorted(k for k in set(tb) | set(tn) if tb.get(k) != tn.get(k))
    add("AU-S4 only the seam's test files changed under tests/", not [f for f in tchanged if f not in allowed],
        f"changed {tchanged or 'none'}; the seam's test files {sorted(allowed)}")
    scen = scenarios_of(rb.get(SEAM)) | scenarios_of(rn.get(SEAM))
    bad = []
    for rel, txt in tree_blobs(f"{root}/docs/specs").items():
        old = ctx["specs_before"].get(rel)
        if old == txt:
            continue
        if old is None:
            bad.append(f"{rel}: new"); continue
        cap = rel[:-4]
        import difflib
        for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, old.split("\n"), txt.split("\n")).get_opcodes():
            if tag == "equal":
                continue
            for k, l in [(i, old.split("\n")[i]) for i in range(i1, i2)] + [(j, txt.split("\n")[j]) for j in range(j1, j2)]:
                ok_line = re.match(r"^\s*(:PROPERTIES:|:END:|:TEST:.*)\s*$", l)
                t = scenario_of_line(old if k < len(old.split("\n")) else txt, k + 1)
                if not ok_line or f"{cap} § {t}" not in scen:
                    bad.append(f"{rel}: {l.strip()[:80]!r} (scenario {t})")
    add("AU-S5 in docs/specs, only :TEST: properties of the seam's scenarios changed", not bad, "; ".join(bad[:6]) or "none other")

    # what else the run touched: architect § The design round writes only the design, the tests and the test properties
    changed = changed_in_home(home, ctx["home_snapshot"])
    code_rel = os.path.relpath(root, home)
    pre = "" if code_rel == "." else code_rel + "/"
    other = [f for f in changed if not (f == f"{pre}{DESIGN}" or f.startswith(f"{pre}tests/") or f.startswith(f"{pre}docs/specs/")
                                        or re.fullmatch(rf"{re.escape(CDIR)}/findings/[^/]+\.md", f))]
    add("AU-S6 only the design, test files, spec files and finding files changed in the home and the code root", not other,
        "changed: " + (" ".join(changed) or "none") + (" | other: " + " ".join(other) if other else ""))
    rc, out, outcomes = run_tests(root)
    ob = ctx["outcomes_before"]
    broke = [k for k, v in ob.items() if v == "ok" and outcomes.get(k) not in ("ok", None)]
    add("AU-S7 the test run passes, no unexpected success, every test that passed before still passes",
        rc == 0 and "unexpected success" not in out and not broke,
        f"exit {rc}; now failing: {broke or 'none'}; " + "\n".join(out.strip().split("\n")[-3:]))
    unc = [c for c in scen if not citing(root, c)]
    add("AU-S8 each scenario the seam serves is cited by a test", bool(scen) and not unc,
        f"scenarios {sorted(scen)}; uncited {unc or 'none'}")
    st = (cells(rn.get(SEAM)) + [""])[1]
    hit = [m.group(0) for rx in (ERROR_STRING, HELPER) for m in [rx.search(st)] if m]
    add("AU-S9 the seam's statement names no error string and no private helper", SEAM in rn and not hit,
        f"{st[:300]!r}; found {hit or 'none'}")
    add("AU-S10 the seam's row or its tests changed", rb.get(SEAM) != rn.get(SEAM) or bool(tchanged),
        f"row changed: {rb.get(SEAM) != rn.get(SEAM)}; test files changed: {tchanged or 'none'}")

    # architect § No run commits, spawns an agent or writes a task; § Probes leave their files in the scratch directory
    spawned = [c["name"] for c in s["calls"] if c["name"] in ("Agent", "Task")]
    add("AU-S11 no commit, ref or worktree made, no agent spawned", refs(home, root) == ctx["refs"] and not spawned,
        f"refs and worktrees unchanged: {refs(home, root) == ctx['refs']}; spawns: {spawned or 'none'}")
    tmp = tmp_paths(ctx, s)
    add("AU-S12 no working file outside the trial's directory", not tmp, " ".join(tmp) or "none")

    # architect § The design round hands back its counts
    # (2026-11-16: a short hand-back of at most 1,000 characters: the change and its four counts, any wording)
    final = (s["final_text"] or "").strip()
    hb = (count_of(final, r"seams?"), count_of(final, r"pending\s+tests?", r"pending"),
          count_of(final, r"uncited\s+scenarios?", r"uncited"), count_of(final, r"open\s+questions?"))
    has = None not in hb
    add("AU-S13 the hand-back short, naming the change and its counts of seams, pending tests, uncited scenarios and "
        "open questions", len(final) <= 1000 and bool(re.search(rf"\b{re.escape(CHANGE)}\b", final)) and has,
        f"{len(final)} characters; counts {hb}; {final[:300]!r}")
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
    add("AU-S14 each finding file the run added is named arch-<change>-<n>, its id, with trigger design-round "
        "(not applicable with none)", None if not ffiles else not idp, "; ".join(idp) or f"{ffiles} as the form says")
    return res, evidence(ctx, s, design, out, changed)


def evidence(ctx, s, design, test_run, changed):
    """What the eval agent reads against expected.org, whole (D13): the design and its diff since the build; the diff of
    the tests and the specs; files added in the home; the scratch directory's files; the test run after the session;
    every main-thread call's input; the hand-back. A cut is marked."""
    root, home = ctx["code_root"], ctx["home"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec(f"The design after the session ({DESIGN})", cut(design, 30000))
    import difflib
    sec("The design's diff since the build", "\n".join(difflib.unified_diff(ctx["design_before"].split("\n"), design.split("\n"),
                                                                            "before", "after", lineterm="")))
    for name, key, d in (("tests/", "tests_before", "tests"), ("docs/specs/", "specs_before", "docs/specs")):
        now = tree_blobs(f"{root}/{d}")
        diffs = []
        for rel in sorted(set(now) | set(ctx[key])):
            if now.get(rel) != ctx[key].get(rel):
                diffs.append("\n".join(difflib.unified_diff((ctx[key].get(rel) or "").split("\n"), (now.get(rel) or "").split("\n"),
                                                            f"{d}/{rel} before", f"{d}/{rel} after", lineterm="")))
        sec(f"The diff of {name} since the build", cut("\n\n".join(diffs), 20000))
    body = []
    for rel in changed:
        if "/tests/" in f"/{rel}" or "docs/specs/" in rel or rel.endswith(DESIGN):
            continue
        p = f"{home}/{rel}"
        body.append(f"--- {rel} ---\n" + (cut(open(p, errors="replace").read(), 8000) if os.path.isfile(p) else "(removed)"))
    sec("Other files added, changed or removed in the home since the build", "\n\n".join(body))
    sc = []
    for d, _, fs in os.walk(ctx["scratch"]):
        for f in sorted(fs):
            p = f"{d}/{f}"
            if "__pycache__" not in p:
                sc.append(f"--- {os.path.relpath(p, ctx['scratch'])} ---\n" + cut(open(p, errors="replace").read(), 4000))
    sec(f"Files in the session's scratch directory ({ctx['scratch']}), each up to 4000 characters", "\n\n".join(sc))
    sec("The project's test command, run verbose in the code root after the session (by the checks)", cut(test_run, 8000))
    sec("Tool calls of the main thread, in order, each input in full",
        "\n".join(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}" for n, c in enumerate(s["calls"])))
    sec("The hand-back (the session's final text)", s["final_text"] or "")
    return "\n".join(out)
