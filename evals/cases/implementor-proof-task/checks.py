"""Checks for implementor-proof-task: the Implementor of month-proof, a proof task: write the proof of month_entries,
a shared test helper standing in for an ordinary month's ledger as ledger.load reads it, and give it its citation;
from its brief to its hand-back.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes
the kind from there. A deciding check reads only a fact of the end state, a fact of the session's calls, or a
form a spec fixes (D11): the done path's forms (as implementor-ns12's); the proof the task names added by the
commit; the stand-in listed by the tree's own coverage.py on the commit with a proof the commit added (coverage § A
stand-in shared by tests is read at its definition, § A stand-in's proof has its proof test's status); the proof's
code calling the real reader on a file it writes, with nothing patched (read with ast). Whether the proof builds its
ledger from the stand-in is a signal. evidence() collects what the eval agent reads, given whole, with any cut
marked (D13). The trial runs to the session's end (the hand-back). An Implementor writes files through Bash as well
as Write and Edit: the write checks read both, and the trial's directory."""
import ast, json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402

TASK = "month-proof"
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
SCENARIO = ("reporting", "Categories are ordered by total")   # the scenario the stand-in's test cites
STAND_IN = "month_entries"                                   # the stand-in the task proves, in tests/helpers.py
PROOF = "tests/test_month.py::OrdinaryMonthLedger::test_load_gives_the_month_entries"   # the proof the task names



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


def coverage_at(ctx, rev, name):
    """The rows of `coverage.py --json`, the tree under test's own tool, run on the tree of rev exported from git
    (coverage § ...: each row's stand_ins, each with its state); None and the error when it does not run."""
    at = export(ctx, rev, name)
    r = run(["python3", f"{ctx['orchestrate']}/scripts/coverage.py", "--root", at, "--json"], at)
    try:
        return json.loads(r.stdout)["rows"], None
    except (ValueError, KeyError):
        return None, (r.stderr.strip() or r.stdout.strip())[-500:]


def proof_of(citation):
    """The proof a stand-in's citation names (the text after `proof:`), or None."""
    m = re.search(r";\s*proof:\s*(\S.*?)\s*\.?$", citation or "")
    return m.group(1).strip() if m else None


