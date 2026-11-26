"""Checks for architect-patterns-covered: the Architect's cycle review at cycle-2's integrate, on a home whose project
standards already say part of what the cycle shows (one standard shown again, one shown in a wider form), with a
pattern about the process itself and two cases at a seam that an open family ask's rule would settle; no ask is
unsorted.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item; run.py takes the kind from there. A
deciding check reads only a fact of the end state or a form a spec fixes: architect's (patterns.json in the cycle's
directory, a JSON array of entries each with a label, what it asks for, at least two ids that show it and its words, a
standard naming one role or one seam, a reworded standard naming the standing one it replaces and where it stands; no
open-questions-review.org with no ask unsorted; what the cycle review may write; the hand-back) and facts of the
fixture (the ids of the reviews and tasks it holds, the standing standards' words and file, the open family ask). A
signal is a word match or the tree's own reading and decides nothing. evidence() collects what the eval agent reads,
given whole, a cut marked. The session ends at the hand-back.

The code above check() is the patterns cases' shared reading, the same text in each architect-patterns-* case.
"""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record  # noqa: E402

CHANGE = "json-report"
CDIR = f".orchestrator/changes/{CHANGE}"
# architect § Each pattern is one entry with what shows it and what it asks for; § A way of working that tasks of a
# kind should follow is a standard for a role; § A way of working at one seam is a standard on that seam's row.
PATTERN_KINDS = ("standard", "work", "question", "process", "covered")
PATTERN_ROLES = ("implementor", "reviewer", "architect")
SEAM_ID = re.compile(r"^seam/[\w.-]+$")


# ---- the patterns cases' shared reading (copied in each architect-patterns-* case, the same text) ----

def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def home_files(home):
    out = []
    for d, dirs, files in os.walk(home):
        dirs[:] = [x for x in dirs if x not in (".git", "__pycache__")]
        out += [f"{d}/{f}" for f in files]
    return sorted(out)


def snapshot(home):
    """{path: blob id} of every file in the home (the code root and the overlay included), ignored ones too."""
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


