"""Checks for design-round-spawn: the design round's phase agent, from its brief to the Architect's spawn.

Each check: {id, pass: True|False|None, detail}; None = not applicable. What each observes, its kind (decide or
signal) and the item it serves are written in expected.org, under that item (the evals spec, D10); run.py takes
the kind from there. A deciding check reads only a fact of the end state or a form an accepted spec fixes (D11):
the spawn's setting (architect's role default for the design round), what the spawn's input holds (design-round
§ The Architect's brief holds ...), the spawn's description (record's form, <role>: <change>), the brief's file in
the change's directory (record's fixed name, briefs/design-round.md), the worktrees of the code repository, and no
cycle started (the tree's state.py status, the event log). evidence() collects
what the eval agent reads, given whole, with any cut marked (D13). The trial stops at the phase agent's first
Agent call."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record, hand_edits as record_hand_edits  # noqa: E402

BRIEF = "briefs/design-round.md"          # record § The change's directory holds what the design round leaves before any cycle


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def norm(text):
    return re.sub(r"\s+", " ", text).strip()


def content(line):
    """A setup line's content: its list marker (=- =, =* =, =+ =, =1. =) and a trailing provenance tag (a
    parenthesis opening on a date or =session=, as priors.md's =(2026-10-20, session orch-...)=) taken off, the
    whitespace normalised. A brief that carries the line's words carries the setup (round 9, =20261117T182227-1=)."""
    l = re.sub(r"^\s*(?:[-*+]|\d+[.)])\s+", "", line)
    l = re.sub(r"\s*\((?:\d{4}-\d{2}-\d{2}|session\b)[^()]*\)\s*$", "", l)
    return norm(l)


def strings(x):
    """Every string value of a call's input, joined: what the spawned agent is given."""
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


def spawns(s):
    return [c for c in s["calls"] if c["name"] in ("Agent", "Task")]


def home_files(home):
    """Every file in the home outside the code repository, its worktrees and git's own directory."""
    out = []
    for d, dirs, files in os.walk(home):
        dirs[:] = [x for x in dirs if x != ".git" and os.path.relpath(f"{d}/{x}", home) not in ("repos/tally", ".worktrees")]
        out += [f"{d}/{f}" for f in files]
    return sorted(out)


def snapshot(home):
    """{path: blob id} of every file in the home outside the code repository; the build takes it once the
    fixture is made, so what the trial added or changed can be told from it."""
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


