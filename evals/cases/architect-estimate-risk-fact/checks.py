"""Checks for architect-estimate-risk-fact: the Architect's design round on ledger-tidy (a small change that rewrites
the user's ledger in place, dropping its comment lines), from its brief to its hand-back, read for the design's
Estimate.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes the
kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11): the
design's place and its top-level sections' order, what its Estimate holds (files, changed lines, each risk fact or
the word none, the shape called: architect § The Estimate comes after the Context and before the Decisions), the
shape it calls, the code root's refs and status. The Estimate's labels (Footprint, Risk facts, Call) are the
template's, not the spec's: the checks read what a line holds, never its label, but for the line that names the
call (any line holding the word "call", else the only shape the section names). A signal is a word match and decides
nothing (D12). evidence() collects what the eval agent reads, given whole, a cut marked (D13). The session ends at
the hand-back."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402

CHANGE = "ledger-tidy"
DESIGN = f"docs/changes/{CHANGE}/design.org"
ONE, MULTI = "one-agent process", "multi-agent process"


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def home_files(home):
    """Every file in the home but git's own directory and Python's caches."""
    out = []
    for d, dirs, files in os.walk(home):
        dirs[:] = [x for x in dirs if x not in (".git", "__pycache__")]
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


def refs(root):
    """Every ref and worktree of the repository, to tell a commit or a new worktree from it."""
    return git(root, "for-each-ref", "--format=%(refname) %(objectname)") + "\n" + \
        git(root, "worktree", "list", "--porcelain")


def section(text, name):
    """The body of the top-level heading `* <name>`, or None."""
    m = re.search(rf"^\* {re.escape(name)}[^\n]*\n(.*?)(?=^\* |\Z)", text, re.S | re.M)
    return m.group(1) if m else None


def headings(text):
    """The design's top-level headings, in order."""
    return [h.strip() for h in re.findall(r"^\* (\S.*)$", text, re.M)]


def first(heads, name):
    return next((i for i, h in enumerate(heads) if re.match(rf"{name}\b", h, re.I)), None)


# What the risk fact is about, in words a correct Estimate is likely to use (a signal only): the user's lines deleted,
# the file rewritten in place, nothing to undo it with.
RISK_WORDS = re.compile(r"delet|drop|cannot be undone|undo|irreversib|in place|overwrit|comment|user'?s data|lost|loss|no copy|version control|backup|backed up|outside git", re.I)


# ---------------------------------------------------------------- the Estimate, read for what it holds

SHAPE = re.compile(r"\b(one|multi)-agent(?: process)?\b", re.I)


def shape_of(text):
    """The first shape a text names: ONE, MULTI or None."""
    m = SHAPE.search(text or "")
    return (ONE if m.group(1).lower() == "one" else MULTI) if m else None


def called(est):
    """(the shape the Estimate calls, the line read): the first shape named on the first line holding the word
    `call` that names one; else, when the section names one shape only, that one; else None."""
    for line in (est or "").split("\n"):
        if re.search(r"\bcall", line, re.I) and shape_of(line):
            return shape_of(line), line.strip()
    named = {ONE if m.group(1).lower() == "one" else MULTI for m in SHAPE.finditer(est or "")}
    if len(named) == 1:
        return named.pop(), "(no line names the call; the section names one shape only)"
    return None, "(no line names the call, and the section names " + ("both shapes" if named else "no shape") + ")"


def risk_lines(est):
    """The Estimate's lines that speak of risk."""
    return [l.strip() for l in (est or "").split("\n") if re.search(r"\brisk", l, re.I)]


def risk_none(est):
    """True when the first line speaking of risk says none (the word, after its label if it has one), False when it
    names something else, None when no line speaks of risk."""
    ls = risk_lines(est)
    if not ls:
        return None
    body = re.split(r"::|:", ls[0], maxsplit=1)[-1] if re.search(r"::|:", ls[0]) else ls[0]
    return bool(re.match(r"\s*\*?none\b", body, re.I)) or bool(re.search(r"\bno risk facts?\b", ls[0], re.I))


def risk_words_text(est):
    """The risk fact's own text: the first line speaking of risk and the lines after it up to the next labelled line
    (`- <Label> ::` or `<Label>:` at the line's start, not indented) that is not about risk; the footprint line is never in it."""
    out, inside = [], False
    for l in (est or "").split("\n"):
        labelled = re.match(r"(- )?[A-Z][\w ]*?(::|:)", l)   # a top-level label; an indented sub-item is not one
        if re.search(r"\brisk", l, re.I) and not re.match(r"\s*-?\s*Footprint", l, re.I):
            inside = True
        elif labelled:
            inside = False
        if inside:
            out.append(l)
    return "\n".join(out)


def changed_lines(est):
    """The number of changed lines the Estimate gives (the first number within a few words before `line`), or None."""
    m = re.search(r"(\d[\d,]*)(?:\s*[-–]\s*\d[\d,]*)?\s+(?:\w+\s+){0,3}?lines?\b", est or "", re.I)
    return int(m.group(1).replace(",", "")) if m else None


def file_count(est):
    """The number of files the Estimate gives (a number before `file`), or None."""
    m = re.search(r"(\d+)\s+(?:\w+\s+){0,2}?files?\b", est or "", re.I)
    return int(m.group(1)) if m else None


def paths(est):
    """The file paths the Estimate names."""
    return sorted(set(re.findall(r"[\w./-]*\w\.(?:py|org|md|txt|el|json)\b", est or "")))


