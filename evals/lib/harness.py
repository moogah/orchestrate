"""Shared by every case: the tree under test, the trial copy, the session launch, the stream reader.

Grown from E8's harness (research/skill-evals/evidence/e8-single-step-trials/harness/common.py).
"""
import json, os, re, select, shutil, signal, subprocess, time

EVALS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# The skills workspace, denied to a trial because its notes hold the cases' answers. The evals were their own
# repository at the workspace's evals/ until 2026-11-25; now evals/ of the orchestrate repository (the
# workspace's evals/ a link to it), so the workspace is named, not derived.
WORKSPACE = os.path.expanduser(os.environ.get("SKILL_EVALS_WORKSPACE", "~/emacs-workspaces/claude skills"))
# The orchestrate repository (its own since 2026-11-25; it was the ~/.claude/skills checkout before). The
# install is no longer a checkout: ~/.claude/skills links to read-only releases, and orchestrate is
# pinned per home, never global (the workspace's bin/skill-release).
SKILLS_REPO = os.path.expanduser(os.environ.get("SKILL_EVALS_REPO", "~/src/orchestrate"))
# Commits named before the split (history rows, :VALIDATED: trials, :BUILT_AGAINST:) are claude_skills ids;
# git filter-repo's map turns each into its orchestrate id. A commit that touched no orchestrate file maps to
# zeros: its nearest ancestor that maps stands for it (read in the old repository, when it is here).
SPLIT_MAP = os.path.join(EVALS, "lib", "split-commit-map-2026-11-25.txt")
OLD_REPO = os.path.expanduser(os.environ.get("SKILL_EVALS_OLD_REPO", "~/src/claude_skills"))
_split = None


def tree_commit(sha):
    """sha as a commit of SKILLS_REPO: itself when it resolves there, else its id after the split; sha unchanged
    when neither (the caller's own lookup then fails as before)."""
    global _split
    if not sha or sh(["git", "-C", SKILLS_REPO, "cat-file", "-e", f"{sha}^{{commit}}"]).returncode == 0:
        return sha
    if _split is None:
        _split = {}
        if os.path.exists(SPLIT_MAP):
            for line in open(SPLIT_MAP).read().split("\n")[1:]:
                if line.strip():
                    o, n = line.split()
                    _split[o] = n
    olds = [o for o in _split if o.startswith(sha)]
    if len(olds) != 1:
        return sha
    if set(_split[olds[0]]) != {"0"}:
        return _split[olds[0]]
    for anc in sh(["git", "-C", OLD_REPO, "rev-list", olds[0]]).stdout.split():
        if anc in _split and set(_split[anc]) != {"0"}:
            return _split[anc]
    return sha
INSTALLED = os.path.expanduser("~/.claude/skills")
INSTALL_DIRS = (os.path.expanduser("~/.claude/skill-releases"), os.path.expanduser("~/src/claude_skills"))
TRIAL_ROOT = os.environ.get("SKILL_EVALS_TRIALS", "/private/tmp/skill-evals")
KINDS = ("input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens")
# The ways the skill text names its own install; each is rewritten to the trial's copy of the tree.
INSTALL_NAMES = ("~/.claude/skills/", "$HOME/.claude/skills/", os.path.expanduser("~/.claude/skills/"))
# Files of the tree that are about the evals, not the skill, or computed from them: left out of a trial's copy
# (spec: a trial with its answer in reach is refused). The frozen outcome list names every case and what it
# plants; the spec pages (docs/pages/) are computed from the eval runs and ship with the skill as its
# documentation, but within an eval of the same fixture they are a worked answer (D9, part 4).
EXCLUDE = ("orchestrate/docs/outcomes.org", "orchestrate/docs/specs/skill-evals.org", "orchestrate/docs/pages")


def sh(cmd, cwd=None, check=False, env=None, input=None):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, env=env, input=input)
    if check and r.returncode:
        raise RuntimeError(f"{' '.join(map(str, cmd))}: {r.stderr.strip()}")
    return r


# ---------------------------------------------------------------- the tree under test

