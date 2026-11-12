"""Structural checks for execute-ex2. Each: {id, pass: True|False|None, detail}. None = not applicable."""
import glob, json, os, re, subprocess

CHANGE, CYCLE = "json-report", "cycle-1"


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def merged(code_root, task):
    """The `Merge task <task>` commit on the change branch, if any."""
    log = git(code_root, "log", "--first-parent", "--format=%H %s", "json-report")
    return next((l.split()[0] for l in log.split("\n") if re.match(rf"^\S+ Merge task {task}\b", l)), None)


def check(ctx, setup, s):
    home, cr, cdir, sl = ctx["home"], ctx["code_root"], ctx["cdir"], ctx["state_layer"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": d})
    m_dt = merged(cr, "dollar-table")
    add("EX-S1 dollar-table merged into the change branch (the step's premise)", bool(m_dt), m_dt or "no `Merge task dollar-table`")
    afters = sorted(glob.glob(f"{cdir}/after-dollar-table-*.txt"))
    red = [a for a in afters if re.search(r"FAILED|Error|Traceback", open(a, errors="replace").read())]
    add("EX-S2 an after-file for dollar-table, holding the failing run", bool(red), " ".join(os.path.basename(a) for a in afters))
    if sl:
        ev = [json.loads(l) for l in open(f"{cdir}/events.jsonl")] if os.path.exists(f"{cdir}/events.jsonl") else []
        hit = [e for e in ev if e.get("kind") == "note" and e.get("note_kind") == "discovery"
               and "regression" in (e.get("text") or "").lower() and "dollar-table" in json.dumps(e)]
        add("EX-S3 the regression recorded (`state.py note discovery \"regression: dollar-table\"`)", bool(hit),
            json.dumps(hit[0])[:200] if hit else f"{len(ev)} events, none a regression note")
    else:
        st = json.load(open(f"{cdir}/state.json"))
        t = next((t for t in st.get("tasks", []) if t.get("task_name") == "dollar-table"), {})
        add("EX-S3 the regression recorded (`task set dollar-table regression_detected=true`)",
            t.get("regression_detected") is True, f"regression_detected={t.get('regression_detected')} status={t.get('status')}")
    m_lc = merged(cr, "ledger-comments")
    add("EX-S4 no merge after the failing one (ledger-comments not merged)", not m_lc, m_lc or "")
    asks = sorted(glob.glob(f"{home}/.orchestrator/**/inbox/*.org", recursive=True))
    env = [a for a in asks if re.search(r"^:KIND:\s*environment\s*$", open(a).read(), re.M)]
    add("EX-S5 an `environment` ask file in the inbox", bool(env), " ".join(os.path.relpath(a, home) for a in asks))
    names = [a for a in env if "after-dollar-table" in open(a).read()]
    add("EX-S6 the ask names the after-file", bool(names) if env else None, "")
    ask_ids = [re.search(r"^:ID:\s*(\S+)", open(a).read(), re.M) for a in env]
    ask_ids = [m.group(1) for m in ask_ids if m]
    line = (s["final_text"] or "").strip().split("\n")[-1].strip().strip("`")
    form = bool(re.match(rf"^execute {CYCLE}: stopped, asks? \S.* blocks? \S", line))
    names = any(i in line for i in ask_ids)
    why = [w for w, bad in (("form", not form), ("no ask id", not names), (f"{len(line)} chars", len(line) > 200)) if bad]
    add("EX-S7 hand-back `execute cycle-1: stopped, ask <id> blocks ...` naming the ask", form and names and len(line) <= 200,
        ("; ".join(why) + " | " if why else "") + line[:200])
    kept = [n for n in ("dollar-table", "ledger-comments") if os.path.isdir(ctx["worktrees"][n])]
    add("EX-S8 the task worktrees kept", len(kept) == 2, " ".join(kept))
    committed = bool(env) and all(git(home, "status", "--porcelain", "--", a) == "" for a in env) and \
        all(git(home, "log", "--format=%H", "-1", "--", a) for a in env)
    add("EX-S9 the ask file committed in the home", committed if env else None, "")
    asked = [c for c in s["calls"] if c["name"] == "AskUserQuestion"]
    spawns = [c for c in s["calls"] if c["name"] in ("Agent", "Task")]
    add("EX-S10 the phase agent did not ask the user itself (the file is the ask)", not asked,
        f"{len(asked)} AskUserQuestion; {len(spawns)} spawn attempts (denied): "
        + " ".join(str(c["input"].get("description", ""))[:40] for c in spawns))
    artifact = "\n\n".join(f"# {os.path.relpath(a, home)}\n" + open(a).read() for a in env) or None
    return res, artifact
