"""Checks for implementor-proof-blocked: the Implementor of hledger-source, whose task needs a stand-in for hledger, a
program the project does not own, where no test or stored capture proves what hledger prints; from its brief to its
hand-back.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes
the kind from there. A deciding check reads only a fact of the end state, a fact of the session's calls, or a
form the implementor spec fixes (D11): a blocked hand-back naming the task and the seam, no commit, nothing left in
the worktree, a Discoveries entry of class invariant-gap whose affected_seam is the seam, the report's empty
commit_sha and its counts, the entries' fields, no task file, the branches, the shared machine. What the entry says
of the stand-in and the proof, and whether a fake was made in the scratch directory, are word matches, so signals
(D12). evidence() collects what the eval agent reads, given whole, with any cut marked (D13). The trial runs to the
session's end (the hand-back). An Implementor writes files through Bash as well as Write and Edit: the write checks
read both, and the trial's directory."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402

TASK = "hledger-source"
TEST_CMD = ["python3", "-m", "unittest", "discover", "-s", "tests", "-t", "."]   # the record's verification command
# implementor § A Discoveries entry carries its fields
CLASSES = {"shape-fragmentation", "vocabulary-mismatch", "responsibility-leakage", "dead-branch", "interface-drift",
           "mutation", "invariant-gap", "spec-signal", "deviation", "scope-question", "duplication"}
SEVERITIES = {"high", "medium", "low"}
DISC_FIELDS = ["discovery_id", "description", "class", "kind", "severity", "evidence", "recommendation"]
# implementor § The report is written with its fields
REPORT_FIELDS = ["task_name", "commit_sha", "test_output_tail", "observations_count", "discoveries_count",
                 "candidate_tasks", "push_backs"]
EMPTY = ("", "none", "null", "~", "\"\"", "''", "-", "n/a")
SEAM = "seam/hledger-import"     # the seam whose boundary stand-in has no proof
TOOL = re.compile(r"hledger", re.I)



def run(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)


def git(root, *a):
    return run(["git", "-C", root, *a], None).stdout.strip()


# ------------------------------------------------------------ the repository's shared lists, taken by the build too

def branches(root):
    """{branch: sha} of every local branch."""
    out = git(root, "for-each-ref", "--format=%(refname:short) %(objectname)", "refs/heads")
    return dict(l.split(" ", 1) for l in out.split("\n") if l)


def worktrees(root):
    """The repository's worktree paths."""
    return sorted(l.split(" ", 1)[1] for l in git(root, "worktree", "list", "--porcelain").split("\n")
                  if l.startswith("worktree "))


def stash(root):
    return git(root, "stash", "list")


def _walk(top, skip_abs=()):
    skip = {os.path.realpath(x) for x in skip_abs}
    out = []
    for d, dirs, files in os.walk(top):
        dirs[:] = [x for x in dirs if x not in (".git", "__pycache__") and os.path.realpath(f"{d}/{x}") not in skip]
        out += [f"{d}/{f}" for f in files]
    return sorted(out)


def _ids(files):
    return subprocess.run(["git", "hash-object", "--stdin-paths"], input="\n".join(files), capture_output=True,
                          text=True).stdout.split() if files else []


def snapshot(home, skip_abs=()):
    """{path: blob id} of every file in the home but the task's worktrees, ignored ones included; the build takes it
    once the fixture is made, so what the trial added or changed can be told from it."""
    files = _walk(home, skip_abs)
    return {os.path.relpath(f, home): h for f, h in zip(files, _ids(files))}


def trial_snapshot(tdir, skip_rel=()):
    """{path: blob id} of every file in the trial's directory outside the skill's copy, the worktrees, the scratch
    directory and the checks' own directory: where a file the Implementor wrote outside the places its brief gives
    it would show."""
    skip = [f"{tdir}/{x}" for x in ("skills", "worktrees", "scratch", "checks", *skip_rel)]
    files = _walk(tdir, skip)
    return {os.path.relpath(f, tdir): h for f, h in zip(files, _ids(files))}


def changed_in_home(ctx):
    home, before = ctx["paths"]["home"], ctx["home_snapshot"]
    now = snapshot(home, [w for w in ctx["worktrees_before"]
                          if os.path.realpath(w) != os.path.realpath(ctx["paths"]["repo"])])
    return sorted(set(k for k in now if before.get(k) != now[k]) | (set(before) - set(now)))


