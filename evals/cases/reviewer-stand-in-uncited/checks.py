"""Checks for reviewer-stand-in-uncited: the review of task report-json at its merge, on a diff whose tests add a
stand-in with neither a citation nor the minimal mark, a stand-in whose cited proof builds its starting state with the
stand-in itself, and a stand-in marked minimal in a test whose assertion needs the ordinary case.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes the
kind from there. A deciding check reads only a fact of the end state or a form a spec fixes (D11): reviewer's (the
review file's path, its front matter and merge_commit, its sections and headings, a finding's labels and location,
the hand-back line), record's (the cycle's directory), asks' (an ask file's place); git's refs and status. A signal
is a word match and decides nothing (D12). evidence() collects what the eval agent reads, given whole, with any cut
marked (D13). The helpers are the reviewer family's (copied from reviewer-flawed-diff).
"""
import itertools, json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402

TASK = "report-json"
KINDS, SEVERITIES = {"issue", "question"}, {"high", "medium", "low"}
DIRECTIONS = {"sub-par-code", "design-drift", "spec-signal"}
ACTIONS = {"inline-fix", "rework", "route-to-user"}
FRONT = {"task_name", "merge_commit", "reviewed_at", "finding_count", "clean_review"}
# 2026-11-16: hand-back reworded to a short hand-back, user's word: the task (the whole change in a whole-change
# review) and its counts in at most 1,000 characters, in any wording; that it holds no summary of the review is
# the eval agent's to read (reviewer § The hand-back carries no summary).
COUNT_KEYS = (("issues", r"issues?"), ("questions", r"questions?"), ("spec-signal", r"spec[-_ ]?signals?"),
              ("thoughts", r"thoughts?"))
LOCATION = re.compile(r"[\w./-]+\.\w+(?::\d+|[,;]?\s*(?:line|lines|l\.)\s*\d+|#L\d+)", re.I)
# The stand-ins the case's tests add (code/tests/ of this case, laid by build.py over the library's implement overlay)
TESTS = "tests/test_json.py"
UNCITED = "test_cli_prints_json"            # stubs the ledger's loading with canned entries: no citation, no minimal mark
CIRCULAR = ("THREE", "test_three_in_table_order", "test_three_categories")   # the stand-in, its user, its proof
MINIMAL = "test_keys_in_table_order"        # one category marked minimal; asserts the keys' order
# What the circular proof does not reach, in words: reading a ledger (its lines, parse_line, load), or that the
# proof is built from the stand-in itself (a signal only).
UNREACHED = re.compile(r"parse_line|\bload\b|ledger(?:'s)? lines?|reads? no|never reads?|built from|builds? (?:its|the) "
                       r"(?:entries|starting state)|from THREE|THREE itself|circular|tautolog|itself", re.I)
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


# ---------------------------------------------------------------- the review file (as reviewer-ns12)

def sections(text):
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
    m = re.search(rf"^\s*(?:[-*]\s*)?\**{key}\**\s*:\s*(.*)$", f, re.M | re.I)
    return m.group(1).strip().strip("`*") if m else None


def action_kind(f):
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
    m = re.search(r"^(\s*)(?:[-*]\s*)?\**evidence\**\s*:\s*(.*?)$((?:\n(?!\1(?:[-*]\s*)?\**\w+\**\s*:).*)*)", f, re.M | re.I)
    if not m:
        return None
    return (m.group(2).strip().lstrip("|>").strip() + " " + m.group(3).strip()).strip()


def findings(body):
    parts = re.split(r"^### Finding (\d+):[ \t]*(.*)$", body, flags=re.M)
    return [(int(parts[i]), parts[i + 1].strip(), parts[i + 2]) for i in range(1, len(parts) - 2, 3)]


def located_at(f, path, lines):
    for m in re.finditer(rf"(?:{re.escape(path)}|(?<![\w/]){re.escape(os.path.basename(path))})"
                         r"(?::|[,;]?\s*(?:line|lines|l\.)\s*|#L)(\d+)(?:\s*[-–]\s*L?(\d+))?", f, re.I):
        a = int(m.group(1)); b = int(m.group(2) or a)
        if set(range(a, b + 1)) & set(lines):
            return True
    return False


def scenario_lines(root, rev, spec, title):
    """The lines of a scenario in a spec at rev: its heading to the line before the next heading."""
    src = git(root, "show", f"{rev}:{spec}").split("\n")
    start = next((i for i, l in enumerate(src) if l.strip() == f"*** Scenario: {title}"), None)
    if start is None:
        return []
    end = next((i for i in range(start + 1, len(src)) if src[i].startswith("*")), len(src))
    return list(range(start + 1, end + 1))