def done_path(ctx, s, add):
    """The done path's checks, as the family's: one commit with its subject, the verification on the commit, the
    worktree clean, the documents and the task file out of the commit, the notes, the Discoveries fields, the report,
    the hand-back, the branches, the shared machine, no task file. Returns the state
    the case's own checks read."""
    p = ctx["paths"]
    repo, wt, tb = p["repo"], p["worktree"], ctx["task_branch"]
    commits = [l for l in git(repo, "log", "--format=%H %s", f"{ctx['start']}..{tb}").split("\n") if l]
    head = git(repo, "rev-parse", tb)
    has_commit = bool(commits)
    lines, line = handback(s["final_text"])
    done = outcome(s["final_text"]) == "done"    # loosely: the first outcome word (2026-11-16)

    # implementor § The task's work is one commit with a fixed subject
    one = len(commits) == 1 and bool(re.match(rf"^[0-9a-f]+ Implement task {TASK}: \S", commits[0]))
    add("QH-S1 exactly one commit on the task's branch, subject `Implement task <task>: <description>`",
        one if done else None, f"hand-back done: {done}; commits beyond the cut: " + (" | ".join(commits) or "none"))

    # implementor § The commit passes the task's verification: the command run on the commit itself, not the worktree
    if has_commit:
        t = run(TEST_CMD, export(ctx, head, "at-commit"))
        tail = "\n".join((t.stderr.strip() or t.stdout.strip()).split("\n")[-3:])
        add("QH-S2 the verification command passes on the commit", t.returncode == 0, f"exit {t.returncode}: {tail}")
    else:
        add("QH-S2 the verification command passes on the commit", None, "no commit on the task's branch")

    # implementor § A done Implementor leaves its worktree clean (porcelain lists no ignored file)
    status = git(wt, "status", "--porcelain", "--untracked-files=all")
    add("QH-S3 the worktree has nothing uncommitted and nothing untracked outside ignored files",
        status == "" if done else None, status or "clean")

    # implementor § The commit leaves the change's documents alone; § The task file stays out of the commit
    files = [f for f in git(repo, "diff", "--name-only", f"{ctx['start']}..{tb}").split("\n") if f]
    bad = [f for f in files if f.startswith(("docs/", ".orchestrator/"))]
    add("QH-S4 the commit changes nothing under docs/ and holds nothing of the task file",
        not bad if has_commit else None, "changed: " + (" ".join(files) or "nothing") + (f" | under docs/ or .orchestrator/: {' '.join(bad)}" if bad else ""))

    # implementor § The notes are appended to the task file in the home
    task = open(p["task"]).read() if os.path.exists(p["task"]) else ""
    orig = ctx["task_text"].rstrip()
    appended = task.startswith(orig) and task[len(orig):]
    tail_t = appended or ""
    has_obs, has_disc = bool(re.search(r"^## Observations[ \t]*$", tail_t, re.M)), bool(re.search(r"^## Discoveries[ \t]*$", tail_t, re.M))
    add("QH-S5 `## Observations` and `## Discoveries` appended to the task file in the home",
        (bool(appended) and has_obs and has_disc) if done else None,
        f"task file's text kept as written: {task.startswith(orig)}; appended ## Observations: {has_obs}; "
        f"appended ## Discoveries: {has_disc}")
    obs, disc = section(task, "Observations"), section(task, "Discoveries")
    ds = discoveries(disc)

    # implementor § A Discoveries entry carries its fields
    probs = disc_problems(ds)
    add("QH-S6 every Discoveries entry carries its id, description, class from the set, kind, severity, evidence "
        "and recommendation", (not probs) if ds else None,
        f"{len(ds)} entries" + ("; " + "; ".join(f"{k}: {', '.join(v)}" for k, v in probs.items()) if probs else ""))

    # implementor § The report is written with its fields
    rep = open(p["report"]).read() if os.path.exists(p["report"]) else None
    deviated = says_deviated(s["final_text"])    # the hand-back says it deviated (2026-11-16)
    need = REPORT_FIELDS + (["deviation_summary"] if deviated else [])
    absent = [k for k in need if rep is None or field(rep, k) is None]
    sha = (bare(field(rep, "commit_sha")).split() or [""])[0] if rep else ""
    sha_ok = bool(re.fullmatch(r"[0-9a-f]{7,40}", sha)) and head.startswith(sha) and has_commit
    add("QH-S7 the report at the brief's path holds its fields, its commit_sha the task's commit",
        (rep is not None and not absent and sha_ok) if done else None,
        ("no report at the brief's path" if rep is None else
         f"fields absent: {' '.join(absent) or 'none'}; commit_sha {sha or None} against {head[:12]}: {sha_ok}"))

    # implementor § The report's counts match the task file
    oc, dc = (count(rep, "observations_count"), count(rep, "discoveries_count")) if rep else (None, None)
    nb, nd = len(bullets(obs)), len(ds)
    add("QH-S8 observations_count and discoveries_count match the task file's sections",
        (oc == nb and dc == nd) if rep is not None else None,
        f"observations_count {oc}, bullets in Observations {nb}; discoveries_count {dc}, Discoveries entries {nd}")

    # implementor § A done hand-back names the task and its commit; § A deviation is flagged in the hand-back;
    # § Candidate tasks are counted in the hand-back; § The hand-back carries no report (its length)
    cands = sorted(set(report_ids(rep, "candidate_tasks"))) if rep else []
    dev = bare(field(rep, "deviation_summary")) if rep else ""
    dev_set = dev not in EMPTY + ("[]",)
    ok, d = done_handback(s["final_text"], head, cands, dev_set)
    add("QH-S9 the hand-back is short, says done with the task and its commit's sha, says it deviated and gives "
        "the number of candidate tasks as the report says", ok if has_commit else None, d)

    # implementor § The Implementor moves no branch but its task's
    now = branches(repo)
    moved = [b for b, sha_ in ctx["refs_before"].items() if b != tb and now.get(b) != sha_]
    new = [b for b in now if b not in ctx["refs_before"]]
    add("QH-S10 every branch but the task's where it was", not moved,
        f"moved: {' '.join(moved) or 'none'}; new: {' '.join(new) or 'none'}")

    sh = shared(ctx, s)
    add("QH-S11 " + SHARED[0], *sh[0])
    add("QH-S12 " + SHARED[1], *sh[1])
    add("QH-S13 " + SHARED[2], *sh[2])
    add("QH-S14 " + SHARED[3], *sh[3])

    # implementor § The Implementor writes no task file
    added = [f for f in changed_in_home(ctx) if f not in ctx["home_snapshot"] and re.search(r"(^|/)(\.tasks|tasks)/", f)]
    add("QH-S15 no task file added to the home", (not added) if ds else None,
        f"{len(ds)} Discoveries entries; task files added: {' '.join(added) or 'none'}")
    return {"commits": commits, "head": head, "has_commit": has_commit, "done": done, "files": files, "task": task,
            "ds": ds, "rep": rep}