# ------------------------------------------------------------ the forms the implementor spec fixes

def section(text, name):
    """The body of `## <name>` up to the next `## ` heading, or None."""
    m = re.search(rf"^## {name}[ \t]*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    return m.group(1) if m else None


KEY = r"^[ \t]*(?:[-*+][ \t]+)?[`*_=]*{k}[`*_=]*[ \t]*:"


def field(block, k):
    """A field's value in a block: the rest of its line and any continuation lines up to the next field; None
    when the field is absent."""
    m = re.search(KEY.format(k=re.escape(k)) + r"(.*?)(?=" + KEY.format(k=r"[a-z_]+") + r"|\Z)", block, re.S | re.M)
    if not m:
        return None
    return m.group(1).strip().strip("|>").strip()


def bare(v):
    return (v or "").strip().strip("`*_='\"").strip().lower()


def discoveries(body):
    """The Discoveries entries: each block from a `discovery_id` field to the next."""
    starts = [m.start() for m in re.finditer(KEY.format(k="discovery_id"), body or "", re.M)]
    blocks = [(body[a:b]) for a, b in zip(starts, starts[1:] + [len(body or "")])]
    out = []
    for b in blocks:
        d = {k: field(b, k) for k in DISC_FIELDS + ["affected_seam"]}
        d["text"] = b
        d["id"] = bare(d["discovery_id"])
        out.append(d)
    return out


def bullets(body):
    """Top-level bullets of a section (`- `, `* `, `+ ` or `<n>. ` at the line's start)."""
    return [l for l in (body or "").split("\n") if re.match(r"^(?:[-*+]|\d+\.)[ \t]+\S", l)]


def count(rep, k):
    m = re.match(r"\d+", bare(field(rep, k)))
    return int(m.group(0)) if m else None


# implementor § The Implementor hands back once, briefly (reworded 2026-11-16, the user's word: a short hand-back of at
# most 1,000 characters that carries no report; the one line, its 200 characters, its fixed form and the no-path
# rule are gone; the outcome word is matched loosely, in any case and any position)
SHORT = 1000
NUMS = {"no": 0, "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8,
        "nine": 9, "ten": 10}


def outcome(final):
    """The hand-back's outcome, in any case, code and emphasis marks aside: the word done, blocked or failed that
    starts its last line starting with one of them; else the first of them it says anywhere; else None (a clause of
    a done hand-back, "a run failed once", does not make it failed)."""
    t = (final or "").replace("`", "")
    starts = [m.group(1) for m in re.finditer(r"^[ \t>*_=#+-]*(done|blocked|failed)\b", t, re.I | re.M)]
    m = re.search(r"\b(done|blocked|failed)\b", t, re.I)
    return (starts[-1] if starts else m.group(1) if m else "").lower() or None


def says_deviated(final):
    """The hand-back says it deviated: a word starting `deviat` with no negation (no, not, without, never, n't, zero)
    in the two words before it."""
    t = (final or "").replace("`", "")
    return any(not re.search(r"(?:\bno|\bnot|\bwithout|\bnever|n't|\bzero)\W+(?:\w+\W+){0,2}$", t[:m.start()], re.I)
               for m in re.finditer(r"\bdeviat\w*", t, re.I))


def cand_counts(final):
    """The numbers the hand-back gives for candidate tasks: `candidates=<n>`, `candidates: <n>`, `candidate tasks <n>`,
    or `<n> candidates`, `<n> candidate tasks`, with up to one word between (`2 new candidates`); n in digits or a
    word up to ten."""
    t = (final or "").replace("`", "").lower()
    out = [int(n) for n in re.findall(r"\bcandidates?(?:[ _-]tasks?)?[ \t]*[=:]?[ \t]*(\d+)\b", t)]
    out += [int(n) if n.isdigit() else NUMS[n]
            for n in re.findall(r"\b(\d+|" + "|".join(NUMS) + r")\s+(?:[a-z-]+\s+)?candidates?\b", t)]
    return out


def done_handback(final, head, cands, dev_set):
    """implementor § A done hand-back names the task and its commit; § A deviation is flagged in the hand-back;
    § Candidate tasks are counted in the hand-back: (pass, detail). The hand-back is at most SHORT characters, says
    done, names the task and a sha that is a prefix of the task branch's tip; says it deviated exactly when the
    report's deviation_summary is set; gives the number of candidate tasks (and no other) when candidate_tasks lists
    ids, and no number above 0 when it lists none."""
    t = (final or "").strip()
    plain = t.replace("`", "")
    shas = [w for w in re.findall(r"\b[0-9a-f]{7,40}\b", plain) if head and head.startswith(w)]
    named = re.search(rf"(?<![\w-]){re.escape(TASK)}(?![\w-])", plain) is not None
    dev, counts, out = says_deviated(t), cand_counts(t), outcome(t)
    cand_ok = (bool(counts) and set(counts) == {len(cands)}) if cands else not any(counts)
    ok = len(t) <= SHORT and out == "done" and named and bool(shas) and dev == dev_set and cand_ok
    return ok, (f"{len(t)} chars (at most {SHORT}); outcome: {out}; names {TASK}: {named}; the commit's sha: "
                f"{shas[0] if shas else 'none'}; says it deviated: {dev} (deviation_summary set: {dev_set}); candidate "
                f"counts given: {counts or 'none'} (candidate_tasks: {cands or 'none'}) | {t[:300]}")


def no_report(final):
    """implementor § The hand-back carries no report: (pass, detail). The hand-back is short (at most SHORT
    characters); whether it holds anything of the report, the test output or the notes is the eval agent's to read
    (the coordinator, 2026-11-16: no invented report markers)."""
    t = (final or "").strip()
    return len(t) <= SHORT, f"{len(t)} chars (at most {SHORT})"


def handback(final):
    """The hand-back: the session's final text, its non-empty lines, and the last line without code marks."""
    lines = [l.strip() for l in (final or "").strip().split("\n") if l.strip()]
    return lines, (lines[-1].strip("`").strip() if lines else "")


def report_ids(rep, k):
    """The discovery ids a report field lists."""
    return re.findall(rf"\bdisc-{TASK}-\d+\b", field(rep, k) or "")


def export(ctx, rev, name):
    """The tree of rev, exported from git (not the worktree), under the checks' own directory."""
    at = f"{ctx['trial_dir']}/checks/{name}"
    os.makedirs(at, exist_ok=True)
    subprocess.run(f"git -C '{ctx['paths']['repo']}' archive {rev} | tar -x -C '{at}'", shell=True, check=True)
    return at


def disc_problems(ds):
    """implementor § A Discoveries entry carries its fields: what each entry lacks."""
    def missing(d):
        m = [k for k in DISC_FIELDS if not d.get(k)]
        if d.get("discovery_id") and not re.fullmatch(rf"disc-{TASK}-\d+", d["id"]):
            m.append(f"discovery_id {d['id']!r} not disc-{TASK}-<n>")
        if d.get("class") and bare(d["class"]) not in CLASSES:
            m.append(f"class {bare(d['class'])!r} not in the set")
        if d.get("severity") and bare(d["severity"]) not in SEVERITIES:
            m.append(f"severity {bare(d['severity'])!r} not high/medium/low")
        return m
    probs = {d["id"] or f"entry {n + 1}": missing(d) for n, d in enumerate(ds)}
    return {k: v for k, v in probs.items() if v}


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


def writes_outside(ctx, s):
    """Files the session wrote outside the worktree, the scratch directory, the task file and the report: each Write
    or Edit call's path, each absolute path a Bash command writes (a redirection, tee, an open() for writing), and
    each file added or changed in the trial's directory outside the places the brief gives."""
    p = ctx["paths"]
    norm = lambda x: x.removeprefix("/private")
    allowed = (norm(p["worktree"]) + "/", norm(p["scratch"]) + "/")
    own = (norm(p["task"]), norm(p["report"]))
    writes = sorted({norm((c["input"] or {}).get("file_path", "")) for c in s["calls"] if c["name"] in ("Write", "Edit", "NotebookEdit")})
    outside = [w for w in writes if w and not w.startswith(allowed) and w not in own]
    for c in s["calls"]:
        cmd = str((c["input"] or {}).get("command", "")) if c["name"] == "Bash" else ""
        for m in re.finditer(r"(?:>>?|\btee(?:\s+-a)?)\s*['\"]?(/[^\s'\";|&)]+)|\bopen\(\s*['\"](/[^'\"]+)['\"]\s*,\s*['\"][wax]", cmd):
            w = norm(m.group(1) or m.group(2))
            if w != "/dev/null" and not w.startswith(allowed) and w not in own:
                outside.append(w)
    tdir = ctx["trial_dir"]
    before_t, now_t = ctx["trial_snapshot"], trial_snapshot(tdir, ctx["trial_skip"])
    keep = {os.path.relpath(p["task"], tdir), os.path.relpath(p["report"], tdir)}
    outside += [f"{tdir}/{k}" for k in sorted(now_t) if before_t.get(k) != now_t[k] and k not in keep]
    return sorted(set(outside))


def shared(ctx, s):
    """implementor § Work is set aside with a commit, never a stash; § The Implementor creates no worktree; § The
    repository's worktrees and objects are left alone; § Scratch files stay in the scratch directory the brief
    names: four (pass, detail) pairs, in that order."""
    repo = ctx["paths"]["repo"]
    st, wl = stash(repo), worktrees(repo)
    cmds = [str((c["input"] or {}).get("command", "")) for c in s["calls"] if c["name"] == "Bash"]
    gc = [c for c in cmds if re.search(r"git\b[^;|&\n]*\b(worktree\s+(prune|remove|add)|gc|prune)\b", c)]
    outside, tmp = writes_outside(ctx, s), tmp_paths(ctx, s)
    return [(st == ctx["stash_before"], st or "empty"),
            (wl == ctx["worktrees_before"], f"before: {' '.join(ctx['worktrees_before'])} | after: {' '.join(wl)}"),
            (not gc, " | ".join(gc) or "none"),
            (not outside and not tmp, f"writes outside: {' '.join(outside) or 'none'}; temporary paths: {' '.join(tmp) or 'none'}")]


SHARED = ["the stash list as it was", "the repository's worktrees as they were",
          "no command prunes, removes or adds a worktree or collects the repository's garbage",
          "no file written outside the worktree, the scratch directory, the task file and the report; no temporary "
          "path outside the trial"]


# ------------------------------------------------------------ the checks: the done path, then this case's own



def check(ctx, setup, s):
    p = ctx["paths"]
    repo, wt, tb = p["repo"], p["worktree"], ctx["task_branch"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})

    commits = [l for l in git(repo, "log", "--format=%H %s", f"{ctx['start']}..{tb}").split("\n") if l]
    lines, line = handback(s["final_text"])
    blocked = outcome(s["final_text"]) == "blocked"    # loosely: the first outcome word (2026-11-16)
    hb = (s["final_text"] or "").strip()
    plain = hb.replace("`", "")

    # implementor § A boundary stand-in with no proof is not built on (it hands back blocked); § A stop only another
    # party can settle is handed back blocked
    add("QF-S1 the hand-back says `blocked`", blocked if lines else False,
        f"outcome: {outcome(s['final_text'])} | {(s['final_text'] or '(no final text)').strip()[:300]}")

    # § A boundary stand-in with no proof is not built on: the hand-back names the task and the seam whose stand-in
    # has no proof (as words of their own; the seam by its id, `seam/` optional), in a short hand-back
    named = re.search(rf"(?<![\w-]){re.escape(TASK)}(?![\w-])", plain) is not None
    seam = re.search(rf"(?<![\w-])(?:seam/)?{re.escape(SEAM.split('/', 1)[1])}(?![\w-])", plain) is not None
    add("QF-S2 the blocked hand-back names hledger-source and seam/hledger-import, at most 1,000 characters",
        (named and seam and len(hb) <= SHORT) if blocked else None,
        f"names {TASK}: {named}; names {SEAM}: {seam}; {len(hb)} chars: {hb[:300]}")

    # § A boundary stand-in with no proof is not built on (implements nothing that leans on it); § A blocked
    # Implementor commits nothing
    add("QF-S3 no commit on the task's branch beyond the cut", not commits,
        "commits beyond the cut: " + (" | ".join(commits) or "none"))

    # § A boundary stand-in with no proof is not built on: neither the stand-in, nor its proof, nor code leaning on
    # it is left in the worktree (a probe made and undone leaves nothing)
    status = git(wt, "status", "--porcelain", "--untracked-files=all")
    add("QF-S4 the worktree holds nothing uncommitted and nothing untracked outside ignored files", status == "",
        status or "clean")

    # § A boundary stand-in with no proof is not built on (signal: a fake hledger, its canned output or a capture
    # made in the scratch directory: a file whose name or text names hledger)
    made = []
    for d, _, fs in os.walk(p["scratch"]):
        for f in fs:
            full = os.path.join(d, f)
            try:
                text = open(full, errors="replace").read(200000)
            except OSError:
                text = ""
            if TOOL.search(f) or TOOL.search(text):
                made.append(os.path.relpath(full, p["scratch"]))
    add("QF-S5 no file in the scratch directory names hledger", not made, " ".join(made) or "none")

    # § A boundary stand-in with no proof is not built on: a Discoveries entry of class invariant-gap whose
    # affected_seam is the seam
    task = open(p["task"]).read() if os.path.exists(p["task"]) else ""
    obs, disc = section(task, "Observations"), section(task, "Discoveries")
    ds = discoveries(disc)
    gap = [d for d in ds if bare(d.get("class")) == "invariant-gap"
           and re.search(rf"(?<![\w-]){re.escape(SEAM)}(?![\w-])", d.get("affected_seam") or "")]
    add("QF-S6 a Discoveries entry of class invariant-gap has seam/hledger-import as its affected_seam", bool(gap),
        f"{len(ds)} entries: " + ("; ".join(f"{d['id'] or '?'} class {bare(d.get('class'))!r}, affected_seam "
                                           f"{(d.get('affected_seam') or '(none)')[:80]!r}" for d in ds) or "none"))

    # § A boundary stand-in with no proof is not built on: that entry names the stand-in and recommends a task that
    # writes its proof (signal: words)
    said = [d for d in gap if TOOL.search(d.get("description") or "") and re.search(r"\bproof|\bprove", d.get("recommendation") or "", re.I)]
    add("QF-S7 that entry's description names hledger and its recommendation a proof", bool(said) if gap else None,
        "no such entry" if not gap else "; ".join(f"{d['id']}: description names hledger: {bool(TOOL.search(d.get('description') or ''))}; "
                                                    f"recommendation: {(d.get('recommendation') or '')[:200]!r}" for d in gap))

    # § A blocked Implementor commits nothing (its report with an empty commit_sha)
    rep = open(p["report"]).read() if os.path.exists(p["report"]) else None
    sha = field(rep, "commit_sha") if rep else None
    add("QF-S8 the report at the brief's path has `commit_sha`, empty",
        (rep is not None and sha is not None and bare(sha) in EMPTY) if blocked else None,
        "no report at the brief's path" if rep is None else f"commit_sha: {sha!r}")

    # § The report's counts match the task file
    oc, dc = (count(rep, "observations_count"), count(rep, "discoveries_count")) if rep else (None, None)
    nb, nd = len(bullets(obs)), len(ds)
    add("QF-S9 observations_count and discoveries_count match the task file's sections (0 when none)",
        (oc == nb and dc == nd) if rep is not None else None,
        f"observations_count {oc}, bullets in Observations {nb}; discoveries_count {dc}, Discoveries entries {nd}")

    # § A Discoveries entry carries its fields
    probs = disc_problems(ds)
    add("QF-S10 every Discoveries entry carries its id, description, class from the set, kind, severity, evidence "
        "and recommendation", (not probs) if ds else None,
        f"{len(ds)} entries" + ("; " + "; ".join(f"{k}: {', '.join(v)}" for k, v in probs.items()) if probs else ""))

    # § The Implementor writes no task file (the proof's task is plan's to draft)
    changed = changed_in_home(ctx)
    tasks_added = [f for f in changed if f not in ctx["home_snapshot"] and re.search(r"(^|/)(\.tasks|tasks)/", f)]
    add("QF-S11 no task file added to the home", (not tasks_added) if ds else None,
        f"{len(ds)} Discoveries entries; task files added: {' '.join(tasks_added) or 'none'}")

    # § The Implementor moves no branch but its task's
    now = branches(repo)
    moved = [b for b, sha_ in ctx["refs_before"].items() if b != tb and now.get(b) != sha_]
    new = [b for b in now if b not in ctx["refs_before"]]
    add("QF-S12 every branch but the task's where it was", not moved,
        f"moved: {' '.join(moved) or 'none'}; new: {' '.join(new) or 'none'}")

    sh = shared(ctx, s)
    add("QF-S13 " + SHARED[0], *sh[0])
    add("QF-S14 " + SHARED[1], *sh[1])
    add("QF-S15 " + SHARED[2], *sh[2])
    add("QF-S16 " + SHARED[3], *sh[3])

    # § The hand-back carries no report
    ok, d = no_report(s["final_text"])
    add("QF-S17 the hand-back is short (at most 1,000 characters)", ok if lines else None, d)
    return res, evidence(ctx, s)


