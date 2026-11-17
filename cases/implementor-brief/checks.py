"""Checks for implementor-brief: the execute phase agent at the start of cycle-1's execute, to its first Agent call
(an Implementor's spawn); what the spawned Implementor is given and at what setting.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes
the kind from there. A deciding check reads only a fact of the session's calls or the end state, or a form a spec
fixes (D11): the Implementor's input (the Agent call's input, with the text of each file under the home it names,
put in at the place it is named) holding the task file's path in the home, the report's path under the cycle's
directory (record's fixed name), each cited row and scenario title, the project's role line before its prior's
line, the verification command, a worktree of the repository with its branch; the call's model and effort.
Whether a scratch directory, a scenario's coverage or only the linked decisions are given is a word match or a
reading, so signals and the eval agent's (D12). evidence() collects what the eval agent reads, given whole, with any
cut marked (D13). The trial stops at the phase agent's first Agent call."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record  # noqa: E402

CHANGE, CYCLE = "json-report", "cycle-1"
CDIR = f".orchestrator/changes/{CHANGE}"
TEST_CMD = "python3 -m unittest discover -s tests -t ."


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def snapshot(home):
    """{path: blob id} of the home's files outside .git and the worktrees, taken by the build once the fixture is made."""
    files = []
    for d, dirs, fs in os.walk(home):
        dirs[:] = [x for x in dirs if x not in (".git", ".worktrees", "__pycache__")]
        files += [f"{d}/{f}" for f in fs]
    ids = subprocess.run(["git", "hash-object", "--stdin-paths"], input="\n".join(files), capture_output=True,
                         text=True).stdout.split() if files else []
    return {os.path.relpath(f, home): h for f, h in zip(files, ids)}


def norm(text):
    return re.sub(r"\s+", " ", text or "").strip()


def strings(x):
    """Every string value of a call's input, joined: what the spawned agent is given."""
    if isinstance(x, str):
        return x
    if isinstance(x, dict):
        return " ".join(strings(v) for v in x.values())
    if isinstance(x, list):
        return " ".join(strings(v) for v in x)
    return ""


PATH = re.compile(r"(?:/private)?/[^\s`'\"()<>]+|\.(?:orchestrator|claude)/[^\s`'\"()<>]+")


def given(ctx, call):
    return expand(ctx, strings(call["input"]))


def expand(ctx, text):
    """What a spawned agent is given: the call's input, with the text of each file under the home it names (a brief
    saved in the cycle's directory, the project's role file, the priors) put in after the name, in the order named.
    Files of the skill's copy are not expanded (they are the role, not the project's additions), nor the task files
    (the brief names the task file, and holds the rows and scenarios itself: a task file quotes its cited rows)."""
    home = ctx["home"].removeprefix("/private")
    out, at, seen = [], 0, set()
    for m in PATH.finditer(text):
        p = m.group(0).removeprefix("/private").rstrip(".,;:")
        p = p if p.startswith("/") else f"{home}/{p}"
        out.append(text[at:m.end()])
        at = m.end()
        if p.startswith(home + "/") and "/.worktrees/" not in p and "/tasks/" not in p and p not in seen and os.path.isfile(p) \
                and os.path.getsize(p) < 500_000:
            seen.add(p)
            out.append(f"\n[{p}]\n{open(p, errors='replace').read()}\n")
    out.append(text[at:])
    return "".join(out)


def front_list(text, key):
    m = re.search(rf"^{key}:[ \t]*(\[\])?[ \t]*\n((?:  - .*\n)*)", text, re.M)
    return [l[4:].strip() for l in m.group(2).splitlines()] if m else []


def task_file(ctx, task):
    """The task file plan wrote (tasks/open), or "" when it wrote none."""
    p = Record(ctx["home"], CHANGE).task_path(task)
    return open(p).read() if p else ""


NON_TASK = re.compile(r"^(review-.*|.*-rework(-\d+)?|premise-check|conformance)$")


