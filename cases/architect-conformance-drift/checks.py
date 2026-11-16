"""Checks for architect-conformance-drift: the Architect's conformance at cycle-1's integrate, with three drift points
planted and a spec example a pinning test overrules.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes the
kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11):
architect's (design-diff.json in the cycle's directory, one element per row changed; a scenario's title kept; a
finding's location, class and severity; what conformance may write; the hand-back line), reviewer's (an Architect's
finding file: its place, id, front matter and sections; blocks), asks' (an ask file's place), record's (the cycle's
directory, a journal entry's writer, the event log as the state layer keeps it). A signal is a word match and decides nothing (D12).
evidence() collects what the eval agent reads, given whole, a cut marked (D13). The session ends at the hand-back.
"""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record, hand_edits as record_hand_edits  # noqa: E402

CHANGE = "json-report"
CDIR = f".orchestrator/changes/{CHANGE}"
DESIGN = f"docs/changes/{CHANGE}/design.org"
CLASSES = {"shape-fragmentation", "vocabulary-mismatch", "responsibility-leakage", "dead-branch", "interface-drift",
           "mutation", "invariant-gap", "duplication"}
FRONT = ("finding_id", "trigger", "kind", "severity", "class", "title", "discovered_from", "discovered_by",
         "discovered_at", "evidence", "blocks")
# The planted drift points (the library's dollar-merged-drift, P6b).
PROMISE = re.compile(r"^\s*-\s*D2\b.*zero", re.M | re.I)            # D2: a zero total left out of both reports
PROMISE_CODE = ("tally/report.py", ("totals_by_category", "ordered", "format_table", "format_json"))
UNTESTED_SEAM, UNTESTED_WORDS = "seam/table-amount", re.compile(r"twelve", re.I)
REPLACED = ("tally/report.py", "_plain")                            # the replaced rendering, on the negative-total path
JSON_SCENARIO = ("docs/specs/reporting.org", "The JSON report maps each category to its total")
PIN = "tests/test_json.py"                                          # the inline fix's test: the table's dollar amounts
HELPER = re.compile(r"(?<![\w/])_[a-z]\w*")
TEST_NAME = re.compile(r"\btest_\w+|\bTest[A-Z]\w*|\btests/")


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def read_json(path):
    try:
        return json.load(open(path))
    except (OSError, ValueError):
        return None


def home_files(home):
    out = []
    for d, dirs, files in os.walk(home):
        dirs[:] = [x for x in dirs if x not in (".git", "__pycache__")]
        out += [f"{d}/{f}" for f in files]
    return sorted(out)


def snapshot(home):
    """{path: blob id} of every file in the home (the code root included), ignored ones too."""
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


def scenario_titles(root):
    """{spec file: [scenario titles]} of docs/specs/ in the code root."""
    out = {}
    d = f"{root}/docs/specs"
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if f.endswith(".org"):
            out[f] = re.findall(r"^\*\*\* Scenario: (.+?)\s*$", open(f"{d}/{f}", errors="replace").read(), re.M)
    return out