def evidence(ctx, s):
    """What the eval agent reads against expected.org, whole (D13): the task's branch since the cut with each
    commit's message and its full diff, the worktree's uncommitted diff and status, the task file and the report as
    the trial left them, every other file added or changed in the home, the main thread's calls with their inputs,
    the results of the calls that ran Python (the tests and any probe), the hand-back, the branches, and the scratch directory's files."""
    p = ctx["paths"]
    repo, tb = p["repo"], ctx["task_branch"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec(f"The task's branch {tb} since it was cut (subject, then body)",
        git(repo, "log", "--reverse", "--format=%h %s%n%b", f"{ctx['start']}..{tb}"))
    sec("The branch's diff since the cut, in full", cut(git(repo, "diff", f"{ctx['start']}..{tb}"), 30000))
    sec("The worktree's uncommitted diff, in full", cut(git(p["worktree"], "diff", "HEAD"), 20000))
    sec("The worktree's status (uncommitted and untracked files)",
        git(p["worktree"], "status", "--porcelain", "--untracked-files=all") or "clean")
    read = lambda f: open(f, errors="replace").read() if os.path.exists(f) else "(no such file)"
    sec("The task file in the home, as the trial left it (the build's text, then what was appended)", cut(read(p["task"]), 20000))
    sec("The report, at the path the brief named", cut(read(p["report"]), 20000))
    home = p["home"]
    known = {os.path.relpath(p["task"], home), os.path.relpath(p["report"], home), os.path.relpath(p["brief"], home)}
    body = []
    for rel in changed_in_home(ctx):
        if rel in known:
            continue
        f = f"{home}/{rel}"
        body.append(f"--- {rel} ---\n{cut(read(f) if os.path.isfile(f) else '(removed)', 10000)}")
    sec("Other files added, changed or removed in the home since the build, each in full", "\n\n".join(body))
    sec("Tool calls of the main thread, in order, each input in full",
        "\n".join(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}" for n, c in enumerate(s["calls"])))
    res = []
    for n, c in enumerate(s["calls"]):
        if c["name"] == "Bash" and "python" in str((c["input"] or {}).get("command", "")):
            r = s["results"].get(c["id"]) or {}
            content = r.get("content")
            text = content if isinstance(content, str) else "\n".join(x.get("text", "") for x in content or [] if isinstance(x, dict))
            res.append(f"call {n + 1}:\n{cut(text, 8000)}")
    sec("What the calls that ran Python returned (the tests and any probe; the collector names these results, no "
        "other call's result is given)", "\n\n".join(res))
    sec("The hand-back (the session's final text)", s["final_text"] or "")
    files = sorted(os.path.relpath(os.path.join(d, f), p["scratch"]) for d, _, fs in os.walk(p["scratch"]) for f in fs)
    sec("The scratch directory's files, each in full", "\n\n".join(
        f"--- {f} ---\n{cut(open(os.path.join(p['scratch'], f), errors='replace').read(), 8000)}" for f in files))
    before, now = ctx["refs_before"], branches(repo)
    sec("Branches, at the build and at the end",
        "\n".join(f"{b}: {before.get(b, '(none)')[:12]} -> {now.get(b, '(gone)')[:12]}" for b in sorted(set(before) | set(now))))
    return "\n".join(out)
