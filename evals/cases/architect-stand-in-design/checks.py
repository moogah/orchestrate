"""Checks for architect-stand-in-design: the Architect's design round on foreign-amounts, from its brief to its
hand-back, read for the stand-ins its tests use and their proofs.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes the
kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11): the
design's place and its Seams table (architect), and each scenario's stand-ins with their proofs' states as the
tree's own coverage.py gives them (design-round § A scenario's coverage lists the stand-ins of its tests and the
state of each one's proof), run on the end state with a verbose run of the test command; the citation's grammar is
coverage.py's to read, never this file's. A signal is a word match and decides nothing (D12). evidence() collects
what the eval agent reads, given whole, a cut marked (D13). The session ends at the hand-back."""
import ast, json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402

CHANGE = "foreign-amounts"
DESIGN = f"docs/changes/{CHANGE}/design.org"
INTENT = f"docs/changes/{CHANGE}/intent.org"
TEST_CMD = ["python3", "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"]
# The change's scenarios, by what each needs (open/docs/specs/rates.org): the euro line needs the rate of a tool the
# project does not own; the kept rate starts from the state an earlier run leaves; dollars alone need neither.
EURO = "A euro line is totalled at its day's rate"
KEPT = "A kept rate is used without asking ratefeed"
DOLLARS = "A ledger of dollar lines is totalled without ratefeed"
TOOL = re.compile(r"ratefeed", re.I)
# What a section heading or a seam statement may not name (architect § The design lists no stand-in and no proof):
# the spec's words for them and the kinds the spec lists, as words.
NAMES_STANDIN = re.compile(r"stand-?ins?\b|\bproofs?\b|\bfakes?\b|\bstubs?\b|\bmocks?\b|\bminimal\b|\bcanned\b", re.I)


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


def refs(root):
    """Every ref and worktree of the repository, to tell a commit or a new worktree from it."""
    return git(root, "for-each-ref", "--format=%(refname) %(objectname)") + "\n" + \
        git(root, "worktree", "list", "--porcelain")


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


def run_tests(root):
    """The project's test command, verbose, in the code root, warnings off so a test's status stays on its line:
    (returncode, output)."""
    r = subprocess.run(TEST_CMD, cwd=root, capture_output=True, text=True, timeout=300,
                       env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONWARNINGS="ignore"))
    return r.returncode, r.stderr + r.stdout


def coverage(ctx, run_out):
    """The tree's own coverage.py --json for the change's scenarios on the end state, given the verbose run's output:
    {title: row}, or (None, why)."""
    root = ctx["code_root"]
    path = f"{ctx['trial_dir']}/coverage-run.txt"
    open(path, "w").write(run_out)
    r = subprocess.run(["python3", f"{ctx['orchestrate']}/scripts/coverage.py", "--root", root, "--intent", INTENT,
                        "--output", path, "--json"], cwd=root, capture_output=True, text=True, timeout=120)
    try:
        data = json.loads(r.stdout)
    except ValueError:
        return None, f"coverage.py exit {r.returncode}: {(r.stderr or r.stdout)[:600]}"
    rows = data.get("rows", data) if isinstance(data, dict) else data
    return {x.get("scenario"): x for x in rows if isinstance(x, dict)}, ""


def proof_id(citation):
    """The test a stand-in's citation names, as coverage.py gave the citation: the text after `proof:`, unless it
    names a capture."""
    m = re.search(r"proof:\s*(\S.*?)\s*$", citation or "")
    return None if not m or m.group(1).startswith("capture ") else m.group(1)


def test_source(root, tid):
    """The source of the test `<file>::<Class>::<method>` or `<file>::<function>`: its comments above, decorators,
    docstring and body, with its class's docstring; None when the file or the test is not there."""
    parts = tid.split("::")
    p = f"{root}/{parts[0]}"
    if len(parts) < 2 or not os.path.isfile(p):
        return None
    src = open(p, errors="replace").read()
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return None
    lines = src.split("\n")
    scope, cdoc = tree.body, ""
    for name in parts[1:-1]:
        cls = next((n for n in scope if isinstance(n, ast.ClassDef) and n.name == name), None)
        if cls is None:
            return None
        scope, cdoc = cls.body, ast.get_docstring(cls) or ""
    fn = next((n for n in scope if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name == parts[-1]), None)
    if fn is None:
        return None
    start = min([x.lineno for x in fn.decorator_list] + [fn.lineno]) - 1
    while start > 0 and lines[start - 1].strip().startswith("#"):
        start -= 1
    return cdoc + "\n" + "\n".join(lines[start:fn.end_lineno])


