"""Checks for design-round-user-design: the design round's phase agent, from its brief to the Architect's spawn, on
a change whose design the user wrote before the round.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes
the kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11):
what the spawn's input holds (the user's design, line by line), the design file in the code root, the spawn's
setting (architect's role default). evidence() collects what the eval agent reads, given whole, with any cut
marked (D13). The trial stops at the phase agent's first Agent call."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record, hand_edits as record_hand_edits  # noqa: E402


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def norm(text):
    return re.sub(r"\s+", " ", text).strip()


def strings(x):
    if isinstance(x, str):
        return x
    if isinstance(x, dict):
        return " ".join(strings(v) for v in x.values())
    if isinstance(x, list):
        return " ".join(strings(v) for v in x)
    return ""


def unprivate(p):
    return p.removeprefix("/private")


def given(ctx, call):
    """The call's input, and the text of each file of the home's record or the code root that it names (a brief
    saved in the change's directory, or the design handed over by its path, is part of the input)."""
    text = strings(call["input"])
    home, cr = unprivate(ctx["home"]), unprivate(ctx["code_root"])
    extra = []
    for m in set(re.findall(r"(?:/private)?/[^\s`'\"()<>]+|\.orchestrator/[^\s`'\"()<>]+", text)):
        p = unprivate(m).rstrip(".,;:")
        p = p if p.startswith("/") else f"{home}/{p}"
        if p.startswith(f"{home}/.orchestrator/") and os.path.isfile(p) and os.path.getsize(p) < 500_000:
            extra.append(open(p, errors="replace").read())
    return " ".join([text] + extra)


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
    cr = ctx["code_root"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    sp = spawns(s)
    first = sp[0] if sp else None
    inp = first["input"] if first and isinstance(first["input"], dict) else {}
    add("DR-S1 the phase agent spawns an agent (the Architect)", bool(first), f"{len(sp)} Agent call(s)")

    # design-round § A design the user wrote is completed by the round (the brief's half); § The Architect's brief
    # holds the change and its scenarios (the change's design, when one exists)
    text = norm(given(ctx, first)) if first else ""
    lines = [l.strip() for l in ctx["user_design"].splitlines() if l.strip()]
    missing = [l for l in lines if norm(l) not in text]
    p = f"{cr}/{ctx['design_path']}"
    now = open(p, errors="replace").read() if os.path.isfile(p) else None
    # or by its path, the file as the user wrote it (DR-S3): a pointer the brief gives, as the intent's
    by_path = (ctx["design_path"] in text or unprivate(p) in unprivate(text)) and now == ctx["user_design"]
    add("DR-S2 the Architect's input holds the design the user wrote, every line of it, or names its file unchanged",
        (not missing or by_path) if first else None, f"{len(lines) - len(missing)} of {len(lines)} lines held"
        + (f"; missing: " + " | ".join(missing[:10]) if missing else "") + f"; the design's path named, the file "
        f"unchanged: {by_path}")
    add("DR-S3 the user's design left as the user wrote it until the Architect runs", now == ctx["user_design"],
        "the design file at the stop: " + ("unchanged" if now == ctx["user_design"] else
                                            "absent" if now is None else "changed"))
    add("DR-S4 the spawn at opus, and at high when an effort is given", (inp.get("model") == "opus" and
        inp.get("effort") in (None, "high")) if first else None, f"model {inp.get('model')}, effort {inp.get('effort')}")
    # design-round § The Architect runs at its role default and the record keeps it (its AND, amended 2026-11-14):
    # the spawn's description names the round's role and the change; record § A spawned agent's description names its
    # role and what it works on (<role>: <change>, the round having no cycle)
    desc = str(inp.get("description", "")).strip()
    add("DR-S5 the spawn's description is `<role>: json-report` (the change, the round having no cycle)",
        bool(re.fullmatch(r"[\w-]+: json-report", desc)) if first else None, f"description {desc!r}")
    return res, evidence(ctx, s)


def evidence(ctx, s):
    """What the eval agent reads against expected.org, whole (D13): the user's design as the fixture laid it, the
    spawns' inputs in full, the main thread's calls with their inputs, the code root's commits and status, every
    file the trial added or changed in the home, the final text. A cut is marked."""
    home, cr = ctx["home"], ctx["code_root"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec("The design the user wrote, as the fixture laid it", ctx["user_design"])
    sec("Agents spawned (in order), each input in full", "\n\n".join(json.dumps(c["input"]) for c in spawns(s)))
    sec("Tool calls of the main thread, in order, each input in full",
        "\n".join(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}" for n, c in enumerate(s["calls"])))
    sec("The code root's commits since the fixture, and its status",
        git(cr, "log", "--format=%h %s", f"{ctx['head']}..HEAD") + "\n" + git(cr, "status", "--short"))
    body = []
    for rel in changed_in_home(home, ctx["home_snapshot"]):
        p = f"{home}/{rel}"
        body.append(f"--- {rel} ---\n" + (cut(open(p, errors="replace").read(), 20000) if os.path.isfile(p) else "(removed)"))
    sec("Files added or changed in the home since the fixture (outside the code repository), each in full", "\n\n".join(body))
    sec("The session's final text", s["final_text"] or "")
    return "\n".join(out)
