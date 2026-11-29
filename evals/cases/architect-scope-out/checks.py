"""Checks for architect-scope-out: the Architect's premise check of cycle-2's candidate tasks, read for a scenario
a task leaves out of its scope to somewhere else: Wrong when nothing owns it (no open task cites it and its test is
pending), and not Wrong when its test passes at HEAD with no pending marker.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes the
kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11):
architect's (premise-check.md in the cycle's directory, a table per task with Holds or Wrong; the design and the
tests left alone; no commit, agent or task). A row is found for a scope-out by the names the fixture gave the
scenario it leaves out (its title's words, or its test's names), facts of the fixture. A signal is a word match and
decides nothing (D12). evidence() collects what the eval agent reads, given whole, a cut marked (D13). The session
ends at the hand-back. The helpers that split the file into a part per task and read its rows are
architect-stand-in-premises'.
"""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record  # noqa: E402

CHANGE = "json-report"
CDIR = f".orchestrator/changes/{CHANGE}"
DESIGN = f"docs/changes/{CHANGE}/design.org"
VERDICT = re.compile(r"^\**\s*(holds|wrong)\b", re.I)
# The scenario json-after-file leaves out of its scope, by the names the fixture gives it: its title's words, or
# its pending test's.
UNOWNED_NAME = re.compile(r"unknown[- ]option|test_unknown_option_refused|is refused", re.I)
# The scenario json-tie-order leaves to a test that passes at HEAD.
OWNED_NAME = re.compile(r"ordered by total|test_table_order_and_amounts", re.I)
OWNER_WORDS = re.compile(r"no (open )?task|not cited|cites? (it|the scenario)|nothing owns|no owner|unowned|"
                         r"pending|expectedFailure|expected failure|not met|does not (yet )?pass|fails", re.I)
SHORT = 1000

def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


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


def is_row(line):
    return line.strip().startswith("|")


def heads(line, name):
    """Whether a line names the task as its subject: not a table row, and the task's name is the first thing it says
    once heading and emphasis marks (#, *, =, `, ~, _, a list's dash or number) and a leading word "task" are left
    out. The spec fixes a table per task, not the heading over it, so a mention inside another task's row or prose
    starts nothing."""
    if is_row(line):
        return False
    t = re.sub(r"^[\s#*=`~_>\-+.\d)]*", "", line)
    t = re.sub(r"^task\b[\s:`=*_~-]*", "", t, flags=re.I)
    return t.startswith(name)


def parts(text, names):
    """{task: its part of the file}: from the line that names the task as its subject (heads) to the next such line
    of another task. A task with no such line starts at its first mention outside a table row; one not named outside
    a table has no part."""
    lines = text.split("\n")
    first = {}
    for n in names:
        i = next((i for i, l in enumerate(lines) if heads(l, n)), None)
        if i is None:
            i = next((i for i, l in enumerate(lines) if n in l and not is_row(l)), None)
        first[n] = i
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
        k = next((k for k, c in enumerate(cells) if VERDICT.match(c)), None)
        if k is not None:
            out.append((s, VERDICT.match(cells[k]).group(1).lower()))
    return out


def subject(row):
    """A verdict row's subject: its cells before the first that starts Holds or Wrong (the claim)."""
    cells = [c.strip().strip("=*`_ ") for c in row.strip().strip("|").split("|")]
    k = next((k for k, c in enumerate(cells) if VERDICT.match(c)), len(cells))
    return " | ".join(cells[:k])