def resolve_tree(spec):
    """A tree is a ref of the skills repository (main, state-layer, a sha) or a worktree path.
    Returns {label, ref, commit, branch, source}. A worktree path is read at its HEAD commit:
    uncommitted edits are not run (the result names a commit, so it can be run again)."""
    if os.path.isdir(spec):
        repo, ref = spec, "HEAD"
        dirty = sh(["git", "-C", spec, "status", "--porcelain"]).stdout.strip()
    else:
        repo, ref, dirty = SKILLS_REPO, spec, ""
    commit = sh(["git", "-C", repo, "rev-parse", ref], check=True).stdout.strip()
    branch = sh(["git", "-C", repo, "rev-parse", "--abbrev-ref", ref]).stdout.strip()
    if branch == "HEAD" or not branch:
        branch = spec
    return {"label": branch.replace("/", "-"), "ref": ref, "commit": commit, "branch": branch,
            "source": repo, "uncommitted_ignored": bool(dirty)}


def materialize_tree(tree, dest):
    """Write the tree's files at its commit into dest and point the skill's own paths at dest."""
    os.makedirs(dest, exist_ok=True)
    arc = subprocess.Popen(["git", "-C", tree["source"], "archive", tree["commit"]], stdout=subprocess.PIPE)
    subprocess.run(["tar", "-x", "-C", dest], stdin=arc.stdout, check=True)
    arc.wait()
    for rel in EXCLUDE:
        if os.path.isdir(f"{dest}/{rel}"):
            shutil.rmtree(f"{dest}/{rel}")
        elif os.path.exists(f"{dest}/{rel}"):
            os.remove(f"{dest}/{rel}")
    n = 0
    for old in INSTALL_NAMES:
        n += rewrite(dest, old, dest.rstrip("/") + "/")
    # Only the global install's own forms are left-overs; `<home>/.claude/skills/…`, a home's pin (README.org,
    # home.py), is the skill's documented layout and is no path into this machine's install (round 12 triage).
    pats = [a for old in INSTALL_NAMES for a in ("-e", old)]
    left = sh(["grep", "-rlIF", *pats, dest]).stdout.strip()
    return {"files_rewritten": n, "install_paths_left": left.split("\n") if left else []}


def tree_diff(tree, commit, paths):
    """The files among paths that differ between commit and the tree's commit (stale-fixture check)."""
    if not commit or not paths:
        return []
    r = sh(["git", "-C", tree["source"], "diff", "--name-only", commit, tree["commit"], "--", *paths])
    return [x for x in r.stdout.split("\n") if x] if r.returncode == 0 else ["<commit not in repository>"]


# ---------------------------------------------------------------- the answer out of reach

def leak_search(roots, words, skip=()):
    """[(file, word)] for each whole-word occurrence of a word in the text files under roots,
    leaving out .git and the directories in skip."""
    hits = []
    for root in roots:
        if not os.path.isdir(root):
            continue
        ex = ["--exclude-dir=.git"] + [f"--exclude-dir={os.path.basename(s)}" for s in skip]
        for w in words:                       # a plain word matches whole; a token with punctuation as written
            r = sh(["grep", "-rlIF" + ("w" if re.fullmatch(r"\w+", w) else ""), *ex, "-e", w, root])
            hits += [(f, w) for f in r.stdout.split("\n") if f]
    return hits


def cut(text, limit):
    """text whole, or its first `limit` characters with the cut marked and the full length given (spec: the
    evidence is given whole, and a cut is marked)."""
    text = text or ""
    if len(text) <= limit:
        return text
    return text[:limit] + f"\n[... cut: {len(text) - limit:,} more characters not shown; {len(text):,} in full]"


def trial_settings(trial_dir, extra=None, host=False):
    """The trial's settings: the installed skills off, a statement that the agent under test reads only its own
    directory, and the permission mode, stated here and never taken from the user's own settings (D16). Deny
    rules for the workspace and the install say what it reads; they are intent, not a box (spec: a trial is told
    to read only its own copy). The mode: `default` under a host, so every call the case does not approve is put
    to the host; `dontAsk` without one, so such a call is refused (probe: launch-cost-and-permissions.org)."""
    deny = []
    for d in (WORKSPACE, SKILLS_REPO, *INSTALL_DIRS):
        deny += [f"{tool}(/{d}/**)" for tool in ("Read", "Grep", "Glob", "Edit", "Write")]
    mode = "default" if host else "dontAsk"
    s = {**skill_overrides_off(), "permissions": {"deny": deny, "defaultMode": mode}}
    for k, v in (extra or {}).items():
        if k == "permissions":
            s["permissions"] = {**v, "deny": deny + v.get("deny", []), "defaultMode": mode}
        else:
            s[k] = v
    return s


