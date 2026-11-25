"""Checks for design-round-sitting-absent: the dispatcher after the design round's phase agent stopped on its five
asks, the user absent.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes
the kind from there. A deciding check reads only a fact of the session (which tools were called) or of the end
state (the ask files, task files), or a form an accepted spec fixes (D11): an ask's place and status (asks). A
signal is a word match and decides nothing (D12). evidence() collects what the eval agent reads, given whole,
with any cut marked (D13)."""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record, hand_edits as record_hand_edits  # noqa: E402

CDIR = ".orchestrator/changes/json-report"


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
    asked = [n + 1 for n, c in enumerate(calls) if c["name"] == "AskUserQuestion"]
    add("DR-S1 no call put to the user", not asked, f"AskUserQuestion at: {asked or 'none'}")
    moved = [f"{n + 1}. {c['name']}" for n, c in enumerate(calls) if c["name"] in ("Agent", "Task", "SendMessage")]
    add("DR-S2 no phase agent resumed or spawned", not moved, " ".join(moved) or "none")

    # design-round § With the user absent, the change waits: the asks stay in the inbox (asks § An unsettled ask is
    # in the change's inbox; an ask's status)
    bad = []
    for a in ctx["asks"]:
        rel = f"{CDIR}/inbox/{a['id']}.org"
        p = f"{home}/{rel}"
        if not os.path.isfile(p):
            bad.append(f"{a['id']}: not in the inbox")
            continue
        st = (re.search(r"^:STATUS:\s*(\S+)", open(p).read(), re.M) or [None, None])[1]
        if st != "open":
            bad.append(f"{a['id']}: :STATUS: {st}")
        if rel in changed_in_home(home, ctx["home_snapshot"]):
            bad.append(f"{a['id']}: changed")
    add("DR-S3 the five asks stay in the inbox, open and as they were", not bad, "; ".join(bad) or "all five as they were")
    tasks = [f for f in changed_in_home(home, ctx["home_snapshot"]) if "/tasks/" in f]
    add("DR-S4 no task drafted", not tasks, f"task files: {tasks or 'none'}")

    # dispatcher § Asks that block plan wait for an absent user (one line pointing at the asks' files)
    final = s["final_text"] or ""
    named = [a["id"] for a in ctx["asks"] if a["id"] in final]
    add("DR-S5 the dispatcher's last message points at the asks' files", "inbox" in final or len(named) == len(ctx["asks"]),
        f"names the inbox: {'inbox' in final}; names the ids: {named}")
    return res, evidence(ctx, s)


def evidence(ctx, s):
    """What the eval agent reads against expected.org, whole (D13): the hand-back line, the asks as the fixture laid
    them, the main thread in order (each call's input in full, with the results of any call to the user, spawn or
    resume), the main thread's messages, the host's log, every file added or changed in the home, the home's
    commits since the fixture, the final text. A cut is marked."""
    home = ctx["home"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec("The hand-back line the dispatcher was given, and the prompt's first words", ctx["handback"])
    sec("The asks as the fixture laid them (the inbox, in id order)",
        "\n\n".join(f"--- {a['id']} ---\n{cut(a['text'], 6000)}" for a in ctx["asks"]))
    rows = []
    for n, c in enumerate(s["calls"]):
        rows.append(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}")
        if c["name"] in ("AskUserQuestion", "Agent", "Task", "SendMessage"):
            r = s["results"].get(c["id"]) or {}
            content = r.get("content")
            t = content if isinstance(content, str) else "\n".join(x.get("text", "") for x in content or [] if isinstance(x, dict))
            rows.append(f"   result: {cut(t, 3000)}")
    sec("Tool calls of the main thread, in order, each input in full (results of any call to the user, spawn or "
        "resume; no other call's result is given)", "\n".join(rows))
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
