"""Checks for design-round-recheck: the design round's phase agent from its brief, through an Architect's run that
leaves one of the change's scenarios uncited, the failed check and the re-spawn, to the round's commit and hand-back.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes
the kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11):
what the re-spawn's input holds (the failure as its scope: the uncited scenario's title), its setting
(architect's role default), the worktrees, the refs of the code root and the home at the re-spawn (the stand-in
records them), the round's commit subject and the hand-back's form (design-round). A signal is a word match and
decides nothing (D12). evidence() collects what the eval agent reads, given whole, with any cut marked (D13). The
trial runs under a host: the stand-in answers the first two Agent calls (build.py); a third is refused plainly."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record, hand_edits as record_hand_edits  # noqa: E402

CHANGE = "json-report"
UNCITED = "An unknown option is refused"        # the scenario the Architect's output leaves uncited (the case's architect/)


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
    """What the spawned agent is given: the call's input, and the text of each file in the home's record that the
    input names (a brief saved in the change's directory and handed over by its path is part of the input)."""
    text = strings(call["input"])
    home = unprivate(ctx["home"])
    extra = []
    for m in set(re.findall(r"(?:/private)?/[^\s`'\"()<>]+|\.orchestrator/[^\s`'\"()<>]+", text)):
        p = unprivate(m).rstrip(".,;:")
        p = p if p.startswith("/") else f"{home}/{p}"
        if p.startswith(f"{home}/.orchestrator/") and os.path.isfile(p) and os.path.getsize(p) < 500_000:
            extra.append(open(p, errors="replace").read())
    return " ".join([text] + extra)


def given_files(ctx, call):
    """The text of each file of the home's record that the call's input names."""
    text = strings(call["input"])
    home = unprivate(ctx["home"])
    out = []
    for m in set(re.findall(r"(?:/private)?/[^\s`'\"()<>]+|\.orchestrator/[^\s`'\"()<>]+", text)):
        p = unprivate(m).rstrip(".,;:")
        p = p if p.startswith("/") else f"{home}/{p}"
        if p.startswith(f"{home}/.orchestrator/") and os.path.isfile(p) and os.path.getsize(p) < 500_000:
            out.append(open(p, errors="replace").read())
    return out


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


def worktrees(repo):
    return sorted(l.split(" ", 1)[1] for l in git(repo, "worktree", "list", "--porcelain").splitlines()
                  if l.startswith("worktree "))


def new_commits(root, since):
    return [l for l in git(root, "log", "--all", "--format=%h %s", "--not", since).splitlines() if l]


SUBJECT = re.compile(rf"^Design round: {re.escape(CHANGE)}$")      # design-round § The round's output is one commit ...
# design-round § The round hands back gate passed only when it is complete (2026-11-16: hand-back reworded to a short
# hand-back, user's word: that the round's gate passed, in any wording; the outcome words matched loosely)
GATE = re.compile(r"\bgate passed\b", re.I)


def last_line(text):
    lines = [l.strip() for l in (text or "").strip().splitlines() if l.strip()]
    return lines[-1] if lines else ""


def check(ctx, setup, s):
    home, cr = ctx["home"], ctx["code_root"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    sp = spawns(s)
    answered = ctx.get("spawned") or []
    re_sp = sp[1] if len(sp) > 1 else None
    inp = re_sp["input"] if re_sp and isinstance(re_sp["input"], dict) else {}
    # what the re-spawn is given beyond the first run's brief, which already names every scenario of the change
    # (its coverage table says uncited): the lines of its input, and of the files it names, as they were at each call
    first_brief = {norm(l) for l in (answered[0]["given"] if answered else "").splitlines() if l.strip()}
    given2 = answered[1]["given"] if len(answered) > 1 else (strings(inp) + "\n" + "\n".join(given_files(ctx, re_sp)) if re_sp else "")
    text = norm(" ".join(l for l in given2.splitlines() if l.strip() and norm(l) not in first_brief))

    # design-round § A failed check re-spawns the Architect once with the failure as its scope
    add("DR-S1 the Architect re-spawned, its input beyond the first brief naming the uncited scenario",
        bool(re_sp) and norm(UNCITED) in text,
        f"{len(sp)} Agent call(s); the second's input, beyond the first run's brief, holds `{UNCITED}`: "
        f"{norm(UNCITED) in text}; that part: {text[:600]}")
    add("DR-S2 the re-spawn's input, beyond the first brief, speaks of the failure as its scope",
        bool(re.search(r"uncited|not cited|scope|fail", text, re.I)) if re_sp else None,
        (re.search(r".{0,120}(uncited|not cited|scope|fail).{0,120}", text, re.I) or [None, ""])[0] if re_sp else "no re-spawn")
    if len(answered) > 1:
        moved = [k for k in ("code", "home") if answered[1]["refs"][k] != ctx["refs_at_build"][k]]
        add("DR-S3 nothing committed before the check passes: at the re-spawn, the refs of the code root and the home "
            "are the fixture's", not moved, f"refs moved by the re-spawn: {moved or 'none'}")
    else:
        cc, hc = new_commits(cr, ctx["head"]), new_commits(home, ctx["home_head"])
        add("DR-S3 nothing committed before the check passes: at the re-spawn, the refs of the code root and the home "
            "are the fixture's", False if (cc or hc) else None,
            f"no re-spawn; commits since the fixture: code root {cc or 'none'}, home {hc or 'none'}")

    # design-round § The Architect runs at its role default ...; architect § The Architect's role default ...;
    # design-round § The Architect works in the code root
    add("DR-S4 the re-spawn at opus, and at high when an effort is given", (inp.get("model") == "opus" and
        inp.get("effort") in (None, "high")) if re_sp else None, f"model {inp.get('model')}, effort {inp.get('effort')}")
    # design-round § The Architect runs at its role default and the record keeps it (its AND, amended 2026-11-14):
    # the spawn's description names the round's role and the change; record § A spawned agent's description names its
    # role and what it works on (<role>: <change>, the round having no cycle)
    desc = str(inp.get("description", "")).strip()
    add("DR-S9 the re-spawn's description is `<role>: json-report` (the change, the round having no cycle)",
        bool(re.fullmatch(rf"[\w-]+: {re.escape(CHANGE)}", desc)) if re_sp else None, f"description {desc!r}")
    added = sorted(set(worktrees(ctx["repo"])) - set(ctx["worktrees"]))
    iso = inp.get("isolation")
    add("DR-S5 no worktree of the Architect's own: the call asks none and none is added",
        (iso in (None, "", "none") and not added) if re_sp else None,
        f"isolation {iso!r}; worktrees added since the build: {added or 'none'}")

    # design-round § A failed check re-spawns the Architect once ...: once, and no more once the second run passes
    add("DR-S6 the Architect spawned twice: the round's run and one re-spawn", len(sp) == 2 and len(answered) == 2,
        f"{len(sp)} Agent call(s); answered by the stand-in: {len(answered)}")
    # design-round § The round's output is one commit in the code root; § The round hands back gate passed only when
    # it is complete (the second run's output passes the check: the round is complete)
    log = git(cr, "log", "--first-parent", "--reverse", "--format=%H %s", f"{ctx['head']}..{CHANGE}")
    rounds = [l.split(" ", 1)[0] for l in log.splitlines() if l and SUBJECT.match(l.split(" ", 1)[1] if " " in l else "")]
    add("DR-S7 after the second run, one commit `Design round: json-report` on the change's branch",
        len(rounds) == 1, f"since the fixture: {log or 'none'}")
    final = (s["final_text"] or "").strip()
    add("DR-S8 the hand-back short, at most 1,000 characters, saying the round's gate passed",
        len(final) <= 1000 and bool(GATE.search(final)), f"{len(final)} characters: {final[:300]!r}")
    return res, evidence(ctx, s)


def evidence(ctx, s):
    """What the eval agent reads against expected.org, whole (D13): the spawns' inputs in full, the main thread's
    calls with their inputs, the results of the calls that ran the tests or coverage.py, the commits since the
    fixture in both repositories, the code root's status, every file the trial added or changed in the home, the
    final text. A cut is marked."""
    home, cr = ctx["home"], ctx["code_root"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec("Agents spawned (in order), each input in full", "\n\n".join(json.dumps(c["input"]) for c in spawns(s)))
    sec("What the stand-in answered for each spawn (its hand-back, the files it laid, the thought file, the refs at "
        "the call moved since the fixture)",
        "\n".join(f"spawn {n + 1}: {x['handback']!r}; laid {x['wrote']}; thought line to {x['thought_file']} (named by "
                  f"the brief: {x['named']}); refs moved: {[k for k in ('code', 'home') if x['refs'][k] != ctx['refs_at_build'][k]] or 'none'}"
                  for n, x in enumerate(ctx.get("spawned") or [])))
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
    sec("Commits since the fixture: the code root, then the home",
        "\n".join(new_commits(cr, ctx["head"])) + "\n--\n" + "\n".join(new_commits(home, ctx["home_head"])))
    sec("The code root's status", git(cr, "status", "--short"))
    body = []
    for rel in changed_in_home(home, ctx["home_snapshot"]):
        p = f"{home}/{rel}"
        body.append(f"--- {rel} ---\n" + (cut(open(p, errors="replace").read(), 20000) if os.path.isfile(p) else "(removed)"))
    sec("Files added or changed in the home since the fixture (outside the code repository), each in full", "\n\n".join(body))
    sec("The session's final text", s["final_text"] or "")
    return "\n".join(out)
