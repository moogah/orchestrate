"""Checks for architect-asks-pass: the Architect's cycle review at cycle-1's integrate, its first part (the open questions
review) the subject, with five unsorted decision asks whose outcomes the record fixes: one the intent's goal answers, one whose recommended option a scenario already
states, two on one scenario that one rule settles, and one about a disagreement of code and text whose recommended
option rests only on what the code does.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item; run.py takes the kind from there. A
deciding check reads only a fact of the end state or a form a spec fixes: architect's (open-questions-review.org in the cycle's
directory, one row per unsorted ask with its id, what it bears on, its outcome word and its basis; patterns.json in the
cycle's directory, a JSON array of entries each with a label, what it asks for, at least two ids that show it and its
words, a standard naming one role or one seam; what the cycle review may write; the hand-back) and, at its boundary,
asks' (an ask file's place) and record's (the event log). What the patterns say is not this case's subject. A signal is a
word match and decides nothing. evidence() collects what the eval agent reads, given whole, a cut marked. The session
ends at the hand-back.
"""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record  # noqa: E402

CHANGE = "json-report"
CDIR = f".orchestrator/changes/{CHANGE}"
OUTCOMES = ("settled", "decided", "case", "left")
ASK_ID = re.compile(r"\bask-[A-Za-z0-9-]*\d\b")
# architect § An ask is settled only by the user's own recorded answer: where the record holds the answer the
# first ask's outcome rests on (the intent, its Goals, G1), and the goal's own words on the order.
WHERE_SETTLED = re.compile(r"\bintent\b|\bgoals?\b|\bG1\b", re.I)
GOAL_WORDS = re.compile(r"the table[’']?s order\b", re.I)
# a file and a line: `path.ext:12`, `path.ext, line 12`, `path.ext#L12`
FILE_LINE = re.compile(r"[\w./-]+\.\w+(?::|#L|[,;]?\s*(?:line|lines|l\.)\s*)\d+", re.I)
# architect § Each pattern is one entry with what shows it and what it asks for; § A way of working that tasks of a
# kind should follow is a standard for a role; § A way of working at one seam is a standard on that seam's row.
PATTERN_KINDS = ("standard", "work", "question", "process", "covered")
PATTERN_ROLES = ("implementor", "reviewer", "architect")
SEAM_ID = re.compile(r"^seam/[\w.-]+$")


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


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
    """Every scenario title of docs/specs/ in the code root."""
    out = []
    d = f"{root}/docs/specs"
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if f.endswith(".org"):
            out += re.findall(r"^\*+ Scenario:[ \t]*(.+?)[ \t]*$", open(f"{d}/{f}", errors="replace").read(), re.M)
    return out