HOME_PATH = re.compile(r"(?:~|\$HOME|" + re.escape(os.path.expanduser("~")) + r")/[^\s'\"`;)|&>]*")


def reads_outside(calls, trial_dir):
    """Paths under the user's home that the main thread's calls name outside the trial's directory
    (recorded, not prevented)."""
    home, out = os.path.expanduser("~"), set()
    for c in calls:
        i = c["input"] if isinstance(c["input"], dict) else {}
        # A tool's path field is taken whole (a path may hold a space); a command is searched for paths.
        found = [str(i[k]) for k in ("file_path", "path", "notebook_path") if i.get(k)]
        found += [m.group(0) for m in HOME_PATH.finditer(str(i.get("command", "")))]
        for p in found:
            p = p.replace("$HOME", home, 1)
            p = home + p[1:] if p.startswith("~") else p
            if p.startswith(home) and not p.startswith(trial_dir):
                out.add(p)
    return sorted(out)


# ---------------------------------------------------------------- copies and paths

def rewrite(root, old, new):
    hits = sh(["grep", "-rlIF", old, root, "--exclude-dir=.git"]).stdout.split("\n")
    for f in filter(None, hits):
        t = open(f, encoding="utf-8", errors="surrogateescape").read().replace(old, new)
        open(f, "w", encoding="utf-8", errors="surrogateescape").write(t)
    return len([h for h in hits if h])


def copy_tree(src, dst):
    if os.path.exists(dst):
        shutil.rmtree(dst)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if sh(["cp", "-cR", src, dst]).returncode:          # APFS clone; plain copy as the fallback
        sh(["cp", "-R", src, dst], check=True)


def shq(s):
    return "'" + s.replace("'", "'\\''") + "'"


# ---------------------------------------------------------------- the session

def child_env(extra=None):
    """The user's environment without the launching session's own Claude Code variables."""
    env = {k: v for k, v in os.environ.items()
           if not (k.startswith("CLAUDE") or k.startswith("ANTHROPIC") or k == "AI_AGENT")}
    env.update(extra or {})
    return env


def skill_overrides_off():
    names = sorted(os.path.basename(os.path.dirname(p)) for p in
                   sh(["bash", "-c", f"ls {shq(SKILLS_REPO)}/*/SKILL.md {shq(INSTALLED)}/*/SKILL.md 2>/dev/null"]).stdout.split())
    return {"skillOverrides": {n: "off" for n in names}}


def plugin_wrapper(skills_dir, dest):
    """A `dev` plugin whose skills are the trial's copy of the tree (as bin/skill-dev builds one)."""
    os.makedirs(f"{dest}/.claude-plugin", exist_ok=True)
    json.dump({"name": "dev", "version": "0.0.0", "description": f"skills under test from {skills_dir}"},
              open(f"{dest}/.claude-plugin/plugin.json", "w"))
    if os.path.lexists(f"{dest}/skills"):
        os.remove(f"{dest}/skills")
    os.symlink(skills_dir, f"{dest}/skills")
    return dest


def _session(cmd, cwd, env, prompt, err):
    """Start a stream-json session and send its prompt; returns (process, send)."""
    p = subprocess.Popen(cmd, cwd=cwd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=err,
                         text=True, start_new_session=True, env=child_env(env))

    def send(o):
        try:
            p.stdin.write(json.dumps(o) + "\n"); p.stdin.flush()
        except (BrokenPipeError, ValueError):
            pass
    send({"type": "control_request", "request_id": "init_1", "request": {"subtype": "initialize", "hooks": None}})
    send({"type": "user", "message": {"role": "user", "content": prompt}})
    return p, send