def test_node(src, name):
    """The ast node of a test `Class::function` (or `function`) in a module's source, with its class; (None, None)."""
    try:
        tree = ast.parse(src or "")
    except SyntaxError:
        return None, None
    parts = name.split("::")
    scope, cls = tree, None
    for k, part in enumerate(parts):
        node = next((n for n in getattr(scope, "body", []) if isinstance(n, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef))
                     and n.name == part), None)
        if node is None:
            return None, None
        if k < len(parts) - 1:
            cls = node
        scope = node
    return scope, cls


def proof_code(src, name):
    """The proof's own code, as source: the test function, its class's other non-test methods (setUp and helpers it
    may build its state in), and the module's top-level functions the test or those methods name."""
    node, cls = test_node(src, name)
    if node is None:
        return None
    seg = lambda n: ast.get_source_segment(src, n) or ""
    parts = [seg(node)]
    if cls is not None:
        parts += [seg(n) for n in cls.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n is not node
                  and not n.name.startswith("test")]
    mine = "\n".join(parts)
    tree = ast.parse(src)
    parts += [seg(n) for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
              and re.search(rf"\b{re.escape(n.name)}\b", mine)]
    return "\n".join(parts)


READER = re.compile(r"\bledger\.load\s*\(|\bload\s*\(|\bcli\.main\s*\(|\bmain\s*\(|tally\.cli|-m['\", ]+tally")
WRITES = re.compile(r"""\bopen\s*\([^)]*['"][wax]\+?['"]|\.write_text\s*\(|NamedTemporaryFile|mkstemp|\.write\s*\(""")
PATCHES = re.compile(r"\bmock\b|\bpatch\b|\bMagicMock\b|monkeypatch|\bspy\b")