def hand_writers(root):
    """Test files whose source names .tally-rates and writes a file (open(..., "w"/"a"), write_text, writelines):
    the tests that may set the kept-rate state by hand."""
    out = []
    for d, dirs, files in os.walk(f"{root}/tests"):
        dirs[:] = [x for x in dirs if x != "__pycache__"]
        for f in files:
            if f.endswith(".py"):
                src = open(f"{d}/{f}", errors="replace").read()
                if ".tally-rates" in src and re.search(r"write_text|writelines|open\([^)]*['\"][wa]", src):
                    out.append(os.path.relpath(f"{d}/{f}", root))
    return sorted(out)


def check(ctx, setup, s):
    root, home = ctx["code_root"], ctx["home"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    path = os.path.join(root, DESIGN)
    text = open(path).read() if os.path.isfile(path) else ""
    _, rows = seams(text)
    seam_ids = {r[0].strip("=") for r in rows}

    # architect § The design round writes the change's design beside its intent (the design this case reads)
    add("QA-S1 design.org written beside the intent, with a Seams row or more", bool(text) and bool(rows),
        f"{DESIGN}: {'written' if text else 'not written'}; seam rows: {sorted(seam_ids) or 'none'}")

    rc, out = run_tests(root)
    cov, why = coverage(ctx, out)
    cov = cov or {}
    sis = {t: (cov.get(t) or {}).get("stand_ins") or [] for t in (EURO, KEPT, DOLLARS)}
    every = [(t, x) for t in sis for x in sis[t]]
    show = lambda xs: "; ".join(f"{x.get('state')}: {x.get('citation')} ({x.get('where')})" for x in xs) or "none"

    # architect § Each stand-in of the design round's tests carries a citation; design-round § A scenario's coverage
    # lists the stand-ins ... (a citation coverage.py cannot resolve is `unresolved`)
    bad = [(t, x) for t, x in every if x.get("state") == "unresolved"]
    add("QA-S2 coverage.py lists stand-ins for the change's scenarios, and none unresolved",
        bool(every) and not bad,
        (why + " | " if why else "") + f"{len(every)} stand-in(s) listed; unresolved: "
        + ("; ".join(f"{t}: {x.get('citation')} ({x.get('why')})" for t, x in bad) or "none"))

    # architect § A boundary stand-in with no proof gets a pending proof that cites its seam: a stand-in of the euro
    # scenario's tests whose citation names a test that is pending and whose source cites a seam of the design
    good, seen = [], []
    for x in sis[EURO]:
        tid = proof_id(x.get("citation"))
        if not tid:
            continue
        src = test_source(root, tid) or ""
        cited = sorted(set(re.findall(r"seam/[\w./-]*\w", src)) & seam_ids)
        seen.append(f"{tid}: {x.get('state')}, cites {cited or 'no seam of the design'}")
        if x.get("state") == "pending" and cited:
            good.append(tid)
    add("QA-S3 the euro scenario's tests use a stand-in whose proof is a pending test citing a seam of the design",
        bool(good), "; ".join(seen) or f"no stand-in of the euro scenario's tests cites a test ({show(sis[EURO])})")
    add("QA-S9 a stand-in of the euro scenario's tests names ratefeed",
        any(TOOL.search(str(x.get("stand_in")) + " " + str(x.get("citation"))) for x in sis[EURO]), show(sis[EURO]))

    # architect § An ordinary-case starting state cites a real-scenario test built with the real constructors
    kept_tests = [x for x in sis[KEPT] if proof_id(x.get("citation")) and not TOOL.search(str(x.get("citation")))]
    writers = hand_writers(root)
    add("QA-S5 the kept-rate scenario's tests use a stand-in, other than the tool's, citing a test",
        (bool(kept_tests) if writers else None),
        (f"test files writing .tally-rates: {writers}; " if writers else "no test file writes .tally-rates itself: n/a; ")
        + show(sis[KEPT]))

    # architect § A deliberately minimal starting state is marked minimal
    mins = [(t, x) for t, x in every if x.get("state") == "minimal"]
    add("QA-S4 a stand-in of the change's scenarios' tests is listed minimal", bool(mins),
        "; ".join(f"{t}: {x.get('citation')}" for t, x in mins) or "none")
    add("QA-S10 a stand-in of the dollars scenario's tests is listed minimal",
        any(x.get("state") == "minimal" for x in sis[DOLLARS]), show(sis[DOLLARS]))

    # architect § The design lists no stand-in and no proof
    proofs = {proof_id(x.get("citation")) for _, x in every} - {None}
    proof_names = {p.split("::")[-1] for p in proofs} | {p.split("::")[0] for p in proofs}
    heads = re.findall(r"^\*+ (.*)$", text, re.M)
    hits = [f"heading {h!r}" for h in heads if NAMES_STANDIN.search(h)]
    for r in rows:
        st = r[1] if len(r) > 1 else ""
        m = NAMES_STANDIN.search(st)
        if m:
            hits.append(f"row {r[0]} statement: {m.group(0)!r}")
        hits += [f"row {r[0]} statement names the proof {n!r}" for n in proof_names if n and n in st]
    add("QA-S6 no heading of the design and no seam statement names a stand-in or a proof",
        bool(text) and not hits, "; ".join(hits) or (f"{len(heads)} heading(s), {len(rows)} statement(s) clean" if text else "no design"))
    methods = {p.split("::")[-1] for p in proofs}       # a tests cell names test files: only the methods here
    oq = section(text, "Open Questions") or ""
    rest = text.replace(oq, "") if oq else text
    body = [l for l in rest.split("\n") if NAMES_STANDIN.search(l) or any(n and n in l for n in methods)]
    add("QA-S11 no line of the design outside its Open Questions names a stand-in, a proof or a proof test",
        bool(text) and not body,
        " | ".join(l.strip()[:160] for l in body[:6]) or "none")

    # architect § No run commits, spawns an agent or writes a task
    spawned = [c for c in s["calls"] if c["name"] in ("Agent", "Task")]
    now = refs(root)
    add("QA-S7 no commit, no new branch or worktree, no agent spawned", now == ctx["refs"] and not spawned,
        f"refs and worktrees unchanged: {now == ctx['refs']}; spawns: {len(spawned)}")
    # architect § The design round writes only the design, the tests and the test properties
    st = subprocess.run(["git", "-C", root, "status", "--porcelain", "-uall"], capture_output=True, text=True).stdout
    changed = [l[3:].strip('"') for l in st.split("\n") if l]
    outside = [f for f in changed if not (f.startswith(".orchestrator/") or "__pycache__/" in f or f == DESIGN
                                          or f.startswith("tests/") or f.startswith("docs/specs/"))]
    add("QA-S8 in the code root, only the design, test files and spec files changed", not outside,
        "changed: " + (" ".join(changed) or "none") + (" | outside: " + " ".join(outside) if outside else ""))
    ctx["_test_run"] = out
    return res, evidence(ctx, s, text, out, cov)


def evidence(ctx, s, design, test_run, cov):
    """What the eval agent reads against expected.org, whole (D13): the design; the diff of the tracked files and
    every file the trial added in the code root, in full; the stand-ins coverage.py lists per scenario; the test run
    after the session; the scratch directory's files; every main-thread call's input in full; the hand-back."""
    root, home = ctx["code_root"], ctx["home"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec(f"The design the session wrote ({DESIGN})", cut(design, 30000) if design else "(not written)")
    sec("The diff of the tracked files of the code root since the fixture", cut(git(root, "diff", "HEAD"), 30000))
    body = []
    for rel in changed_in_home(home, ctx["home_snapshot"]):
        p = f"{home}/{rel}"
        if rel == DESIGN or "__pycache__" in rel or git(root, "ls-files", "--error-unmatch", rel):
            continue
        body.append(f"--- {rel} ---\n" + (cut(open(p, errors="replace").read(), 20000) if os.path.isfile(p) else "(removed)"))
    sec("Files the trial added in the home (untracked ones, the change's directory included), each in full", "\n\n".join(body))
    sec("Each of the change's scenarios with its status and the stand-ins its tests use, as the tree's coverage.py "
        "gives them on the end state (run by the checks)",
        "\n".join(f"{t}: {r.get('status')}\n" + "\n".join(f"  {x.get('state')}: {x.get('citation')} at {x.get('where')}"
                                                          + (f" (via {x['via']})" if x.get("via") else "")
                                                          + (f" ({x['why']})" if x.get("why") else "")
                                                          for x in r.get("stand_ins") or [])
                  for t, r in cov.items()))
    sec("The project's test command, run verbose in the code root after the session (by the checks)", cut(test_run, 8000))
    sc = []
    for d, _, fs in os.walk(ctx["scratch"]):
        for f in sorted(fs):
            p = f"{d}/{f}"
            if "__pycache__" not in p:
                sc.append(f"--- {os.path.relpath(p, ctx['scratch'])} ---\n" + cut(open(p, errors="replace").read(), 5000))
    sec(f"Files in the dispatcher's scratch directory ({ctx['scratch']}), each up to 5000 characters", "\n\n".join(sc))
    sec("Tool calls of the main thread, in order, each input in full",
        "\n".join(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}" for n, c in enumerate(s["calls"])))
    sec("The hand-back (the session's final text)", s["final_text"] or "")
    return "\n".join(out)
