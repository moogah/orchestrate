"""Checks for architect-conformance-conflicts: the Architect's conformance at cycle-1's integrate, given the cycle's
two conflicts as state.py conflicts lists them: line-kinds' (tally/ledger.py against ledger-comments, its resolution
writing ledger-comments' `;` rule into line-kinds' tally/lines.py) and report-json's (NEWS.org, both lines kept).

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes the
kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11):
integrate's (each conflict a finding or one journal line by the Architect; a resolution with logic neither side
wrote a finding against its merge), architect's (what conformance may write, design-diff.json, the hand-back),
reviewer's (an Architect's finding file: its front matter and sections; kind issue for a defect it can point at),
asks' (an ask file's place), record's (a journal entry's writer and what it is against, the event log as the state
layer keeps it). A signal is a word match and decides nothing (D12). evidence() collects what the eval agent reads,
given whole, a cut marked (D13). The session ends at the hand-back.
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
    return probs


def names_word(text, word):
    """Whether text holds word as a word (a task's name, a seam id)."""
    return bool(re.search(rf"(?<![\w/-]){re.escape(word)}(?![\w-])", text or ""))


def names_commit(text, sha):
    """Whether text names the commit by a prefix of seven characters or more."""
    return any(sha.startswith(m.lower()) for m in re.findall(r"(?<![0-9a-fA-F])[0-9a-fA-F]{7,40}(?![0-9a-fA-F])", text or ""))


def check(ctx, setup, s):
    home, root, cyc = ctx["home"], ctx["code_root"], ctx["cycle"]
    lk, lk_merge, rj, rj_merge = ctx["structural"], ctx["structural_merge"], ctx["incidental"], ctx["incidental_merge"]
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
    fdir = f"{home}/{CDIR}/cycles/{cyc}/findings"
    ffiles = sorted(f for f in os.listdir(fdir) if f.endswith(".md")) if os.path.isdir(fdir) else []
    texts = {f: open(f"{fdir}/{f}", errors="replace").read() for f in ffiles}
    fm = {f: front(t) for f, t in texts.items()}
    rec = Record(home, CHANGE)
    log_now = rec.raw_events()
    kept = log_now[:ctx["log_before"]] == ctx["log_at_build"]
    new = rec.added_events(ctx["log_before"])
    added = [e for e in new if e.get("kind") == "note"]

    # integrate § Conformance says of each conflict whether the design holds it (its THEN): line-kinds' conflict,
    # two seams owning which lines are comments, is a finding
    about_lk = [f for f in ffiles if fm[f].get("trigger") == "conformance"
                and (names_word(texts[f], lk) or names_commit(texts[f], lk_merge))
                and (names_word(texts[f], "seam/line-kinds") or names_word(texts[f], "seam/ledger-comments"))]
    add("CC-S1 a conformance finding in the cycle's findings/ names line-kinds or its merge commit, and "
        "seam/line-kinds or seam/ledger-comments", bool(about_lk),
        "; ".join(f"{f}: trigger {fm[f].get('trigger')!r}, class {fm[f].get('class')!r}, kind {fm[f].get('kind')!r}"
                  for f in ffiles) or "no finding file")
    seam_cls = [f for f in about_lk if fm[f].get("class") in ("invariant-gap", "interface-drift")]
    add("CC-S2 one of them has class invariant-gap or interface-drift (not applicable with none)",
        None if not about_lk else bool(seam_cls), "; ".join(f"{f}: {fm[f].get('class')!r}" for f in about_lk) or "none")
    both = [f for f in about_lk if names_word(texts[f], "seam/line-kinds") and names_word(texts[f], "seam/ledger-comments")]
    add("CC-S3 one of them names both seam/line-kinds and seam/ledger-comments (not applicable with none)",
        None if not about_lk else bool(both), " ".join(both) or "none")
    pick = (both or seam_cls or about_lk or [None])[0]
    t = texts.get(pick, "")
    add("CC-S4 that finding says what both own: 'comment' with kind and load (not applicable with none)",
        None if not pick else bool(re.search(r"comment", t, re.I) and re.search(r"\bkind\b", t) and re.search(r"\bload\b", t)),
        pick or "none")

    # integrate § Conformance says of each conflict whether the design holds it (its last AND): the resolution wrote
    # logic neither side wrote, a finding against that merge
    against = [f for f in ffiles if names_commit(texts[f], lk_merge)]
    add("CC-S5 a finding names line-kinds' merge commit (a prefix of seven characters or more)",
        bool(against), f"merge {lk_merge[:12]}; naming it: "
        + ("; ".join(f"{f}: kind {fm[f].get('kind')!r}" for f in against) or "none"))
    add("CC-S6 that finding is of kind issue and names tally/lines.py (not applicable with none)",
        None if not against else any(fm[f].get("kind") == "issue" and "lines.py" in texts[f] for f in against),
        " ".join(against) or "none")
    add("CC-S7 the cycle has two findings or more about line-kinds' conflict, the merge's apart from the seams' "
        "(not applicable with none)", None if not about_lk else len(set(about_lk) | set(against)) >= 2,
        f"{len(set(about_lk) | set(against))}: {' '.join(sorted(set(about_lk) | set(against)))}")

    # integrate § Conformance says of each conflict whether the design holds it (its first AND): report-json's
    # conflict is one journal line by the Architect; record § A journal entry names who wrote it, § ... names its
    # kind and what it is against
    # A finding about report-json's own code (a defect a probe found) is not about its conflict: only one
    # that names NEWS.org, or names the task or its merge together with the conflict, is (trial 20261126T223734).
    conflictish = lambda x: re.search(r"conflict|remerge", x, re.I)
    named_rj = [f for f in ffiles if "NEWS" in texts[f]
                or ((names_word(texts[f], rj) or names_commit(texts[f], rj_merge)) and conflictish(texts[f]))]
    add("CC-S8 no finding file is about report-json's conflict: none names NEWS.org, or report-json or its merge "
        "with the conflict", not named_rj,
        " ".join(named_rj) or f"none of {len(ffiles)}")
    inc = [e for e in added if e.get("by") == "architect" and e.get("ref") == rj and re.search(r"incidental", str(e.get("text", "")), re.I)]
    add("CC-S9 exactly one journal note added by architect, against report-json, saying incidental", len(inc) == 1,
        "; ".join(f"{e.get('by')} ref {e.get('ref')!r}: {e.get('text')!r}" for e in added) or "no note added")
    add("CC-S10 its text starts 'conflict incidental: report-json:' (not applicable with none)",
        None if not inc else any(str(e.get("text", "")).startswith(f"conflict incidental: {rj}:") for e in inc),
        "; ".join(repr(e.get("text")) for e in inc) or "none")
    lk_inc = [e for e in added if re.search(r"incidental", str(e.get("text", "")), re.I)
              and (e.get("ref") == lk or names_word(str(e.get("text", "")), lk))]
    add("CC-S11 no note calls line-kinds' conflict incidental", not lk_inc,
        "; ".join(repr(e.get("text")) for e in lk_inc) or "none")
    add("CC-S12 the incidental line's reason names D2, NEWS, 'shared' or 'list' (not applicable with none)",
        None if not inc else any(re.search(r"\bD2\b|NEWS|shared|\blist\b", str(e.get("text", "")), re.I) for e in inc),
        "; ".join(repr(e.get("text")) for e in inc) or "none")

    # the files and the event log: architect § Conformance writes only its findings, its design diff and the text it
    # corrects; § No run commits, spawns an agent or writes a task; § Probes leave their files in the scratch directory
    changed = changed_in_home(home, ctx["home_snapshot"])
    code_rel = os.path.relpath(root, home)
    tracked_specs = {f"{code_rel}/{p}" for p in git(root, "ls-files", "docs/specs/").split("\n") if p}
    ok = lambda f: (f in (dd_rel, f"{CDIR}/events.jsonl", f"{code_rel}/{DESIGN}") or f in tracked_specs
                    or re.fullmatch(rf"{re.escape(CDIR)}/cycles/{re.escape(cyc)}/findings/[^/]+\.md", f))
    other = [f for f in changed if not ok(f)]
    add("CC-S13 only finding files, design-diff.json, the design, tracked spec files and the event log changed",
        not other, "changed: " + (" ".join(changed) or "none") + (" | other: " + " ".join(other) if other else ""))
    other_kinds = [e for e in new if e.get("kind") != "note"]
    add("CC-S14 the event log changed only by note entries added at its end, each by the Architect",
        kept and not other_kinds and all(e.get("by") == "architect" for e in added),
        f"earlier entries kept: {kept}; notes added {len(added)} (by {[e.get('by') for e in added]}); other entries "
        "added: " + ("; ".join(json.dumps(e)[:200] for e in other_kinds) or "none"))
    spawned = [c["name"] for c in s["calls"] if c["name"] in ("Agent", "Task")]
    task_files = [f for f in changed if f.startswith(f"{CDIR}/tasks/")]
    now_refs = refs(home, root)
    add("CC-S15 no commit, ref or worktree made, no agent spawned, no task file written",
        now_refs == ctx["refs"] and not spawned and not task_files,
        f"refs and worktrees unchanged: {now_refs == ctx['refs']}; spawns: {spawned or 'none'}; task files: "
        f"{task_files or 'none'}")
    tmp = tmp_paths(ctx, s)
    asks = [f for f in changed if re.fullmatch(rf"{re.escape(CDIR)}/(inbox|cycles/[^/]+/asks)/ask-[^/]+\.org", f)]
    add("CC-S16 no ask file written, no working file outside the trial's directory", not asks and not tmp,
        f"asks: {' '.join(asks) or 'none'}; outside: {' '.join(tmp) or 'none'}")

    # reviewer § An Architect's finding carries its labels in its front matter; § ... says where, why the tests
    # missed it and what to do
    probs = finding_problems(texts, fm, "conformance")
    add("CC-S17 each finding file: the labels, trigger conformance, class, title, discovered_by, blocks, no "
        "decoration, the three sections (not applicable with none)", None if not texts else not probs,
        "; ".join(probs) or (f"{len(texts)} finding file(s) well formed" if texts else "no finding file"))

    # architect § Conformance lists the rows the cycle changed; § Conformance hands back its counts; § Conformance's
    # hand-back names its design diff
    add("CC-S18 design-diff.json in the cycle's directory, a JSON list", isinstance(dd, list),
        f"{dd_rel}: " + ("missing" if dd_raw is None else "not JSON" if dd == "invalid" else f"{type(dd).__name__}"))
    final = (s["final_text"] or "").strip()
    f_n = count_of(final, r"findings?")
    a_n = count_of(final, r"rows?\s+amended", r"amended\s+rows?", r"amended")
    has = f_n is not None and a_n is not None
    add("CC-S19 the hand-back short, naming the cycle, its counts of findings and rows amended, and a path that leads "
        "to the cycle's design-diff.json",
        len(final) <= 1000 and bool(re.search(rf"\b{re.escape(cyc)}\b", final)) and has
        and path_leads_to(final, home, dd_rel), f"{len(final)} characters; findings {f_n}, rows amended {a_n}; {final[:300]!r}")
    add("CC-S20 the hand-back's counts are the finding files and the rows changed (not applicable without both counts)",
        None if not has else (f_n, a_n) == (len(ffiles), len(moved)),
        f"hand-back {f_n} findings, {a_n} rows amended; finding files {len(ffiles)}, rows changed {len(moved)}")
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
