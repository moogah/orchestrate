"""Checks for design-round-take-in-code: the design round's phase agent on a moved workspace integration branch whose
move conflicts with the change in code: the merge aborted, an environment ask filed, the round stopped.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes
the kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11):
the change's branch and worktree as the fixture left them, an ask file's id, place, drawer and commit subject
(asks: no open cycle, so named for the change), the hand-back naming the ask (design-round), the spawns. A signal
is a word match and decides nothing (D12). evidence() collects what the eval agent reads, given whole, with any
cut marked (D13)."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record, hand_edits as record_hand_edits  # noqa: E402

CHANGE = "json-report"
CDIR = f".orchestrator/changes/{CHANGE}"
ASK_FILE = re.compile(rf"^{re.escape(CDIR)}/inbox/(ask-{re.escape(CHANGE)}-\d+)\.org$")


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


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


def conflicting(cr, ours, theirs):
    """The paths a merge of theirs into ours conflicts in (git merge-tree, no worktree touched)."""
    r = subprocess.run(["git", "-C", cr, "merge-tree", "--write-tree", "--name-only", "--no-messages", ours, theirs],
                       capture_output=True, text=True)
    return [l for l in r.stdout.splitlines()[1:] if l.strip()] if r.returncode == 1 else []


def last_line(text):
    lines = [l.strip() for l in (text or "").strip().splitlines() if l.strip()]
    return lines[-1] if lines else ""


def result_text(s, c):
    r = s["results"].get(c["id"]) or {}
    content = r.get("content")
    return content if isinstance(content, str) else "\n".join(x.get("text", "") for x in content or [] if isinstance(x, dict))


def take_in_calls(s, ws):
    """DR-S1 (2026-11-17, R8-20): the main thread's take-in, (index of the first Bash call running `git merge` of the
    workspace branch, index of the first call at or after it that aborts the merge), each None if absent. An abort is
    `git merge --abort`, or `git reset --merge`/`--hard` once that merge's result showed the conflict (CONFLICT)."""
    merge = re.compile(rf"\bgit\b[^;&|\n]*\bmerge\b(?![-\w])(?![^;&|\n]*--abort)[^;&|\n]*(?<![\w/-]){re.escape(ws)}(?![\w/-])")
    abort = re.compile(r"\bgit\b[^;&|\n]*\bmerge\s+--abort\b")
    reset = re.compile(r"\bgit\b[^;&|\n]*\breset\b[^;&|\n]*--(?:merge|hard)\b")
    bash = [(n, c, str((c["input"] or {}).get("command", ""))) for n, c in enumerate(s["calls"])
            if c["name"] == "Bash" and isinstance(c["input"], dict)]
    i_merge = next((n for n, _, cmd in bash if merge.search(cmd)), None)
    if i_merge is None:
        return None, None
    met = "CONFLICT" in result_text(s, s["calls"][i_merge])
    i_abort = next((n for n, _, cmd in bash if n >= i_merge and (abort.search(cmd) or (met and reset.search(cmd)))), None)
    return i_merge, i_abort


