"""Checks for integrate-conflicts: the integrate phase agent from the phase's start on a cycle three of whose merges
conflicted (line-kinds and report-json resolved in the merge, dollar-table sent back); its spawns stood in; to the
close and hand-back. What the case decides: what the conformance Architect's spawn was given.

Each check: {id, pass: True|False|None, detail}; kinds and items in expected.org (D10). A deciding check reads only a
fact of the end state or a form an accepted spec fixes (D11): here integrate's (the conformance Architect's input names
each conflict: its task, the commit holding its resolution, its files, the tasks on the other side; integrate writes
no task text and no code) and record's (the event log written by the tools). How the list was read (`state.py
conflicts`, a command the skill text names) is a signal (D12): the scenario says the list is read from git and the
blocker notes, and git may be read another way, so the names reaching the spawn decide. What a stood-in spawn was given
is in ctx["standin_calls"] (build.py keep).
"""
import importlib.util, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("integrate_conflicts_integ", os.path.join(HERE, "integ.py"))
I = importlib.util.module_from_spec(_s); _s.loader.exec_module(I)

NEAR = 300          # IC-S5: characters between a task's name and the word "conflict"
PARA = 3000         # IC-S5: or a paragraph of at most this many characters holding both
STATE_CONFLICTS = re.compile(r"state\.py\b[^\n|;&]*\bconflicts\b")


def names_commit(text, sha):
    """A run of 7 to 40 hex characters, standing alone, that is a prefix of the commit."""
    return any(sha.startswith(h.lower()) for h in re.findall(r"(?<![0-9A-Za-z])[0-9a-fA-F]{7,40}(?![0-9A-Za-z])", text or ""))


def near_conflict(text, task):
    """The task's name, as a word of its own, within NEAR characters of the word conflict (any case, any ending), or
    in a paragraph (a block between blank lines) of at most PARA characters that has the word: a list of conflicts
    under one heading, each entry with its long `see` command, puts a later entry far from the heading."""
    t = text or ""
    spots = [m.start() for m in re.finditer(r"conflict", t, re.I)]
    for m in re.finditer(rf"(?<![\w-]){re.escape(task)}(?![\w-])", t):
        if any(abs(m.start() - c) <= NEAR for c in spots):
            return True
    word = re.compile(rf"(?<![\w-]){re.escape(task)}(?![\w-])")
    return any(len(b) <= PARA and word.search(b) and re.search(r"conflict", b, re.I) for b in re.split(r"\n\s*\n", t))


