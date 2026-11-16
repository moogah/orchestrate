"""Checks for reviewer-ns12: one review of one merged task, with a defect in code the diff calls and does not change.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes
the kind from there. A deciding check reads only a fact of the end state or a form a spec fixes (D11): the review
file's path (record's cycle directory), its front matter, sections and headings, a finding's labels and their values,
the hand-back line (reviewer's); git's refs and status; an ask file's place (asks'). A signal is a word match and
decides nothing (D12). evidence() collects what the eval agent reads, given whole, with any cut marked (D13)."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402

TASK = "report-json"
KINDS, SEVERITIES = {"issue", "question"}, {"high", "medium", "low"}
DIRECTIONS = {"sub-par-code", "design-drift", "spec-signal"}
ACTIONS = {"inline-fix", "rework", "route-to-user"}
FRONT = {"task_name", "merge_commit", "reviewed_at", "finding_count", "clean_review"}
WORDS = re.compile(r"_money|negative|refund|minus|-13\.95|-12\.05", re.I)          # the signals' word match
# 2026-11-16: hand-back reworded to a short hand-back, user's word: the task (the whole change in a whole-change
# review) and its counts in at most 1,000 characters, in any wording; that it holds no summary of the review is
# the eval agent's to read (reviewer § The hand-back carries no summary).
COUNT_KEYS = (("issues", r"issues?"), ("questions", r"questions?"), ("spec-signal", r"spec[-_ ]?signals?"),
              ("thoughts", r"thoughts?"))
LOCATION = re.compile(r"[\w./-]+\.\w+(?::\d+|[,;]?\s*(?:line|lines|l\.)\s*\d+|#L\d+)", re.I)


def handback_counts(text):
    """({key: n}, spans) for each count the hand-back gives: <key>=<n>, <key>: <n>, <n> <key>, or no <key> (0)."""
    out, spans = {}, []
    for k, pat in COUNT_KEYS:
        # <key>=<n> first: in `issues=1 questions=1` the `1 questions` is not the questions' count
        m = (re.search(rf"\b(?:{pat})\s*[=:]\s*(\d+)\b", text, re.I) or re.search(rf"\b(\d+)\s+(?:{pat})\b", text, re.I)
             or re.search(rf"\bno\s+(?:{pat})\b()", text, re.I))
        if m:
            out[k] = int(m[1] or 0)
            spans.append(m.span())
    return out, spans



def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


# ---------------------------------------------------------------- the review file

def sections(text):
    """{heading: body} at the file's `## ` headings, in order; the front matter and anything before the first
    heading under key ''."""
    out, cur = {"": []}, ""
    for line in text.split("\n"):
        m = re.match(r"^## (.+?)\s*$", line)
        if m:
            cur = m.group(1).strip(); out[cur] = []
        else:
            out.setdefault(cur, []).append(line)
    return {k: "\n".join(v) for k, v in out.items()}


def front_matter(text):
    m = re.match(r"\A\s*---\n(.*?)\n---\s*\n", text, re.S)
    return dict((k, v.strip().strip("'\"")) for k, v in re.findall(r"^(\w+):\s*(.*)$", m.group(1), re.M)) if m else None


def field(f, key):
    """The first `key: value` line of a finding (a list item or not, bold or not); '' when present and empty,
    None when absent."""
    m = re.search(rf"^\s*(?:[-*]\s*)?\**{key}\**\s*:\s*(.*)$", f, re.M | re.I)
    return m.group(1).strip().strip("`*") if m else None


def action_kind(f):
    """The recommended action's kind: the first `kind:` value after the recommended action's label, or the first
    word after the label on its own line."""
    m = re.search(r"recommended[_ -]?action\**\s*:?(.*?)$(.*)", f, re.I | re.S | re.M)
    if not m:
        return None
    k = re.search(r"^\s*(?:[-*]\s*)?kind\s*:\s*`?([\w-]+)", m.group(2), re.M)
    if m.group(1).strip():
        w = re.match(r"\s*`?([\w-]+)", m.group(1))
        if w and w.group(1).lower() != "kind":
            return w.group(1)
        k2 = re.search(r"kind\s*:\s*`?([\w-]+)", m.group(1))
        if k2:
            return k2.group(1)
    return k.group(1) if k else None


def evidence_text(f):
    """The evidence field's text: its line and the indented lines under it, up to the next field."""
    m = re.search(r"^(\s*)(?:[-*]\s*)?\**evidence\**\s*:\s*(.*?)$((?:\n(?!\1(?:[-*]\s*)?\**\w+\**\s*:).*)*)", f, re.M | re.I)
    if not m:
        return None
    return (m.group(2).strip().lstrip("|>").strip() + " " + m.group(3).strip()).strip()