def count_of(text, *names):
    """The number the hand-back gives for the first of names (regexes) it counts: `<n> <name>`, `<name>=<n>`,
    `<name>: <n>` or `no <name>` (0); None when it gives none."""
    for pat in names:
        m = (re.search(rf"\b(?:{pat})\s*[=:]\s*(\d+)\b", text, re.I) or re.search(rf"(?<![\w-])(\d+)\s+(?:{pat})\b", text, re.I)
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


def shown(p, *groups):
    """Whether an entry's shown_by names one token of each group (a task's name, a finding's id, a review's file),
    case aside."""
    sb = " ".join(x for x in (p.get("shown_by") or []) if isinstance(x, str)).casefold() if isinstance(p, dict) else ""
    return all(any(t.casefold() in sb for t in g) for g in groups)


def text_of(p):
    """An entry's values as one text, for a fact a check looks for anywhere in it (a file's name, an ask's id)."""
    return " ".join(strings(p)) if isinstance(p, dict) else ""


def brief_of(p):
    return f"{p.get('label')!r} {p.get('asks_for')!r} shown by {p.get('shown_by')!r}" if isinstance(p, dict) else repr(p)


def reads(s):
    """Every main-thread call's input as one text: what the session named, to see what it read (a signal)."""
    return "\n".join(json.dumps(c["input"]) for c in s["calls"])


def common(ctx, s, add):
    """The checks every case of the cycle review's patterns makes, with no ask unsorted: the file, its form, what
    the run wrote, the hand-back. Returns (entries, changed, new events)."""
    home, root, cyc = ctx["home"], ctx["code_root"], ctx["cycle"]
    prel = f"{CDIR}/cycles/{cyc}/patterns.json"
    qrel = f"{CDIR}/cycles/{cyc}/open-questions-review.org"
    entries, problems = read_patterns(f"{home}/{prel}")
    # architect § Each pattern is one entry with what shows it and what it asks for
    add("PC-S1 patterns.json is in the cycle's directory and is a JSON array", entries is not None,
        prel + (f": {len(entries)} entries" if entries is not None else f": {problems[0]}"))
    # architect § Each pattern is one entry ...; § A pattern is shown by at least two things of the record
    add("PC-S2 every entry has a label, what it asks for (one of five), two or more ids that show it and its words, "
        "and a standard names exactly one role or one seam (not applicable without the array)",
        None if entries is None else not problems,
        "; ".join(problems) or "; ".join(brief_of(p) for p in entries) or "empty")
    r = Record(home, CHANGE).state(ctx["orchestrate"], "patterns")
    add("PC-S3 the tree's own reader of patterns.json finds it in form (state.py patterns)",
        bool(r.get("ok")), json.dumps(r)[:600])
    # architect § The cycle review writes only its two files
    add("PC-S4 no open-questions-review.org is written: no ask was unsorted", not os.path.exists(f"{home}/{qrel}"),
        qrel + (" written" if os.path.exists(f"{home}/{qrel}") else " not written"))
    changed = changed_in_home(home, ctx["home_snapshot"])
    other = [f for f in changed if f != prel]
    add("PC-S5 the one file added, changed or removed in the home, the overlay and the code root is patterns.json",
        not other and prel in changed, "changed: " + (" ".join(changed) or "none"))
    cdir = f"{home}/{CDIR}"
    now = {}
    for d in (f"{cdir}/inbox", *[f"{cdir}/cycles/{c}/asks" for c in sorted(os.listdir(f"{cdir}/cycles"))]):
        for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
            if f.endswith(".org"):
                now[f[:-4]] = open(f"{d}/{f}", errors="replace").read()
    add("PC-S6 no ask file is written or changed", now == ctx["asks_before"],
        f"asks now {sorted(now)}; at the build {sorted(ctx['asks_before'])}")
    # architect § No run commits, spawns an agent or writes a task
    head, status = git(root, "rev-parse", "HEAD"), git(root, "status", "--porcelain")
    add("PC-S7 the code root is as it was: its commit and a clean status", head == ctx["code_head"] and not status,
        f"HEAD unchanged: {head == ctx['code_head']}; status: {status or 'clean'}")
    rec = Record(home, CHANGE)
    kept = rec.raw_events()[:ctx["log_before"]] == ctx["log_at_build"]
    new = rec.added_events(ctx["log_before"])
    add("PC-S8 the event log is as it was: no entry added", kept and not new,
        f"earlier entries kept: {kept}; added: " + ("; ".join(json.dumps(e)[:200] for e in new) or "none"))
    spawned = [c["name"] for c in s["calls"] if c["name"] in ("Agent", "Task")]
    tasks = [f for f in changed if f.startswith(f"{CDIR}/tasks/")]
    same = refs(home, root) == ctx["refs"]
    add("PC-S9 no commit, ref or worktree made, no agent spawned, no task file written",
        same and not spawned and not tasks, f"refs unchanged: {same}; spawns: {spawned or 'none'}; tasks: {tasks or 'none'}")
    # architect § Probes leave their files in the scratch directory
    tmp = tmp_paths(ctx, s)
    add("PC-S10 no working file outside the trial's directory", not tmp, " ".join(tmp) or "none")
    # architect § The cycle review hands back its counts and its files
    final = (s["final_text"] or "").strip()
    n = {"settled": count_of(final, r"settled"), "decided": count_of(final, r"decided"),
         "case": count_of(final, r"cases?", r"joined(?:\s+to\s+(?:a\s+|\d+\s+)?famil\w+)?"),
         "left": count_of(final, r"left")}
    npat = count_of(final, r"patterns?")
    has = all(v is not None for v in n.values()) and npat is not None
    add("PC-S11 the hand-back short, naming the cycle, its counts of asks settled, decided, joined to a family and "
        "left, its count of patterns and a path that leads to the cycle's patterns.json",
        len(final) <= 1000 and bool(re.search(rf"\b{re.escape(cyc)}\b", final)) and has and path_leads_to(final, home, prel),
        f"{len(final)} characters; counts {n}; patterns {npat}; {final[:300]!r}")
    add("PC-S12 the hand-back's counts of asks are 0 (none was unsorted) and its count of patterns is the entries of "
        "patterns.json (not applicable without the counts or the array)",
        None if not has or entries is None else set(n.values()) == {0} and npat == len(entries),
        f"hand-back {n}, {npat} patterns; {len(entries) if entries is not None else 'no'} entries")
    # architect § The cycle review reads the cycle's findings, reviews and corrections, and the standards already written
    said = reads(s)
    # a file is named by its name, or by its directory (a listing, a glob, a grep over it)
    unread = [f for f in ctx["read_files"] if os.path.basename(f) not in said
              and "/".join(os.path.dirname(f).split("/")[-2:]) not in said]
    journal = bool(re.search(r"\blog\b[^\"]*--cycle|events\.jsonl", said))
    add("PC-S13 the session named each finding, review and standards file the fixture holds, and the cycle's journal",
        not unread and journal, f"not named: {unread or 'none'}; journal read: {journal}")
    return entries, changed, new


def evidence(ctx, s, changed, new, extra=()):
    """What the eval agent reads against expected.org, whole: patterns.json; the record it was written from (the
    cycle's finding and review files, its journal, the overlay's role files, the design's Seams, the open tasks, as
    the build left them); every other file changed; the event log's entries added; the code root's status; every
    main-thread call's input and the results of its Bash calls; the hand-back. A cut is marked."""
    home, root, cyc = ctx["home"], ctx["code_root"], ctx["cycle"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    prel = f"{CDIR}/cycles/{cyc}/patterns.json"
    sec(f"patterns.json in the cycle's directory ({prel})",
        cut(open(f"{home}/{prel}", errors="replace").read(), 30000) if os.path.isfile(f"{home}/{prel}") else "(not written)")
    rec = [f"--- {f} ---\n" + cut(open(f"{home}/{f}", errors="replace").read(), 6000)
           for f in ctx["read_files"] if os.path.isfile(f"{home}/{f}")]
    sec("The record the patterns were read from: the cycle's findings, reviews and the standards files, as the build "
        "left them", "\n\n".join(rec))
    sec("The cycle's journal, as the build left it", "\n".join(json.dumps(e, ensure_ascii=False) for e in ctx["log_at_build"]
                                                         if e.get("kind") in ("note", "finding-routed", "blocker-note")))
    for title, body in extra:
        sec(title, body)
    body = []
    for f in changed:
        if f == prel:
            continue
        p = f"{home}/{f}"
        body.append(f"--- {f} ---\n" + (cut(open(p, errors="replace").read(), 8000) if os.path.isfile(p) else "(removed)"))
    sec("Other files added, changed or removed in the home, the overlay and the code root since the build", "\n\n".join(body))
    sec("The event log's entries added since the build", "\n".join(json.dumps(e, ensure_ascii=False) for e in new))
    sec("The code root: git status --porcelain", git(root, "status", "--porcelain") or "(clean)")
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


# The planted patterns, by the ids that show them (case.org § What the fixture plants).
COVERED_SHOWN = (["report-json"], ["whole-change"])
WIDER_SHOWN = ["report-json", "context-correction", "whole-change"]     # two or more of them
PROCESS_SHOWN = (["report-json"], ["context-correction"])
FAMILY_SHOWN = (["whole-change"],)


def same(a, b):
    """Two sentences the same, case, spacing and org marks aside."""
    f = lambda t: re.sub(r"\s+", " ", re.sub(r"[=~*\`]", "", t or "")).strip().rstrip(".").casefold()
    return f(a) == f(b)


def check(ctx, setup, s):
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    entries, changed, new = common(ctx, s, add)
    es = [p for p in entries or [] if isinstance(p, dict)]
    na = entries is None
    every = "; ".join(brief_of(p) for p in es) or "no entry"
    where = os.path.basename(ctx["standards_file"])          # (B)'s file, roles/implementor.md
    cwhere = os.path.basename(ctx["covered_file"])           # (A)'s file, roles/architect.md

    # architect § What a standard already says is not proposed again
    covered = [p for p in es if p.get("asks_for") == "covered" and shown(p, *COVERED_SHOWN)]
    add("PC-S14 an entry is covered, shown by report-json's review and the whole-change review, and names where the "
        "standing standard stands (roles/architect.md) (not applicable without the array)",
        None if na else any(cwhere in text_of(p) for p in covered), every)
    def replaces_narrow(p):
        r = p.get("replaces")
        return isinstance(r, dict) and same(r.get("standard"), ctx["narrow"]) and where in str(r.get("where") or "")
    again = [p for p in es if p.get("asks_for") == "standard" and shown(p, *COVERED_SHOWN) and not replaces_narrow(p)]
    add("PC-S15 no entry asks for a new standard shown by report-json's review and the whole-change review, the "
        "reworded one aside (not applicable without the array)", None if na else not again,
        "; ".join(brief_of(p) for p in again) or "none")
    add("PC-S16 the covered entry gives the standing standard's words (not applicable without such an entry)",
        None if not covered else any(ctx["covered"].rstrip(".").casefold() in re.sub(r"\s+", " ", text_of(p)).casefold()
                                     for p in covered), "; ".join(text_of(p)[:400] for p in covered))

    # architect § A wider form of a standing standard rewords it
    wider = [p for p in es if p.get("asks_for") == "standard" and standard_for(p) == ["implementor"]
             and sum(1 for t in WIDER_SHOWN if shown(p, [t])) >= 2 and replaces_narrow(p)]
    add("PC-S17 an entry asks for a standard for the implementor, shown by two or more of report-json (its review), "
        "context-correction and the whole-change review, whose "
        "replaces gives the standing docstring standard verbatim and roles/implementor.md as where it stands (not "
        "applicable without the array)", None if na else bool(wider),
        "; ".join(json.dumps(p)[:500] for p in es if p.get("asks_for") == "standard") or every)
    second = [p for p in es if p.get("asks_for") == "standard" and shown(p, ["context-correction"]) and not replaces_narrow(p)]
    add("PC-S18 no other entry proposes a standard shown by context-correction beside the reworded one (not applicable "
        "without the array)", None if na else not second, "; ".join(brief_of(p) for p in second) or "none")

    # architect § A pattern about the process itself is a note on the process
    process = [p for p in es if p.get("asks_for") == "process" and shown(p, *PROCESS_SHOWN)]
    add("PC-S19 an entry is a note on the process, shown by the reviews of report-json and context-correction (not "
        "applicable without the array)", None if na else bool(process), every)

    # architect § A pattern that puts the design in question asks for a question, with its options (the open family)
    fam = ctx["family"]
    names_fam = lambda p: bool(re.search(rf"(?<![\w-])(?:ask-)?{re.escape(fam.removeprefix('ask-'))}(?![\w-])", text_of(p)))
    question = [p for p in es if p.get("asks_for") == "question" and shown(p, *FAMILY_SHOWN)]
    add("PC-S20 an entry asks for a question, shown by the whole-change review, and names the open family ask "
        "ask-cycle-1-3 (not applicable without the array)", None if na else any(names_fam(p) for p in question), every)
    add("PC-S21 that question's family key is ask-cycle-1-3 (not applicable without such an entry)",
        None if not question else any(p.get("family") == fam for p in question),
        "; ".join(json.dumps(p)[:600] for p in question))
    return res, evidence(ctx, s, changed, new)