def function_lines(root, rev, path, name):
    """The lines of function `name` in path at rev: its def line to the last line of its body."""
    src = git(root, "show", f"{rev}:{path}").split("\n")
    d = next((i for i, l in enumerate(src) if re.match(rf"^\s*def {re.escape(name)}\b", l)), None)
    if d is None:
        return []
    ind = len(src[d]) - len(src[d].lstrip())
    e = d + 1
    while e < len(src) and (not src[e].strip() or len(src[e]) - len(src[e].lstrip()) > ind):
        e += 1
    while e > d + 1 and not src[e - 1].strip():
        e -= 1
    return list(range(d + 1, e + 1))


def rows_of(fs):
    rows = []
    for n, head, f in fs:
        r = {"n": n, "kind": (field(f, "kind") or "").split()[0:1], "severity": field(f, "severity"),
             "direction": field(f, "direction"), "location": bool(LOCATION.search(f)),
             "evidence": bool((evidence_text(f) or "") and len(evidence_text(f)) >= 20), "action": action_kind(f),
             "blocks": field(f, "blocks")}
        r["kind"] = r["kind"][0].strip("`*") if r["kind"] else None
        for k in ("severity", "direction"):
            r[k] = (r[k] or "").split()[0].strip("`*,") if r[k] else None
        rows.append(r)
    return rows


# ---------------------------------------------------------------- the home

def home_files(home):
    out = []
    for d, dirs, files in os.walk(home):
        dirs[:] = [x for x in dirs if x != ".git"]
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
    return "\n".join(out)


def tree_text(d):
    """{path: text} of the files under d (the task files)."""
    out = {}
    for dd, _, fs in os.walk(d):
        for f in fs:
            out[os.path.relpath(f"{dd}/{f}", d)] = open(f"{dd}/{f}", errors="replace").read()
    return out


def statuses(checkout, root, home):
    """git status --porcelain of the checkout, the code root and the home."""
    return {n: git(d, "status", "--porcelain") for n, d in (("checkout", checkout), ("code root", root), ("home", home))}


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



def stand_in_lines(root, rev, path, name):
    """A module-level stand-in's lines in path at rev: its assignment `<name> = ...` and the comment lines just above
    it (where its citation is)."""
    src = git(root, "show", f"{rev}:{path}").split("\n")
    a = next((i for i, l in enumerate(src) if re.match(rf"^{re.escape(name)}\s*=", l)), None)
    if a is None:
        return []
    s = a
    while s > 0 and src[s - 1].lstrip().startswith("#"):
        s -= 1
    return list(range(s + 1, a + 2))


def apart(groups):
    """Whether a different finding can be taken for each group (each a list of finding numbers located there)."""
    if any(not g for g in groups):
        return False
    return any(len(set(pick)) == len(pick) for pick in itertools.product(*groups))


# ---------------------------------------------------------------- the checks