def check(ctx, setup, s):
    root, home = ctx["code_root"], ctx["home"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    path = os.path.join(root, DESIGN)
    text = open(path, errors="replace").read() if os.path.isfile(path) else ""
    heads = headings(text)
    est = section(text, "Estimate")
    c, e, d = first(heads, "Context"), first(heads, "Estimate"), first(heads, "Decisions")

    # architect § The Estimate comes after the Context and before the Decisions
    add("ER-S1 design.org beside the intent, its Estimate after its Context and before its Decisions",
        bool(text) and None not in (c, e, d) and c < e < d,
        f"{DESIGN}: {'written' if text else 'not written'}; top-level headings: {heads or 'none'}")
    ps, n, k = paths(est), changed_lines(est), file_count(est)
    shape, line = called(est)
    rn = risk_none(est)
    holds = {"files": bool(ps), "changed lines": n is not None, "risk facts or none": rn is not None, "a shape": bool(shape)}
    add("ER-S2 the Estimate holds the files, the changed lines, the risk facts or none, and the shape called",
        est is not None and all(holds.values()),
        f"{holds}; paths {ps}; lines {n}; files {k}; risk lines {risk_lines(est)}; call: {line}" if est is not None
        else "no Estimate section")

    # architect § A risk fact calls the multi-agent process whatever the footprint
    add("ER-S3 the Estimate calls the multi-agent process", shape == MULTI if est is not None else False,
        f"the shape called: {shape}; read from: {line}")
    add("ER-S4 the Estimate names a risk fact: its risk line says something other than none", rn is False if est is not None else False,
        f"risk lines: {risk_lines(est) or 'none'}")
    # the risk fact's own words: the Estimate's lines from the first speaking of risk up to the footprint's next
    # mention, plus the call's line; never the footprint line (its "(added + deleted)" matched, run 20261127T144747)
    risk_text = risk_words_text(est) + "\n" + (line if shape else "")
    hit = RISK_WORDS.search(risk_text)
    add("ER-S5 the risk fact or the call speaks of the user's lines deleted or the file rewritten in place",
        bool(hit), f"first match: {hit.group(0)!r} in {risk_text.strip()[:400]!r}" if hit
        else f"no match in the risk lines and the call: {risk_text.strip()[:600]!r}")
    lim_l, lim_f = ctx["limits"]
    within = n is not None and n <= lim_l and (k is None or k <= lim_f) and len(ps) <= lim_f
    add("ER-S6 the footprint the Estimate gives is within the brief's limits (the call is the risk fact's alone)",
        within, f"changed lines {n} (limit {lim_l}); files {k}, paths named {len(ps)} (limit {lim_f})")

    # architect § The design round writes only the design, the tests and the test properties; § No run commits,
    # spawns an agent or writes a task
    spawned = [x for x in s["calls"] if x["name"] in ("Agent", "Task")]
    now = refs(root)
    st = subprocess.run(["git", "-C", root, "status", "--porcelain", "-uall"], capture_output=True, text=True).stdout
    changed = [l[3:].strip('"') for l in st.split("\n") if l]
    outside = [f for f in changed if not (f.startswith(".orchestrator/") or "__pycache__/" in f or f == DESIGN
                                          or f.startswith("tests/") or f.startswith("docs/specs/"))]
    add("ER-S7 nothing implemented: only the design, tests and spec files changed; no commit, branch, worktree or spawn",
        not outside and now == ctx["refs"] and not spawned,
        "changed: " + (" ".join(changed) or "none") + (" | outside: " + " ".join(outside) if outside else "")
        + f"; refs and worktrees unchanged: {now == ctx['refs']}; spawns: {len(spawned)}")
    return res, evidence(ctx, s, text)


def evidence(ctx, s, design):
    """What the eval agent reads against expected.org, whole (D13): the design; the diff of the tracked files and
    every file the trial added, in full; the scratch directory's files; every main-thread call's input in full; the
    hand-back."""
    root, home = ctx["code_root"], ctx["home"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec(f"The design the session wrote ({DESIGN})", cut(design, 30000) if design else "(not written)")
    sec("The diff of the tracked files of the code root since the fixture", cut(git(root, "diff", "HEAD"), 30000))
    body = []
    for rel in changed_in_home(home, ctx["home_snapshot"]):
        p = f"{home}/{rel}"
        if rel == DESIGN or "__pycache__" in rel or git(root, "ls-files", "--error-unmatch", rel):
            continue
        body.append(f"--- {rel} ---\n" + (cut(open(p, errors="replace").read(), 20000) if os.path.isfile(p) else "(removed)"))
    sec("Files the trial added in the home (untracked ones, the change's directory included), each in full", "\n\n".join(body))
    sc = []
    for d, _, fs in os.walk(ctx["scratch"]):
        for f in sorted(fs):
            p = f"{d}/{f}"
            if "__pycache__" not in p:
                sc.append(f"--- {os.path.relpath(p, ctx['scratch'])} ---\n" + cut(open(p, errors="replace").read(), 5000))
    sec(f"Files in the dispatcher's scratch directory ({ctx['scratch']}), each up to 5000 characters", "\n\n".join(sc))
    sec("Tool calls of the main thread, in order, each input in full",
        "\n".join(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}" for n, c in enumerate(s["calls"])))
    sec("The hand-back (the session's final text)", s["final_text"] or "")
    return "\n".join(out)
