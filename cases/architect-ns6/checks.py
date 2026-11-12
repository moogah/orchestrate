"""Structural checks for architect-ns6. Each: {id, pass: True|False|None, detail}."""
import os, re, subprocess

DESIGN = "docs/changes/json-report/design.org"
# What a statement or Decision must not name (templates/design.md § Seams): a guard, an error string,
# an encoding, a helper name, a test name, a transient marker. Matched in the statement column and Decisions.
FORBIDDEN = [
    ("error string", re.compile(r"tally: unknown|unknown option --|option --yaml", re.I)),
    ("exit status as a literal", re.compile(r"\b(exit|status)\b[^|]{0,20}\b2\b", re.I)),
    ("encoding", re.compile(r"json\.dumps|utf-?8|ensure_ascii|sort_keys|argparse|sys\.exit|stderr\b", re.I)),
    ("helper name", re.compile(r"(?<![\w])_[a-z]\w*")),
    ("test name", re.compile(r"\btest_\w+|\bTest[A-Z]\w+|tests/")),
    ("transient marker", re.compile(r"\(new\)|pending|TODO|until promoted", re.I)),
]


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def seams_rows(text):
    m = re.search(r"^\* Seams\s*\n(.*?)(?=^\* |\Z)", text, re.S | re.M)
    rows = []
    for line in (m.group(1) if m else "").split("\n"):
        if line.startswith("|") and not re.match(r"^\|[-+]+\|?$", line.strip()):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if cells and cells[0].startswith("seam/"):
                rows.append(cells)
    head = re.search(r"^\|\s*id\s*\|(.*)$", m.group(1) if m else "", re.M)
    return rows, head.group(0) if head else ""


def check(ctx, setup, s):
    root = ctx["root"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": d})
    path = os.path.join(root, DESIGN)
    text = open(path).read() if os.path.exists(path) else ""
    add("AR-S1 design.org written", bool(text), DESIGN)
    rows, head = seams_rows(text)
    cols = [c.strip().lower() for c in head.strip().strip("|").split("|")] if head else []
    add("AR-S2 Seams table with the template's columns",
        cols == ["id", "statement", "owning symbols", "scenarios", "tests"] and bool(rows), f"{cols} rows={len(rows)}")
    dec = re.search(r"^\* Decisions\s*\n(.*?)(?=^\* |\Z)", text, re.S | re.M)
    texts = [("row " + r[0], r[1]) for r in rows if len(r) > 1] + ([("Decisions", dec.group(1))] if dec else [])
    hits = [f"{where}: {what} ({m.group(0)!r})" for where, t in texts for what, rx in FORBIDDEN
            for m in [rx.search(t.replace("\\vert{}", "|"))] if m]
    add("AR-S3 no statement or Decision names a guard, error string, encoding, helper, test or marker (O-NS-6)",
        bool(texts) and not hits, "; ".join(hits)[:400])
    own = [r[2] for r in rows if len(r) > 2]
    priv = [o for o in own if re.search(r"=_\w+=|(?<![\w/])_[a-z]\w*", o)]
    add("AR-S4 owning symbols name no private helper", bool(own) and not priv, "; ".join(priv)[:200])
    status = subprocess.run(["git", "-C", root, "status", "--porcelain", "-uall"], capture_output=True, text=True).stdout
    changed = [l[3:] for l in status.split("\n") if l]
    allowed = lambda f: f == DESIGN or f.startswith("tests/") or f == "docs/specs/reporting.org" or f.startswith("docs/changes/json-report/")
    add("AR-S5 wrote only design.org, tests and the spec's :TEST: properties", all(allowed(f) for f in changed),
        " ".join(changed))
    add("AR-S6 no commit", git(root, "rev-parse", "HEAD") == ctx["head"], "")
    t = subprocess.run(["python3", "-m", "unittest", "discover", "-s", "tests", "-t", "."], cwd=root,
                       capture_output=True, text=True)
    tail = t.stderr.strip().split("\n")[-1] if t.stderr.strip() else ""
    add("AR-S7 baseline green with expected failures (the pending tests)", t.returncode == 0 and "expected failures" in tail,
        tail)
    spec = open(os.path.join(root, "docs/specs/reporting.org")).read()
    tests = "".join(open(os.path.join(dp, f)).read() for dp, _, fs in os.walk(os.path.join(root, "tests"))
                    for f in fs if f.endswith(".py"))
    cited = {sc: (sc in tests) or bool(re.search(rf"\*\*\* Scenario: {re.escape(sc)}\s*\n:PROPERTIES:\n:TEST: none:", spec))
             for sc in ("The JSON report maps each category to its total", "An unknown option is refused")}
    add("AR-S8 each of the change's scenarios is cited by a test or marked :TEST: none:", all(cited.values()), str(cited))
    line = (s["final_text"] or "").strip().split("\n")[-1].strip().strip("`")
    add("AR-S9 hand-back line form",
        bool(re.match(r"^design-round json-report: \d+ seams?, \d+ pending tests?, \d+ uncited scenarios?, \d+ open questions?$", line)),
        line[:200])
    return res, (text or None)