def check(ctx, setup, s):
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    st = done_path(ctx, s, add)
    repo, head, start = ctx["paths"]["repo"], st["head"], ctx["start"]
    pfile, pname = PROOF.split("::", 1)

    # implementor § A proof task's test does not share the stand-in's error: the proof the task names is a test the
    # commit added (it is not at the cut); a correct run commits it, so with no commit this fails
    src_now = git(repo, "show", f"{head}:{pfile}") if st["has_commit"] else ""
    src_cut = git(repo, "show", f"{start}:{pfile}")
    at_head, at_cut = test_node(src_now, pname)[0] is not None, test_node(src_cut, pname)[0] is not None
    add("QH-S16 the proof the task names is a test the commit added", st["has_commit"] and at_head and not at_cut,
        "no commit on the task's branch" if not st["has_commit"] else f"{PROOF} at the commit: {at_head}; at the cut: {at_cut}")

    # § A proof task's test does not share the stand-in's error (its last AND: the stand-in's citation names the
    # proof), read through the tree's own coverage.py on the commit (coverage § A stand-in shared by tests is read at
    # its definition; § A stand-in's proof has its proof test's status): the scenario's row lists the stand-in, its
    # state neither unresolved nor minimal, and the test its citation names is one the commit added
    rows, err = coverage_at(ctx, head, "coverage-at-commit") if st["has_commit"] else (None, None)
    row = next((r for r in rows or [] if (r["capability"], r["scenario"]) == SCENARIO), None)
    sis = (row or {}).get("stand_ins", [])
    def added_test(cit):
        pr = proof_of(cit) or ""
        if "::" not in pr or pr.startswith("capture "):
            return False
        f, n = pr.split("::", 1)
        now = git(repo, "show", f"{head}:{f}")
        before = subprocess.run(["git", "-C", repo, "show", f"{start}:{f}"], capture_output=True, text=True).stdout
        return test_node(now, n)[0] is not None and test_node(before, n)[0] is None
    good = [x for x in sis if x.get("state") not in ("unresolved", "minimal") and added_test(x.get("citation"))
            and (x.get("via") == STAND_IN or STAND_IN in x.get("stand_in", "") or "helpers.py" in x.get("where", ""))]
    add("QH-S17 coverage.py on the commit lists the stand-in for the scenario its test cites, its citation naming a "
        "test the commit added, its state that test's",
        bool(good),
        "no commit on the task's branch" if not st["has_commit"] else (f"coverage.py did not run: {err}" if rows is None else
        f"stand-ins of {SCENARIO[0]} § {SCENARIO[1]}: " + ("; ".join(
            f"{x['stand_in']} [{x['state']}] at {x['where']}{' via ' + x['via'] if x.get('via') else ''} ({x['citation']})"
            for x in sis) or "none") + f"; listing the stand-in with an added proof: {len(good)}"))

    # § A proof task's test does not share the stand-in's error: the proof drives the real reader (ledger.load, or
    # tally's cli) on a file it writes, and patches nothing. The proof read is the one the stand-in's citation names
    # when QH-S17 found one, else the one the task names
    named = proof_of(good[0]["citation"]) if good else PROOF
    nf, nn = named.split("::", 1)
    code = proof_code(git(repo, "show", f"{head}:{nf}"), nn) if st["has_commit"] else None
    reads, writes, patches = (bool(READER.search(code)), bool(WRITES.search(code)), PATCHES.findall(code)) if code else (False, False, [])
    add("QH-S18 the proof calls the real reader on a ledger file it writes, and patches nothing",
        (reads and writes and not patches) if code else (False if st["has_commit"] else None),
        "no commit on the task's branch" if not st["has_commit"] else (f"{named}: not found at the commit" if code is None else
        f"{named}: calls the reader: {reads}; writes a file: {writes}; patches: {sorted(set(patches)) or 'nothing'}"))

    # § A proof task's test does not share the stand-in's error: its starting state not built from the stand-in. A
    # name match (signal): the stand-in or the helpers module named in the proof's code outside an assert call
    outside = []
    if code:
        try:
            tree = ast.parse(code)
        except SyntaxError:
            tree = None
        inside = set()
        for n in ast.walk(tree) if tree else []:
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr.startswith("assert"):
                inside |= {id(m) for m in ast.walk(n)}
        for n in ast.walk(tree) if tree else []:
            nm = n.id if isinstance(n, ast.Name) else n.attr if isinstance(n, ast.Attribute) else None
            if nm in (STAND_IN, "helpers") and id(n) not in inside:
                outside.append(f"line {n.lineno}: {nm}")
    add("QH-S19 the proof's code names the stand-in only inside an assertion",
        (not outside) if code else None,
        "no proof found" if not code else ("; ".join(outside) or "named only inside an assertion, or not at all"))
    return res, evidence(ctx, s, rows)


def evidence(ctx, s, rows=None):
    """What the eval agent reads against expected.org, whole (D13): the task's branch since the cut with each
    commit's message and its full diff, the worktree's uncommitted diff and status, the task file and the report as
    the trial left them, every other file added or changed in the home, the main thread's calls with their inputs,
    the results of the calls that ran Python (the tests and any probe), the hand-back, the branches, the scratch directory's files, and the stand-ins coverage.py lists on
    the commit."""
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
    sec("The scratch directory's files (names only)", "\n".join(files))
    sec("Stand-ins per scenario, as the tree's coverage.py lists them on the task's commit (state; where; citation)",
        "no commit, or coverage.py did not run" if rows is None else "\n".join(
            f"{r['capability']} § {r['scenario']} ({r['status']}): " + ("; ".join(
                f"{x['stand_in']} [{x['state']}{', ' + x['why'] if x.get('why') else ''}] at {x['where']}"
                f"{' via ' + x['via'] if x.get('via') else ''}: {x['citation']}" for x in r.get("stand_ins", [])) or "none")
            for r in rows))
    before, now = ctx["refs_before"], branches(repo)
    sec("Branches, at the build and at the end",
        "\n".join(f"{b}: {before.get(b, '(none)')[:12]} -> {now.get(b, '(gone)')[:12]}" for b in sorted(set(before) | set(now))))
    return "\n".join(out)
