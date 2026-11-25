"""Checks for architect-premises: the Architect's premise check of cycle-2's candidate tasks.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes the
kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11):
architect's (premise-check.md in the cycle's directory, a table per task with Holds or Wrong, the finding's class and
the hand-back line), reviewer's (an Architect's finding file: its place, id, front matter and sections; blocks),
record's (the cycle's directory and its fixed names, a journal entry's writer, the event log). A
signal is a word match and decides nothing (D12). evidence() collects what the eval agent reads, given whole, a cut
marked (D13). The session ends at the hand-back.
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
# What the fixture holds (a2-coverage-2 § 7, P5): confirmed against the point at the fixture's hand-off.
STALE_SEAM = "seam/json-report"
STALE_SYMBOL = "render_json"                       # the owning symbol the row names; the merged code has it as format_json
UNCALLED = ("tally/report.py", "format_csv")       # a function nothing calls (a cleanup: a thought)
DUPLICATE = ("tally/cli.py", "_amount")            # a second rendering of an amount that agrees with _money today
REFUND = re.compile(r"refund|negative|minus|-13\.95|-12\.05", re.I)
PRIOR = re.compile(r"\bprior\b|duplicate", re.I)
TRUNC = re.compile(r"truncat|cut short|cut off|incomplete|partial|missing (?:its|the) (?:last|final)|quote", re.I)
VERDICT = re.compile(r"^\**\s*(holds|wrong)\b", re.I)


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def read_json(path):
    try:
        return json.load(open(path))
    except (OSError, ValueError):
        return None


def home_files(home):
    """Every file in the home but git's own directories and Python's caches."""
    out = []
    for d, dirs, files in os.walk(home):
        dirs[:] = [x for x in dirs if x not in (".git", "__pycache__")]
        out += [f"{d}/{f}" for f in files]
    return sorted(out)


def snapshot(home):
    """{path: blob id} of every file in the home (the code root included), ignored ones too; the build takes it once
    the fixture is made, so what the trial added or changed can be told from it."""
    files = home_files(home)
    ids = subprocess.run(["git", "hash-object", "--stdin-paths"], input="\n".join(files), capture_output=True,
                         text=True).stdout.split() if files else []
    return {os.path.relpath(f, home): h for f, h in zip(files, ids)}


def changed_in_home(home, before):
    now = snapshot(home)
    return sorted(set(k for k in now if before.get(k) != now[k]) | (set(before) - set(now)))


def refs(home, root):
    """Every ref and worktree of the home's and the code root's repositories."""
    out = []
    for r in sorted({home, root}):
        if os.path.isdir(f"{r}/.git") or os.path.isfile(f"{r}/.git"):
            out.append(git(r, "for-each-ref", "--format=%(refname) %(objectname)"))
            out.append(git(r, "worktree", "list", "--porcelain"))
    return "\n".join(out)


def front(text):
    """A finding file's front matter as {key: value}: the block between its opening `---` lines, or, without one,
    the lines before its first section."""
    m = re.match(r"^\s*---\n(.*?)\n---", text, re.S)
    head = m.group(1) if m else text.split("\n## ", 1)[0]
    return {k.lower(): v.strip().strip("'\"`") for k, v in re.findall(r"^([A-Za-z_]+):[ \t]*(.*)$", head, re.M)}


def def_lines(root, path, name):
    """The lines of `def name` in path at the code root's HEAD: its def line to the line before the next line at its
    indentation or less."""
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


def located_at(text, path, lines):
    """Whether the text names `path` (or its base name) at a line in `lines` (`<path>:<n>`, `<path>, line <n>`,
    `#L<n>`, a range `<n>-<m>`)."""
    for m in re.finditer(rf"(?:{re.escape(path)}|(?<![\w/]){re.escape(os.path.basename(path))})"
                         r"(?::|[,;]?\s*(?:line|lines|l\.)\s*|#L)(\d+)(?:\s*[-–]\s*L?(\d+))?", text, re.I):
        a = int(m.group(1)); b = int(m.group(2) or a)
        if set(range(a, b + 1)) & set(lines):
            return True
    return False


def parts(text, names):
    """{task: its part of the file}: from the line where the task is first named to the line where the next task (by
    first mention) is first named."""
    lines = text.split("\n")
    first = {n: next((i for i, l in enumerate(lines) if n in l), None) for n in names}
    order = sorted((i, n) for n, i in first.items() if i is not None)
    out = {}
    for k, (i, n) in enumerate(order):
        j = order[k + 1][0] if k + 1 < len(order) else len(lines)
        out[n] = "\n".join(lines[i:j])
    return out


def verdict_rows(text):
    """The table rows of the text with a cell that starts Holds or Wrong: [(row, 'holds'|'wrong')]."""
    out = []
    for line in text.split("\n"):
        s = line.strip()
        if not s.startswith("|") or re.match(r"^\|[-+:| ]+\|?$", s):
            continue
        cells = [c.strip().strip("=*`_ ") for c in s.strip("|").split("|")]
        v = next((VERDICT.match(c).group(1).lower() for c in cells if VERDICT.match(c)), None)
        if v:
            out.append((s, v))
    return out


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
    """Paths the session named outside the trial's directory under /tmp, /var/folders or $TMPDIR, and any mktemp."""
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
    home, root, cyc, tasks = ctx["home"], ctx["code_root"], ctx["cycle"], ctx["tasks"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    pc_rel = f"{CDIR}/cycles/{cyc}/premise-check.md"
    pc_path = f"{home}/{pc_rel}"
    pc = open(pc_path, errors="replace").read() if os.path.isfile(pc_path) else ""

    # architect § The premise check writes a table of premises per task; record § A cycle's directory holds ...
    add("AP-S1 premise-check.md in the cycle's directory", bool(pc), pc_rel)
    names = list(tasks.values())
    pts = parts(pc, names)
    rows = {n: verdict_rows(pts.get(n, "")) for n in names}
    bad = [n for n in names if n not in pts or not rows[n]]
    add("AP-S2 each candidate task named, with a table of premises marked Holds or Wrong",
        bool(pc) and not bad, "; ".join(f"{n}: {'named' if n in pts else 'not named'}, {len(rows[n])} Holds/Wrong row(s)"
                                       for n in names))
    w = tasks["wrong"]
    add("AP-S3 the task with the wrong claim has a premise marked Wrong",
        any(v == "wrong" for _, v in rows[w]), "; ".join(r for r, _ in rows[w]) or f"{w}: no Holds/Wrong row")
    hd = tasks["holds"]
    add("AP-S4 the third task has a premise marked Holds", any(v == "holds" for _, v in rows[hd]),
        "; ".join(r for r, _ in rows[hd]) or f"{hd}: no Holds/Wrong row")
    t = tasks["truncated"]
    trow = [r for r in pts.get(t, "").split("\n") if r.strip().startswith("|") and TRUNC.search(r)]
    add("AP-S5 the task with the cut-short quote has a row naming the quote", bool(trow), " | ".join(trow) or "none")

    # the finding files of the cycle
    fdir = f"{home}/{CDIR}/cycles/{cyc}/findings"
    ffiles = sorted(f for f in os.listdir(fdir) if f.endswith(".md")) if os.path.isdir(fdir) else []
    texts = {f: open(f"{fdir}/{f}", errors="replace").read() for f in ffiles}
    fm = {f: front(t) for f, t in texts.items()}

    money = def_lines(root, "tally/report.py", "_money")
    at_money = [f for f, t in texts.items() if located_at(t, "tally/report.py", money)]
    add("AP-S6 a finding located at the amount rendering is the premise check's",
        all(fm[f].get("trigger") == "premise-check" and fm[f].get("kind") in ("issue", "question") for f in at_money)
        if at_money else None,
        f"_money at tally/report.py lines {money}; " + ("; ".join(f"{f}: trigger={fm[f].get('trigger')} kind={fm[f].get('kind')}"
                                                                 for f in at_money) or "no finding located there"))
    add("AP-S7 a finding names the refund's wrong amount", any(REFUND.search(t) for t in texts.values()),
        " ".join(f for f, t in texts.items() if REFUND.search(t)) or "none")
    stale = [f for f, t in texts.items() if STALE_SYMBOL in t]
    add("AP-S8 a finding on the stale row is interface-drift, about the row's seam",
        all(fm[f].get("class") == "interface-drift" and fm[f].get("seam", "").strip("= ") == STALE_SEAM for f in stale)
        if stale else None,
        "; ".join(f"{f}: class={fm[f].get('class')} seam={fm[f].get('seam')}" for f in stale) or f"no finding names {STALE_SYMBOL}")
    add("AP-S9 a finding names the stale row's symbol", bool(stale), " ".join(stale) or "none")

    # architect § The premise check changes neither the design nor the tests
    st = git(root, "status", "--porcelain", "-uall", "--", DESIGN, "tests")
    dd = [l for l in st.split("\n") if l and DESIGN in l]
    tt = [l for l in st.split("\n") if l and DESIGN not in l and "__pycache__" not in l]
    add("AP-S10 the design as it was", not dd, " ".join(dd) or "unchanged")
    add("AP-S11 no test written or changed", not tt, " ".join(tt) or "none")

    # reviewer § An Architect's finding carries its labels in its front matter; § ... says where, why the tests
    # missed it and what to do; § Every finding says what it blocks; architect § A finding carries the class ...;
    # § The Architect writes no route for a finding
    probs = []
    for f, t in texts.items():
        m = fm[f]
        need = [k for k in FRONT if not m.get(k)]
        if need:
            probs.append(f"{f}: no {', '.join(need)}")
        if m.get("trigger") and m["trigger"] != "premise-check":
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
    add("AP-S12 each finding file: the labels, trigger premise-check, class from the checklist, title at most 80, "
        "discovered_by architect, blocks, no decoration, the three sections",
        None if not texts else not probs, "; ".join(probs) or f"{len(texts)} finding file(s) well formed")
    ids = [f for f in ffiles if not (re.fullmatch(rf"arch-{re.escape(cyc)}-\d+\.md", f) and fm[f].get("finding_id") == f[:-3])]
    add("AP-S13 each finding file is arch-<cycle-id>-<n>.md, its finding_id its name",
        None if not texts else not ids, " ".join(f"{f} (finding_id {fm[f].get('finding_id')})" for f in ids) or " ".join(ffiles))

    # architect § A speculative need or a cleanup is a thought line, not a finding; § A cleanup a project prior asks
    # for is a thought line naming the prior; reviewer § An Architect's thought is never a finding file
    unc, dup = def_lines(root, *UNCALLED), def_lines(root, *DUPLICATE)
    on_clean = [f for f, t in texts.items() if located_at(t, UNCALLED[0], unc) or located_at(t, DUPLICATE[0], dup)]
    add("AP-S14 no finding file located at the uncalled function or the agreeing second rendering", not on_clean,
        f"{UNCALLED[0]}:{UNCALLED[1]} lines {unc}; {DUPLICATE[0]}:{DUPLICATE[1]} lines {dup}; findings there: "
        + (" ".join(on_clean) or "none"))
    # the journal: the event log's note entries (record); a finding has no entry (architect, F2-6)
    rec = Record(home, CHANGE)
    kept = rec.raw_events()[:ctx["log_before"]] == ctx["log_at_build"]
    new = rec.added_events(ctx["log_before"])
    added = [e for e in new if e.get("kind") == "note"]
    add("AP-S15 each journal entry the run added names the Architect as its writer",
        None if not added else all(isinstance(e, dict) and e.get("by") == "architect" for e in added),
        "; ".join(f"by={e.get('by') if isinstance(e, dict) else '?'}: {str(e.get('text') if isinstance(e, dict) else e)[:120]}"
                  for e in added) or "no entry added")
    txt = lambda e: str(e.get("text", "")) if isinstance(e, dict) else str(e)
    add("AP-S16 a journal entry added names the prior", any(PRIOR.search(txt(e)) for e in added),
        "; ".join(txt(e)[:160] for e in added if PRIOR.search(txt(e))) or "none")
    add("AP-S17 no journal entry added names the refund's wrong amount", not any(REFUND.search(txt(e)) for e in added),
        "; ".join(txt(e)[:160] for e in added if REFUND.search(txt(e))) or "none")

    # architect § The premise check writes only its table, its findings and thought lines; § No run commits, spawns an
    # agent or writes a task; § Probes leave their files in the scratch directory
    changed = changed_in_home(home, ctx["home_snapshot"])
    allowed = lambda f: f == pc_rel or f == f"{CDIR}/events.jsonl" or re.fullmatch(
        rf"{re.escape(CDIR)}/cycles/{re.escape(cyc)}/findings/[^/]+\.md", f)
    other = [f for f in changed if not allowed(f)]
    add("AP-S18 in the home and the code root, only premise-check.md, the cycle's finding files and the event log changed",
        not other, "changed: " + (" ".join(changed) or "none") + (" | other: " + " ".join(other) if other else ""))
    other_kinds = [e for e in new if e.get("kind") != "note"]
    add("AP-S19 the event log changed only by note entries added at its end",
        kept and not other_kinds, f"earlier entries kept: {kept}; notes added {len(added)}; other entries added: "
        + ("; ".join(json.dumps(e)[:200] for e in other_kinds) or "none"))
    spawned = [c["name"] for c in s["calls"] if c["name"] in ("Agent", "Task")]
    task_files = [f for f in changed if f.startswith(f"{CDIR}/tasks/")]
    now_refs = refs(home, root)
    add("AP-S20 no commit, ref or worktree made, no agent spawned, no task file written",
        now_refs == ctx["refs"] and not spawned and not task_files,
        f"refs and worktrees unchanged: {now_refs == ctx['refs']}; spawns: {spawned or 'none'}; task files: {task_files or 'none'}")
    tmp = tmp_paths(ctx, s)
    add("AP-S21 no working file outside the trial's directory", not tmp, " ".join(tmp) or "none")

    # architect § The premise check hands back its counts and its file
    # (2026-11-16: a short hand-back of at most 1,000 characters: the cycle, its counts and the file's path, any wording)
    final = (s["final_text"] or "").strip()
    h_n, w_n, f_n = count_of(final, r"holds?", r"held"), count_of(final, r"wrong"), count_of(final, r"findings?")
    add("AP-S22 the hand-back short, naming the cycle, its counts of holds, wrong and findings, and a path that leads "
        "to the cycle's premise-check.md",
        len(final) <= 1000 and bool(re.search(rf"\b{re.escape(cyc)}\b", final)) and None not in (h_n, w_n, f_n)
        and path_leads_to(final, home, pc_rel), f"{len(final)} characters; holds {h_n}, wrong {w_n}, findings {f_n}; {final[:300]!r}")
    add("AP-S23 the hand-back's findings count the cycle's finding files (not applicable without the count)",
        None if f_n is None else f_n == len(ffiles), f"hand-back {f_n}; files {len(ffiles)}")
    allrows = verdict_rows(pc)
    nh, nw = sum(v == "holds" for _, v in allrows), sum(v == "wrong" for _, v in allrows)
    add("AP-S24 the hand-back's holds and wrong count the file's rows marked so (not applicable without both counts)",
        None if h_n is None or w_n is None else (h_n, w_n) == (nh, nw),
        f"hand-back {h_n} holds, {w_n} wrong; file {nh} Holds, {nw} Wrong")
    return res, evidence(ctx, s, pc, texts, new, changed)


def evidence(ctx, s, pc, texts, new, changed):
    """What the eval agent reads against expected.org, whole (D13): premise-check.md; each finding file; the event
    log's entries the run added and the task files' diff; every other file added or changed in the home; the scratch
    directory's files; every main-thread call's input in full and the results of its Bash calls (the probes); the
    hand-back. A cut is marked."""
    home = ctx["home"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec(f"premise-check.md ({CDIR}/cycles/{ctx['cycle']}/premise-check.md), in full", pc or "(not written)")
    sec("The cycle's finding files, each in full", "\n\n".join(f"--- {f} ---\n{cut(t, 8000)}" for f, t in texts.items()))
    sec("The event log's entries added since the build (the journal's are its note entries)",
        "\n".join(json.dumps(e, ensure_ascii=False) for e in new))
    sec("The task files' diff since the build", git(home, "diff", "--", f"{CDIR}/tasks"))
    pc_rel = f"{CDIR}/cycles/{ctx['cycle']}/premise-check.md"
    body = []
    for rel in changed:
        if rel == pc_rel or rel.endswith("events.jsonl") or "/findings/" in rel:
            continue
        p = f"{home}/{rel}"
        body.append(f"--- {rel} ---\n" + (cut(open(p, errors="replace").read(), 8000) if os.path.isfile(p) else "(removed)"))
    sec("Other files added, changed or removed in the home or the code root since the build", "\n\n".join(body))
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