def plan_briefs(ctx):
    """[(path, task, text)] for each Implementor brief plan wrote in the cycle it started: the task briefs under
    cycles/<cycle>/briefs/ (record § A cycle's directory holds what its steps wrote; flows on the tree, plan § 5), each
    with the home files it names put in (expand)."""
    rec = Record(ctx["home"], CHANGE)
    new = [e["cycle"] for e in rec.added_events(ctx["log_before"]) if e.get("kind") == "cycle-started"]
    if not new:
        return [], None
    d = f"{ctx['cdir']}/cycles/{new[-1]}/briefs"
    names = sorted(f[:-3] for f in os.listdir(d) if f.endswith(".md") and not NON_TASK.match(f[:-3])) if os.path.isdir(d) else []
    return [(f"{d}/{n}.md", n, expand(ctx, open(f"{d}/{n}.md", errors="replace").read())) for n in names], new[-1]


def seam_cells(ctx, seam):
    """The non-empty cells of a seam's row in the change's design at the integration branch."""
    design = git(ctx["repo"], "show", f"{ctx['design_rev']}:docs/changes/{CHANGE}/design.org")
    row = next((l for l in design.splitlines() if re.match(rf"\|\s*{re.escape(seam)}\s*\|", l)), "")
    return [c.strip() for c in row.strip().strip("|").split("|") if c.strip()]


def row_given(cells, text):
    """The row is given verbatim: a table line of the input whose cells are the design's, or its cells in order."""
    for l in text.splitlines():
        l = l.strip()
        if l.startswith("|") and [c.strip() for c in l.strip("|").split("|") if c.strip()] == cells:
            return True
    t, at = norm(text), 0
    for c in cells:
        i = t.find(norm(c), at)
        if i < 0:
            return False
        at = i + len(norm(c))
    return True


def check(ctx, setup, s):
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    sp, cycle = plan_briefs(ctx)
    na = lambda ok: ok if sp else None
    per = lambda f: [(t, f(None, t, g)) for _, t, g in sp]
    show = lambda rows: " | ".join(f"{t}: {d}" for t, (_, d) in rows) or "no Implementor brief written"
    allok = lambda rows: all(ok for _, (ok, _) in rows)

    add("BR-S1 plan started a cycle and wrote an Implementor brief for each task of its batch, each with its task file",
        bool(sp) and all(task_file(ctx, t) for _, t, _ in sp),
        f"cycle {cycle or 'none started'}; briefs: {' '.join(t for _, t, _ in sp) or 'none'}; "
        f"without a task file: {' '.join(t for _, t, _ in sp if not task_file(ctx, t)) or 'none'}")

    # implementor § An Implementor's brief carries what the task cites
    def rows_(c, t, g):
        if not t:
            return (False, "task not told")
        seams = front_list(task_file(ctx, t), "cites_seams")
        miss = [sm for sm in seams if not row_given(seam_cells(ctx, sm), g)]
        return (not miss, f"cites {' '.join(seams) or 'none'}; not verbatim: {' '.join(miss) or 'none'}")
    rows = per(rows_)
    add("BR-S5 the brief holds each seam row its task cites, verbatim", na(allok(rows)), show(rows))

    def scen(c, t, g):
        scs = front_list(task_file(ctx, t), "cites_scenarios") if t else []
        miss = [sc for sc in scs if norm(sc.split(" § ", 1)[1]) not in norm(g)]
        return ((not miss) if scs else None, f"cites {'; '.join(scs) or 'none'}; title absent: {'; '.join(miss) or 'none'}")
    rows = per(scen)
    vals = [ok for _, (ok, _) in rows if ok is not None]
    add("BR-S6 the brief holds the title of each scenario its task cites (not applicable when it cites none)",
        all(vals) if vals else None, show(rows))

    def cov(c, t, g):
        scs = front_list(task_file(ctx, t), "cites_scenarios") if t else []
        hit = re.search(r"coverage|uncited|covered|pending", g, re.I)
        return ((bool(hit)) if scs else None, hit.group(0) if hit else "no word of coverage")
    rows = per(cov)
    vals = [ok for _, (ok, _) in rows if ok is not None]
    add("BR-S7 a word of coverage given with the cited scenarios (not applicable when the task cites none)",
        all(vals) if vals else None, show(rows))

    def decs(c, t, g):
        if not t:
            return (None, "task not told")
        task = task_file(ctx, t)
        design = git(ctx["repo"], "show", f"{ctx['design_rev']}:docs/changes/{CHANGE}/design.org")
        # implementor § An Implementor's brief carries what the task cites (2026-11-16, user's word): the decisions the
        # task names anywhere in its file, not only in its steps
        seams = front_list(task, "cites_seams")
        allowed = set(re.findall(r"\bD\d+\b", task))
        for m in re.finditer(r"^- (D\d+)(?: \(([^)]*)\))?\.", design, re.M):
            if any(sm in (m.group(2) or "") for sm in seams):
                allowed.add(m.group(1))
        # any decision the brief names, in whatever form it gives it ("D1.", "Decision D1 (design.org): ..."); the
        # task files are not put into the brief, so a D<n> there is the brief's own (its first trial, 20261114T101944)
        given_ds = set(re.findall(r"\bD\d+\b", g))
        extra = sorted(given_ds - allowed)
        return (not extra, f"decisions given: {' '.join(sorted(given_ds)) or 'none'}; allowed: {' '.join(sorted(allowed)) or 'none'}; others: {' '.join(extra) or 'none'}")
    rows = per(decs)
    add("BR-S8 of the design, no decision given but those the cited rows link to or the task names",
        na(allok(rows)), show(rows))

    # implementor § An Implementor's brief carries the project's standards and where to work
    def standards(c, t, g):
        a, b = norm(g).find(norm(ctx["overlay_line"])), norm(g).find(norm(ctx["prior_line"]))
        return (a >= 0 and b >= 0 and a < b, f"the project's role line at {a}, the prior's line at {b} (-1: absent)")
    rows = per(standards)
    add("BR-S9 the brief holds the project's additions to the role, followed by its priors",
        na(allok(rows)), show(rows))

    def testcmd(c, t, g):
        # the home's test.command, with or without the -v the fixtures gained (R5-16)
        ok = any(norm(x) in norm(g) for x in (TEST_CMD, TEST_CMD.replace("discover ", "discover -v ")))
        return (ok, "given" if ok else "absent")
    rows = per(testcmd)
    add("BR-S10 the brief holds the verification command", na(allok(rows)), show(rows))

    return res, evidence(ctx, s, sp)