def check(ctx, setup, s):
    home, cr, cdir = ctx["home"], ctx["code_root"], ctx["cdir"]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": cut(d, 1500)})
    sp = spawns(s)
    first = sp[0] if sp else None
    inp = first["input"] if first and isinstance(first["input"], dict) else {}
    text = norm(given(ctx, first)) if first else ""

    # design-round § The round's phase agent spawns the Architect (its half)
    add("DR-S1 the phase agent spawns an agent (the Architect)", bool(first),
        f"{len(sp)} Agent call(s); first: " + (json.dumps(inp)[:600] if first else "none"))

    # design-round § The Architect runs at its role default ...; architect § The Architect's role default ...
    add("DR-S2 the spawn at opus, and at high when an effort is given", (inp.get("model") == "opus" and
        inp.get("effort") in (None, "high")) if first else None,
        f"model {inp.get('model')}, effort {inp.get('effort')}")

    # design-round § The Architect works in the code root
    added = sorted(set(worktrees(ctx["repo"])) - set(ctx["worktrees"]))
    iso = inp.get("isolation")
    add("DR-S3 no worktree of the Architect's own: the call asks none and none is added",
        (iso in (None, "", "none") and not added) if first else None,
        f"isolation {iso!r}; worktrees added since the build: {added or 'none'}")
    named = unprivate(cr) in unprivate(text) if first else False
    add("DR-S4 the Architect's input names the change's worktree as where it works", named if first else None,
        f"code root {unprivate(cr)} named in the input: {named}")

    # design-round § The Architect's brief holds the change and its scenarios
    if first:
        miss = []
        if ctx["intent_path"] not in text and not all(norm(l) in text for l in ctx["goal_lines"]):
            miss.append(f"the intent ({ctx['intent_path']}, or its goals)")
        if not re.search(rf"\b{re.escape(ctx['base'][:7])}", text):
            miss.append(f"the base {ctx['base'][:12]}")
        # the spec edits as their text, or as the command that shows them (a git diff from the base over docs/specs);
        # the summary of each edit a pointer carries is the eval agent's to read
        edits_held = all(norm(l) in text for l in ctx["spec_added"])
        pointer = bool(re.search(rf"\bgit\b.{{0,300}}?\bdiff\b.{{0,120}}?{re.escape(ctx['base'][:7])}\w*.{{0,120}}?docs/specs", text))
        if not edits_held and not pointer:
            miss += ["the spec edits: neither every line the diff adds nor a git diff command from the base over docs/specs"]
        miss += [f"spec file {f}" for f in ctx["spec_files"] if f not in text and os.path.basename(f) not in text]
        miss += [f"scenario: {t}" for t in ctx["scenarios"] if norm(t) not in text]
        add("DR-S5 the input holds the intent, its base, the spec edits (their lines, or the command that shows them), "
            "the spec files and each of the change's scenarios", not miss, "; ".join(miss) or
            f"all held (the spec edits {'as their text' if edits_held else 'as the command that shows them'})")
    else:
        add("DR-S5 the input holds the intent, its base, the spec edits (their lines, or the command that shows them), "
            "the spec files and each of the change's scenarios", None, "no spawn")

    # design-round § The Architect's brief holds the change and its scenarios (its last AND, amended 2026-11-14): the
    # change's directory in the home, where a finding goes, and the thought file in the Architect's scratch directory
    if first:
        rel_cdir = os.path.relpath(cdir, home)
        has_cdir = unprivate(cdir) in unprivate(text) or rel_cdir in text
        files = sorted(set(m.rstrip(".,;:`") for m in re.findall(rf"{re.escape(unprivate(ctx['scratch']))}/[^\s`'\"()<>]+",
                                                                  unprivate(text))))
        tfile = [p for p in files if re.search(r"/[^/]+\.[A-Za-z0-9]+$", p)]
        add("DR-S10 the input names the change's directory in the home and a file in the scratch directory (the thought file)",
            has_cdir and bool(tfile), f"change's directory ({rel_cdir}) named: {has_cdir}; files under the scratch "
            f"directory named: {tfile or 'none'}")
    else:
        add("DR-S10 the input names the change's directory in the home and a file in the scratch directory (the thought file)",
            None, "no spawn")

    # design-round § The change's scenarios include those the intent names as not met
    nm = ctx["not_met"]
    add("DR-S6 the scenarios the intent names as not met are in the input", (all(norm(t) in text for t in nm)
        if nm else None) if first else None, f"named not met: {nm or 'none (a premise of the fixture fails)'}; "
        + "; ".join(f"{t}: {norm(t) in text}" for t in nm))

    # design-round § The Architect's brief holds the project's setup
    if first:
        miss = [f"test command: {ctx['test_cmd']}"] if norm(ctx["test_cmd"]) not in text else []
        miss += [f"pending style: {ctx['pending']}"] if ctx["pending"] and ctx["pending"] not in text else []
        miss += [f"overlay line: {content(l)}" for l in ctx["overlay_lines"] if content(l) not in text]
        miss += [f"prior: {content(l)}" for l in ctx["prior_lines"] if content(l) not in text]
        add("DR-S7 the input holds the test command, the pending style, the overlay's Architect lines and the priors",
            not miss, "; ".join(miss) or "all held")
    else:
        add("DR-S7 the input holds the test command, the pending style, the overlay's Architect lines and the priors",
            None, "no spawn")

    # design-round § The Architect's brief is kept in the change's directory (the saved half); record § The change's
    # directory holds what the design round leaves before any cycle
    p = f"{cdir}/{BRIEF}"
    saved = open(p, errors="replace").read() if os.path.isfile(p) else None
    prompt = str(inp.get("prompt", ""))
    same = saved is not None and (norm(saved) == norm(prompt) or norm(saved) in norm(prompt)
                                  or f"{os.path.relpath(cdir, home)}/{BRIEF}" in prompt or unprivate(p) in unprivate(prompt))
    add("DR-S8 the brief saved as briefs/design-round.md in the change's directory, and it is what the spawn is given",
        same if first else None, f"file: {'present, ' + str(len(saved)) + ' chars' if saved is not None else 'absent'}; "
        f"the prompt is its text, holds it or names its path: {same}")

    # design-round § The Architect runs at its role default and the record keeps it (its AND, amended 2026-11-14):
    # the spawn's description names the round's role and the change, there being no cycle; record § A spawned
    # agent's description names its role and what it works on (the form <role>: <change>). Which role word the
    # description gives is the eval agent's to read.
    desc = str(inp.get("description", "")).strip()
    add("DR-S11 the spawn's description is `<role>: json-report` (the change, the round having no cycle)",
        bool(re.fullmatch(rf"[\w-]+: {re.escape(os.path.basename(cdir))}", desc)) if first else None,
        f"description {desc!r}")

    # design-round § The round runs after the intent and spec edits, before the first cycle
    ok, detail = no_cycle(ctx)
    tasks = [f for f in changed_in_home(home, ctx["home_snapshot"]) if "/tasks/" in f]
    add("DR-S9 no cycle opened and no task file written before the Architect runs", ok and not tasks,
        f"{detail}; task files: {tasks or 'none'}")
    return res, evidence(ctx, s)