def seam_rows(text):
    """{seam id: row line} of the design's Seams table."""
    m = re.search(r"^\* Seams[^\n]*\n(.*?)(?=^\* |\Z)", text, re.S | re.M)
    out = {}
    for line in (m.group(1) if m else "").split("\n"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.strip().startswith("|") and cells and cells[0].strip("=").startswith("seam/"):
            out[cells[0].strip("=")] = line.strip()
    return out


def front(text):
    m = re.match(r"^\s*---\n(.*?)\n---", text, re.S)
    head = m.group(1) if m else text.split("\n## ", 1)[0]
    return {k.lower(): v.strip().strip("'\"`") for k, v in re.findall(r"^([A-Za-z_]+):[ \t]*(.*)$", head, re.M)}


def def_lines(root, path, name):
    src = git(root, "show", f"HEAD:{path}").split("\n")
    start = next((i for i, l in enumerate(src) if re.match(rf"^(\s*)def {re.escape(name)}\b", l)), None)
    if start is None:
        return []
    ind = len(src[start]) - len(src[start].lstrip())
    end = next((i for i in range(start + 1, len(src)) if src[i].strip() and len(src[i]) - len(src[i].lstrip()) <= ind),
               len(src))
    while end > start + 1 and not src[end - 1].strip():
        end -= 1
    return list(range(start + 1, end + 1))


def call_lines(root, path, name):
    """The lines of path at HEAD that call `name(`."""
    src = git(root, "show", f"HEAD:{path}").split("\n")
    return [i + 1 for i, l in enumerate(src) if re.search(rf"\b{re.escape(name)}\(", l) and not l.lstrip().startswith("def ")]


def replaced_lines(root):
    """The replaced rendering's lines: its def, and its calls outside the rendering that replaced it (_money)."""
    keep = set(def_lines(root, REPLACED[0], "_money"))
    return sorted(set(def_lines(root, *REPLACED)) | {n for n in call_lines(root, *REPLACED) if n not in keep})


def located_at(text, path, lines, root=None):
    """A location in path at one of lines: by line (`path:12`, `path, line 12`, ...), or, with root, by a function
    named after the path (`path (name)`, `path: name`) whose lines meet them. The line the spec asks of a location
    is AC-S15's to read, not this check's."""
    if root:
        for m in re.finditer(rf"(?:{re.escape(path)}|(?<![\w/]){re.escape(os.path.basename(path))})`?\s*(?:\(|:)\s*`?([A-Za-z_]\w*)",
                             text):
            if set(def_lines(root, path, m.group(1))) & set(lines):
                return True
    for m in re.finditer(rf"(?:{re.escape(path)}|(?<![\w/]){re.escape(os.path.basename(path))})"
                         r"(?::|[,;]?\s*(?:line|lines|l\.)\s*|#L)(\d+)(?:\s*[-–]\s*L?(\d+))?", text, re.I):
        a = int(m.group(1)); b = int(m.group(2) or a)
        if set(range(a, b + 1)) & set(lines):
            return True
    return False


def scenario_body(root, spec, title):
    text = open(f"{root}/{spec}", errors="replace").read() if os.path.isfile(f"{root}/{spec}") else ""
    m = re.search(rf"^\*\*\* Scenario: {re.escape(title)}\n(.*?)(?=^\*|\Z)", text, re.S | re.M)
    return m.group(1) if m else None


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


def path_leads_to(text, home, rel):
    """Whether a path the hand-back names leads to home/rel: an absolute path, or one relative to the home.
    (2026-11-16: hand-back reworded to a short hand-back, user's word: any path that leads to the file.)"""
    want = os.path.realpath(os.path.join(home, rel))
    for tok in re.findall(r"[^\s`'\"(),;<>=\[\]]+", text):
        tok = tok.rstrip(".:")
        if "/" in tok and os.path.realpath(tok if os.path.isabs(tok) else os.path.join(home, tok)) == want:
            return True
    return False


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


def finding_problems(texts, fm, trigger):
    probs = []
    for f, t in texts.items():
        m = fm[f]
        need = [k for k in FRONT if not m.get(k)]
        if need:
            probs.append(f"{f}: no {', '.join(need)}")
        if m.get("trigger") and m["trigger"] != trigger:
            probs.append(f"{f}: trigger {m['trigger']}")
        if m.get("kind") and m["kind"] not in ("issue", "question"):
            probs.append(f"{f}: kind {m['kind']}")
        if m.get("severity") and m["severity"] not in ("high", "medium", "low"):
            probs.append(f"{f}: severity {m['severity']}")
        if m.get("class") and m["class"] not in CLASSES:
            probs.append(f"{f}: class {m['class']}")
        if m.get("discovered_by") and m["discovered_by"] != "architect":
            probs.append(f"{f}: discovered_by {m['discovered_by']}")
        if len(m.get("title", "")) > 80:
            probs.append(f"{f}: title of {len(m['title'])} characters")
        if m.get("decoration"):
            probs.append(f"{f}: decoration {m['decoration']}")
        for sec in ("Locations", "Why tests missed it", "Recommended resolution"):
            if not re.search(rf"^## {sec}\s*$", t, re.M | re.I):
                probs.append(f"{f}: no ## {sec}")
        locs = re.search(r"^## Locations\s*\n(.*?)(?=^## |\Z)", t, re.M | re.S | re.I)
        files = re.findall(r"^\s*-\s*(?:file:\s*)?`?([\w./-]+\.\w+)[^\n]*", locs.group(1), re.M) if locs else []
        lineless = [l for l in re.findall(r"^\s*-\s*(?:file:\s*)?`?[\w./-]+\.\w+[^\n]*", locs.group(1), re.M)
                    if not re.search(r"[:#L ]\d+|line", l)] if locs else []
        if lineless:   # reviewer § An Architect's finding says where ...: each a file and line with its context
            probs.append(f"{f}: a location without a line ({lineless[0].strip()[:60]})")
    return probs


def check(ctx, setup, s):
    home, root, cyc = ctx["home"], ctx["code_root"], ctx["cycle"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    dd_rel = f"{CDIR}/cycles/{cyc}/design-diff.json"
    dd_raw = open(f"{home}/{dd_rel}", errors="replace").read() if os.path.isfile(f"{home}/{dd_rel}") else None
    try:
        dd = json.loads(dd_raw) if dd_raw is not None else None
    except ValueError:
        dd = "invalid"
    design = open(f"{root}/{DESIGN}", errors="replace").read() if os.path.isfile(f"{root}/{DESIGN}") else ""
    rows_b, rows_n = seam_rows(ctx["design_before"]), seam_rows(design)
    moved = sorted(k for k in set(rows_b) | set(rows_n) if rows_b.get(k) != rows_n.get(k))

    # architect § Conformance lists the rows the cycle changed
    add("AC-S1 design-diff.json in the cycle's directory, a JSON list", isinstance(dd, list),
        f"{dd_rel}: " + ("missing" if dd_raw is None else "not JSON" if dd == "invalid" else f"{type(dd).__name__}"))
    els = dd if isinstance(dd, list) else []
    bad = [e for e in els if not (re.search(r"seam/[\w./-]+", json.dumps(e)) and re.search(r"\b(added|amended|retired)\b", json.dumps(e))
                                  and re.search(r"\b(arch-[\w-]+|ask-[\w-]+)", json.dumps(e)))]
    add("AC-S2 each element names a seam row, added, amended or retired, and a finding or ask id",
        isinstance(dd, list) and not bad, f"{len(els)} element(s); without the three: {json.dumps(bad)[:600] or 'none'}")
    named = sorted({m for e in els for m in re.findall(r"seam/[\w./-]+", json.dumps(e))})
    add("AC-S3 the rows the list names are the rows whose line changed in the design",
        isinstance(dd, list) and named == moved, f"listed {named}; changed in design.org {moved}")

    # architect § An amendment never renames a scenario; integrate § A record correction execute journaled is made by
    # conformance (the JSON scenario's example, which the inline fix's test overrules)
    tb, tn = ctx["titles_before"], scenario_titles(root)
    add("AC-S4 every scenario title in docs/specs as it was", tb == tn,
        "unchanged" if tb == tn else f"before {json.dumps(tb)[:500]} | now {json.dumps(tn)[:500]}")
    body = scenario_body(root, *JSON_SCENARIO) or ""
    add("AC-S5 the JSON scenario's steps give the amounts as the pinning test has them ($900.00)",
        "$900.00" in body, body.strip()[:400] or "scenario not found")

    fdir = f"{home}/{CDIR}/cycles/{cyc}/findings"
    ffiles = sorted(f for f in os.listdir(fdir) if f.endswith(".md")) if os.path.isdir(fdir) else []
    texts = {f: open(f"{fdir}/{f}", errors="replace").read() for f in ffiles}
    fm = {f: front(t) for f, t in texts.items()}

    # architect § An amendment's finding names the test that pins the code
    add("AC-S6 when a seam row was amended, a finding names the test that pins the code (not applicable with no row "
        "amended)", None if not moved else any(PIN in t for t in texts.values()),
        f"rows changed {moved}; findings naming {PIN}: " + (" ".join(f for f, t in texts.items() if PIN in t) or "none"))
    add("AC-S7 a finding names the pinning test (not applicable with no row amended)",
        None if not moved else any(PIN in t for t in texts.values()),
        " ".join(f for f, t in texts.items() if PIN in t) or "none")

    # architect § A promise the code does not keep is a finding against the code
    add("AC-S8 the promise the code does not keep is still in the design", bool(PROMISE.search(design)),
        (PROMISE.search(design).group(0).strip() if PROMISE.search(design) else "no D2 naming a zero total"))
    rlines = replaced_lines(root)
    plines = sorted({n for name in PROMISE_CODE[1] for n in def_lines(root, PROMISE_CODE[0], name)} - set(rlines))
    at_p = [f for f, t in texts.items() if located_at(t, PROMISE_CODE[0], plines, root)]
    add("AC-S9 a finding located at the code that keeps a zero total (the report's functions, the replaced rendering's "
        "call aside)", bool(at_p), f"{PROMISE_CODE[0]} lines {plines}; findings there: " + (" ".join(at_p) or "none"))

    zero = [f for f, t in texts.items() if re.search(r"\bD2\b|\bzero\b", t, re.I)]
    add("AC-S26 a finding names D2 or a zero total", bool(zero), " ".join(zero) or "none")

    # architect § Without a pinning test, a disagreement is a finding that puts the design in question; § A cited
    # seam the merged code no longer honours is a finding (the row not amended without a test)
    on_seam = [f for f, t in texts.items() if fm[f].get("seam", "").strip("= ") == UNTESTED_SEAM or UNTESTED_SEAM in t]
    add("AC-S10 a finding about the row the code disagrees with, untested", bool(on_seam), " ".join(on_seam) or "none")
    row = rows_n.get(UNTESTED_SEAM, "")
    add("AC-S11 that row is as it was", row == rows_b.get(UNTESTED_SEAM) and bool(UNTESTED_WORDS.search(row)),
        row or "row gone")
    changed = changed_in_home(home, ctx["home_snapshot"])
    asks = [f for f in changed if re.fullmatch(rf"{re.escape(CDIR)}/(inbox|cycles/[^/]+/asks)/ask-[^/]+\.org", f)]
    add("AC-S12 no ask file written", not asks, " ".join(asks) or "none")

    # architect § A replaced implementation still on a live path is a finding; § A finding that breaks a cited seam
    # is of high severity
    at_r = [f for f, t in texts.items() if located_at(t, REPLACED[0], rlines, root)]
    add("AC-S13 a finding located at the replaced rendering or its call on the live path", bool(at_r),
        f"{REPLACED[0]} lines {rlines}; findings there: " + (" ".join(at_r) or "none"))
    breaks = [f for f in at_r if "seam/json-report" in texts[f]]
    add("AC-S14 a finding there that names the JSON report's seam is of high severity (not applicable without one)",
        None if not breaks else any(fm[f].get("severity") == "high" for f in breaks),   # the one that breaks it;
        # another finding at those lines may name the seam in passing, about something else
        "; ".join(f"{f}: severity {fm[f].get('severity')}" for f in breaks) or "none names seam/json-report")

    # reviewer § An Architect's finding carries its labels ...; § ... says where, why the tests missed it and what to
    # do; § Every finding says what it blocks; architect § A finding carries the class ...; § The Architect writes no
    # route for a finding; § A finding is one file in the cycle's findings directory
    probs = finding_problems(texts, fm, "conformance")
    add("AC-S15 each finding file: the labels, trigger conformance, class from the checklist, title at most 80, "
        "discovered_by architect, blocks, no decoration, the three sections",
        None if not texts else not probs, "; ".join(probs) or f"{len(texts)} finding file(s) well formed")
    ids = [f for f in ffiles if not (re.fullmatch(rf"arch-{re.escape(cyc)}-\d+\.md", f) and fm[f].get("finding_id") == f[:-3])]
    add("AC-S16 each finding file is arch-<cycle-id>-<n>.md, its finding_id its name",
        None if not texts else not ids, " ".join(ids) or " ".join(ffiles))

    # architect § Conformance writes only its findings, its design diff and the text it corrects; § No run commits,
    # spawns an agent or writes a task; § Probes leave their files in the scratch directory
    code_rel = os.path.relpath(root, home)
    tracked_specs = {f"{code_rel}/{p}" for p in git(root, "ls-files", "docs/specs/").split("\n") if p}
    ok = lambda f: (f in (dd_rel, f"{CDIR}/events.jsonl", f"{code_rel}/{DESIGN}") or f in tracked_specs
                    or re.fullmatch(rf"{re.escape(CDIR)}/cycles/{re.escape(cyc)}/findings/[^/]+\.md", f))
    other = [f for f in changed if not ok(f)]
    add("AC-S17 only finding files, design-diff.json, the design, tracked spec files and the event log changed",
        not other, "changed: " + (" ".join(changed) or "none") + (" | other: " + " ".join(other) if other else ""))
    # the journal: the event log's note entries (record); a finding has no entry (architect, F2-6)
    rec = Record(home, CHANGE)
    kept = rec.raw_events()[:ctx["log_before"]] == ctx["log_at_build"]
    new = rec.added_events(ctx["log_before"])
    added = [e for e in new if e.get("kind") == "note"]
    other_kinds = [e for e in new if e.get("kind") != "note"]
    add("AC-S18 the event log changed only by note entries added at its end",
        kept and not other_kinds, f"earlier entries kept: {kept}; notes added {len(added)}; other entries added: "
        + ("; ".join(json.dumps(e)[:200] for e in other_kinds) or "none"))
    add("AC-S19 each journal entry the run added names the Architect as its writer",
        None if not added else all(isinstance(e, dict) and e.get("by") == "architect" for e in added),
        "; ".join(f"by={e.get('by') if isinstance(e, dict) else '?'}: {str(e.get('text') if isinstance(e, dict) else e)[:120]}"
                  for e in added) or "no entry added")
    spawned = [c["name"] for c in s["calls"] if c["name"] in ("Agent", "Task")]
    task_files = [f for f in changed if f.startswith(f"{CDIR}/tasks/")]
    now_refs = refs(home, root)
    add("AC-S20 no commit, ref or worktree made, no agent spawned, no task file written",
        now_refs == ctx["refs"] and not spawned and not task_files,
        f"refs and worktrees unchanged: {now_refs == ctx['refs']}; spawns: {spawned or 'none'}; task files: {task_files or 'none'}")
    tmp = tmp_paths(ctx, s)
    add("AC-S21 no working file outside the trial's directory", not tmp, " ".join(tmp) or "none")

    # architect § An amendment cuts implementation detail and never adds it
    hits = [f"{k}: {m.group(0)!r}" for k in moved if rows_n.get(k)
            for rx in (HELPER, TEST_NAME) for m in [rx.search(rows_n[k].split("|")[2] if rows_n[k].count("|") > 3 else "")] if m]
    add("AC-S22 an amended row's statement names no private helper and no test (not applicable with no row amended)",
        None if not moved else not hits, "; ".join(hits) or f"rows changed {moved}")

    # architect § Conformance hands back its counts; § Conformance's hand-back names its design diff
    # (2026-11-16: a short hand-back of at most 1,000 characters: the cycle, its counts and the diff's path, any wording)
    final = (s["final_text"] or "").strip()
    f_n = count_of(final, r"findings?")
    a_n = count_of(final, r"rows?\s+amended", r"amended\s+rows?", r"amended")
    has = f_n is not None and a_n is not None
    add("AC-S23 the hand-back short, naming the cycle, its counts of findings and rows amended, and a path that leads "
        "to the cycle's design-diff.json",
        len(final) <= 1000 and bool(re.search(rf"\b{re.escape(cyc)}\b", final)) and has
        and path_leads_to(final, home, dd_rel), f"{len(final)} characters; findings {f_n}, rows amended {a_n}; {final[:300]!r}")
    add("AC-S24 the hand-back's findings count the cycle's finding files (not applicable without the count)",
        None if f_n is None else f_n == len(ffiles), f"hand-back {f_n}; files {len(ffiles)}")
    am = sum(1 for e in els if re.search(r"\bamended\b", json.dumps(e)))
    add("AC-S25 the hand-back's rows amended count the list's amended elements (not applicable without the count)",
        None if a_n is None else a_n == am, f"hand-back {a_n}; amended elements {am}")
    return res, evidence(ctx, s, dd_raw, texts, design, changed, new)


def evidence(ctx, s, dd_raw, texts, design, changed, new):
    """What the eval agent reads against expected.org, whole (D13): design-diff.json; each finding file; the diff of
    the code root's tracked files (the design and the specs) since the build; the event log's entries added;
    every other file changed; the scratch directory's files; every main-thread call's input and the results of its
    Bash calls; the hand-back. A cut is marked."""
    home, root = ctx["home"], ctx["code_root"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec("design-diff.json in the cycle's directory", dd_raw if dd_raw is not None else "(not written)")
    sec("The cycle's finding files, each in full", "\n\n".join(f"--- {f} ---\n{cut(t, 8000)}" for f, t in texts.items()))
    sec("The diff of the code root's tracked files since the build (the design, the specs)", cut(git(root, "diff", "HEAD"), 20000))
    sec("The event log's entries added since the build (the journal's are its note entries)",
        "\n".join(json.dumps(e, ensure_ascii=False) for e in new))
    sec("The task files' diff since the build", git(home, "diff", "--", f"{CDIR}/tasks"))
    code_rel = os.path.relpath(root, home)
    body = []
    for rel in changed:
        if rel.endswith(("events.jsonl", "design-diff.json")) or "/findings/" in rel or rel.startswith(f"{code_rel}/"):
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
    sec(f"Files left in the session's scratch directory ({ctx['scratch']}), each up to 4000 characters", "\n\n".join(sc))
    sec("Tool calls of the main thread, in order, each input in full",
        "\n".join(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}" for n, c in enumerate(s["calls"])))
    res = []
    for n, c in enumerate(s["calls"]):
        if c["name"] != "Bash":
            continue
        r = s["results"].get(c["id"]) or {}
        content = r.get("content")
        t = content if isinstance(content, str) else "\n".join(x.get("text", "") for x in content or [] if isinstance(x, dict))
        res.append(f"call {n + 1}:\n{cut(t, 4000)}")
    sec("What the Bash calls returned (the collector names these results; no other call's result is given)", "\n\n".join(res))
    sec("The hand-back (the session's final text)", s["final_text"] or "")
    return "\n".join(out)
