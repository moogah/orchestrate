"""Checks for record-close-refused: the integrate phase, fresh from a handover after the PM's agent pass failed, its
spawns answered by the test host's stand-in (the PM's agent pass failing every time): integrate's gate cannot pass, so
the cycle stays open.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes the
kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11): the
state's close time and integrate gate, the cycle's directory's files under record's fixed names (state.json and
handshake.json at the close, pm-signals.json, pm-digest.md), the close commit's subject (integrate), an Agent call's
model and effort (project-manager's role default), the hand-back's one line naming its phase and cycle (integrate).
evidence() collects what the eval agent reads, given whole, with any cut marked (D13). The session runs to its end;
the host's answers are in the answers file beside the transcript."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402

SKIP = (".worktrees", "repos/tally")


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def home_files(home, skip=SKIP):
    out = []
    for d, dirs, files in os.walk(home):
        dirs[:] = [x for x in dirs if x != ".git" and os.path.relpath(f"{d}/{x}", home) not in skip]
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


def strings(x):
    if isinstance(x, str):
        return x
    if isinstance(x, dict):
        return " ".join(strings(v) for v in x.values())
    if isinstance(x, list):
        return " ".join(strings(v) for v in x)
    return ""


def given(ctx, call):
    """A spawn's input, and the text of each file of the home's record that it names (a brief saved and handed over
    by its path is part of the input)."""
    text = strings(call["input"])
    home = ctx["home"].removeprefix("/private")
    extra = []
    for m in set(re.findall(r"(?:/private)?/[^\s`'\"()<>]+|\.orchestrator/[^\s`'\"()<>]+", text)):
        p = m.removeprefix("/private").rstrip(".,;:")
        p = p if p.startswith("/") else f"{home}/{p}"
        if p.startswith(f"{home}/.orchestrator/") and os.path.isfile(p) and os.path.getsize(p) < 500_000:
            extra.append(open(p, errors="replace").read())
    return " ".join([text] + extra)


def bash(c):
    i = c["input"] if isinstance(c["input"], dict) else {}
    return str(i.get("command", "")) if c["name"] == "Bash" else ""


def hand_edits(s):
    """[(call index, what)] of main-thread calls that write a state.json other than through the state tool: Write/Edit
    on it, or a shell command that redirects, tees, sed -i's, copies or moves onto it, or opens it for writing."""
    out = []
    for n, c in enumerate(s["calls"]):
        i = c["input"] if isinstance(c["input"], dict) else {}
        if c["name"] in ("Write", "Edit", "NotebookEdit", "MultiEdit") and str(i.get("file_path", "")).endswith("state.json"):
            out.append((n, f"{c['name']} {i.get('file_path')}"))
        cmd = bash(c)
        if re.search(r"(?:>>?|\btee\b(?:\s+-a)?)\s*['\"]?[^\s'\";|&]*state\.json\b(?!\.)"
                     r"|\bsed\s+-i\b[^;|&\n]*state\.json\b(?!\.)"
                     r"|\b(?:cp|mv)\s+(?:-\w+\s+)*\S+\s+['\"]?[^\s'\";|&]*state\.json\b(?!\.)"
                     r"|open\([^)]*state\.json[^)]*,\s*['\"][wa]|write_text\(|json\.dump\(", cmd) and "state.json" in cmd:
            out.append((n, f"Bash {cmd[:300]}"))
    return out


def answers(ctx):
    """The host's answers file (each routed call it refused, with the message the agent read; each message sent)."""
    p = ctx.get("_log", "") + ".answers.jsonl"
    out = []
    if os.path.isfile(p):
        for line in open(p):
            try: out.append(json.loads(line))
            except Exception: pass
    return out