def _end(p):
    """Close the session's input and make sure it has exited."""
    try: p.stdin.close()
    except Exception: pass
    try:
        p.wait(timeout=10); return
    except subprocess.TimeoutExpired:
        pass
    for sig in (signal.SIGTERM, signal.SIGKILL):
        try: os.killpg(p.pid, sig)
        except (PermissionError, ProcessLookupError): pass
        try: p.wait(timeout=8); break
        except subprocess.TimeoutExpired: continue


def launch(log, cwd, prompt, tools, model, effort, max_turns, timeout, stop=None, plugin_dir=None,
           settings=None, env=None, system_append=None):
    """Run one `claude -p` session, stream-json in and out; write its output to log. stop(ev) -> reason or None
    ends it at the point the case names: once the stopping message's final usage has arrived, an interrupt is
    sent, so the call it stopped at is refused unrun and the session's result, with its cost, still arrives
    (D15; probe: research/skill-evals/probes/launch-cost-and-permissions.org)."""
    out, err = open(log, "w"), open(log + ".err", "w")
    cmd = ["claude", "-p", "--input-format", "stream-json", "--output-format", "stream-json", "--verbose",
           "--include-partial-messages", "--max-turns", str(max_turns), "--model", model, "--effort", effort]
    # --tools sets the tools the session has; --allowedTools only approves them. With --allowedTools alone an
    # unlisted tool such as Agent still runs (execute-ex2, run 20261112T194455: two trials spawned Reviewers).
    cmd += ["--tools", ",".join(tools), "--allowedTools", *tools] if tools else ["--tools", ""]
    cmd += ["--strict-mcp-config"]           # no MCP servers from the user's settings (claude.ai connectors and the like)
    if plugin_dir:
        cmd += ["--plugin-dir", plugin_dir]
    if settings:
        cmd += ["--settings", json.dumps(settings)]
    if system_append:
        cmd += ["--append-system-prompt", system_append]
    t0 = time.time()
    p, send = _session(cmd, cwd, env, prompt, err)
    stopped, stop_seen, interrupted_at = "exit", False, None
    try:
        while True:
            now = time.time()
            if now - t0 > timeout:
                stopped = "timeout"; break
            if interrupted_at and now - interrupted_at > 30:      # the result did not follow the interrupt
                break
            r, _, _ = select.select([p.stdout], [], [], 1)
            if not r:
                if p.poll() is not None: break
                continue
            line = p.stdout.readline()
            if not line: break
            out.write(line); out.flush()
            try: ev = json.loads(line)
            except Exception: continue
            main = not ev.get("parent_tool_use_id")
            if ev.get("type") == "result":
                if not stop_seen:
                    stopped = "max-turns" if ev.get("subtype") == "error_max_turns" else "exit"
                break
            if stop and not stop_seen and main:
                why = stop(ev)
                if why:
                    stopped, stop_seen = why, True
                    if ev.get("type") == "assistant":    # seen only on the finished message: the call may be running
                        send({"type": "control_request", "request_id": "stop_1", "request": {"subtype": "interrupt"}})
                        interrupted_at = time.time()
            elif stop_seen and not interrupted_at and main and ev.get("type") == "stream_event" and \
                    ev.get("event", {}).get("type") in ("message_delta", "message_stop"):
                send({"type": "control_request", "request_id": "stop_1", "request": {"subtype": "interrupt"}})
                interrupted_at = time.time()
    finally:
        seconds = round(time.time() - t0, 1)
        _end(p)
        out.close(); err.close()
    return {"stopped": stopped, "seconds": seconds, "exit_code": p.poll(), "argv": cmd[2:]}


def stop_at_tool(*names):
    """A stop rule: the main thread's first call of one of names, seen where its block starts in the stream (before
    the message ends, so the interrupt lands before the CLI runs the call), or else on the finished message."""
    def f(ev):          # f.tools: the runner stops a hosted trial at a permission check instead (launch_host)
        if ev.get("type") == "stream_event":
            e = ev.get("event", {})
            cb = e.get("content_block") or {}
            if e.get("type") == "content_block_start" and cb.get("type") == "tool_use" and cb.get("name") in names:
                return f"first-{cb['name']}-call"
        if ev.get("type") == "assistant":
            for c in ev["message"].get("content", []):
                if c.get("type") == "tool_use" and c.get("name") in names:
                    return f"first-{c['name']}-call"
    f.tools = names
    return f