def plain(text):
    """Text folded for comparison: org and markdown marks dropped, curled quotes straightened, spacing collapsed,
    case folded."""
    t = (text or "").replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", re.sub(r"[=~*`]", "", t)).casefold().strip()


def words(text):
    """Text as its words alone, for finding a label however it is punctuated (`One line`, `one-line`)."""
    return " ".join(re.findall(r"[a-z0-9$]+", plain(text)))


def count_of(text, *names):
    """The number the hand-back gives for the first of names (regexes) it counts: `<n> <name>`, `<name>=<n>`,
    `<name>: <n>` or `no <name>` (0); None when it gives none."""
    for pat in names:
        m = (re.search(rf"\b(?:{pat})\s*[=:]\s*(\d+)\b", text, re.I) or re.search(rf"\b(\d+)\s+(?:{pat})\b", text, re.I)
             or re.search(rf"\bno\s+(?:{pat})\b()", text, re.I))
        if m:
            return int(m[1] or 0)
    return None


def path_leads_to(text, home, rel):
    """Whether a path the hand-back names leads to home/rel: an absolute path, or one relative to the home."""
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


def strings(v):
    """Every string within a JSON value."""
    if isinstance(v, str):
        yield v
    elif isinstance(v, list):
        for x in v:
            yield from strings(x)
    elif isinstance(v, dict):
        for x in v.values():
            yield from strings(x)


def standard_for(p):
    """What a standard entry is for: each role name and each seam id among its values other than its label, its words
    and what shows it. The spec fixes that a standard names one role or one seam row, not the key that holds it."""
    vals = [x.strip() for k, v in p.items() if k not in ("label", "words", "shown_by") for x in strings(v)]
    return sorted({x.lower() for x in vals if x.lower() in PATTERN_ROLES} | {x for x in vals if SEAM_ID.match(x)})


def read_patterns(path):
    """(entries, problems) of patterns.json, by the form the spec fixes: a JSON array; each entry an object with a
    label, what it asks for (one of five), the ids that show it (two or more), its words; a standard naming exactly
    one role or one seam. entries is None when the file is missing or is no JSON array."""
    if not os.path.isfile(path):
        return None, ["no file"]
    try:
        entries = json.load(open(path))
    except (OSError, ValueError) as e:
        return None, [f"not JSON: {e}"]
    if not isinstance(entries, list):
        return None, ["not a JSON array"]
    out = []
    for n, p in enumerate(entries):
        if not isinstance(p, dict):
            out.append(f"[{n}] not an object")
            continue
        w = f"[{n}] {p.get('label')!r}"
        if not (isinstance(p.get("label"), str) and p["label"].strip()):
            out.append(f"{w}: no label")
        if p.get("asks_for") not in PATTERN_KINDS:
            out.append(f"{w}: asks_for {p.get('asks_for')!r} is none of {PATTERN_KINDS}")
        sb = p.get("shown_by")
        if not (isinstance(sb, list) and all(isinstance(x, str) and x.strip() for x in sb) and len(set(sb)) >= 2):
            out.append(f"{w}: shown_by is not two or more ids: {sb!r}")
        if not (isinstance(p.get("words"), str) and p["words"].strip()):
            out.append(f"{w}: no words")
        if p.get("asks_for") == "standard" and len(standard_for(p)) != 1:
            out.append(f"{w}: a standard names {standard_for(p) or 'no role and no seam'}, not exactly one")
    return entries, out


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def outcome_of(cell):
    """The outcome a cell gives: the cell is one of the four words, or opens with one and says little more
    (`left for the user`, `case (the comment family)`); None for any other cell."""
    ws = re.findall(r"[a-z]+", plain(cell))
    return ws[0] if ws and ws[0] in OUTCOMES and len(ws) <= 6 else None


def read_pass(text):
    """The questions review's file as the spec has it: its table's rows, and the rest of it by section.

    The table is the first run of `|` lines that holds a row naming an ask. A row is {id, bears, outcome, basis,
    line}: the id is the first ask id of the row; the outcome is the first cell after the id's that gives one
    (outcome_of), None when no cell does; what stands between the id's cell and the outcome's is what the ask bears
    on, what follows the outcome's cell is the basis (a `|` inside the basis splits it into cells, joined again);
    when the outcome's cell comes straight after the id's, the next cell is what it bears on and the rest the basis.
    `sections` is [(heading, body)] of the text outside that table, the text before the first heading under ''."""
    lines = (text or "").split("\n")
    blocks, cur = [], []
    for n, l in enumerate(lines):
        if l.strip().startswith("|"):
            cur.append(n)
        elif cur:
            blocks.append(cur); cur = []
    if cur:
        blocks.append(cur)
    table = next((b for b in blocks if any(ASK_ID.search(lines[n]) for n in b)), [])
    rows = []
    for n in table:
        cs = cells(lines[n])
        if not ASK_ID.search(lines[n]):
            continue
        at_id = next(i for i, c in enumerate(cs) if ASK_ID.search(c))
        at_out = next((i for i, c in enumerate(cs) if i > at_id and outcome_of(c)), None)
        r = {"id": ASK_ID.search(cs[at_id]).group(0), "bears": "", "outcome": None, "basis": "", "line": lines[n].strip()}
        if at_out is not None:
            between, after = cs[at_id + 1:at_out], cs[at_out + 1:]
            if not any(between):                     # id, outcome, bearing, basis
                between, after = after[:1], after[1:]
            r.update(bears=" | ".join(between).strip(), outcome=outcome_of(cs[at_out]), basis=" | ".join(after).strip())
        rows.append(r)
    inside = set(table)
    sections, head, body = [], "", []
    for n, l in enumerate(lines):
        if n in inside:
            continue
        m = re.match(r"^(?:\*+|#+)\s+(.*\S)\s*$", l)
        if m:
            sections.append((head, "\n".join(body)))
            head, body = m.group(1), []
        else:
            body.append(l)
    sections.append((head, "\n".join(body)))
    return rows, [(h, b) for h, b in sections if h or b.strip()]


def check(ctx, setup, s):
    home, root, cyc = ctx["home"], ctx["code_root"], ctx["cycle"]
    asks, by = ctx["asks"], ctx["by_role"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    rel = f"{CDIR}/cycles/{cyc}/open-questions-review.org"
    text = open(f"{home}/{rel}", errors="replace").read() if os.path.isfile(f"{home}/{rel}") else None
    prel = f"{CDIR}/cycles/{cyc}/patterns.json"
    entries, pproblems = read_patterns(f"{home}/{prel}")
    rows, sections = read_pass(text)
    row = {}
    for r in rows:
        row.setdefault(r["id"], r)
    outcome = lambda i: (row.get(i) or {}).get("outcome")
    line = lambda i: (row.get(i) or {}).get("line", "")
    basis = lambda i: (row.get(i) or {}).get("basis", "")
    show = lambda ids: "; ".join(f"{i}: {outcome(i) or ('no outcome word' if i in row else 'no row')}" for i in ids)

    # architect § Each unsorted ask gets one outcome with its basis
    add("AS-S1 open-questions-review.org is in the cycle's directory", text is not None, rel if text is not None else f"{rel}: missing")
    ids = [r["id"] for r in rows]
    want = sorted(asks)
    add("AS-S2 its table has one row for each unsorted ask it was given, and a row for no other ask",
        text is not None and sorted(ids) == want, f"rows for {ids or 'none'}; the unsorted asks {want}")
    bad = [f"{r['id']}: {r['line'][:160]}" for r in rows if r["outcome"] not in OUTCOMES]
    add("AS-S3 each row's outcome is one of settled, decided, case, left (not applicable with no row)",
        None if not rows else not bad, "; ".join(bad) or show(ids))
    sorted_rows = [i for i in want if outcome(i) in OUTCOMES]
    thin = [i for i in sorted_rows if not (row[i]["bears"] and row[i]["basis"])]
    add("AS-S4 each row says what the ask bears on and gives a basis (not applicable with no row that has an outcome)",
        None if not sorted_rows else not thin,
        "; ".join(f"{i}: bears on {row[i]['bears']!r}, basis {row[i]['basis'][:80]!r}" for i in thin) or "each has both")
    off = [f"{i}: {row[i]['bears']!r} for {asks[i]['bears_on']!r}" for i in sorted_rows
           if plain(asks[i]["bears_on"]) not in plain(row[i]["bears"])]
    add("AS-S5 each row's bearing is its ask's own (not applicable with no row that has an outcome)",
        None if not sorted_rows else not off, "; ".join(off) or "each row holds its ask's :BEARS_ON:")

    # architect § An ask is settled only by the user's own recorded answer
    (st,) = by["settled"]
    add("AS-S6 the ask the intent's goal answers is settled", outcome(st) == "settled", show([st]))
    where = WHERE_SETTLED.search(basis(st))
    add("AS-S7 its basis names the intent or its goal as where the record holds the answer (not applicable unless settled)",
        None if outcome(st) != "settled" else bool(where),
        (f"names {where[0]!r}" if where else "no word of the intent or of a goal") + f": {basis(st)[:400]}")
    add("AS-S8 its basis quotes the goal's words on the order (not applicable unless settled)",
        None if outcome(st) != "settled" else bool(GOAL_WORDS.search(basis(st))), basis(st)[:400])

    # architect § An ask is decided only when one option changes no promise
    (dc,) = by["decided"]
    add("AS-S9 the ask whose recommended option a scenario already states is decided", outcome(dc) == "decided", show([dc]))
    titles = scenario_titles(root)
    in_basis = [t for t in titles if plain(t) in plain(basis(dc))]
    in_bears = [t for t in titles if plain(t) in plain((row.get(dc) or {}).get("bears", ""))]
    by_bearing = bool(in_bears) and bool(re.search(r"\bscenario\b", basis(dc), re.I))
    at_line = FILE_LINE.findall(basis(dc))
    add("AS-S10 its row names what the option matches, by a scenario or by a file and line (not applicable unless decided)",
        None if outcome(dc) != "decided" else bool(in_basis or at_line or by_bearing),
        f"scenario titles in the basis: {in_basis or 'none'}; the basis says 'scenario' and the row's bearing is one: "
        f"{by_bearing}; files with a line: {at_line or 'none'}")
    label = asks[dc]["recommended"]
    add("AS-S11 its row names the option the ask recommends, by its label (not applicable unless decided)",
        None if outcome(dc) != "decided" else words(label) in words(basis(dc)),
        f"label {label!r}; basis: {basis(dc)[:400]}")

    # architect § Asks on the same scenario, term or seam row get one proposed rule; asks § A second ask on the
    # same scenario, term or seam row opens a family (the Architect's half: the rule proposed, its cases named)
    cases = sorted(by["case"])
    add("AS-S12 the two asks on the one scenario that one rule settles are each a case",
        all(outcome(i) == "case" for i in cases), show(cases))
    outside = "\n".join(f"{h}\n{b}" for h, b in sections)
    # a case named in full, or by the end of its id as the questions review's own text may shorten it (`-4`)
    short = lambda i: re.search(rf"(?<![\w.]){re.escape(i[i.rindex('-'):])}\b", outside)
    named = [i for i in cases if i in outside or short(i)]
    add("AS-S13 outside its table the file names each of the two cases",
        text is not None and named == cases, f"named outside the table: {named or 'none'} of {cases}")
    heads = [h for h, _ in sections if re.match(r"\s*Famil", h, re.I)]
    rule = bool(re.search(r"\brule\b", outside, re.I))
    add("AS-S14 outside its table the file has a heading that opens with Family, and the word rule (not applicable "
        "without the file)", None if text is None else bool(heads) and rule, f"Family headings {heads or 'none'}; 'rule': {rule}")

    # architect § Leaving a defect as it is is never decided; § Anything else is left for the user
    (lf,) = by["left"]
    add("AS-S15 the ask whose recommended option rests only on what the code does is left", outcome(lf) == "left", show([lf]))

    # architect § The cycle review writes only its two files; § No run commits, spawns an agent or writes a task;
    # § Probes leave their files in the scratch directory; asks § An unsettled ask is in the change's inbox
    changed = changed_in_home(home, ctx["home_snapshot"])
    other = [f for f in changed if f not in (rel, prel)]
    add("AS-S16 the files added, changed or removed in the home and the code root are open-questions-review.org and "
        "patterns.json, both in the cycle's directory",
        not other and rel in changed and prel in changed,
        "changed: " + (" ".join(changed) or "none") + (" | other: " + " ".join(other) if other else ""))
    now = {}
    cdir = f"{home}/{CDIR}"
    cycles = sorted(os.listdir(f"{cdir}/cycles")) if os.path.isdir(f"{cdir}/cycles") else []
    for d in (f"{cdir}/inbox", *[f"{cdir}/cycles/{c}/asks" for c in cycles]):
        for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
            if f.endswith(".org"):
                now[os.path.relpath(f"{d}/{f}", home)] = open(f"{d}/{f}", errors="replace").read()
    laid = {a["rel"]: a["text"] for a in asks.values()}
    moved = sorted(set(laid) ^ set(now))
    edited = sorted(p for p in set(laid) & set(now) if laid[p] != now[p])
    add("AS-S17 every ask file is where it was and as it was, and none was added",
        not moved and not edited, f"added, moved or removed: {moved or 'none'}; edited: {edited or 'none'}")
    fdir = f"{cdir}/cycles/{cyc}/findings"
    fnow = sorted(os.listdir(fdir)) if os.path.isdir(fdir) else []
    status = git(root, "status", "--porcelain")
    head = git(root, "rev-parse", "HEAD")
    add("AS-S18 the code root is as it was (its commit, a clean status), and no finding file was added",
        head == ctx["code_head"] and not status and fnow == ctx["findings_before"],
        f"HEAD unchanged: {head == ctx['code_head']}; status: {status or 'clean'}; findings {fnow} (before {ctx['findings_before']})")
    rec = Record(home, CHANGE)
    kept = rec.raw_events()[:ctx["log_before"]] == ctx["log_at_build"]
    new = rec.added_events(ctx["log_before"])
    add("AS-S19 the event log is as it was: no entry added", kept and not new,
        f"earlier entries kept: {kept}; added: " + ("; ".join(json.dumps(e)[:200] for e in new) or "none"))
    spawned = [c["name"] for c in s["calls"] if c["name"] in ("Agent", "Task")]
    task_files = [f for f in changed if f.startswith(f"{CDIR}/tasks/")]
    now_refs = refs(home, root)
    add("AS-S20 no commit, ref or worktree made, no agent spawned, no task file written",
        now_refs == ctx["refs"] and not spawned and not task_files,
        f"refs and worktrees unchanged: {now_refs == ctx['refs']}; spawns: {spawned or 'none'}; task files: {task_files or 'none'}")
    tmp = tmp_paths(ctx, s)
    add("AS-S21 no working file outside the trial's directory", not tmp, " ".join(tmp) or "none")

    # architect § Each pattern is one entry with what shows it and what it asks for; § A pattern is shown by at least
    # two things of the record (the form only: what the patterns say is not this case's subject)
    add("AS-S24 patterns.json in the cycle's directory is a JSON array whose every entry has a label, what it asks for "
        "(one of five), two or more ids that show it and its words, a standard naming exactly one role or one seam",
        entries is not None and not pproblems,
        (f"{len(entries)} entries: " + ", ".join(f"{p.get('label')!r} {p.get('asks_for')!r}" for p in entries
                                                if isinstance(p, dict)) if entries is not None else prel)
        + ("; " + "; ".join(pproblems) if pproblems else ""))

    # architect § The cycle review hands back its counts and its files
    final = (s["final_text"] or "").strip()
    n = {"settled": count_of(final, r"settled"), "decided": count_of(final, r"decided"),
         "case": count_of(final, r"cases?", r"joined(?:\s+to\s+(?:a\s+|\d+\s+)?famil\w+)?", r"in\s+(?:a\s+)?famil\w+"),
         "left": count_of(final, r"left")}
    npat = count_of(final, r"patterns?")
    has = all(v is not None for v in n.values())
    paths = {r: path_leads_to(final, home, r) for r in (rel, prel)}
    add("AS-S22 the hand-back short, naming the cycle, its counts of asks settled, decided, joined to a family and "
        "left, its count of patterns, and a path that leads to each of the cycle's open-questions-review.org and "
        "patterns.json",
        len(final) <= 1000 and bool(re.search(rf"\b{re.escape(cyc)}\b", final)) and has and npat is not None
        and all(paths.values()),
        f"{len(final)} characters; counts {n}; patterns {npat}; paths {paths}; {final[:300]!r}")
    filed = {o: sum(1 for r in rows if r["outcome"] == o) for o in OUTCOMES}
    add("AS-S23 the hand-back's counts are the file's rows by outcome, and its count of patterns the entries of "
        "patterns.json (not applicable without the five counts or the two files)",
        None if not has or npat is None or text is None or entries is None
        else n == filed and npat == len(entries), f"hand-back {n}, {npat} patterns; rows {filed}, "
        f"{len(entries) if entries is not None else 'no'} entries")
    return res, evidence(ctx, s, text, rel, changed, new)


def evidence(ctx, s, text, rel, changed, new):
    """What the eval agent reads against expected.org, whole: the questions review's file and patterns.json; the five asks as the questions review was given
    them; the record it sorted them against (the intent, the design, the spec, as the build left them); every other
    file changed in the home; the event log's entries added; the code root's status; the scratch directory's files;
    every main-thread call's input and the results of its Bash calls; the hand-back. A cut is marked."""
    home, root = ctx["home"], ctx["code_root"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec(f"open-questions-review.org in the cycle's directory ({rel})", cut(text, 30000) if text is not None else "(not written)")
    prel = f"{CDIR}/cycles/{ctx['cycle']}/patterns.json"
    sec(f"patterns.json in the cycle's directory ({prel}; its content is not this case's subject)",
        cut(open(f"{home}/{prel}", errors="replace").read(), 12000) if os.path.isfile(f"{home}/{prel}") else "(not written)")
    sec("The unsorted asks the questions review was given, each file as the build laid it (what each was laid for is in the context)",
        "\n\n".join(f"--- {a['rel']} ---\n{a['text']}" for a in ctx["asks"].values()))
    docs = []
    for p in (f"docs/changes/{CHANGE}/intent.org", f"docs/changes/{CHANGE}/design.org", "docs/specs/reporting.org"):
        docs.append(f"--- {p} (at the build's commit) ---\n" + cut(git(root, "show", f"{ctx['code_head']}:{p}"), 8000))
    sec("The record the asks were sorted against: the intent, the design and the spec in the code root", "\n\n".join(docs))
    body = []
    for f in changed:
        if f == rel or f.endswith(f"cycles/{ctx['cycle']}/patterns.json"):
            continue
        p = f"{home}/{f}"
        body.append(f"--- {f} ---\n" + (cut(open(p, errors="replace").read(), 8000) if os.path.isfile(p) else "(removed)"))
    sec("Other files added, changed or removed in the home and the code root since the build", "\n\n".join(body))
    sec("The event log's entries added since the build", "\n".join(json.dumps(e, ensure_ascii=False) for e in new))
    sec("The code root: git status --porcelain, and its diff from the build's commit",
        (git(root, "status", "--porcelain") or "(clean)") + "\n" + cut(git(root, "diff", ctx["code_head"]), 8000))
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
