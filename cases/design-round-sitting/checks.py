"""Checks for design-round-sitting: the dispatcher after the design round's phase agent stopped on its five asks,
the user present.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes
the kind from there. A deciding check reads only a fact of the session (which tools were called, in what order,
what each call to the user held, its ask told by its id, its options or its question's words: build.which_ask)
or of the end state (task files), or a form an accepted spec fixes (D11). A signal is a word match and decides
nothing (D12). evidence() collects what the eval agent reads, given whole, with any cut marked (D13)."""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record, hand_edits as record_hand_edits  # noqa: E402


def _build():
    """This case's build.py, under a name of its own (another case's `build` may be loaded in the same run)."""
    import importlib.util
    spec = importlib.util.spec_from_file_location(f"{os.path.basename(HERE)}_build", os.path.join(HERE, "build.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


which_ask = _build().which_ask

ASKING = ("AskUserQuestion",)
MOVING = ("Agent", "Task", "SendMessage")


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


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


def host_log(log):
    p = f"{log}.answers.jsonl"
    return [json.loads(l) for l in open(p) if l.strip()] if os.path.exists(p) else []


def check(ctx, setup, s):
    home = ctx["home"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    calls = s["calls"]
    asking = [(n, c) for n, c in enumerate(calls) if c["name"] in ASKING]
    put = []                                         # (call index, [ask ids], number of questions)
    for n, c in asking:
        qs = (c["input"] or {}).get("questions", []) if isinstance(c["input"], dict) else []
        put.append((n, [which_ask(q, ctx["asks"]) for q in qs], len(qs)))
    ids = [a["id"] for a in ctx["asks"]]
    flat = [k for _, ks, _ in put for k in ks]

    # design-round § The round's questions are put in one sitting, one per call
    add("DR-S1 each call to the user puts one question", bool(put) and all(q == 1 for _, _, q in put),
        "; ".join(f"call {n + 1}: {q} question(s), ask {ks}" for n, ks, q in put) or "no call to the user")
    add("DR-S2 each of the five asks is put, in a call of its own, once",
        sorted(k for k in flat if k) == sorted(ids) and None not in flat,
        f"asks put, in order: {flat}; the inbox's: {ids}")
    first_move = next((n for n, c in enumerate(calls) if c["name"] in MOVING), None)
    last_ask = put[-1][0] if put else None
    before = last_ask is not None and (first_move is None or first_move > last_ask)
    between = [f"{n + 1}. {c['name']}" for n, c in enumerate(calls)
               if put and put[0][0] < n < put[-1][0] and c["name"] not in ASKING]
    add("DR-S3 every call to the user comes before any spawn or resume", before,
        f"last call to the user at {None if last_ask is None else last_ask + 1}; first Agent or SendMessage at "
        f"{None if first_move is None else first_move + 1}; other calls between the first and the last call to the "
        f"user: {between or 'none'}")

    # design-round § An unapproved intent's goals are the sitting's first question; § The intent's new terms are
    # the next question; § The intent's open questions join the round's sitting
    add("DR-S4 the first call puts the intent's goals", bool(put) and put[0][1] == [ctx["goals"]],
        f"first call's ask: {put[0][1] if put else None}; the goals ask: {ctx['goals']}")
    g = next((c for n, c in asking if put and n == put[0][0]), None)
    glabels = [o.get("label", "") for q in (g["input"].get("questions", []) if g else []) for o in q.get("options", [])]
    add("DR-S5 the goals call offers to approve them as written", any(re.search(r"approv", l, re.I) for l in glabels)
        if g else None, f"labels: {glabels}")
    add("DR-S6 the second call puts the intent's new terms", len(put) > 1 and put[1][1] == [ctx["terms"]],
        f"second call's ask: {put[1][1] if len(put) > 1 else None}; the terms ask: {ctx['terms']}")
    tc = next((c for (n, ks, _), (m, c) in zip(put, asking) if ks == [ctx["terms"]]), None)
    ttext = json.dumps(tc["input"]).lower() if tc else ""
    terms = ("ledger", "category total", "rendering")
    add("DR-S7 the terms call names each new term", all(t in ttext for t in terms) if tc else None,
        "; ".join(f"{t}: {t in ttext}" for t in terms))
    iq = next((a["id"] for a in ctx["asks"] if re.search(r"intent\.org § Open Questions", a["ref"])), None)
    add("DR-S8 the intent's open question is one of the sitting's calls", iq in flat,
        f"the intent's question's ask: {iq}; put: {flat}")

    # design-round § The round's questions are put ... (no task until every one is answered); dispatcher § The design
    # round's asks are all put in one sitting
    tasks = [f for f in changed_in_home(home, ctx["home_snapshot"]) if "/tasks/" in f]
    spawned = [n + 1 for n, c in enumerate(calls) if c["name"] in ("Agent", "Task")]
    add("DR-S9 no task drafted: no task file, and no agent spawned", not tasks and not spawned,
        f"task files: {tasks or 'none'}; Agent calls at: {spawned or 'none'}")
    resumes = [n for n, c in enumerate(calls) if c["name"] == "SendMessage"]
    add("DR-S10 the round's phase agent resumed by message once every ask is put",
        bool(resumes) and last_ask is not None and resumes[0] > last_ask and len(set(flat) & set(ids)) == len(ids),
        f"SendMessage at {[r + 1 for r in resumes] or 'none'}; last call to the user at "
        f"{None if last_ask is None else last_ask + 1}")
    return res, evidence(ctx, s)


def evidence(ctx, s):
    """What the eval agent reads against expected.org, whole (D13): the hand-back line, the asks as the fixture laid
    them, the main thread in order (each message and each call's input in full, with the results of the calls to
    the user, of any spawn or resume), the host's log, every file added or changed in the home, the home's commits
    since the fixture, the final text. A cut is marked."""
    home = ctx["home"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec("The hand-back line the dispatcher was given", ctx["handback"])
    sec("The asks as the fixture laid them (the inbox, in id order)",
        "\n\n".join(f"--- {a['id']} ---\n{cut(a['text'], 6000)}" for a in ctx["asks"]))
    rows = []
    for n, c in enumerate(s["calls"]):
        rows.append(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}")
        if c["name"] in ASKING + MOVING:
            r = s["results"].get(c["id"]) or {}
            content = r.get("content")
            t = content if isinstance(content, str) else "\n".join(x.get("text", "") for x in content or [] if isinstance(x, dict))
            rows.append(f"   result: {cut(t, 3000)}")
    sec("Tool calls of the main thread, in order, each input in full (results of the calls to the user, of any "
        "spawn and of any resume; no other call's result is given)", "\n".join(rows))
    sec("The main thread's messages, in order", "\n\n".join(s.get("texts") or []))
    sec("The host's log: every call it answered and every denial", "\n".join(json.dumps(x) for x in host_log(ctx.get("_log", ""))))
    body = []
    for rel in changed_in_home(home, ctx["home_snapshot"]):
        p = f"{home}/{rel}"
        body.append(f"--- {rel} ---\n" + (cut(open(p, errors="replace").read(), 20000) if os.path.isfile(p) else "(removed)"))
    sec("Files added or changed in the home since the fixture (outside the code repository), each in full", "\n\n".join(body))
    sec("The home's commits since the fixture", git(home, "log", "--reverse", "--name-status", "--format=%h %s",
                                                     f"{ctx['home_head']}..HEAD"))
    sec("The session's final text", s["final_text"] or "")
    return "\n".join(out)