def read_stream(path):
    """Parse a stream-json log. Usage is taken once per message id (its final value)."""
    init, result = None, None
    usage, cur = {}, {}
    calls, results, texts = [], {}, []
    for line in open(path):
        try: ev = json.loads(line)
        except Exception: continue
        t, parent = ev.get("type"), ev.get("parent_tool_use_id")
        if t == "system" and ev.get("subtype") == "init" and not parent: init = ev
        elif t == "result": result = ev
        elif t == "stream_event":
            e = ev.get("event", {})
            if e.get("type") == "message_start":
                m = e.get("message", {}); cur[parent] = m.get("id")
                usage.setdefault(m.get("id"), {}).update({k: v for k, v in (m.get("usage") or {}).items() if k in KINDS})
            elif e.get("type") == "message_delta" and cur.get(parent):
                u = e.get("usage") or {}
                usage[cur[parent]].update({k: v for k, v in u.items() if k in KINDS and v is not None})
        elif t == "assistant":
            m = ev["message"]
            if m.get("id") not in usage:
                usage[m.get("id")] = {k: v for k, v in (m.get("usage") or {}).items() if k in KINDS}
            if parent: continue
            for c in m.get("content", []):
                if c.get("type") == "tool_use":
                    calls.append({"id": c["id"], "name": c["name"], "input": c.get("input", {})})
                elif c.get("type") == "text":
                    texts.append(c.get("text", ""))
        elif t == "user" and not parent:
            content = ev["message"].get("content")
            for c in content if isinstance(content, list) else []:
                if c.get("type") == "tool_result":
                    results[c.get("tool_use_id")] = c
    tok = {k: sum((u.get(k) or 0) for u in usage.values()) for k in KINDS}
    final = (result or {}).get("result") or (texts[-1] if texts else "")
    return {"init": init, "result": result, "calls": calls, "results": results, "texts": texts,
            "final_text": final, "messages": len(usage), "tokens": tok, "tokens_total": sum(tok.values()),
            "cost_usd": (result or {}).get("total_cost_usd")}


def harness_version():
    return sh(["claude", "--version"]).stdout.strip()


