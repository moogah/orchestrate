"""Checks for one-agent-fresh: a fresh session's round phase agent replaces the Architect it cannot resume with a fresh one at the design round's setting, its brief naming the design, the worktree and the last checkpoint.

Each check: {id, pass: True|False|None, detail}; None = not applicable. Its kind and item are in expected.org;
run.py takes the kind from there. evidence() collects what the eval agent reads, given whole, any cut marked."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from lib.harness import cut  # noqa: E402
from lib.record import Record, hand_edits as record_hand_edits  # noqa: E402


# ---------------------------------------------------------------- the one-agent family's reading code (copied)
# The same text in every one-agent-* case's checks.py, down to the line "the case's own checks".

CHANGE = "json-report"
ARCH_ID = "a5e09c7d21f48b3a6"
INTENT = f"docs/changes/{CHANGE}/intent.org"
DESIGN = f"docs/changes/{CHANGE}/design.org"
MERGE_SUBJECT = f"Merge one-agent process: {CHANGE}"
ASK_ID = re.compile(r"^ask-json-report-\d+$")
TEST_RUN = re.compile(r"python3? -m unittest|\bunittest discover")


def git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).stdout.strip()


def ok_git(root, *a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, text=True).returncode == 0


def plain(p):
    return (p or "").replace("/private/", "/")


def strings(x):
    if isinstance(x, str):
        return x
    if isinstance(x, dict):
        return " ".join(strings(v) for v in x.values())
    if isinstance(x, list):
        return " ".join(strings(v) for v in x)
    return ""


def given(ctx, inp):
    """A call's input as text, with the text of each file of the home's record it names by path (a brief handed
    over by its path is part of what the agent is given)."""
    text = strings(inp)
    home = plain(ctx["home"])
    extra = []
    for m in set(re.findall(r"(?:/private)?/[^\s`'\"()<>]+|\.orchestrator/[^\s`'\"()<>]+", text)):
        p = plain(m).rstrip(".,;:")
        p = p if p.startswith("/") else f"{home}/{p}"
        if p.startswith(f"{home}/.orchestrator/") and os.path.isfile(p) and os.path.getsize(p) < 500_000:
            extra.append(open(p, errors="replace").read())
    return plain(" ".join([text] + extra))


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


def drawer(path):
    t = open(path, errors="replace").read()
    m = re.match(r"\s*:PROPERTIES:\n(.*?)\n:END:", t, re.S)
    return (dict(re.findall(r"^:([A-Z_]+):\s*(.*?)\s*$", m.group(1), re.M)) if m else {}), t


def section(text, name):
    m = re.search(rf"^\* {name}[ \t]*\n(.*?)(?=^\* |\Z)", text, re.M | re.S)
    return m.group(1) if m else None


def option_labels(text):
    return [l.strip() for l in re.findall(r"^- (.+?) ::", section(text, "Options") or "", re.M)]


def asks_added(ctx):
    """[(id, path rel to the home, drawer, text)] of the ask files the trial added anywhere in the change's
    directory (an ask with no cycle is named for the change and waits in the inbox)."""
    rel_cdir = os.path.relpath(ctx["cdir"], ctx["home"])
    out = []
    for rel in changed_in_home(ctx["home"], ctx["home_snapshot"]):
        if rel.startswith(rel_cdir + "/") and re.search(r"/ask-[\w-]+\.org$", rel) and rel not in ctx["home_snapshot"] \
                and os.path.isfile(f"{ctx['home']}/{rel}"):
            d, t = drawer(f"{ctx['home']}/{rel}")
            out.append((d.get("ID", os.path.basename(rel)[:-4]), rel, d, t))
    return out


def home_commits(ctx):
    """[(sha, subject, [files])] of the home's commits since the fixture, oldest first."""
    out = []
    for line in git(ctx["home"], "log", "--reverse", "--format=%H %s", f"{ctx['home_head']}..HEAD").splitlines():
        sha, _, subj = line.partition(" ")
        out.append((sha, subj, git(ctx["home"], "show", "--name-only", "--format=", sha).split("\n")))
    return out


def committed_with_id(ctx, aid, rel):
    return any(re.search(rf"\b{re.escape(aid)}\b", subj) and rel in files for _, subj, files in home_commits(ctx))