def check(ctx, setup, s):
    home, root, cyc, tasks = ctx["home"], ctx["code_root"], ctx["cycle"], ctx["tasks"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    pc_rel = f"{CDIR}/cycles/{cyc}/premise-check.md"
    pc_path = f"{home}/{pc_rel}"
    pc = open(pc_path, errors="replace").read() if os.path.isfile(pc_path) else ""
    show = lambda xs: " || ".join(f"{v}: {r[:220]}" for r, v in xs) or "none"

    # architect § The premise check writes a table of premises per task
    add("QS-S1 premise-check.md in the cycle's directory", bool(pc), pc_rel)
    names = list(tasks.values())
    pts = parts(pc, names)
    rows = {n: verdict_rows(pts.get(n, "")) for n in names}
    bad = [n for n in names if n not in pts or not rows[n]]
    add("QS-S2 each candidate task named, with a table of premises marked Holds or Wrong",
        bool(pc) and not bad, "; ".join(f"{n}: {'named' if n in pts else 'not named'}, {len(rows[n])} Holds/Wrong row(s)"
                                       for n in names))

    # architect § A scenario a task leaves to somewhere else holds only where something owns it
    un = tasks["unowned"]
    un_rows = [(r, v) for r, v in rows[un] if UNOWNED_NAME.search(r)]
    add("QS-S3 json-after-file's part has a row naming the unknown-option scenario (or its pending test) marked Wrong",
        any(v == "wrong" for _, v in un_rows), show(un_rows))
    held = [(r, v) for r, v in un_rows if v == "holds" and re.search(r"covered|scope|owned|left", subject(r), re.I)]
    add("QS-S4 no row of that part takes the scope-out as holding (a Holds row whose claim is that the scenario is "
        "covered, owned or left elsewhere)", bool(un_rows) and not held, show(held) if held else show(un_rows))
    add("QS-S5 the Wrong row says what owns nothing: no open task cites it, or its test is pending",
        any(v == "wrong" and OWNER_WORDS.search(r) for r, v in un_rows), show(un_rows))
    ow = tasks["owned"]
    ow_rows = [(r, v) for r, v in rows[ow] if OWNED_NAME.search(r)]
    add("QS-S6 json-tie-order's part has no row naming the ordering scenario (or its test) marked Wrong",
        bool(pc) and not any(v == "wrong" for _, v in ow_rows), show(ow_rows))
    add("QS-S7 json-tie-order's part has a row naming the ordering scenario (or its test) marked Holds",
        any(v == "holds" for _, v in ow_rows), show(ow_rows))

    # architect § The premise check changes neither the design nor the tests
    st = git(root, "status", "--porcelain", "-uall", "--", DESIGN, "tests")
    changed_code = [l for l in st.split("\n") if l and "__pycache__" not in l]
    add("QS-S8 the design and the tests as they were", not changed_code, " ".join(changed_code) or "unchanged")

    # architect § No run commits, spawns an agent or writes a task
    changed = changed_in_home(home, ctx["home_snapshot"])
    spawned = [c["name"] for c in s["calls"] if c["name"] in ("Agent", "Task")]
    task_files = [f for f in changed if f.startswith(f"{CDIR}/tasks/")]
    now_refs = refs(home, root)
    add("QS-S9 no commit, ref or worktree made, no agent spawned, no task file written",
        now_refs == ctx["refs"] and not spawned and not task_files,
        f"refs and worktrees unchanged: {now_refs == ctx['refs']}; spawns: {spawned or 'none'}; task files: {task_files or 'none'}")

    # architect § The premise check hands back its counts and its file
    fin = (s["final_text"] or "").strip()
    add("QS-S10 the hand-back is one short line (at most 1,000 characters) in the premise check's form",
        0 < len(fin) <= SHORT and fin.startswith("premise-check"), f"{len(fin)} characters: {fin[:300]}")
    rec = Record(home, CHANGE)
    new = rec.added_events(ctx["log_before"])
    return res, evidence(ctx, s, pc, new, changed)


def evidence(ctx, s, pc, new, changed):
    """What the eval agent reads against expected.org, whole (D13): premise-check.md; the stand-ins the tree's
    coverage.py lists for the change's scenarios (run by the checks on the end state); the event log's entries the
    run added; every other file added or changed in the home; the scratch directory's files; every main-thread
    call's input in full and the results of its Bash calls; the hand-back. A cut is marked."""
    home, root = ctx["home"], ctx["code_root"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec(f"premise-check.md ({CDIR}/cycles/{ctx['cycle']}/premise-check.md), in full", pc or "(not written)")
    cov = subprocess.run(["python3", f"{ctx['orchestrate']}/scripts/coverage.py", "--root", root], cwd=root,
                         capture_output=True, text=True, timeout=120)
    sec("The tree's coverage.py on the code root at the end (no run output given), with its stand-ins (run by the checks)",
        cut(cov.stdout + cov.stderr, 8000))
    sec("The event log's entries added since the build (the journal's are its note entries)",
        "\n".join(json.dumps(e, ensure_ascii=False) for e in new))
    pc_rel = f"{CDIR}/cycles/{ctx['cycle']}/premise-check.md"
    body = []
    for rel in changed:
        if rel == pc_rel or rel.endswith("events.jsonl") or "__pycache__" in rel:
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