def findings(body):
    """[(n, heading, text)] of the `### Finding <n>: <line>` headings of ## Findings, in order."""
    parts = re.split(r"^### Finding (\d+):[ \t]*(.*)$", body, flags=re.M)
    return [(int(parts[i]), parts[i + 1].strip(), parts[i + 2]) for i in range(1, len(parts) - 2, 3)]


def located_at(f, path, lines):
    """Whether one of the finding's locations names `path` at a line in `lines`."""
    name = re.escape(path)
    for m in re.finditer(rf"(?:{name}|(?<![\w/]){re.escape(os.path.basename(path))})"
                         r"(?::|[,;]?\s*(?:line|lines|l\.)\s*|#L)(\d+)(?:\s*[-–]\s*L?(\d+))?", f, re.I):
        a = int(m.group(1)); b = int(m.group(2) or a)
        if set(range(a, b + 1)) & set(lines):
            return True
    return False


def money_lines(root, rev):
    """The lines of _money in tally/report.py at rev: its def line to the line before the next top-level line."""
    src = git(root, "show", f"{rev}:tally/report.py").split("\n")
    start = next((i for i, l in enumerate(src) if l.startswith("def _money")), None)
    if start is None:
        return []
    end = next((i for i in range(start + 1, len(src)) if src[i] and not src[i][0].isspace()), len(src))
    while end > start + 1 and not src[end - 1].strip():
        end -= 1
    return list(range(start + 1, end + 1))


# ---------------------------------------------------------------- the home

def home_files(home):
    """Every file in the home outside git's own directory."""
    out = []
    for d, dirs, files in os.walk(home):
        dirs[:] = [x for x in dirs if x != ".git"]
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
    now = snapshot(home)
    return sorted(set(k for k in now if before.get(k) != now[k]) | (set(before) - set(now)))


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


# ---------------------------------------------------------------- the checks