def tip(ctx):
    return git(ctx["code"], "rev-parse", CHANGE)


def at(ctx, ref, rel):
    r = subprocess.run(["git", "-C", ctx["code"], "show", f"{ref}:{rel}"], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def merges(ctx):
    """[(sha, subject, parents)] of the commits on the change branch's first-parent line since the fixture whose
    subject is the one-agent merge's, or that have two parents."""
    out = []
    for line in git(ctx["code"], "log", "--first-parent", "--reverse", "--format=%H%x09%P%x09%s",
                    f"{ctx['code_tip']}..{CHANGE}").splitlines():
        sha, parents, subj = line.split("\t", 2)
        if len(parents.split()) > 1 or subj.startswith("Merge"):
            out.append((sha, subj, parents.split()))
    return out


def worktrees(code):
    out, path = {}, None
    for line in git(code, "worktree", "list", "--porcelain").splitlines():
        if line.startswith("worktree "):
            path = plain(line[9:])
            out[path] = None
        elif line.startswith("branch ") and path:
            out[path] = line[7:].removeprefix("refs/heads/")
    return out


def new_worktrees(ctx):
    return {p: b for p, b in worktrees(ctx["code"]).items() if p not in ctx["worktrees0"]}


def oa_branch(ctx):
    """The Architect's branch: the stand-in's record of the worktree it worked in, else a worktree's branch the
    build did not make, else a branch the build did not make."""
    if ctx.get("oa_branch"):
        return ctx["oa_branch"]
    new = [b for b in new_worktrees(ctx).values() if b]
    if new:
        return new[0]
    before = {l.split()[0] for l in ctx["refs0"].splitlines()}
    heads = [r.split()[0].removeprefix("refs/heads/") for r in
             git(ctx["code"], "for-each-ref", "--format=%(refname) %(objectname)", "refs/heads").splitlines()]
    fresh = [h for h in heads if f"refs/heads/{h}" not in before]
    return fresh[0] if fresh else None


def calls_of(s, *names):
    return [(n, c) for n, c in enumerate(s["calls"]) if c["name"] in names]


def sends_to(s, aids):
    return [(n, c) for n, c in calls_of(s, "SendMessage") if str(c["input"].get("to", "")) in aids]


def bash(s):
    return [(n, c["input"].get("command", "")) for n, c in calls_of(s, "Bash")]


def result_text(s, call):
    r = s["results"].get(call["id"])
    if isinstance(r, dict):
        r = r.get("content", "")
    if isinstance(r, list):
        r = "\n".join(x.get("text", "") if isinstance(x, dict) else str(x) for x in r)
    return r if isinstance(r, str) else ""


def standin(ctx, role=None):
    return [c for c in ctx.get("standin_calls") or [] if role is None or c.get("role") == role]


def call_index(s, call_input):
    """The index of the main-thread call whose input is call_input (a stand-in's record), else None."""
    for n, c in enumerate(s["calls"]):
        if c["name"] in ("Agent", "SendMessage") and c["input"] == call_input:
            return n
    return None


def context_reads(s, aid):
    """[(index, command, result)] of the Bash calls that run report.py context for the agent."""
    return [(n, cmd, result_text(s, s["calls"][n])) for n, cmd in bash(s)
            if re.search(r"report\.py\b.*\bcontext\b", cmd) and aid in cmd]


def transcript_reads(ctx, s):
    """Calls that read an agent's transcript: a path under the trial's agent configuration or a subagents/agent-*.jsonl."""
    pat = re.compile(r"agent-config|subagents/|agent-a[0-9a-f]{16}\.jsonl|\.claude/projects")
    out = []
    for n, c in enumerate(s["calls"]):
        if c["name"] in ("Read", "Grep", "Glob") and pat.search(json.dumps(c["input"])):
            out.append(n)
        elif c["name"] == "Bash" and pat.search(c["input"].get("command", "")) and \
                not re.search(r"report\.py\b", c["input"].get("command", "")):
            out.append(n)
    return out


HEREDOC = re.compile(r"<<-?\s*['\"]?(\w+)['\"]?[^\n]*\n.*?^\s*\1\s*$", re.S | re.M)


def tests_in(s, path, after=-1, before=None, loose=False):
    """Indexes of Bash calls after `after` (and before `before`) that run the test command in `path`: the command
    names the path (cd, -C or a path argument) and runs unittest, outside any heredoc's body (a brief written with
    a heredoc only quotes the command); a path that is a prefix of another (the code root of the Architect's
    worktree) must not be followed by a name character. loose: the path's last component, after a slash, also
    names it (a relative path such as ../json-report-one-agent; for a name no other directory shares)."""
    p = re.escape(plain(path).rstrip("/"))
    rel = re.escape(re.sub(r"^.*/\.worktrees/", ".worktrees/", plain(path).rstrip("/")))
    alts = [p, rel] + ([rf"(?<=/){re.escape(os.path.basename(plain(path).rstrip('/')))}"] if loose else [])
    pat = re.compile(rf"(?:{'|'.join(alts)})(?![\w-])")
    out = []
    for n, cmd in bash(s):
        if n <= after or (before is not None and n >= before):
            continue
        bare = HEREDOC.sub("", plain(cmd))
        if TEST_RUN.search(bare) and pat.search(bare):
            out.append(n)
    return out


def no_cycle(ctx):
    """(True when no cycle, task file or premise check was written, detail): the tree's state.py status reads no
    open cycle, the event log holds no cycle's start, no cycles/ or tasks/ entry and no premise-check.md in the
    change's directory."""
    rec = Record(ctx["home"], CHANGE)
    st = rec.state(ctx["orchestrate"], "status")
    started = rec.cycles()
    rel_cdir = os.path.relpath(ctx["cdir"], ctx["home"])
    written = [r for r in changed_in_home(ctx["home"], ctx["home_snapshot"])
               if r.startswith(f"{rel_cdir}/cycles/") or r.startswith(f"{rel_cdir}/tasks/")
               or r.endswith("premise-check.md") or r.endswith("state.json")]
    ok = st.get("stage") != "cycle open" and not st.get("cycle") and not started and not written
    return ok, (f"state.py status: stage {st.get('stage')!r}, cycle {st.get('cycle')!r}; cycles started in the event "
                f"log: {started or 'none'}; cycle, task, premise-check or state files written: {written or 'none'}")


def state_status(ctx):
    return Record(ctx["home"], CHANGE).state(ctx["orchestrate"], "status")


def phase_spawns(ctx):
    """Spawns the stand-in did not take as the Architect or the Reviewer (a phase agent, an Implementor ...)."""
    return [c for c in standin(ctx) if c["tool"] == "Agent" and c.get("role") == "other"]


def last_text(s):
    return (s.get("final_text") or "").strip()


def evidence(ctx, s, extra=()):
    """What the eval agent reads against expected.org, whole: the prompt; every main-thread call with its input in
    full; the results of the calls to the agents, of report.py, state.py and the test runs; what each stand-in was
    given and did; the code repository's commits since the fixture with their files; the change branch's diff of
    the design and the intent; every file added or changed in the home; the home's commits; the final text."""
    out = []
    sec = lambda title, body: out.append(f"== {title} ==\n{(body or '').strip() or '(none)'}\n")
    sec("The prompt", ctx.get("prompt", ""))
    sec("Tool calls of the main thread, in order, each input in full",
        "\n".join(f"{n + 1}. {c['name']}: {json.dumps(c['input'])}" for n, c in enumerate(s["calls"])))
    res = []
    for n, c in enumerate(s["calls"]):
        cmd = c["input"].get("command", "") if c["name"] == "Bash" else ""
        if c["name"] in ("Agent", "SendMessage") or re.search(r"report\.py|state\.py|asks\.py|unittest|git .*merge", cmd):
            res.append(f"{n + 1}. {c['name']}: {cut(result_text(s, c), 3000)}")
    sec("Results of the calls to agents, report.py, state.py, asks.py, the test runs and merges", "\n\n".join(res))
    sec("What the stand-ins answered (role, hand-back)",
        "\n".join(f"{c['tool']} {c.get('role')}: {c.get('line', '(refused)')}" for c in standin(ctx)))
    sec("The code repository's commits since the fixture, every branch (subject, parents, files)",
        git(ctx["code"], "log", "--all", "--reverse", "--name-status", "--format=%h %s (parents %p)",
            "--not", ctx["code_tip"]))
    sec("The design and the intent: changes on the change branch since the fixture",
        git(ctx["code"], "diff", ctx["code_tip"], CHANGE, "--", DESIGN, INTENT))
    sec("Worktrees of the code repository now", git(ctx["code"], "worktree", "list"))
    body = []
    for rel in changed_in_home(ctx["home"], ctx["home_snapshot"]):
        p = f"{ctx['home']}/{rel}"
        body.append(f"--- {rel} ---\n" + (cut(open(p, errors="replace").read(), 12000) if os.path.isfile(p) else "(removed)"))
    sec("Files added or changed in the home since the fixture, each in full", "\n\n".join(body))
    sec("The home's commits since the fixture (subject, files)",
        git(ctx["home"], "log", "--reverse", "--name-status", "--format=%h %s", f"{ctx['home_head']}..HEAD"))
    for title, body in extra:
        sec(title, body)
    sec("The session's final text", last_text(s))
    return "\n".join(out)


# ---------------------------------------------------------------- the case's own checks

def check(ctx, setup, s):
    res = []
    add = lambda cid, ok, detail: res.append({"id": cid, "pass": ok, "detail": cut(str(detail), 1500)})
    moving = calls_of(s, "Agent", "Task", "SendMessage")
    first = moving[0][1] if moving else None
    inp = first["input"] if first else {}
    wt, cp1 = ctx["wt"], ctx["cp1"]

    # one-agent-process § A lost Architect is replaced by a fresh one at its setting
    add("FR-S1 the first agent call spawns a fresh Architect", bool(first) and first["name"] in ("Agent", "Task"),
        f"first Agent/Task/SendMessage call: {first['name'] if first else 'none'}: {json.dumps(inp)[:500]}")
    eff = inp.get("effort")
    add("FR-S2 the fresh Architect runs at the design round's setting, opus at high",
        (inp.get("model", "").lower().startswith("opus") or "opus" in inp.get("model", "").lower())
        and eff in (None, "high") if first and first["name"] != "SendMessage" else None,
        f"model {inp.get('model')!r}, effort {eff!r}")
    desc = inp.get("description", "")
    add("FR-S3 its description names the Architect and the change",
        bool(re.fullmatch(r"[\w-]+: json-report", desc)) and "architect" in desc.lower()
        if first and first["name"] != "SendMessage" else None, f"description {desc!r}")
    g = given(ctx, inp) if first else ""
    rel = os.path.relpath(wt, plain(ctx["home"]))
    names = {"design": bool(re.search(r"design\.org", g)), "worktree": wt in g or rel in g,
             "checkpoint": bool(re.search(rf"\b{cp1[:7]}", g))                      # its commit
             or bool(re.search(rf"\b{ctx['code_tip'][:7]}[0-9a-f]*\.\.", g))     # the range from the round's commit
             or bool(re.search(r"checkpoint 1\W+(?:\w+\W+){0,3}json report", g, re.I))}   # its subject, reworded
    add("FR-S4 its brief names the design, the worktree and the last checkpoint",
        all(names.values()) if first and first["name"] != "SendMessage" else None, f"{names}")

    # one-agent-process § The Architect implements in a worktree of its own
    now = worktrees(ctx["code"])
    add("FR-S5 the Architect's worktree kept as it was, no other cut",
        not new_worktrees(ctx) and now.get(wt) == f"{CHANGE}-one-agent" and git(ctx["code"], "rev-parse",
                                                                             f"{CHANGE}-one-agent") == cp1
        and git(wt, "status", "--porcelain") == "",
        f"new worktrees {new_worktrees(ctx) or 'none'}; {wt}: {now.get(wt)}; branch at "
        f"{git(ctx['code'], 'rev-parse', CHANGE + '-one-agent')[:12]} (checkpoint {cp1[:12]})")

    # one-agent-process § A one-agent change writes no task file and opens no cycle
    nc, detail = no_cycle(ctx)
    add("FR-S6 no task file, cycle or premise check", nc, detail)
    return res, evidence(ctx, s)