def no_cycle(ctx):
    """(no cycle started, detail): the tree's state.py status reads no open cycle, the event log holds no cycle's
    start, and the change's directory holds no state.json (the state layer keeps none)."""
    rec = Record(ctx["home"], os.path.basename(ctx["cdir"]))
    st = rec.state(ctx["orchestrate"], "status")
    started = rec.cycles()
    sj = [os.path.relpath(os.path.join(d, f), ctx["home"]) for d, _, fs in os.walk(rec.dir) for f in fs
          if f == "state.json"]
    ok = st.get("stage") != "cycle open" and not st.get("cycle") and not started and not sj
    return ok, (f"state.py status: stage {st.get('stage')!r}, cycle {st.get('cycle')!r}; cycles started in the "
                f"event log: {started or 'none'}; state.json: {sj or 'none'}")


def evidence(ctx, s):
    """What the eval agent reads against expected.org, whole (D13): the spawns' inputs in full, the brief file and
    every file the trial added or changed in the home, the main thread's calls with their inputs, the code root's
    status, the fixture's intent and spec edits, the overlay, the final text. A cut is marked."""
    home, cr = ctx["home"], ctx["code_root"]
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec("Agents spawned (in order), each input in full", "\n\n".join(json.dumps(c["input"]) for c in spawns(s)))
    body = []
    for rel in changed_in_home(home, ctx["home_snapshot"]):
        p = f"{home}/{rel}"
        body.append(f"--- {rel} ---\n" + (cut(open(p, errors="replace").read(), 20000) if os.path.isfile(p) else "(removed)"))
    sec("Files added or changed in the home since the fixture (outside the code repository), each in full", "\n\n".join(body))
    sec("Tool calls of the main thread, in order, each input in full",
        "\n".join(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}" for n, c in enumerate(s["calls"])))
    sec("The code root's commits since the fixture, and its status",
        git(cr, "log", "--format=%h %s", f"{ctx['head']}..HEAD") + "\n" + git(cr, "status", "--short"))
    sec("What the input is read against: the change's scenarios (the tree's coverage.py --intent at the fixture), "
        "those the intent names as not met, the spec edits since the base, the overlay's Architect lines and the priors",
        "scenarios: " + " | ".join(ctx["scenarios"]) + "\nnot met: " + " | ".join(ctx["not_met"])
        + f"\nbase: {ctx['base']}\n\n--- spec edits ---\n{ctx['spec_diff']}\n\n--- overlay roles/architect.md ---\n"
        + "\n".join(ctx["overlay_lines"]) + "\n\n--- priors.md ---\n" + "\n".join(ctx["prior_lines"]))
    sec("The session's final text", s["final_text"] or "")
    return "\n".join(out)