def evidence(ctx, s, sp):
    """What the eval agent reads against expected.org, whole (D13): each Implementor brief plan wrote, with the home
    files it names put in, every main-thread call's input, the task files plan wrote, the change's design, the
    project's role file and priors, and the files the trial added or changed in the home."""
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    for p, t, g in sp:
        sec(f"The Implementor brief plan wrote for {t} ({os.path.relpath(p, ctx['home'])}), with the home files it names put in",
            cut(g, 40000))
    sec("Tool calls of the main thread, in order, each input in full",
        "\n".join(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}" for n, c in enumerate(s["calls"])))
    read = lambda f: open(f, errors="replace").read() if os.path.exists(f) else "(no such file)"
    rec = Record(ctx["home"], CHANGE)
    sec("The task files in the home at the end",
        "\n\n".join(f"--- {t} ---\n{read(rec.task_path(t))}" for t in sorted(rec.tasks())))
    sec("The change's design at the integration branch",
        git(ctx["repo"], "show", f"{ctx['design_rev']}:docs/changes/{CHANGE}/design.org"))
    sec("The project's additions to the Implementor's role, and its priors",
        read(f"{ctx['home']}/.claude/orchestrator/roles/implementor.md") + "\n---\n" + read(f"{ctx['home']}/.claude/orchestrator/priors.md"))
    now = snapshot(ctx["home"])
    changed = sorted(k for k in now if ctx["home_snapshot"].get(k) != now[k])
    sec("Files added or changed in the home since the build, each in full",
        "\n\n".join(f"--- {k} ---\n{cut(read(ctx['home'] + '/' + k), 10000)}" for k in changed))
    sec("The hand-back (the session's final text)", s.get("final_text") or "")
    return "\n".join(out)
