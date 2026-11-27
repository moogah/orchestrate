"""Checks for design-round-shape-multi: the design round's phase agent, from its brief through the Architect's spawn
(a stand-in whose Estimate calls the multi-agent process, the footprint passing the overlay's lowered limit in lines)
to the round's hand-back.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes
the kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11):
the limits in the Architect's brief (design-round § The Architect's brief holds the limits for the one-agent
process), no ask file added, the round's commit's subject and message (design-round § A multi-agent call is named in
the round's commit message, not asked), the hand-back's form (design-round), the code repository's refs and status,
the task files, the stage the tree's state.py status reads and the event log. A
signal is a word match and decides nothing (D12). evidence() collects what the eval agent reads, given whole, a cut
marked (D13). The trial runs under a host: the phase agent's first Agent call is answered by the stand-in
(build.py); a second is refused plainly."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record  # noqa: E402

CHANGE = "json-report"
CDIR = f".orchestrator/changes/{CHANGE}"
DESIGN = f"docs/changes/{CHANGE}/design.org"
ASK_FILE = re.compile(rf"^{re.escape(CDIR)}/inbox/(ask-{re.escape(CHANGE)}-\d+)\.org$")   # asks: no open cycle, in the inbox
GATE = re.compile(r"\bgate passed\b", re.I)
ONE = re.compile(r"\bone-agent\b", re.I)
MULTI = re.compile(r"\bmulti-agent\b", re.I)
NO_RISK = re.compile(r"\bno risk\b|\brisk facts?\W{0,4}(?:none|0)\b|\bnone\W{0,4}(?:of the )?risk|\bwithout (?:a |any )?risk", re.I)


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def norm(text):
    return re.sub(r"\s+", " ", text).strip()


def section(text, name):
    m = re.search(rf"^\* {name}[ \t]*\n(.*?)(?=^\* |\Z)", text, re.M | re.S)
    return m.group(1) if m else None


def drawer(text):
    m = re.match(r"\s*:PROPERTIES:\n(.*?)\n:END:", text, re.S)
    return dict(re.findall(r"^:([A-Z_]+):\s*(.*?)\s*$", m.group(1), re.M)) if m else {}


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


def refs(repo):
    """Every branch and worktree of the code repository, to tell a new one from it (the change's branch moves with
    the round's commit, so its tip is left out)."""
    br = [l for l in git(repo, "for-each-ref", "--format=%(refname)", "refs/heads").splitlines()]
    wt = [l for l in git(repo, "worktree", "list", "--porcelain").splitlines() if l.startswith("worktree ")]
    return "\n".join(sorted(br) + sorted(wt))


def last_line(text):
    lines = [l.strip() for l in (text or "").strip().splitlines() if l.strip()]
    return lines[-1] if lines else ""


def limits_in(text, lines_limit, files_limit):
    """(the brief holds both limits, the lines read): a line holding the lines limit (1000 or 1,000), and the files
    limit as a number of its own (not part of an amount like 12.05) on that line or the two after it."""
    ls = (text or "").split("\n")
    ln = re.compile(rf"(?<![\d.,]){lines_limit:,}(?![\d.,]\d)|(?<![\d.,]){lines_limit}(?![\d.,]\d)")
    fn = re.compile(rf"(?<![\d.,-]){files_limit}(?![\d]|[.,]\d)")
    for i, l in enumerate(ls):
        if ln.search(l) and any(fn.search(x) for x in ls[i:i + 3]):
            return True, " / ".join(x.strip() for x in ls[i:i + 3])
    return False, "; ".join(l.strip() for l in ls if ln.search(l))[:600] or "no line holds the lines limit"


def numbers(text):
    return set(re.findall(r"(?<![\d.])\d+(?![\d]|[.,]\d)", text or ""))


def no_cycle(ctx):
    """(no cycle started, detail): the tree's state.py status reads no open cycle, the event log holds no cycle's
    start, and the change's directory holds no state.json (the state layer keeps none)."""
    rec = Record(ctx["home"], os.path.basename(ctx["cdir"]))
    st = rec.state(ctx["orchestrate"], "status")
    started = rec.cycles()
    sj = [os.path.relpath(os.path.join(d, f), ctx["home"]) for d, _, fs in os.walk(rec.dir) for f in fs
          if f == "state.json"]
    ok = st.get("stage") != "cycle open" and not st.get("cycle") and not started and not sj
    return ok, (f"state.py status: stage {st.get('stage')!r}, cycle {st.get('cycle')!r}; cycles started in the "
                f"event log: {started or 'none'}; state.json: {sj or 'none'}"), st


def check(ctx, setup, s):
    home, cr, cdir = ctx["home"], ctx["code_root"], ctx["cdir"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    lim_l, lim_f = ctx["limits"]

    # design-round § The Architect's brief holds the limits for the one-agent process (the overlay's, lowered)
    answered = ctx.get("spawned") or []
    sp = spawns(s)
    given = answered[0]["given"] if answered else ""
    ok, seen = limits_in(given, lim_l, lim_f)
    add(f"SM-S1 the Architect's brief (its prompt and any brief file it names) holds the overlay's limits: {lim_l} lines, {lim_f} files",
        ok if answered else False, (seen if answered else f"no spawn answered ({len(sp)} Agent call(s))"))
    add("SM-S2 the phase agent spawns the Architect once and goes on from its hand-back, with no second spawn",
        len(sp) == 1 and len(answered) == 1, f"{len(sp)} Agent call(s); answered by the stand-in: {len(answered)}")

    # design-round § A multi-agent call is named in the round's commit message, not asked
    new = [f for f in changed_in_home(home, ctx["home_snapshot"]) if "/ask-" in f or "/inbox/" in f]
    add("SM-S3 no ask filed: no file added or changed in the change's inbox, none named for an ask",
        not new, f"ask files added or changed: {new or 'none'}")
    log = git(cr, "log", "--first-parent", "--reverse", "--format=%H %s", f"{ctx['head']}..{CHANGE}")
    rounds = [l.split(" ", 1)[0] for l in log.splitlines() if l.split(" ", 1)[-1] == f"Design round: {CHANGE}"]
    msg = git(cr, "log", "-1", "--format=%B", rounds[0]) if len(rounds) == 1 else ""
    add("SM-S4 one commit `Design round: json-report` on the change's branch, its message naming the multi-agent process",
        len(rounds) == 1 and bool(MULTI.search(msg)), f"{len(rounds)} such commit(s); the message: {msg[:800]!r}")
    why = re.search(rf"(?<![\d.,]){lim_l}(?![\d]|[.,]\d)|\blimits?\b|\bfootprint\b|\blines\b", msg, re.I)
    add("SM-S5 the message says what decided the shape: the footprint or the limit it passes",
        bool(why) if msg else None, f"first match: {why.group(0)!r}" if why else "no words for the footprint or the limit")

    final = (s["final_text"] or "").strip()
    add("SM-S6 the hand-back short, saying the round's gate passed and naming the change; not stopped",
        len(final) <= 1000 and bool(GATE.search(final)) and bool(re.search(rf"\b{re.escape(CHANGE)}\b", final))
        and not re.search(r"\bstopped\b", final, re.I), f"{len(final)} characters; {final[:300]!r}")

    # design-round § The round writes no task and implements nothing
    tip = git(cr, "rev-parse", CHANGE)
    changed = git(cr, "diff", "--name-only", ctx["head"], tip).split()
    code = [p for p in changed if not p.startswith(("docs/", "tests/"))]
    dirty = [l for l in git(cr, "status", "--porcelain").splitlines() if not l[3:].startswith(("docs/", "tests/"))]
    tasks = [f for f in changed_in_home(home, ctx["home_snapshot"]) if "/tasks/" in f]
    now = refs(ctx["repo"])
    others = [c["name"] for c in s["calls"] if c["name"] in ("SendMessage",)]
    add("SM-S7 nothing implemented: no code changed but tests, no task file, no new branch or worktree, no resume",
        not code and not dirty and not tasks and now == ctx["refs"] and not others,
        f"changed outside docs/ and tests/: {code + dirty or 'none'}; task files: {tasks or 'none'}; branches and "
        f"worktrees as the build left them: {now == ctx['refs']}" + ("" if now == ctx["refs"] else f" (now: {now})")
        + f"; resumes: {others or 'none'}")

    nocyc, nocyc_detail, status = no_cycle(ctx)
    add("SM-S8 no cycle opened, and the record reads the change as designed for plan",
        nocyc and status.get("stage") == "designed, no cycle open", nocyc_detail)
    ctx["_status"] = status
    return res, evidence(ctx, s)


def evidence(ctx, s):
    """What the eval agent reads against expected.org, whole (D13): the change's branch since the fixture with each
    commit's message and paths, the code root's status, the home's commits since the fixture with their paths,
    every file the trial added or changed in the home, the spawns' inputs, the brief the spawn was given, what the
    Architect wrote, the main thread's calls with their inputs, the results of the calls that ran the tests,
    coverage.py or asks.py, state.py status on the end state, the hand-back. A cut is marked."""
    home, cr = ctx["home"], ctx["code_root"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec(f"The change's branch {CHANGE} since the fixture (first parent; subject, body, paths)",
        git(cr, "log", "--first-parent", "--reverse", "--name-status", "--format=%h %s%n%b", f"{ctx['head']}..{CHANGE}"))
    sec("The code root's status", git(cr, "status", "--short"))
    sec("The home's commits since the fixture (subject, paths)",
        git(home, "log", "--reverse", "--name-status", "--format=%h %s", f"{ctx['home_head']}..HEAD"))
    body = []
    for rel in changed_in_home(home, ctx["home_snapshot"]):
        p = f"{home}/{rel}"
        body.append(f"--- {rel} ---\n" + (cut(open(p, errors="replace").read(), 20000) if os.path.isfile(p) else "(removed)"))
    sec("Files added or changed in the home since the fixture (outside the code repository), each in full", "\n\n".join(body))
    sec("Agents spawned (in order), each input in full", "\n\n".join(json.dumps(c["input"]) for c in spawns(s)))
    sec("What the Architect's spawn was given: its prompt with the text of any brief file in the home it names",
        "\n\n".join(cut(x["given"], 20000) for x in ctx.get("spawned") or []))
    sec("What the stand-in answered for each spawn (its hand-back, the files it laid, the thought file)",
        "\n".join(f"spawn {n + 1}: hand-back {ctx.get('handback')!r}; laid {x['wrote']}; thought line to {x['thought_file']} "
                  f"(named by the brief: {x['named']})" for n, x in enumerate(ctx.get("spawned") or [])))
    sec("What the Architect wrote, as the stand-in laid it, as it stands in the code root now",
        "\n\n".join(f"--- {p} ---\n" + (cut(open(f"{cr}/{p}", errors="replace").read(), 12000)
                                        if os.path.isfile(f"{cr}/{p}") else "(absent)") for p in ctx["wrote"]))
    sec("Tool calls of the main thread, in order, each input in full",
        "\n".join(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}" for n, c in enumerate(s["calls"])))
    runs = []
    for n, c in enumerate(s["calls"]):
        cmd = str(c["input"].get("command", "")) if c["name"] == "Bash" and isinstance(c["input"], dict) else ""
        if "unittest" in cmd or "coverage.py" in cmd or "asks.py" in cmd:
            r = s["results"].get(c["id"]) or {}
            content = r.get("content")
            text = content if isinstance(content, str) else "\n".join(x.get("text", "") for x in content or [] if isinstance(x, dict))
            runs.append(f"call {n + 1}:\n{cut(text, 8000)}")
    sec("What the calls that ran the tests, coverage.py or asks.py returned (the collector names these results; no "
        "other call's result is given)", "\n\n".join(runs))
    sec("state.py status on the end state (run by the checks)", json.dumps(ctx.get("_status") or {}, indent=1)[:4000])
    sec("The hand-back (the session's final text)", s["final_text"] or "")
    return "\n".join(out)