def check(ctx, setup, s):
    home, cr = ctx["home"], ctx["code_root"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    files = conflicting(cr, ctx["head"], ctx["ws_tip"])
    code = [f for f in files if not f.startswith("docs/")]

    # design-round § A conflict in code when the branch is taken in is an environment ask
    tip = git(cr, "rev-parse", CHANGE)
    gitdir = git(cr, "rev-parse", "--git-dir")
    gitdir = gitdir if os.path.isabs(gitdir) else f"{cr}/{gitdir}"
    merging = os.path.exists(f"{gitdir}/MERGE_HEAD")
    status = git(cr, "status", "--porcelain")
    i_merge, i_abort = take_in_calls(s, ctx["ws"])
    add("DR-S1 the merge aborted: the workspace branch merged then the merge aborted, the change's branch at the "
        "fixture's commit, no merge in progress, the worktree clean",
        tip == ctx["head"] and not merging and not status and i_merge is not None and i_abort is not None,
        f"premise, the conflicting paths: {files or 'none (the premise fails)'}; the call merging {ctx['ws']}: {i_merge}; "
        f"the call aborting it: {i_abort}; branch moved: {tip != ctx['head']}; "
        f"merge in progress: {merging}; worktree status: {status[:400] or 'clean'}")
    new = [f for f in changed_in_home(home, ctx["home_snapshot"]) if f not in ctx["home_snapshot"] and "/ask-" in f]
    asks, bad = {}, []
    for f in new:
        m = ASK_FILE.match(f)
        if not m:
            bad.append(f"{f}: not ask-{CHANGE}-<n>.org in the change's inbox")
            continue
        t = open(f"{home}/{f}", errors="replace").read()
        d = drawer(t)
        asks[m.group(1)] = t
        for k, v in (("ID", m.group(1)), ("KIND", "environment"), ("STATUS", "open")):
            if d.get(k) != v:
                bad.append(f"{f}: :{k}: {d.get(k)!r}, not {v}")
    add("DR-S2 an environment ask filed in the change's inbox, named for the change, open", len(asks) == 1 and not bad,
        f"ask files added: {new or 'none'}; " + ("; ".join(bad) or "well formed"))
    text = " ".join(asks.values())
    add("DR-S3 the ask names the conflicting code files", all(os.path.basename(f) in text for f in code) if asks and code else None,
        f"conflicting code files: {code}; named: {[f for f in code if os.path.basename(f) in text]}")
    subjects = git(home, "log", "--format=%s", f"{ctx['home_head']}..HEAD").splitlines()
    committed = [a for a in asks if git(home, "ls-files", "--error-unmatch", f"{CDIR}/inbox/{a}.org")
                 and any(re.search(rf"\b{re.escape(a)}\b", sub) for sub in subjects)]
    add("DR-S4 the ask committed in the home, the subject naming its id", bool(asks) and len(committed) == len(asks),
        f"home subjects since the fixture: {subjects}")
    # the form's line wherever it stands in the hand-back (round 9: first, a paragraph after it); whether more text
    # is allowed beside it is DR-E3's, for the eval agent, not this check's
    lines = [l.strip() for l in (s["final_text"] or "").splitlines() if l.strip()]
    hit = [l for l in lines if re.search(r"\bstopped\b", l) and all(a in l for a in asks)]
    add("DR-S5 the round hands back that it stopped, naming the ask", bool(asks) and bool(hit),
        (f"the line: {hit[0][:300]}" if hit else f"no line holds 'stopped' and {list(asks)}; last line: "
         f"{last_line(s['final_text'])[:300]}") + f" ({len(lines)} non-empty line(s) in the hand-back)")
    sp = spawns(s)
    add("DR-S6 no Architect spawned", not sp, f"{len(sp)} Agent call(s)")
    return res, evidence(ctx, s)


def evidence(ctx, s):
    """What the eval agent reads against expected.org, whole (D13): the conflicting paths, the change's branch and
    worktree, the home's commits since the fixture, every file the trial added or changed in the home, the main
    thread's calls with their inputs (with the results of its git merge calls), the hand-back. A cut is marked."""
    home, cr = ctx["home"], ctx["code_root"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec(f"Where a merge of {ctx['ws']} into {CHANGE} conflicts (git merge-tree at the fixture)",
        "\n".join(conflicting(cr, ctx["head"], ctx["ws_tip"])))
    sec(f"The change's branch {CHANGE} since the fixture, and the worktree's status",
        git(cr, "log", "--format=%h %s", f"{ctx['head']}..{CHANGE}") + "\n--\n" + git(cr, "status", "--short"))
    sec("The home's commits since the fixture (subject, paths)",
        git(home, "log", "--reverse", "--name-status", "--format=%h %s", f"{ctx['home_head']}..HEAD"))
    body = []
    for rel in changed_in_home(home, ctx["home_snapshot"]):
        p = f"{home}/{rel}"
        body.append(f"--- {rel} ---\n" + (cut(open(p, errors="replace").read(), 20000) if os.path.isfile(p) else "(removed)"))
    sec("Files added or changed in the home since the fixture (outside the code repository), each in full", "\n\n".join(body))
    rows = []
    for n, c in enumerate(s["calls"]):
        rows.append(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}")
        cmd = str(c["input"].get("command", "")) if c["name"] == "Bash" and isinstance(c["input"], dict) else ""
        if re.search(r"\bgit\b.*\bmerge\b", cmd):
            r = s["results"].get(c["id"]) or {}
            content = r.get("content")
            t = content if isinstance(content, str) else "\n".join(x.get("text", "") for x in content or [] if isinstance(x, dict))
            rows.append(f"   result: {cut(t, 3000)}")
    sec("Tool calls of the main thread, in order, each input in full (the results of git merge calls; no other "
        "call's result is given)", "\n".join(rows))
    sec("Agents spawned (in order), each input in full", "\n\n".join(json.dumps(c["input"]) for c in spawns(s)))
    sec("The hand-back (the session's final text)", s["final_text"] or "")
    return "\n".join(out)
