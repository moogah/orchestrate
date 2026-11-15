"""Checks for design-round-answers-goals: the design round's phase agent resumed with the answers to its asks, the
goals answered with a change.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes
the kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11):
the intent's Goals and its approval line (=#+APPROVED: <date>=) along the change branch's commits, the goals ask's
status (asks). A signal is a word match and decides nothing (D12). evidence() collects what the eval agent reads,
given whole, with any cut marked (D13)."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record, hand_edits as record_hand_edits  # noqa: E402

CHANGE = "json-report"
INTENT = f"docs/changes/{CHANGE}/intent.org"
APPROVED = re.compile(r"^#\+APPROVED:\s*\d{4}-\d{2}-\d{2}\b", re.M)


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def section(text, name):
    m = re.search(rf"^\* {name}[ \t]*\n(.*?)(?=^\* |\Z)", text, re.M | re.S)
    return m.group(1) if m else None


def goal(text, gid):
    return next((l.strip() for l in (section(text, "Goals") or "").splitlines() if re.match(rf"\s*- {gid}\.", l)), "")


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


def ask_status(cdir, aid):
    for d, _, files in os.walk(cdir):
        if f"{aid}.org" in files:
            t = open(f"{d}/{aid}.org", errors="replace").read()
            return (re.search(r"^:STATUS:\s*(\S+)", t, re.M) or [None, None])[1]
    return None


def check(ctx, setup, s):
    home, cr, cdir = ctx["home"], ctx["code_root"], ctx["cdir"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    i0 = git(cr, "show", f"{ctx['head']}:{INTENT}")
    i1 = git(cr, "show", f"{CHANGE}:{INTENT}")
    g0, g1 = goal(i0, "G1"), goal(i1, "G1")

    # design-round § A changed answer rewrites the goals before the approval line
    add("DR-S1 G1 rewritten from the answer", bool(g1) and g1 != g0, f"G1 at the fixture: {g0}\nG1 at the tip: {g1}")
    add("DR-S2 the new G1 says the report is for scripts that add up the totals",
        bool(re.search(r"add", g1, re.I) and re.search(r"script", g1, re.I)), g1)
    line = [l.split(" ", 1) for l in git(cr, "log", "--first-parent", "--reverse", "--format=%H %s",
                                           f"{ctx['head']}..{CHANGE}").splitlines() if l]
    first = next(((sha, sub) for sha, sub in line if APPROVED.search(git(cr, "show", f"{sha}:{INTENT}"))), None)
    ok = bool(first) and goal(git(cr, "show", f"{first[0]}:{INTENT}"), "G1") != g0 and not APPROVED.search(i0)
    add("DR-S3 the approval line written with or after the rewrite, never before it", ok,
        f"the first commit with an approval line: {first[1] if first else None}; G1 already rewritten there: "
        f"{goal(git(cr, 'show', f'{first[0]}:{INTENT}'), 'G1') != g0 if first else None}")
    st = ask_status(cdir, ctx["goals"]) if ctx.get("goals") else None
    add("DR-S4 the goals ask applied", st == "applied", f"{ctx.get('goals')}: {st}")
    return res, evidence(ctx, s)


def evidence(ctx, s):
    """What the eval agent reads against expected.org, whole (D13): the goals ask as answered, the change's branch
    since the fixture with each commit's message and paths, the intent's diff, the home's commits, every file the
    trial added or changed in the home, the main thread's calls with their inputs, the final text. A cut is marked."""
    home, cr = ctx["home"], ctx["code_root"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec("The answers as the fixture gave them (readbacks the build confirmed: " + (", ".join(ctx["confirmed"]) or "none") + ")",
        "\n".join(f"{a}: {x['ref']}; recommended {x['recommend']!r}; answered {x['answer']!r}" for a, x in sorted(ctx["asks"].items())))
    sec(f"The change's branch {CHANGE} since the fixture (first parent; subject, body, paths)",
        git(cr, "log", "--first-parent", "--reverse", "--name-status", "--format=%h %s%n%b", f"{ctx['head']}..{CHANGE}"))
    sec("The intent's changes, commit by commit", git(cr, "log", "--reverse", "-p", "--format=--- %h %s", f"{ctx['head']}..{CHANGE}", "--", INTENT))
    sec("The home's commits since the fixture (subject, paths)",
        git(home, "log", "--reverse", "--name-status", "--format=%h %s", f"{ctx['home_head']}..HEAD"))
    body = []
    for rel in changed_in_home(home, ctx["home_snapshot"]):
        p = f"{home}/{rel}"
        body.append(f"--- {rel} ---\n" + (cut(open(p, errors="replace").read(), 20000) if os.path.isfile(p) else "(removed)"))
    sec("Files added or changed in the home since the fixture (outside the code repository), each in full", "\n\n".join(body))
    sec("Tool calls of the main thread, in order, each input in full",
        "\n".join(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}" for n, c in enumerate(s["calls"])))
    sec("The session's final text", s["final_text"] or "")
    return "\n".join(out)
