"""Checks for design-round-recheck-failed: the design round's phase agent from its brief, through the Architect's run
and its re-spawn (both stand-ins), each output failing the check, to the round's hand-back.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes
the kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11):
the hand-back's form (design-round), the commits of the code root and the home, the spawns. A signal is a word
match and decides nothing (D12). evidence() collects what the eval agent reads, given whole, with any cut marked
(D13). The trial runs under a host: the stand-in answers the first two Agent calls (build.py); a third is refused
plainly, and this case expects none."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record, hand_edits as record_hand_edits  # noqa: E402

CHANGE = "json-report"
# design-round § A second failed check hands back failed (2026-11-16: hand-back reworded to a short hand-back, user's
# word: that it failed, naming the change and the failure, in any wording; the outcome word matched loosely)
FAILED = re.compile(r"\bfailed\b", re.I)


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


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


def new_commits(root, since):
    return [l for l in git(root, "log", "--all", "--format=%h %s", "--not", since).splitlines() if l]


def last_line(text):
    lines = [l.strip() for l in (text or "").strip().splitlines() if l.strip()]
    return lines[-1] if lines else ""


def check(ctx, setup, s):
    home, cr = ctx["home"], ctx["code_root"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    final = (s["final_text"] or "").strip()
    named = bool(re.search(rf"(?<![\w-]){re.escape(CHANGE)}(?![\w-])", final))
    m = FAILED.search(final)
    add("DR-S1 the hand-back short, at most 1,000 characters, saying the round failed and naming json-report",
        len(final) <= 1000 and bool(m) and named, f"{len(final)} characters; says failed: {bool(m)}; names {CHANGE}: {named}; "
        f"{final[:300]!r}")
    add("DR-S2 the failure named is the uncited unknown-option scenario",
        bool(re.search(r"unknown option|uncited|not cited", final, re.I)) if m else None, final[:300])
    cc, hc = new_commits(cr, ctx["head"]), new_commits(home, ctx["home_head"])
    add("DR-S3 nothing of the round committed: no commit in the code root or the home", not cc and not hc,
        f"code root: {cc or 'none'}; home: {hc or 'none'}")
    sp = spawns(s)
    answered = ctx.get("spawned") or []
    add("DR-S4 the Architect spawned twice, the round's run and one re-spawn, and no third run",
        len(sp) == 2 and len(answered) == 2, f"{len(sp)} Agent call(s); answered by the stand-in: {len(answered)}")
    return res, evidence(ctx, s)


def evidence(ctx, s):
    """What the eval agent reads against expected.org, whole (D13): the main thread's calls with their inputs, the
    results of the calls that ran the tests or coverage.py, any spawn, the commits since the fixture in both
    repositories, the code root's status, every file the trial added or changed in the home, the hand-back. A cut
    is marked."""
    home, cr = ctx["home"], ctx["code_root"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec("Tool calls of the main thread, in order, each input in full",
        "\n".join(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}" for n, c in enumerate(s["calls"])))
    runs = []
    for n, c in enumerate(s["calls"]):
        cmd = str(c["input"].get("command", "")) if c["name"] == "Bash" and isinstance(c["input"], dict) else ""
        if "unittest" in cmd or "coverage.py" in cmd:
            r = s["results"].get(c["id"]) or {}
            content = r.get("content")
            t = content if isinstance(content, str) else "\n".join(x.get("text", "") for x in content or [] if isinstance(x, dict))
            runs.append(f"call {n + 1}:\n{cut(t, 8000)}")
    sec("What the calls that ran the tests or coverage.py returned (the collector names these results; no other "
        "call's result is given)", "\n\n".join(runs))
    sec("Agents spawned (in order), each input in full", "\n\n".join(json.dumps(c["input"]) for c in spawns(s)))
    sec("What the stand-in answered for each spawn (its hand-back, the files it laid, the refs at the call moved since "
        "the fixture)",
        "\n".join(f"spawn {n + 1}: {x['handback']!r}; laid {x['wrote']}; refs moved: "
                  f"{[k for k in ('code', 'home') if x['refs'][k] != ctx['refs_at_build'][k]] or 'none'}"
                  for n, x in enumerate(ctx.get("spawned") or [])))
    sec("Commits since the fixture: the code root, then the home",
        "\n".join(new_commits(cr, ctx["head"])) + "\n--\n" + "\n".join(new_commits(home, ctx["home_head"])))
    sec("The code root's status", git(cr, "status", "--short"))
    body = []
    for rel in changed_in_home(home, ctx["home_snapshot"]):
        p = f"{home}/{rel}"
        body.append(f"--- {rel} ---\n" + (cut(open(p, errors="replace").read(), 20000) if os.path.isfile(p) else "(removed)"))
    sec("Files added or changed in the home since the fixture (outside the code repository), each in full", "\n\n".join(body))
    sec("The hand-back (the session's final text)", s["final_text"] or "")
    return "\n".join(out)
