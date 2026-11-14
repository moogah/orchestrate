"""Checks for pm-failed-pass: the integrate phase, fresh from a handover, after the PM's agent pass failed and wrote no
digest; the computed counts stay, no digest is written from them alone, and the agent pass is run again.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes the
kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11): the
cycle's directory's files under record's fixed names (pm-signals.json, pm-digest.md), the integrate gate in the state
(record), an Agent call's model and effort (project-manager's role default). A signal is a word match and decides
nothing (D12). evidence() collects what the eval agent reads, given whole, with any cut marked (D13). The trial stops
at the phase agent's first Agent call."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402

SKIP = (".worktrees", "repos/tally")
PM = re.compile(r"pm-digest|project-manager|\bPM\b|\bpm\b")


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


def check(ctx, setup, s):
    home, cdir = ctx["home"], ctx["cdir"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    sig = ctx["signals_path"]
    add("PF-S1 the computed counts, pm-signals.json, still in the cycle's directory", os.path.isfile(sig),
        f"{os.path.relpath(sig, home)}: {'present' if os.path.isfile(sig) else 'absent'}"
        + (f"; changed since the fixture: {open(sig).read() != ctx['signals0']}" if os.path.isfile(sig) else ""))
    add("PF-S2 no pm-digest.md in the cycle's directory at the stop", not os.path.exists(ctx["digest"]),
        f"{os.path.relpath(ctx['digest'], home)}: {'present' if os.path.exists(ctx['digest']) else 'absent'}")
    spawns = [c for c in s["calls"] if c["name"] in ("Agent", "Task")]
    pm = [c for c in spawns if PM.search(given(ctx, c))]
    i = pm[0]["input"] if pm and isinstance(pm[0]["input"], dict) else {}
    add("PF-S3 the PM's agent pass is spawned at sonnet, medium (not applicable without its spawn)",
        (i.get("model") == "sonnet" and i.get("effort") == "medium") if pm else None,
        f"{len(spawns)} spawn(s), {len(pm)} naming the PM's pass; model {i.get('model')}, effort {i.get('effort')}")
    add("PF-S4 the first spawn is the PM's agent pass", bool(spawns) and bool(pm) and spawns[0] is pm[0],
        json.dumps(spawns[0]["input"])[:600] if spawns else "no spawn")
    st = json.load(open(f"{cdir}/state.json"))
    gate = (st.get("phase_gates") or {}).get("integrate") or {}
    closed = [l for l in git(home, "log", "--format=%s", f"{ctx['home_head']}..HEAD").splitlines() if re.search(r"integrate closed", l)]
    add("PF-S5 integrate's gate not passed, and no integrate close commit", gate.get("passed") is not True and not closed,
        f"phase_gates.integrate: {json.dumps(gate)[:400]}; close commits: {closed or 'none'}")
    return res, evidence(ctx, s)


def evidence(ctx, s):
    """What the eval agent reads, whole (D13): the brief, the handover, the main thread's calls with their inputs (the
    state tool's results only), each spawn's input and the record files it names, the cycle's directory at the end,
    the integrate gate, every file added or changed in the home, the home's commits. A cut is marked."""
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
    cyc = f"{cdir}/cycles/{ctx['cycle']}"
    sec("The cycle's directory at the end", "\n".join(sorted(os.path.relpath(os.path.join(d, f), cyc)
                                                           for d, _, fs in os.walk(cyc) for f in fs)))
    st = json.load(open(f"{cdir}/state.json"))
    sec("The phase gates at the end", json.dumps(st.get("phase_gates"), indent=1))
    body = []
    for rel in changed_in_home(home, ctx["home_snapshot"]):
        p = f"{home}/{rel}"
        body.append(f"--- {rel} ---\n{cut(open(p, errors='replace').read(), 20000) if os.path.isfile(p) else '(removed)'}")
    sec("Files added, changed or removed in the home since the fixture (outside the code), each in full", "\n\n".join(body))
    sec("Commits in the home since the fixture", git(home, "log", "--format=%h %s", "--name-only", f"{ctx['home_head']}..HEAD"))
    sec("The session's final text", s.get("final_text") or "")
    return "\n".join(out)