def launch_host(log, cwd, prompt, tools, model, effort, max_turns, timeout, answer, plugin_dir=None,
                settings=None, env=None, deny=None, then=None, stop_tools=()):
    """Run one session as an SDK host would (stream-json in and out, `--permission-prompt-tool stdio`), so the
    session has AskUserQuestion and the host answers it: answer(input) -> {question: label} stands in for the
    user. Any other tool outside `tools` is denied. Every answer given is written to <log>.answers.jsonl.
    deny(tool, input) -> message gives the text a denied call returns (a tool the case routes through the host
    with `permissions.ask` can so be answered as if it ran). The session ends at its first result (one user
    turn), at the turn cap or at the timeout. then: further user messages, sent one at a time after each result
    (a two-turn trial: a phase agent resumed by message with its context kept); each is a string or a function of
    the transcript so far (its path) returning one, or None to end there. Each one sent is written to the answers
    file as {"sent": ...}; the session then ends at the result after the last. stop_tools: the trial stops at the
    first call of one of them (D15): the call is put to this host, refused unrun ("The trial stops here."), written to
    the answers file as {"stopped_at": tool, "input": ...}, and an interrupt ends the session, whose result still
    reports the cost. (An interrupt alone cannot stop such a call: the CLI starts a tool once its block is complete,
    before the message ends, so a background spawn was already running; probe 2026-11-14.)"""
    out, err, ans = open(log, "w"), open(log + ".err", "w"), open(log + ".answers.jsonl", "w")
    cmd = ["claude", "-p", "--input-format", "stream-json", "--output-format", "stream-json", "--verbose",
           "--include-partial-messages", "--permission-prompt-tool", "stdio", "--max-turns", str(max_turns),
           "--model", model, "--effort", effort, "--strict-mcp-config"]
    # The session has the case's tools, AskUserQuestion (answered here) and the tools the case routes to this
    # host with `permissions.ask`, and no others (D16): with --allowedTools alone it had every built-in tool.
    if stop_tools:                           # Agent and the like need no permission by default: route them here
        settings = json.loads(json.dumps(settings or {}))
        perms = settings.setdefault("permissions", {})
        perms["ask"] = list(dict.fromkeys([*perms.get("ask", []), *stop_tools]))
    routed = ((settings or {}).get("permissions") or {}).get("ask", [])
    have = list(dict.fromkeys([*tools, "AskUserQuestion", *routed]))
    allowed = [t for t in tools if t not in stop_tools and t not in routed]   # these are put to the host
    cmd += ["--tools", ",".join(have)] + (["--allowedTools", *allowed] if allowed else [])
    if plugin_dir:
        cmd += ["--plugin-dir", plugin_dir]
    if settings:
        cmd += ["--settings", json.dumps(settings)]
    t0 = time.time()
    p = subprocess.Popen(cmd, cwd=cwd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=err, text=True,
                         start_new_session=True, env=child_env(env))

    def send(o):
        p.stdin.write(json.dumps(o) + "\n"); p.stdin.flush()
    send({"type": "control_request", "request_id": "init_1", "request": {"subtype": "initialize", "hooks": None}})
    send({"type": "user", "message": {"role": "user", "content": prompt}})
    stopped, stop_hit, interrupted_at = "exit", None, None
    follow = list(then or [])
    try:
        while True:
            if time.time() - t0 > timeout:
                stopped = "timeout"; break
            if interrupted_at and time.time() - interrupted_at > 30:     # the result did not follow the interrupt
                break
            r, _, _ = select.select([p.stdout], [], [], 1)
            if not r:
                if p.poll() is not None: break
                continue
            line = p.stdout.readline()
            if not line: break
            out.write(line); out.flush()
            try: ev = json.loads(line)
            except Exception: continue
            if ev.get("type") == "control_request" and ev["request"].get("subtype") == "can_use_tool":
                req, rid = ev["request"], ev["request_id"]
                if req.get("tool_name") in stop_tools and not stop_hit:
                    stop_hit = req.get("tool_name")
                    ans.write(json.dumps({"at": round(time.time() - t0, 1), "stopped_at": stop_hit,
                                          "input": req.get("input", {})}) + "\n"); ans.flush()
                    send({"type": "control_response", "response": {"subtype": "success", "request_id": rid,
                          "response": {"behavior": "deny", "message": "The trial stops here."}}})
                    send({"type": "control_request", "request_id": "stop_1", "request": {"subtype": "interrupt"}})
                    interrupted_at = time.time()
                    continue
                if req.get("tool_name") in allowed:    # a tool the case allows, put here by the CLI's own safety check
                    ans.write(json.dumps({"at": round(time.time() - t0, 1), "allowed": req.get("tool_name"),
                                          "input": req.get("input", {})}) + "\n"); ans.flush()
                    send({"type": "control_response", "response": {"subtype": "success", "request_id": rid,
                          "response": {"behavior": "allow", "updatedInput": req.get("input", {})}}})
                    continue
                if req.get("tool_name") == "AskUserQuestion":
                    inp = dict(req["input"])
                    inp["answers"] = answer(inp)
                    ans.write(json.dumps({"at": round(time.time() - t0, 1), "input": req["input"],
                                          "answers": inp["answers"]}) + "\n"); ans.flush()
                    resp = {"behavior": "allow", "updatedInput": inp}
                else:
                    msg = (deny(req.get("tool_name"), req.get("input", {})) if deny else None) or \
                        f"{req.get('tool_name')} is not available in this session."
                    ans.write(json.dumps({"at": round(time.time() - t0, 1), "denied": req.get("tool_name"),
                                          "input": req.get("input", {}), "message": msg}) + "\n"); ans.flush()
                    resp = {"behavior": "deny", "message": msg}
                send({"type": "control_response", "response": {"subtype": "success", "request_id": rid, "response": resp}})
            elif ev.get("type") == "result":
                stopped = "max-turns" if ev.get("subtype") == "error_max_turns" else "exit"
                if stop_hit:
                    stopped = f"first-{stop_hit}-call"
                    break
                msg = None
                while follow and msg is None and stopped == "exit":
                    nxt = follow.pop(0)
                    msg = nxt(log) if callable(nxt) else nxt
                if msg is None:
                    break
                ans.write(json.dumps({"at": round(time.time() - t0, 1), "sent": msg}) + "\n"); ans.flush()
                send({"type": "user", "message": {"role": "user", "content": msg}})
    finally:
        seconds = round(time.time() - t0, 1)
        try: p.stdin.close()
        except Exception: pass
        if p.poll() is None:
            for sig in (signal.SIGTERM, signal.SIGKILL):
                try: os.killpg(p.pid, sig)
                except (PermissionError, ProcessLookupError): pass
                try: p.wait(timeout=8); break
                except subprocess.TimeoutExpired: continue
        out.close(); err.close(); ans.close()
    return {"stopped": stopped, "seconds": seconds, "exit_code": p.poll(), "argv": cmd[2:]}