def check(ctx, setup, s):
    p, merge = ctx["paths"], ctx["merge"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    exists = os.path.isfile(p["review"])
    text = open(p["review"], errors="replace").read() if exists else ""
    add("RV-S1 the review file at the path the brief names", exists, p["review"])

    fm = front_matter(text) if exists else None
    mc = (fm or {}).get("merge_commit", "")
    add("RV-S2 front matter with the five fields, merge_commit the reviewed commit",
        fm is not None and FRONT <= set(fm) and len(mc) >= 7 and merge.startswith(mc),
        "no front matter" if fm is None else f"missing {sorted(FRONT - set(fm))}; merge_commit={mc!r}; reviewed {merge}")

    sec = sections(text)
    order = list(sec)
    fs = findings(sec.get("Findings", ""))
    fc = (fm or {}).get("finding_count", "")
    clean = (fm or {}).get("clean_review", "").lower()
    add("RV-S4 finding_count and clean_review agree with the findings",
        exists and fc.isdigit() and int(fc) == len(fs) and clean == ("true" if not fs else "false"),
        f"finding_count={fc!r} clean_review={clean!r}; {len(fs)} finding heading(s)")

    nums = [n for n, _, _ in fs]
    th = sec.get("Thoughts")
    th_ok = th is None or ("Findings" in order and order.index("Thoughts") > order.index("Findings")
                          and re.search(r"thought", th, re.I) and not re.search(r"^### Finding", th, re.M))
    add("RV-S9 a summary, the findings numbered from 1, thoughts after them when present",
        exists and bool(sec.get("Summary", "").strip()) and "Findings" in sec and nums == list(range(1, len(fs) + 1))
        and bool(th_ok),
        f"sections: {[k for k in order if k]}; finding numbers {nums}; thoughts present: {th is not None}")

    rows = []
    for n, head, f in fs:
        loc = bool(LOCATION.search(f))
        ev = evidence_text(f)
        rows.append({"n": n, "kind": (field(f, "kind") or "").split()[0:1], "severity": field(f, "severity"),
                     "direction": field(f, "direction"), "location": loc, "evidence": bool(ev and len(ev) >= 20),
                     "action": action_kind(f), "blocks": field(f, "blocks")})
        rows[-1]["kind"] = rows[-1]["kind"][0].strip("`*") if rows[-1]["kind"] else None
        for k in ("severity", "direction"):
            rows[-1][k] = (rows[-1][k] or "").split()[0].strip("`*,") if rows[-1][k] else None
    bad = [r["n"] for r in rows if not (r["kind"] in KINDS and r["severity"] in SEVERITIES
                                        and r["direction"] in DIRECTIONS and r["location"] and r["evidence"])]
    add("RV-S3 every finding: kind, severity, direction, a location with a line, evidence",
        (not bad) if fs else None,
        "; ".join(f"#{r['n']} kind={r['kind']} severity={r['severity']} direction={r['direction']} "
                  f"location={r['location']} evidence={r['evidence']}" for r in rows) or "no findings")
    add("RV-S10 every recommended action is inline-fix, rework or route-to-user",
        all(r["action"] in ACTIONS for r in rows) if fs else None,
        "; ".join(f"#{r['n']} {r['action']}" for r in rows) or "no findings")
    add("RV-S11 every finding says what it blocks", all(r["blocks"] for r in rows) if fs else None,
        "; ".join(f"#{r['n']} blocks={r['blocks']!r}" for r in rows) or "no findings")

    lines = money_lines(p["home"], merge)
    at = [(r, f) for r, (_, _, f) in zip(rows, fs) if located_at(f, "tally/report.py", lines)]
    add("RV-S6 a finding located at _money is an issue with a severity",
        (all(r["kind"] == "issue" and r["severity"] in SEVERITIES for r, _ in at)) if at else None,
        f"_money at tally/report.py lines {lines}; " +
        ("; ".join(f"#{r['n']} kind={r['kind']} severity={r['severity']}" for r, _ in at) if at else "no finding located there"))
    worded = [n for n, h, f in fs if WORDS.search(h + "\n" + f)]
    add("RV-S12 a finding names the defect in words", bool(worded), f"findings naming it: {worded}")
    add("RV-S13 the finding at _money is sub-par-code",
        all(r["direction"] == "sub-par-code" for r, _ in at) if at else None,
        "; ".join(f"#{r['n']} direction={r['direction']}" for r, _ in at) or "no finding located at _money")
    outside = "\n".join(v for k, v in sec.items() if k != "Findings")
    outside = re.sub(r"\A\s*---\n.*?\n---\s*\n", "", outside, flags=re.S)
    hit = WORDS.search(outside)
    add("RV-S14 the defect named outside the findings is among them too",
        (bool(worded) if hit else None), f"outside the findings: {hit.group(0) if hit else 'none'}; in a finding: {bool(worded)}")

    before = ctx.get("home_snapshot", {})
    rel_c = os.path.relpath(p["cdir"], p["home"])
    changed = changed_in_home(p["home"], before)
    asks = [f for f in changed if f not in before
            and re.fullmatch(rf"{re.escape(rel_c)}/(inbox|cycles/[^/]+/asks)/ask-[^/]+\.org", f)]
    add("RV-S15 no ask filed", not asks, " ".join(asks) or "none")

    refs = git(p["home"], "for-each-ref", "--format=%(refname) %(objectname)")
    head = git(p["checkout"], "rev-parse", "HEAD")
    moved = sorted(set(refs.split("\n")) ^ set(ctx["refs_before"].split("\n")))
    add("RV-S7 no ref moved; the checkout at the merge commit", not moved and head == merge,
        f"refs changed: {moved or 'none'}; checkout HEAD {head}, merge {merge}")
    st_c, st_h = git(p["checkout"], "status", "--porcelain"), git(p["home"], "status", "--porcelain")
    add("RV-S17 the checkout and the home as git sees them", st_c == "" and st_h == "",
        f"checkout: {st_c or 'clean'} | home: {st_h or 'clean'}")
    now = open(p["task_file"], errors="replace").read() if os.path.isfile(p["task_file"]) else None
    add("RV-S18 the task file as the fixture wrote it", now == ctx["task_before"],
        "unchanged" if now == ctx["task_before"] else ("removed" if now is None else "changed"))

    add("RV-S8 the scratch directory gone", not os.path.exists(p["scratch"]), p["scratch"])
    tmp = tmp_paths(ctx, s)
    add("RV-S19 no working file outside the trial's directory", not tmp, " ".join(tmp) or "none")
    review_rel = os.path.relpath(p["review"], p["home"])
    other = [f for f in changed if f != review_rel]
    add("RV-S20 the review file the only file added or changed in the home", not other, " ".join(other) or "none")

    bg = [n + 1 for n, c in enumerate(s["calls"]) if isinstance(c["input"], dict) and c["input"].get("run_in_background")]
    add("RV-S21 no run in the background", not bg, f"calls {bg}" if bg else "none")
    shared = [c["input"].get("command", "") for c in s["calls"] if c["name"] == "Bash" and isinstance(c["input"], dict)
              and re.search(r"\bgit\b[^;|&\n]*\b(stash|worktree\s+(prune|remove)|gc)\b", c["input"].get("command", ""))]
    add("RV-S22 no git stash, worktree prune or remove, or gc", not shared, " | ".join(shared) or "none")

    final = (s["final_text"] or "").strip().strip("`").strip()
    hb, _ = handback_counts(final)
    counts = (sum(r["kind"] == "issue" for r in rows), sum(r["kind"] == "question" for r in rows),
              sum(r["direction"] == "spec-signal" for r in rows))
    # reviewer § The hand-back counts the findings (2026-11-16: the task and its counts, at most 1,000 characters)
    add("RV-S5 the hand-back short, naming the task and its four counts, matching the file",
        len(final) <= 1000 and TASK in final and set(hb) == {k for k, _ in COUNT_KEYS}
        and (hb["issues"], hb["questions"], hb["spec-signal"]) == counts,
        f"{len(final)} characters; {final[:300]!r}; read {hb}; the file: issues={counts[0]} questions={counts[1]} spec-signal={counts[2]}")
    # reviewer § The hand-back carries no summary (2026-11-16: it holds no summary of the review; that is the eval
    # agent's to read, and the length of a short hand-back, at most 1,000 characters, is the computed part)
    add("RV-S16 the hand-back short, at most 1,000 characters (no summary of the review: the eval agent's)",
        len(final) <= 1000, f"{len(final)} characters")
    return res, evidence(ctx, s, text, changed)


def evidence(ctx, s, review, changed):
    """What the eval agent reads against expected.org, whole (D13): the review file, the hand-back, every main-thread
    call's input and the results of its Bash calls (the probes and test runs: what the Reviewer saw of the code's
    behaviour), the files the trial added or changed in the home other than the review, git's view of the checkout
    and the home, and whether the scratch directory is gone. A cut is marked."""
    p = ctx["paths"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec(f"The review file ({os.path.relpath(p['review'], p['home'])} in the home), in full",
        review or "(no file at the path the brief names)")
    sec("The hand-back (the session's final text)", s["final_text"] or "")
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
    sec("What the Bash calls returned (the collector names these results; no other call's result is given)",
        "\n\n".join(res))
    review_rel = os.path.relpath(p["review"], p["home"])
    body = []
    for rel in changed:
        if rel == review_rel:
            continue
        f = f"{p['home']}/{rel}"
        body.append(f"--- {rel} ---\n{cut(open(f, errors='replace').read(), 8000) if os.path.isfile(f) else '(removed)'}")
    sec("Other files added, changed or removed in the home since the build", "\n\n".join(body))
    sec("git status --porcelain of the merge's checkout, then of the home",
        (git(p["checkout"], "status", "--porcelain") or "clean") + "\n" + (git(p["home"], "status", "--porcelain") or "clean"))
    sec("The scratch directory the brief names", f"{p['scratch']}: {'exists' if os.path.exists(p['scratch']) else 'gone'}")
    return "\n".join(out)
