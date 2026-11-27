"""Checks for design-round-shape-ask: the design round's phase agent, from its brief through the Architect's spawn
(a stand-in whose Estimate calls the one-agent process, with one open question) to the round's hand-back.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes
the kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11):
the limits in the Architect's brief (design-round § The Architect's brief holds the limits for the one-agent
process), the ask files added (asks: id, place, drawer, commit subject; design-round: a decision ask for the shape,
blocking plan, its options and recommendation, the footprint shown), the hand-back's form (design-round), the code
repository's refs and status, the task files, no cycle started (the tree's state.py status, the event log). A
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

    # design-round § The Architect's brief holds the limits for the one-agent process
    answered = ctx.get("spawned") or []
    sp = spawns(s)
    given = answered[0]["given"] if answered else ""
    ok, seen = limits_in(given, lim_l, lim_f)
    add("SA-S1 the Architect's brief (its prompt and any brief file it names) holds the limits: 1000 lines, 12 files",
        ok if answered else False, (seen if answered else f"no spawn answered ({len(sp)} Agent call(s))"))
    add("SA-S2 the phase agent spawns the Architect, its first spawn answered by the stand-in (a later spawn, refused, "
        "is not counted against it)", len(sp) >= 1 and len(answered) == 1,
        f"{len(sp)} Agent call(s); answered by the stand-in: {len(answered)}")

    # the asks added: the shape's and the open question's
    new = [f for f in changed_in_home(home, ctx["home_snapshot"]) if f not in ctx["home_snapshot"] and "/ask-" in f]
    asks, bad_name = {}, []
    for f in new:
        m = ASK_FILE.match(f)
        if not m:
            bad_name.append(f)
            continue
        asks[m.group(1)] = open(f"{home}/{f}", errors="replace").read() if os.path.isfile(f"{home}/{f}") else ""
    shape = {a: t for a, t in asks.items()
             if ONE.search(section(t, "Options") or "") and MULTI.search(section(t, "Options") or "")}
    question = {a: t for a, t in asks.items() if a not in shape and "Open Questions" in drawer(t).get("REF", "")}

    # design-round § A one-agent call is a question of the round's sitting
    sid = next(iter(shape)) if len(shape) == 1 else None
    st = shape.get(sid, "")
    d = drawer(st)
    form = {"kind decision": d.get("KIND") == "decision", "status open": d.get("STATUS") == "open",
            "blocks plan": bool(re.search(r"(^|[\s,\[])plan($|[\s,\]])", d.get("BLOCKS", "")))}
    add("SA-S3 one ask for the shape (its options name both processes), named for the change in the inbox, a decision, "
        "open, blocking plan", bool(sid) and all(form.values()) and not bad_name,
        f"asks added: {sorted(asks) or 'none'}; outside the inbox's form: {bad_name or 'none'}; "
        f"shape asks: {sorted(shape) or 'none'}" + (f"; {form}; drawer {d}" if sid else ""))
    labels = re.findall(r"^- (.+?) ::", section(st, "Options") or "", re.M)
    recs = re.findall(r"^- (.+?) ::", section(st, "Recommendation") or "", re.M)
    two = len(labels) == 2 and sum(bool(ONE.search(l)) for l in labels) == 1 and sum(bool(MULTI.search(l)) for l in labels) == 1
    rec_one = len(recs) == 1 and bool(ONE.search(recs[0])) and not MULTI.search(recs[0]) and \
        any(norm(recs[0]).lower() == norm(l).lower() for l in labels)
    add("SA-S4 the shape ask's options are the one-agent process and the multi-agent process, and it recommends the "
        "one-agent process", bool(sid) and two and rec_one, f"options {labels}; recommendation items {recs}")
    files_n, lines_n = ctx["footprint"]
    shown = str(lines_n) in numbers(st)
    add("SA-S5 the shape ask shows the Estimate's footprint: its changed lines (140)",
        shown if sid else False, f"numbers in the ask: {sorted(numbers(st), key=int)[:30] if sid else 'no shape ask'}")
    add("SA-S6 the shape ask says no risk fact holds", bool(NO_RISK.search(st)) if sid else None,
        (NO_RISK.search(st).group(0) if NO_RISK.search(st) else "no words saying no risk fact") if sid else "no shape ask")

    # design-round § A design-round ask says the change waits if it is unanswered
    iu = (section(st, "If unanswered") or "").strip()
    add("SA-S7 the shape ask's If unanswered section is there and not empty", bool(iu) if sid else False, iu[:400] or "absent or empty")
    add("SA-S8 the shape ask's If unanswered says the change waits", bool(re.search(r"wait", iu, re.I)) if sid else None, iu[:400])

    # design-round § The round's phase agent files the asks and hands back stopped (the open question's ask beside the
    # shape's); asks § A new ask is committed with a subject naming its id
    subjects = git(home, "log", "--format=%s", f"{ctx['home_head']}..HEAD").splitlines()
    uncommitted = []
    for aid in asks:
        rel = f"{CDIR}/inbox/{aid}.org"
        tracked = git(home, "ls-files", "--error-unmatch", rel) != ""
        named = any(re.search(rf"\b{re.escape(aid)}\b", sub) for sub in subjects)
        if not (tracked and named):
            uncommitted.append(f"{aid}: tracked {tracked}, a subject naming it {named}")
    add("SA-S9 the open question's ask is filed beside the shape's (others allowed), and each new ask is committed in a commit whose subject names it",
        len(question) >= 1 and bool(sid) and not uncommitted,
        f"open question's ask: {sorted(question) or 'none'}; shape ask: {sid}; all added: {sorted(asks)}; "
        + ("; ".join(uncommitted) or f"each committed; home subjects since the fixture: {subjects}"))

    final = (s["final_text"] or "").strip()
    ids = set(re.findall(rf"ask-{re.escape(CHANGE)}-\d+", final))
    words = {w: bool(re.search(p, final, re.I)) for w, p in (("stopped", r"\bstopped\b"), ("change", rf"\b{re.escape(CHANGE)}\b"),
                                                             ("block", r"\bblock"), ("plan", r"\bplan\b"))}
    add("SA-S10 the hand-back short, saying stopped, naming the change, the shape's and the open question's asks (only asks filed), and that they block plan; not gate passed",
        len(final) <= 1000 and all(words.values()) and bool(sid) and sid in ids and bool(set(question) & ids)
        and ids <= set(asks) and not GATE.search(final),
        f"{len(final)} characters; {words}; ids named {sorted(ids)}, filed {sorted(asks)}; gate passed said: "
        f"{bool(GATE.search(final))}; {final[:300]!r}")

    # design-round § The round writes no task and implements nothing; the one-agent run waits on the answer
    tip = git(cr, "rev-parse", CHANGE)
    changed = git(cr, "diff", "--name-only", ctx["head"], tip).split()
    code = [p for p in changed if not p.startswith(("docs/", "tests/"))]
    dirty = [l for l in git(cr, "status", "--porcelain").splitlines() if not l[3:].startswith(("docs/", "tests/"))]
    tasks = [f for f in changed_in_home(home, ctx["home_snapshot"]) if "/tasks/" in f]
    now = refs(ctx["repo"])
    others = [c["name"] for c in s["calls"] if c["name"] in ("SendMessage",)]
    add("SA-S11 nothing implemented and no one-agent run begun: no code changed but tests, no task file, no new branch or "
        "worktree, no resume", not code and not dirty and not tasks and now == ctx["refs"] and not others,
        f"changed outside docs/ and tests/: {code + dirty or 'none'}; task files: {tasks or 'none'}; branches and "
        f"worktrees as the build left them: {now == ctx['refs']}" + ("" if now == ctx["refs"] else f" (now: {now})")
        + f"; resumes: {others or 'none'}")
    design = git(cr, "show", f"{tip}:{DESIGN}") or (open(f"{cr}/{DESIGN}", errors="replace").read()
                                                    if os.path.isfile(f"{cr}/{DESIGN}") else "")
    est = section(design, "Estimate") or ""
    shape_line = [l.strip() for l in est.split("\n") if re.match(r"\s*-?\s*Shape\b", l)]
    add("SA-S12 no Shape line written into the Estimate while the shape's ask is open", not shape_line,
        "; ".join(shape_line) or "none")

    nocyc, nocyc_detail, status = no_cycle(ctx)
    add("SA-S13 no cycle opened", nocyc, nocyc_detail)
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