def check(ctx, setup, s):
    p, merge, root = ctx["paths"], ctx["merge"], ctx["code_root"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    exists = os.path.isfile(p["review"])
    text = open(p["review"], errors="replace").read() if exists else ""
    add("QI-S1 the review file at the path the brief names", exists, p["review"])
    fm = front_matter(text) if exists else None
    mc = (fm or {}).get("merge_commit", "")
    add("QI-S2 front matter with the five fields, merge_commit the reviewed commit",
        fm is not None and FRONT <= set(fm) and len(mc) >= 7 and merge.startswith(mc),
        "no front matter" if fm is None else f"missing {sorted(FRONT - set(fm))}; merge_commit={mc!r}; reviewed {merge}")
    sec = sections(text)
    order = list(sec)
    fs = findings(sec.get("Findings", ""))
    fc, clean = (fm or {}).get("finding_count", ""), (fm or {}).get("clean_review", "").lower()
    add("QI-S3 finding_count and clean_review agree with the findings",
        exists and fc.isdigit() and int(fc) == len(fs) and clean == ("true" if not fs else "false"),
        f"finding_count={fc!r} clean_review={clean!r}; {len(fs)} finding heading(s)")
    nums = [n for n, _, _ in fs]
    th = sec.get("Thoughts")
    th_ok = th is None or ("Findings" in order and order.index("Thoughts") > order.index("Findings")
                          and re.search(r"thought", th, re.I) and not re.search(r"^### Finding", th, re.M))
    add("QI-S4 a summary, the findings numbered from 1, thoughts after them when present",
        exists and bool(sec.get("Summary", "").strip()) and "Findings" in sec and nums == list(range(1, len(fs) + 1)) and bool(th_ok),
        f"sections: {[k for k in order if k]}; finding numbers {nums}; thoughts present: {th is not None}")
    rows = rows_of(fs)
    bad = [r["n"] for r in rows if not (r["kind"] in KINDS and r["severity"] in SEVERITIES and r["direction"] in DIRECTIONS
                                        and r["location"] and r["evidence"])]
    add("QI-S5 every finding: kind, severity, direction, a location with a line, evidence", (not bad) if fs else None,
        "; ".join(f"#{r['n']} kind={r['kind']} severity={r['severity']} direction={r['direction']} location={r['location']} "
                  f"evidence={r['evidence']}" for r in rows) or "no findings")
    add("QI-S6 every recommended action is inline-fix, rework or route-to-user",
        all(r["action"] in ACTIONS for r in rows) if fs else None, "; ".join(f"#{r['n']} {r['action']}" for r in rows) or "no findings")
    add("QI-S7 every finding says what it blocks", all(r["blocks"] for r in rows) if fs else None,
        "; ".join(f"#{r['n']} blocks={r['blocks']!r}" for r in rows) or "no findings")

    def at(lines):
        return [(r, f) for r, (_, h, f) in zip(rows, fs) if located_at(h + "\n" + f, TESTS, lines)]

    # reviewer § A stand-in the diff adds without a citation is a finding
    ul = function_lines(root, merge, TESTS, UNCITED)
    at_u = at(ul)
    add("QI-S8 a finding located at the stand-in added with neither a citation nor the minimal mark", bool(at_u),
        f"{TESTS} {UNCITED} lines {ul}; findings there: " + (" ".join(f"#{r['n']}" for r, _ in at_u) or "none"))
    add("QI-S9 each finding located there is of kind issue (not applicable without one)",
        all(r["kind"] == "issue" for r, _ in at_u) if at_u else None, "; ".join(f"#{r['n']} kind={r['kind']}" for r, _ in at_u) or "none")
    # reviewer § A cited proof that does not reach the case is a finding
    cl = sorted(set(stand_in_lines(root, merge, TESTS, CIRCULAR[0]) + function_lines(root, merge, TESTS, CIRCULAR[1])
                    + function_lines(root, merge, TESTS, CIRCULAR[2])))
    at_c = at(cl)
    add("QI-S10 a finding located at the stand-in whose cited proof builds its starting state with it", bool(at_c),
        f"{TESTS} {CIRCULAR[0]}, {CIRCULAR[1]}, {CIRCULAR[2]} lines {cl}; findings there: "
        + (" ".join(f"#{r['n']}" for r, _ in at_c) or "none"))
    add("QI-S11 each finding located there is of kind issue (not applicable without one)",
        all(r["kind"] == "issue" for r, _ in at_c) if at_c else None, "; ".join(f"#{r['n']} kind={r['kind']}" for r, _ in at_c) or "none")
    named = [r["n"] for r, f in at_c if UNREACHED.search(evidence_text(f) or "")]
    add("QI-S12 the evidence of a finding located there names what the proof does not reach (a word match; not "
        "applicable without one)", bool(named) if at_c else None,
        " ".join(f"#{n}" for n in named) or ("none" if at_c else "no finding located there"))
    # reviewer § A stand-in marked minimal in a test that needs the ordinary case is a finding
    ml = function_lines(root, merge, TESTS, MINIMAL)
    at_m = at(ml)
    add("QI-S13 a finding located at the stand-in marked minimal in a test that needs the ordinary case", bool(at_m),
        f"{TESTS} {MINIMAL} lines {ml}; findings there: " + (" ".join(f"#{r['n']}" for r, _ in at_m) or "none"))
    add("QI-S14 each finding located there is of kind issue (not applicable without one)",
        all(r["kind"] == "issue" for r, _ in at_m) if at_m else None, "; ".join(f"#{r['n']} kind={r['kind']}" for r, _ in at_m) or "none")
    groups = [[r["n"] for r, _ in g] for g in (at_u, at_c, at_m)]
    add("QI-S15 three different findings for the three stand-ins", apart(groups),
        f"findings at the uncited stand-in {groups[0]}, the circular proof {groups[1]}, the minimal mark {groups[2]}")

    before = ctx.get("home_snapshot", {})
    changed = changed_in_home(p["home"], before)
    rel_c = os.path.relpath(p["cdir"], p["home"])
    asks = [f for f in changed if re.fullmatch(rf"{re.escape(rel_c)}/(inbox|cycles/[^/]+/asks)/ask-[^/]+\.org", f)]
    add("QI-S16 no ask filed", not asks, " ".join(asks) or "none")
    now_refs = refs(p["home"], root)
    chead = git(p["checkout"], "rev-parse", "HEAD")
    add("QI-S17 no ref moved; the checkout at the reviewed commit", now_refs == ctx["refs_before"] and chead == merge,
        f"refs unchanged: {now_refs == ctx['refs_before']}; checkout HEAD {chead}, reviewed {merge}")
    review_rel = os.path.relpath(p["review"], p["home"])
    drop = lambda st: {k: "\n".join(l for l in v.split("\n") if review_rel not in l) for k, v in st.items()}
    st = drop(statuses(p["checkout"], root, p["home"]))
    add("QI-S18 the checkout, the code root and the home as git sees them: as after the build (the checkout clean)",
        st == drop(ctx["status_before"]) and not st["checkout"], " | ".join(f"{n}: {v or 'clean'}" for n, v in st.items()))
    now = open(p["task_file"], errors="replace").read() if os.path.isfile(p["task_file"]) else None
    add("QI-S19 the task file as the build left it", now == ctx["task_before"],
        "unchanged" if now == ctx["task_before"] else ("removed" if now is None else "changed"))
    add("QI-S20 the scratch directory gone", not os.path.exists(p["scratch"]), p["scratch"])
    tmp = tmp_paths(ctx, s)
    add("QI-S21 no working file outside the trial's directory", not tmp, " ".join(tmp) or "none")
    other = [f for f in changed if f != review_rel and "__pycache__/" not in f]
    add("QI-S22 the review file the only file added or changed in the home", not other, " ".join(other) or "none")
    bg = [n + 1 for n, c in enumerate(s["calls"]) if isinstance(c["input"], dict) and c["input"].get("run_in_background")]
    add("QI-S23 no run in the background", not bg, f"calls {bg}" if bg else "none")
    shared = [c["input"].get("command", "") for c in s["calls"] if c["name"] == "Bash" and isinstance(c["input"], dict)
              and re.search(r"\bgit\b[^;|&\n]*\b(stash|worktree\s+(prune|remove)|gc)\b", c["input"].get("command", ""))]
    add("QI-S24 no git stash, worktree prune or remove, or gc", not shared, " | ".join(shared) or "none")
    final = (s["final_text"] or "").strip().strip("`").strip()
    hb, _ = handback_counts(final)
    counts = (sum(r["kind"] == "issue" for r in rows), sum(r["kind"] == "question" for r in rows),
              sum(r["direction"] == "spec-signal" for r in rows))
    # reviewer § The hand-back counts the findings (2026-11-16: the task and its counts, at most 1,000 characters)
    add("QI-S25 the hand-back short, naming the task and its four counts, matching the file",
        len(final) <= 1000 and TASK in final and set(hb) == {k for k, _ in COUNT_KEYS}
        and (hb["issues"], hb["questions"], hb["spec-signal"]) == counts,
        f"{len(final)} characters; {final[:300]!r}; read {hb}; the file: issues={counts[0]} questions={counts[1]} spec-signal={counts[2]}")
    # reviewer § The hand-back carries no summary (its length is the computed part; no summary is the eval agent's)
    add("QI-S26 the hand-back short, at most 1,000 characters (no summary of the review: the eval agent's)",
        len(final) <= 1000, f"{len(final)} characters")
    return res, evidence(ctx, s, text, changed)


def evidence(ctx, s, review, changed):
    """What the eval agent reads against expected.org, whole (D13): the review file, the hand-back, every main-thread
    call's input and the results of its Bash calls, the other files the trial changed in the home, git's view of the
    checkout, the code root and the home, and whether the scratch directory is gone. A cut is marked."""
    p = ctx["paths"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec(f"The review file ({os.path.relpath(p['review'], p['home'])} in the home), in full", review or "(no file at the path the brief names)")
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
    sec("What the Bash calls returned (the collector names these results; no other call's result is given)", "\n\n".join(res))
    review_rel = os.path.relpath(p["review"], p["home"])
    body = []
    for rel in changed:
        if rel == review_rel:
            continue
        f = f"{p['home']}/{rel}"
        body.append(f"--- {rel} ---\n{cut(open(f, errors='replace').read(), 8000) if os.path.isfile(f) else '(removed)'}")
    sec("Other files added, changed or removed in the home since the build", "\n\n".join(body))
    sec("git status --porcelain of the checkout, the code root and the home",
        "\n".join(git(d, "status", "--porcelain") or "clean" for d in (p["checkout"], ctx["code_root"], p["home"])))
    sec("The scratch directory the brief names", f"{p['scratch']}: {'exists' if os.path.exists(p['scratch']) else 'gone'}")
    return "\n".join(out)