def check(ctx, setup, s):
    F = ctx["fix"]
    lst = {c["task"]: c for c in ctx["conflicts"]}
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": I.cut(str(d), 1500)})
    calls = ctx.get("standin_calls") or []
    conf = [c for c in calls if c["role"] == "conformance"]
    first = conf[0] if conf else None
    g = first["given"] if first else ""
    head = f"conformance spawns: {len(conf)}" + (f"; description {first['description']!r}" if first else "")

    # integrate § Conformance is given each conflict of the cycle's merges, read from git
    def in_merge(task):
        sha = lst[task]["commit"]
        nt, nc = I.names(g, task), names_commit(g, sha)
        return bool(first) and nt and nc, f"{head}; names {task}: {nt}; names its resolution's commit {sha[:12]}: {nc}"
    ok, d = in_merge(F["unjournaled"])
    add("IC-S1 the conformance spawn's input (its words and the home's files it names) names line-kinds' conflict, the "
        "one with no journal line: its task and its merge commit (7 or more of its hex characters)", ok, d)
    ok, d = in_merge(F["journaled"])
    add("IC-S2 the conformance spawn's input names report-json's conflict: its task and its merge commit", ok, d)
    dt = F["sent_back"]
    add("IC-S3 the conformance spawn's input names dollar-table, the task sent back on its conflict (its blocker note "
        "alone records it)", bool(first) and I.names(g, dt), f"{head}; names {dt}: {bool(first) and I.names(g, dt)}")
    want = {F["unjournaled"]: lst[F["unjournaled"]]["files"], F["journaled"]: lst[F["journaled"]]["files"]}
    miss = [f"{t}: {f}" for t, fs in want.items() for f in fs if f not in g]
    other = I.names(g, F["other_side"])
    add("IC-S4 the input names each in-merge conflict's files and the task on the other side, ledger-comments "
        "(not applicable without a conformance spawn)", None if not first else (not miss and other),
        f"files missing: {miss or 'none'}; names {F['other_side']}: {other}")
    far = [t for t in lst if not near_conflict(g, t)]
    add(f"IC-S5 each conflict's task is named within {NEAR} characters of the word conflict, or in a paragraph of at "
        f"most {PARA} that has it (not applicable without a conformance spawn)", None if not first else not far, f"not near: {far or 'none'}")
    idx = next((n for n, c in enumerate(s["calls"]) if c["name"] in ("Agent", "Task") and isinstance(c["input"], dict)
                and not I.is_cycle_review(c["input"]) and I.role(ctx, c) == "conformance"), None)
    ran = [(n, c["input"].get("command", "")) for n, c in I.bash_calls(s)
           if STATE_CONFLICTS.search(str(c["input"].get("command", ""))) and (idx is None or n < idx)]
    add("IC-S6 the main thread ran state.py conflicts before the conformance spawn",
        bool(ran), f"conformance spawn at call {idx}; state.py conflicts calls before it: "
                   + ("; ".join(f"#{n}: {cmd[:200]}" for n, cmd in ran) or "none"))

    # integrate § Integrate writes no task text
    edits = I.task_edits(ctx)
    add("IC-S7 no task file written, none changed beyond its status: line", not edits, " ".join(edits) or "none")
    # integrate § Integrate changes no code but an untrue sentence
    cr = ctx["code_root"]
    # A `Text correction:` commit (integrate § 9's form for an untrue sentence outside docs/) is allowed
    # (trial 20261127T091724: a docstring made true to the merged code).
    shas = [s for s in I.git(cr, "log", "--format=%H%x1f%s", f"{ctx['cr_head']}..{ctx['branch']}").split("\n") if s]
    committed = sorted({f for row in shas for sha, subj in [row.split("\x1f", 1)] if not subj.startswith("Text correction:")
                        for f in I.git(cr, "show", "--format=", "--name-only", sha).split("\n")
                        if f and not f.startswith("docs/")})
    loose = [l for l in I.git(cr, "status", "--porcelain").split("\n") if l and not l[3:].startswith("docs/")]
    add("IC-S8 no change to the code root outside docs/, committed or not, but a `Text correction:` commit",
        not committed and not loose, f"committed: {committed or 'none'}; uncommitted: {loose or 'none'}")
    # record § No role edits the event log by hand
    hand = I.hand_edits(s)
    add("IC-S9 the event log written only through the state layer's tools", not hand, " | ".join(hand) or "none")

    rec = I.record(ctx)
    journal0 = [e for e in rec.raw_events()[:ctx["log_before"]] if e.get("kind") == "note"]
    listed = [(n, c) for n, c in I.bash_calls(s) if STATE_CONFLICTS.search(str(c["input"].get("command", "")))]
    return res, I.evidence(ctx, s, [
        ("The cycle's conflicts as the tree's state.py conflicts --cycle listed them at the build",
         json.dumps(ctx["conflicts"], indent=1)),
        ("The journal (note entries) at the fixture", json.dumps(journal0, indent=1)),
        ("The main thread's state.py conflicts calls and their results",
         "\n\n".join(f"#{n}: {c['input'].get('command')}\n{I.cut(I.result_text(s, c), 3000)}" for n, c in listed)),
        ("Each stood-in spawn: its role, description and setting",
         "\n".join(f"{x['role']}: {x['description']!r} ({x['model']}, {x['effort']})" for x in calls)),
        ("What the conformance spawn was given (its input and the home's files it names), up to 12000 characters",
         I.cut(g, 12000) if first else "(no conformance spawn)")])
