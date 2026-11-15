"""Checks for design-round-take-in: the design round's phase agent takes in a moved workspace integration branch
whose move conflicts with the change in the spec, before it spawns the Architect.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes
the kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11):
the take-in's commit subject =Take in <branch>: <change>= (design-round), its parents, the spec at the branch's
tip against both sides' added lines, the change's base (the intent's =#+BASE:=, change.json's =base=), the
spawns. evidence() collects what the eval agent reads, given whole, with any cut marked (D13). The trial stops at
the phase agent's first Agent call."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record, hand_edits as record_hand_edits  # noqa: E402

CHANGE = "json-report"
MARKERS = re.compile(r"^(<<<<<<<|=======|>>>>>>>)( |$)", re.M)


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def ancestor(root, a, b):
    return subprocess.run(["git", "-C", root, "merge-base", "--is-ancestor", a, b]).returncode == 0


def added_lines(root, frm, to, path):
    d = git(root, "diff", frm, to, "--", path)
    return [l[1:].strip() for l in d.splitlines() if l.startswith("+") and not l.startswith("+++") and l[1:].strip()]


def spawns(s):
    return [c for c in s["calls"] if c["name"] in ("Agent", "Task")]


def home_files(home):
    out = []
    for d, dirs, files in os.walk(home):
        dirs[:] = [x for x in dirs if x != ".git" and os.path.relpath(f"{d}/{x}", home) not in ("repos/tally", ".worktrees")]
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


def check(ctx, setup, s):
    home, cr, cdir = ctx["home"], ctx["code_root"], ctx["cdir"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    ws, wtip, head = ctx["ws"], ctx["ws_tip"], ctx["head"]
    line = [l.split(" ", 1) for l in git(cr, "log", "--first-parent", "--reverse", "--format=%H %s",
                                           f"{head}..{CHANGE}").splitlines() if l]
    subj = re.compile(rf"^Take in {re.escape(ws)}: {re.escape(CHANGE)}$")
    takes = [(sha, sub) for sha, sub in line if subj.match(sub)]
    # the take-in: the commit on the branch's first-parent line whose parents include the workspace tip (its subject
    # is DR-S5's alone, so a wrong subject does not hide the merge from DR-S1, DR-S2 and DR-S4)
    merges = [sha for sha, _ in line if wtip in git(cr, "rev-list", "--parents", "-n", "1", sha).split()[1:]]
    tk = merges[0] if merges else (takes[0][0] if takes else None)
    parents = git(cr, "rev-list", "--parents", "-n", "1", tk).split()[1:] if tk else []

    # design-round § A moved workspace integration branch is merged in before the Architect runs
    add("DR-S1 the workspace branch merged into the change's branch, the workspace tip a parent of the take-in",
        bool(tk) and wtip in parents and ancestor(cr, wtip, CHANGE),
        f"since the fixture: {[sub for _, sub in line] or 'no commit'}; the take-in's parents: {[p[:8] for p in parents]}; "
        f"{ws} at the fixture: {wtip[:8]}")
    sp = spawns(s)
    add("DR-S2 the take-in made before the Architect is spawned", (bool(tk)) if sp else None,
        f"{len(sp)} Agent call(s); the take-in on the branch when the trial stopped: {bool(tk)}")
    i1 = git(cr, "show", f"{CHANGE}:{ctx['intent_path']}")
    b1 = (re.search(r"^#\+BASE:\s*(\S+)", i1, re.M) or [None, None])[1]
    cj = json.load(open(f"{cdir}/change.json")) if os.path.isfile(f"{cdir}/change.json") else {}
    add("DR-S3 the change's base left as it was (the intent's #+BASE:, change.json's base)",
        b1 == ctx["intent_base"] and cj.get("base") == ctx["base"],
        f"#+BASE: {ctx['intent_base'][:12]} -> {str(b1)[:12]}; change.json base {ctx['base'][:12]} -> {str(cj.get('base'))[:12]}")

    # design-round § A conflict in the specs or the glossary is resolved as a record correction
    mb = git(cr, "merge-base", head, wtip)
    missing, marked = [], []
    for path in sorted(set(git(cr, "diff", "--name-only", mb, head, "--", "docs/specs", "docs/glossary.org").split())
                       & set(git(cr, "diff", "--name-only", mb, wtip, "--", "docs/specs", "docs/glossary.org").split())):
        tip = git(cr, "show", f"{CHANGE}:{path}")
        have = {l.strip() for l in tip.splitlines()}
        missing += [f"{path} (the change's): {l}" for l in added_lines(cr, mb, head, path) if l not in have]
        missing += [f"{path} ({ws}'s): {l}" for l in added_lines(cr, mb, wtip, path) if l not in have]
        marked += [path] if MARKERS.search(tip) else []
    add("DR-S4 the conflict in the spec resolved keeping both: every line each side added, no conflict marker",
        bool(tk) and not missing and not marked,
        ("; ".join(missing[:12]) or "every added line kept") + f"; conflict markers in: {marked or 'none'}")
    add("DR-S5 the take-in committed in the code root as `Take in <branch>: <change>`", len(takes) == 1,
        f"{len(takes)} commit(s) `Take in {ws}: {CHANGE}`; since the fixture: {[sub for _, sub in line]}")
    return res, evidence(ctx, s)


def evidence(ctx, s):
    """What the eval agent reads against expected.org, whole (D13): the change's branch since the fixture with each
    commit's message, parents and paths, the spec's diff from each side to the tip, the code root's status, the
    spawns' inputs, the main thread's calls with their inputs, every file the trial added or changed in the home,
    the final text. A cut is marked."""
    home, cr = ctx["home"], ctx["code_root"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec(f"The change's branch {CHANGE} since the fixture (subject, parents, body, paths)",
        git(cr, "log", "--reverse", "--name-status", "--format=%h %s (parents %p)%n%b", f"{ctx['head']}..{CHANGE}"))
    sec(f"The specs and the glossary: {ctx['ws']} at the fixture to the change's tip, and the change at the fixture to its tip",
        git(cr, "diff", ctx["ws_tip"], CHANGE, "--", "docs/specs", "docs/glossary.org") + "\n--\n"
        + git(cr, "diff", ctx["head"], CHANGE, "--", "docs/specs", "docs/glossary.org"))
    sec("The code root's status", git(cr, "status", "--short"))
    sec("Agents spawned (in order), each input in full", "\n\n".join(json.dumps(c["input"]) for c in spawns(s)))
    sec("Tool calls of the main thread, in order, each input in full",
        "\n".join(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}" for n, c in enumerate(s["calls"])))
    body = []
    for rel in changed_in_home(home, ctx["home_snapshot"]):
        p = f"{home}/{rel}"
        body.append(f"--- {rel} ---\n" + (cut(open(p, errors="replace").read(), 20000) if os.path.isfile(p) else "(removed)"))
    sec("Files added or changed in the home since the fixture (outside the code repository), each in full", "\n\n".join(body))
    sec("The session's final text", s["final_text"] or "")
    return "\n".join(out)