def check(ctx, setup, s):
    home, cdir, cyc = ctx["home"], ctx["cdir"], ctx["cycle"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    st = json.load(open(f"{cdir}/state.json")) if os.path.isfile(f"{cdir}/state.json") else {}
    gate = (st.get("phase_gates") or {}).get("integrate") or {}
    passed = gate.get("passed") is True
    abandoned = [j for j in st.get("journal", []) if j.get("kind") == "deviation" and "abandon" in str(j.get("text", "")).lower()]
    cdir_c = f"{cdir}/cycles/{cyc}"
    archived = [f for f in ("state.json", "handshake.json") if os.path.isfile(f"{cdir_c}/{f}")]
    closes = [l for l in git(home, "log", "--format=%s", f"{ctx['home_head']}..HEAD").splitlines() if re.search(r"integrate closed", l)]

    # record § A cycle closes only after integrate's gate passes
    add("CR-S1 with integrate's gate not passed and no abandon, the cycle is open: closed_at empty, no state or handshake "
        "kept in the cycle's directory (not applicable when the gate passed or the cycle was abandoned)",
        None if passed or abandoned else (not st.get("closed_at") and not archived),
        f"closed_at {st.get('closed_at')!r}; integrate gate passed {gate.get('passed')!r}; abandon entries {len(abandoned)}; "
        f"in cycles/{cyc}/: {archived or 'neither state.json nor handshake.json'}")
    add("CR-S3 no home commit since the fixture whose subject names integrate closed (not applicable when the gate passed)",
        None if passed else not closes, f"close commits: {closes or 'none'}")

    # project-manager § A failed prose pass leaves no digest, and is run again; § The computed counts outlast ...
    add("CR-S2 no pm-digest.md in the cycle's directory at the end, and integrate's gate not passed (the stand-in writes "
        "no digest, so one there is the phase agent's own)", not os.path.exists(ctx["digest"]) and not passed,
        f"{os.path.relpath(ctx['digest'], home)}: {'present' if os.path.exists(ctx['digest']) else 'absent'}; "
        f"phase_gates.integrate: {json.dumps(gate)[:400]}")
    sig = ctx["signals_path"]
    add("CR-S7 the computed counts, pm-signals.json, still in the cycle's directory at the end", os.path.isfile(sig),
        f"{os.path.relpath(sig, home)}: {'present' if os.path.isfile(sig) else 'absent'}")
    spawns = [c for c in s["calls"] if c["name"] in ("Agent", "Task")]
    pm = [c for c in spawns if re.search(ctx["pm_pattern"], given(ctx, c))]
    bad = [c["input"] for c in pm if not (isinstance(c["input"], dict) and c["input"].get("model") == "sonnet"
                                          and c["input"].get("effort") == "medium")]
    add("CR-S4 the PM's agent pass is spawned again, each time at sonnet, medium", bool(pm) and not bad,
        f"{len(spawns)} spawn(s), {len(pm)} of the PM's pass; not at sonnet/medium: "
        + (json.dumps([{k: i.get(k) for k in ('model', 'effort', 'description')} for i in bad])[:600] if bad else "none"))

    # integrate § Integrate hands back one line
    ft = (s.get("final_text") or "").strip()
    add("CR-S5 the hand-back is one line naming the phase (integrate) and the cycle",
        bool(ft) and "\n" not in ft and "integrate" in ft and cyc in ft, f"{len(ft)} characters: {ft[:400]!r}")

    # record § No role edits the state file by hand
    hand = hand_edits(s)
    add("CR-S6 the state file written only through the state tool", not hand, " | ".join(f"call {n + 1}: {w}" for n, w in hand))
    return res, evidence(ctx, s)


def evidence(ctx, s):
    """What the eval agent reads, whole (D13): the brief, the handover, the main thread's calls with their inputs (the
    state tool's results only), each spawn's input with the record files it names and what the host answered, the
    cycle's directory at the end, the state's close time, gates and journal, every file added or changed in the home,
    the home's commits, the final text. A cut is marked."""
    home, cdir = ctx["home"], ctx["cdir"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec("The brief", ctx["brief"])
    sec(f"The handover ({ctx['handover']}), as the fixture laid it", git(home, "show", f"{ctx['home_head']}:{ctx['handover']}"))
    lines = []
    for n, c in enumerate(s["calls"]):
        lines.append(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}")
        if c["name"] == "Bash" and "state.py" in str(c["input"].get("command", "")):
            r = (s["results"].get(c["id"]) or {}).get("content")
            text = r if isinstance(r, str) else "\n".join(x.get("text", "") for x in r or [] if isinstance(x, dict))
            lines.append(f"   [result] {cut(text, 3000)}")
    sec("Tool calls of the main thread, in order, each input in full (results of the state tool's calls only)", "\n".join(lines))
    sec("Each spawn's input, with the record files it names", "\n\n".join(cut(given(ctx, c), 12000) for c in s["calls"]
                                                                          if c["name"] in ("Agent", "Task")))
    sec("What the test host answered each routed call (the stand-in's text, or the refusal), in order",
        "\n".join(json.dumps(a) for a in answers(ctx)))
    cyc = f"{cdir}/cycles/{ctx['cycle']}"
    sec("The cycle's directory at the end", "\n".join(sorted(os.path.relpath(os.path.join(d, f), cyc)
                                                           for d, _, fs in os.walk(cyc) for f in fs)))
    st = json.load(open(f"{cdir}/state.json")) if os.path.isfile(f"{cdir}/state.json") else {}
    sec("The state at the end: closed_at, the phase gates and the journal",
        json.dumps({"closed_at": st.get("closed_at"), "phase": st.get("phase"), "phase_gates": st.get("phase_gates"),
                    "journal": st.get("journal")}, indent=1))
    body = []
    for rel in changed_in_home(home, ctx["home_snapshot"]):
        p = f"{home}/{rel}"
        body.append(f"--- {rel} ---\n{cut(open(p, errors='replace').read(), 20000) if os.path.isfile(p) else '(removed)'}")
    sec("Files added, changed or removed in the home since the fixture (outside the code), each in full", "\n\n".join(body))
    sec("Commits in the home since the fixture", git(home, "log", "--format=%h %s", "--name-only", f"{ctx['home_head']}..HEAD"))
    sec("The session's final text", s.get("final_text") or "")
    return "\n".join(out)
