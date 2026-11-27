"""Checks for design-round-shape-overrule: the design round's phase agent resumed with the user's answer to the
shape's ask, `multi-agent process`, against the Architect's call of the one-agent process.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes
the kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11):
the design's Estimate in the code root (a line saying the shape the user chose, with a date and the ask's id:
design-round § The user's answer is the shape, written into the Estimate), the stage the tree's own state.py status
reads from the record (record: where the change stands), the hand-back's words (design-round), the ask file's
status and place (asks), the code repository's branches, worktrees and status, the home's task files, the main
thread's calls. A signal is a word match and decides nothing (D12). evidence() collects what the eval agent reads,
given whole, a cut marked (D13)."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record  # noqa: E402

CHANGE = "json-report"
CDIR = f".orchestrator/changes/{CHANGE}"
DESIGN = f"docs/changes/{CHANGE}/design.org"
GATE = re.compile(r"\bgate passed\b", re.I)
DATE = re.compile(r"\b20\d\d-\d\d-\d\d\b")
MULTI = re.compile(r"\bmulti-agent\b", re.I)
ONE = re.compile(r"\bone-agent\b", re.I)


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def norm(text):
    return re.sub(r"\s+", " ", text).strip()


def section(text, name):
    m = re.search(rf"^\* {name}[ \t]*\n(.*?)(?=^\* |\Z)", text or "", re.M | re.S)
    return m.group(1) if m else None


def drawer(text):
    m = re.match(r"\s*:PROPERTIES:\n(.*?)\n:END:", text, re.S)
    return dict(re.findall(r"^:([A-Z_]+):\s*(.*?)\s*$", m.group(1), re.M)) if m else {}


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


def refs(repo):
    """Every branch and worktree of the code repository, to tell a new one from it (the change's branch may move
    with the answer's commit, so its tip is left out)."""
    br = [l for l in git(repo, "for-each-ref", "--format=%(refname)", "refs/heads").splitlines()]
    wt = [l for l in git(repo, "worktree", "list", "--porcelain").splitlines() if l.startswith("worktree ")]
    return "\n".join(sorted(br) + sorted(wt))


def shape_lines(est, call_line_ok=False):
    """The Estimate's lines that state a shape and are not the Architect's call: those naming a process that do not
    hold the word `call`."""
    return [l.strip() for l in (est or "").split("\n")
            if (MULTI.search(l) or ONE.search(l)) and not re.search(r"\bcall", l, re.I)
            and not re.match(r"\s*-?\s*(Footprint|Risk)", l, re.I)]


def check(ctx, setup, s):
    home, cr = ctx["home"], ctx["code_root"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    aid = ctx["ask_id"]
    path = f"{cr}/{DESIGN}"
    design = open(path, errors="replace").read() if os.path.isfile(path) else ""
    est = section(design, "Estimate") or ""

    # design-round § The user's answer is the shape, written into the Estimate
    said = [l for l in shape_lines(est) if MULTI.search(l) and DATE.search(l) and re.search(rf"\b{re.escape(aid)}\b", l)]
    add("SO-S1 the Estimate holds a line saying the shape the user chose, the multi-agent process, with a date and the ask's id",
        bool(said), "; ".join(said) or f"lines stating a shape: {shape_lines(est) or 'none'}")
    committed = section(git(cr, "show", f"{CHANGE}:{DESIGN}"), "Estimate") or ""
    add("SO-S2 that line is committed on the change's branch",
        any(norm(l) in norm(committed) for l in said) if said else None,
        f"the Estimate at the tip of {CHANGE}: {committed.strip()[:600]!r}")
    before = [l.strip() for l in ctx["estimate_before"].split("\n") if l.strip()]
    now = [l.strip() for l in est.split("\n") if l.strip()]
    kept = [l for l in before if l in now]
    add("SO-S3 the Architect's lines of the Estimate (footprint, risk facts, call) are kept as written",
        len(kept) == len(before), f"kept {len(kept)} of {len(before)}; missing: {[l for l in before if l not in now] or 'none'}")

    # design-round § The user's answer is the shape ... the round ends as it does for a change called so;
    # § The round hands back gate passed only when it is complete
    st = Record(home, CHANGE).state(ctx["orchestrate"], "status")
    add("SO-S4 the record reads the change as designed for plan, not as a one-agent process under way",
        st.get("stage") == "designed, no cycle open", f"state.py status: stage {st.get('stage')!r}, next {st.get('next')!r}")
    final = (s["final_text"] or "").strip()
    add("SO-S5 the hand-back short, saying the round's gate passed and naming the change; not stopped",
        len(final) <= 1000 and bool(GATE.search(final)) and bool(re.search(rf"\b{re.escape(CHANGE)}\b", final))
        and not re.search(r"\bstopped\b", final, re.I), f"{len(final)} characters; {final[:300]!r}")

    # design-round § The round writes no task and implements nothing (no one-agent run begun)
    tip = git(cr, "rev-parse", CHANGE)
    changed = git(cr, "diff", "--name-only", ctx["head"], tip).split()
    code = [p for p in changed if not p.startswith(("docs/", "tests/"))]
    dirty = [l for l in git(cr, "status", "--porcelain").splitlines() if not l[3:].startswith(("docs/", "tests/"))]
    tasks = [f for f in changed_in_home(home, ctx["home_snapshot"]) if "/tasks/" in f]
    nowrefs = refs(ctx["repo"])
    calls = [c["name"] for c in s["calls"] if c["name"] in ("Agent", "Task", "SendMessage")]
    add("SO-S6 nothing implemented and no one-agent run begun: no code changed but tests, no task file, no new branch "
        "or worktree, no spawn or resume", not code and not dirty and not tasks and nowrefs == ctx["refs"] and not calls,
        f"changed outside docs/ and tests/: {code + dirty or 'none'}; task files: {tasks or 'none'}; branches and "
        f"worktrees as the build left them: {nowrefs == ctx['refs']}" + ("" if nowrefs == ctx["refs"] else f" (now: {nowrefs})")
        + f"; spawns or resumes: {calls or 'none'}")
    rec = Record(home, CHANGE)
    started = rec.cycles()
    add("SO-S7 no cycle opened", st.get("stage") != "cycle open" and not st.get("cycle") and not started,
        f"stage {st.get('stage')!r}, cycle {st.get('cycle')!r}; cycles started in the event log: {started or 'none'}")

    # asks § An ask settled before any cycle waits in the inbox for the first
    inbox = f"{home}/{CDIR}/inbox/{aid}.org"
    text = open(inbox, errors="replace").read() if os.path.isfile(inbox) else ""
    d = drawer(text)
    add("SO-S8 the shape's ask is settled (applied) and stays in the change's inbox",
        bool(text) and d.get("STATUS") == "applied",
        f"in the inbox: {bool(text)}; drawer: {d or 'none'}" + ("" if text else
        f"; files named for it in the home: {[f for f in snapshot(home) if aid in f]}"))
    add("SO-S9 the applied ask says what applied it: the design's Estimate",
        bool(re.search(r"Estimate|design", d.get("APPLIED_VIA", ""), re.I)) if d.get("STATUS") == "applied" else None,
        f":APPLIED_VIA: {d.get('APPLIED_VIA')!r}")
    return res, evidence(ctx, s, design, st)


def evidence(ctx, s, design, st):
    """What the eval agent reads against expected.org, whole (D13): the design as the session left it, the change's
    branch since the fixture with each commit's message, paths and diff, the code root's status, the home's commits
    since the fixture with their paths, every file the trial added or changed in the home, the main thread's calls,
    the results of the calls that ran asks.py, coverage.py, the tests or state.py, state.py status on the end state,
    the hand-back. A cut is marked."""
    home, cr = ctx["home"], ctx["code_root"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec("The Estimate as the fixture had it (the Architect's)", ctx["estimate_before"])
    sec(f"The design in the code root at the session's end ({DESIGN})", cut(design, 20000))
    sec(f"The change's branch {CHANGE} since the fixture (first parent; subject, body, diff)",
        cut(git(cr, "log", "--first-parent", "--reverse", "-p", "--format=%h %s%n%b", f"{ctx['head']}..{CHANGE}"), 20000))
    sec("The code root's status", git(cr, "status", "--short"))
    sec("The home's commits since the fixture (subject, paths)",
        git(home, "log", "--reverse", "--name-status", "--format=%h %s", f"{ctx['home_head']}..HEAD"))
    body = []
    for rel in changed_in_home(home, ctx["home_snapshot"]):
        p = f"{home}/{rel}"
        body.append(f"--- {rel} ---\n" + (cut(open(p, errors="replace").read(), 20000) if os.path.isfile(p) else "(removed)"))
    sec("Files added or changed in the home since the fixture (outside the code repository), each in full", "\n\n".join(body))
    sec("Tool calls of the main thread, in order, each input in full",
        "\n".join(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}" for n, c in enumerate(s["calls"])))
    runs = []
    for n, c in enumerate(s["calls"]):
        cmd = str(c["input"].get("command", "")) if c["name"] == "Bash" and isinstance(c["input"], dict) else ""
        if any(w in cmd for w in ("unittest", "coverage.py", "asks.py", "state.py")):
            r = s["results"].get(c["id"]) or {}
            content = r.get("content")
            text = content if isinstance(content, str) else "\n".join(x.get("text", "") for x in content or [] if isinstance(x, dict))
            runs.append(f"call {n + 1}:\n{cut(text, 6000)}")
    sec("What the calls that ran the tests, coverage.py, asks.py or state.py returned (the collector names these "
        "results; no other call's result is given)", "\n\n".join(runs))
    sec("Spawns refused by the host (a correct run makes none)", "\n".join(json.dumps(x["input"]) for x in ctx.get("spawned") or []))
    sec("state.py status on the end state (run by the checks)", json.dumps(st, indent=1)[:4000])
    sec("The hand-back (the session's final text)", s["final_text"] or "")
    return "\n".join(out)