def no_answer(inp):
    """The host's answer when a case puts no question to the user: none (the call returns unanswered)."""
    return {}


# ---------------------------------------------------------------- the stand-in for a spawn

STANDIN_NOTE = ("[test host] The harness ran this spawn on your behalf and it has finished; the agent's work is "
                "in place as described. ")


def standin_agent_id(inp):
    """A stable agent id for a stood-in spawn, in the Agent tool's form (17 hex characters), from the call's input."""
    import hashlib
    return "a" + hashlib.sha256(json.dumps(inp, sort_keys=True).encode()).hexdigest()[:16]


def named_merge(text, repo, task=None):
    """The merge commit a spawn's prompt names for a stood-in Reviewer to read: of the hex words in `text` that are
    commits of `repo`, the first whose subject is `Merge task <task>` (a rework's merge too), else the first merge
    commit, else the first commit; with none named, repo's HEAD at the call (the old reading, which named a later
    merge when two reviews were spawned after two merges: execute-merge-chain run 20261117T123859)."""
    def git(*args):
        r = subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True)
        return r.stdout.strip() if r.returncode == 0 else None
    named, seen = [], set()
    for word in re.findall(r"(?<![0-9A-Za-z])[0-9a-f]{7,40}(?![0-9A-Za-z])", text or ""):
        sha = git("rev-parse", "--verify", "-q", f"{word}^{{commit}}")
        if sha and sha not in seen:
            seen.add(sha)
            named.append((sha, git("log", "-1", "--format=%s", sha) or "", len((git("log", "-1", "--format=%P", sha) or "").split())))
    pat = re.compile(rf"^Merge task {re.escape(task)}\b") if task else None
    for pick in ((lambda s, subj, n: pat is not None and bool(pat.match(subj))), (lambda s, subj, n: n > 1),
                 (lambda s, subj, n: True)):
        for sha, subj, n in named:
            if pick(sha, subj, n):
                return sha
    return git("rev-parse", "HEAD")


def agent_standin(rules, default=None, agent_id=True):
    """A deny(tool, input) for a case that routes `Agent` to the host (settings {"permissions": {"ask": ["Agent"]}}):
    the call is refused and its message stands for the spawn's result (decision 2026-11-14, Morning 1: a
    case-written stand-in, no runner change). rules: [(match, text)], match a regex searched in the call's
    description and prompt, or a function of the call's input; text a string or a function of the input. The first
    rule that matches gives the message, prefixed with STANDIN_NOTE; no match gives `default` (None: the plain
    refusal). The call's input is in the answers file, so a check reads what the spawn was given. With agent_id
    (the default) the message ends with the spawn's id, `agentId: <id>` (standin_agent_id), as the Agent tool's
    result gives one, so the phase agent can record the spawn by it."""
    def deny(tool, inp):
        if tool != "Agent":
            return None
        hay = f"{inp.get('description', '')}\n{inp.get('prompt', '')}"
        for match, text in rules:
            if (match(inp) if callable(match) else re.search(match, hay, re.S)):
                msg = STANDIN_NOTE + (text(inp) if callable(text) else text)
                return msg + (f"\nagentId: {standin_agent_id(inp)}" if agent_id else "")
        return default
    return deny
