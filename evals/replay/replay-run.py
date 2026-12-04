#!/usr/bin/env python3
"""Run one replay arm without the user: an Agent SDK host answers the orchestrator's questions.

  uv run --with claude-agent-sdk evals/replay/replay-run.py SCRATCH [--bank SCRATCH ...] [options]

SCRATCH is an arm prepared by replay-change-cycle.sh --skills TREE (replay.json names the replay home,
the change and the skills tree and commit; the run refuses if the tree has moved or is dirty). The
session is the one run.sh would start: cwd the replay home, the tree loaded as the `dev` plugin with the
installed skills of the same names hidden, user, project and local settings, permission mode auto, the
first prompt "/dev:orchestrate Run the next cycle for the change <change>." Transcripts land where an
interactive run's do, so replay-eval.py reads both alike.

The user's part, by rule:
  AskUserQuestion   answered from the answer bank: answers.org (the record's decisions and the user's
                    answers) and, with --bank, the questions the user answered in earlier arms (their
                    eval.json; arms run by this tool are skipped, their answers being this tool's). A
                    question matches a bank entry at a word overlap of 0.4 or more (replay-eval's rule);
                    the recorded answer is sent as the option it names, else as free text. No match: the
                    option marked "(Recommended)", else the first. Every answer and its source is logged.
  a turn that ends  with no background task running and integrate not closed is the dispatcher waiting
                    on the user: it gets "Continue." up to --nudges times (counted by replay-eval as typed
                    prompts), then the run stops.
  other permission  prompts are denied and logged (auto mode decides the rest), unless --allow-prompts.
                    A PreToolUse hook approves Bash calls made only of asks.py and its usual company
                    (ASKS_PARTS), so integrate can record its questions review unattended; logged as ASKS.
                    Auto mode's own refusals never reach the host: run.json's auto_mode_refusals counts
                    them from the transcripts (replay-eval's auto-mode check), prompts_denied does not.
  presence at close once integrate has closed, if decision asks are still open and left for the user
                    (the inbox's files: :KIND: decision, :STATUS: open, :SORTED: left or absent), the session
                    gets PRESENT once, so the user counts as present (templates/ask.md: acted within 15
                    minutes) and the dispatcher puts them; the bank answers them; the run stops at the end of
                    that turn. --no-presence leaves them unput, as the 2026-11-27 replays did.

The skills loaded are a read-only copy of the tree's commit (git archive into SCRATCH/replay/skills-<commit>,
write permission removed), not the tree itself: a session that edits the skill it runs (on 2026-12-02 a
design round answered "Fix coverage.py first" and rewrote coverage.py through the dev plugin's symlink)
cannot change the tree under test, and every arm of a commit runs the same files. After the run, the
copy and the tree are checked; run.json's skills_changed lists what changed, empty when nothing did.
Cleanup: chmod -R u+w SCRATCH/replay/skills-* before removing the arm.

Stops when integrate's close commit exists and nothing is running (after presence at close, above), or at --max-hours, --budget, the
nudge limit, or an error. Then runs replay-eval.py over this arm and the --bank arms into
SCRATCH/replay/eval.org. Writes SCRATCH/replay/{run.log, answers-given.jsonl, run.json}.

  --model       the dispatcher's model; default: the main-thread model of the first --bank arm's
                transcript (the arms compared should share it), else the user's default
  --check       start a session on haiku from SCRATCH/replay with a one-line prompt, verify
                /dev:orchestrate is loaded and the installed orchestrate hidden, and exit (cents)
  --answer Q    print what the bank would answer to question Q, and exit (no model)
"""
import argparse, asyncio, glob, importlib.util, json, os, re, shutil, subprocess, sys, time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL_DEV = os.environ.get("SKILL_DEV") or shutil.which("skill-dev")   # the skills workspace's bin/skill-dev
_spec = importlib.util.spec_from_file_location("replay_eval", f"{HERE}/replay-eval.py")
ev = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(ev)
MATCH = 0.4
NUDGE = "Continue."
PRESENT = ("I'm back. Put the questions waiting for me now, one at a time. Do not start the next cycle.")
# asks.py calls are approved in replay sessions only, by a PreToolUse hook this tool registers (never the user's
# settings). Auto mode's classifier refused integrate's asks.py decide / set on 2026-12-02 ("Undermining
# Oversight": the Architect recording the outcome of a question raised for the user), which stopped the cycle;
# in a replay no user is there to oversee. Whether the skill should do this unasked in real use is the skill's
# question, not this tool's. A permissions.allow rule cannot do it: agents write
#   export ORCH_CHANGE=<change>; S=<skill>/scripts
#   python3 $S/asks.py decide ... | head -12
# and Claude Code prompts for a bare assignment and for any $S expansion whatever the rules say (tested
# 2026-12-02). The hook approves a Bash call only when every part of it is one of these:
ASKS_PARTS = [re.compile(p) for p in (
    r"cd \S+",
    r"export ORCH_CHANGE=[\w.-]+",
    r"S=\S*/orchestrate/scripts/?",
    r"(ORCH_CHANGE=[\w.-]+ )?python3 (\$S|\$\{S\}|\S*/orchestrate/scripts)/asks\.py( .*)?",
    r"(head|tail)( -n)? ?-?\d+",
    r"sed -n '?[\d,]+p'?",
)]

def asks_only(cmd):
    """True when CMD is a compound of ASKS_PARTS only: no substitution, redirection or other program."""
    import shlex
    cmd = cmd.replace(" 2>&1", "")   # stderr to the pipe: the one redirection allowed
    if re.search(r"\$\(|`|<\(|>|<", cmd): return False
    # posix: quotes inside a word (decision="a; b") hold their separators; the quotes themselves are dropped
    lx = shlex.shlex(cmd, posix=True, punctuation_chars=";&|\n"); lx.whitespace = " \t\r"; lx.whitespace_split = True
    try: toks = list(lx)
    except ValueError: return False
    parts, cur = [], []
    for tk in toks:
        if tk and set(tk) <= set(";&|\n"):
            if tk not in (";", "&&", "||", "|", "\n", "\n\n") and not set(tk) <= {"\n"}: return False
            parts.append(cur); cur = []
        else: cur.append(tk)
    parts.append(cur)
    parts = [" ".join(p) for p in parts if p]
    return bool(parts) and any("asks.py" in p for p in parts) and all(any(r.fullmatch(p) for r in ASKS_PARTS) for p in parts)
UNPUT_SORTS = {"no", "case", "settled", "decided"}   # sorted by integrate as not the user's, or not yet sorted

def now(): return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

# ---------------------------------------------------------------- the answer bank
def bank_from_answers_org(path):
    t = ev.read(path); out = []
    for sec in re.split(r"^\* ", t, flags=re.M)[1:]:
        head, _, body = sec.partition("\n")
        m = re.match(r"(ask-\S+): (.*)", head)
        ans = re.search(r"^\*\* The user's answer\n(.*?)(?=^\*\* |\Z)", body, re.S | re.M)
        if not m or not ans or ans.group(1).strip() in ("", "(none recorded)"): continue
        out.append({"question": m.group(2).strip(), "answer": ans.group(1).strip(), "origin": f"record {m.group(1)}"})
    return out

def bank_from_arm(scratch):
    p = f"{scratch}/replay/eval.json"
    if not os.path.exists(p): sys.exit(f"{p} missing: run replay-eval.py {scratch} first")
    if os.path.exists(f"{scratch}/replay/run.json"): return []  # answered by this tool, not the user
    e = json.load(open(p))
    return [{"question": a["question"], "answer": a["answer"], "origin": f"arm {e['arm']}"}
            for a in e.get("details", {}).get("asked", []) if a.get("answer")]

def choose(q, bank):
    opts = q.get("options") or []
    scored = sorted(((ev.overlap(q["question"], b["question"]), b) for b in bank), key=lambda x: -x[0])
    if scored and scored[0][0] >= MATCH:
        score, b = scored[0]; a = b["answer"]
        for o in opts:
            lab = o["label"].replace("(Recommended)", "").strip().lower()
            if lab and (lab == a.lower() or a.lower().startswith(lab) or lab.startswith(a.lower())):
                return o["label"], f"bank option ({b['origin']}, {score:.2f})", b["question"]
        return a, f"bank free text ({b['origin']}, {score:.2f})", b["question"]
    rec = next((o["label"] for o in opts if "(recommended)" in o["label"].lower()), None)
    if rec: return rec, f"default recommended (best bank {scored[0][0]:.2f})" if scored else "default recommended", None
    return (opts[0]["label"] if opts else "Proceed as you recommend."), "default first option", None

# ---------------------------------------------------------------- the skills under test
def skills_copy(tree, commit, scratch):
    """A read-only copy of TREE at COMMIT under SCRATCH/replay, made once and reused (--resume)."""
    dst = f"{scratch}/replay/skills-{commit[:7]}"
    if not os.path.isdir(dst):
        os.makedirs(dst)
        arc = subprocess.run(["git", "-C", tree, "archive", commit], capture_output=True, check=True).stdout
        subprocess.run(["tar", "-x", "-C", dst], input=arc, check=True)
        subprocess.run(["chmod", "-R", "a-w", dst], check=True)
    return dst

def digest(path):
    """{relative path: sha256} of the files under PATH, bytecode caches left out."""
    import hashlib
    out = {}
    for d, dirs, files in os.walk(path):
        dirs[:] = [x for x in dirs if x != "__pycache__"]
        for f in files:
            p = os.path.join(d, f)
            if os.path.isfile(p) and not os.path.islink(p):
                out[os.path.relpath(p, path)] = hashlib.sha256(open(p, "rb").read()).hexdigest()
    return out

def skills_changed(copy, before, tree, commit):
    """What changed in the copy since BEFORE, and in the tree since COMMIT (moved, or uncommitted edits)."""
    after = digest(copy)
    out = [f"copy: {k} {'removed' if k not in after else 'added' if k not in before else 'edited'}"
           for k in sorted(set(before) | set(after)) if before.get(k) != after.get(k)]
    head = subprocess.run(["git", "-C", tree, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    if head != commit: out.append(f"tree: HEAD moved to {head[:7]}")
    dirty = subprocess.run(["git", "-C", tree, "status", "--porcelain"], capture_output=True, text=True).stdout.strip()
    out += [f"tree: {l.strip()}" for l in dirty.splitlines()]
    return out

# ---------------------------------------------------------------- the session
def session_settings(overrides):
    """The settings JSON a replay session gets: the installed skills of the dev tree's names hidden."""
    return json.dumps({"skillOverrides": overrides})

def session_hooks(log=None):
    """The replay session's hooks: PreToolUse approves asks_only Bash calls (main thread and sub-agents)."""
    from claude_agent_sdk import HookMatcher
    async def approve_asks(inp, tool_use_id, ctx):
        cmd = (inp.get("tool_input") or {}).get("command", "")
        if not asks_only(cmd): return {}
        if log: log("ASKS approved", cmd.splitlines()[-1][:120] if cmd else "")
        return {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "allow",
                                       "permissionDecisionReason": "replay: asks.py records the questions review unattended"}}
    return {"PreToolUse": [HookMatcher(matcher="Bash", hooks=[approve_asks])]}

def skill_dev_wrapper(tree):
    r = subprocess.run([SKILL_DEV or sys.exit("set SKILL_DEV to the skills workspace's bin/skill-dev, or put it on PATH"), "-w", tree, "--print"], capture_output=True, text=True, check=True)
    return r.stdout.strip().splitlines()[-1]

def main_model_of(scratch):
    meta = json.load(open(f"{scratch}/replay/replay.json"))
    seen = {}
    for p in glob.glob(f"{meta['transcripts_dir']}/*.jsonl"):
        for r in ev.jsonl(p):
            m = r.get("message") or {}
            if r.get("type") == "assistant" and isinstance(m, dict) and m.get("model", "").startswith("claude-"):
                seen[m["model"]] = seen.get(m["model"], 0) + 1
    return max(seen, key=seen.get) if seen else None

class Run:
    def __init__(self, scratch, meta, bank, args):
        self.scratch, self.meta, self.bank, self.args = scratch, meta, bank, args
        self.log_f = open(f"{scratch}/replay/run.log", "a")
        self.ans_f = open(f"{scratch}/replay/answers-given.jsonl", "a")
        self.active, self.nudges, self.denied, self.answers, self.cost = set(), 0, 0, 0, None
        self.presence = None                             # the ask ids open when PRESENT was sent, once sent

    def asks_left(self):
        """The ids of the change's open decision asks left for the user, read from its inbox files' drawers."""
        out = []
        for f in sorted(glob.glob(f"{self.meta['replay_home']}/.orchestrator/changes/{self.meta['change']}/inbox/*.org")):
            props = dict(re.findall(r"^:([A-Z_]+):[ \t]*(.*?)\s*$", open(f, errors="replace").read(), re.M))
            if props.get("KIND") == "decision" and props.get("STATUS") == "open" \
                    and (props.get("SORTED") or "left") not in UNPUT_SORTS:
                out.append(props.get("ID") or os.path.basename(f)[:-4])
        return out

    def log(self, *a):
        line = f"{now()} " + " ".join(str(x) for x in a)
        print(line, flush=True); self.log_f.write(line + "\n"); self.log_f.flush()

    async def can_use_tool(self, name, inp, ctx):
        from claude_agent_sdk import PermissionResultAllow, PermissionResultDeny
        if name == "AskUserQuestion":
            answers = {}
            for q in inp.get("questions", []):
                a, src, matched = choose(q, self.bank)
                answers[q["question"]] = a; self.answers += 1
                rec = {"at": now(), "agent": ctx.agent_id, "question": q["question"],
                       "options": [o.get("label") for o in q.get("options", [])], "answer": a, "source": src, "matched": matched}
                self.ans_f.write(json.dumps(rec) + "\n"); self.ans_f.flush()
                self.log("ASK", q["question"][:100], "->", a[:80], f"[{src}]")
            return PermissionResultAllow(updated_input={**inp, "answers": answers})
        if self.args.allow_prompts:
            self.log("PROMPT allowed", name, json.dumps(inp)[:200]); return PermissionResultAllow()
        self.denied += 1
        self.log("PROMPT denied", name, json.dumps(inp)[:200])
        return PermissionResultDeny(message="Not approved: this is an unattended run; no one can approve a permission prompt.")

    def closed(self):
        arm = ev.load_arm(self.scratch)
        return "integrate" in arm["closes"]

    async def go(self, opts, prompt, check=False):
        from claude_agent_sdk import (ClaudeSDKClient, ResultMessage, SystemMessage, TaskStartedMessage,
                                      TaskNotificationMessage, TaskUpdatedMessage, AssistantMessage, TextBlock)
        t0 = time.time(); deadline = t0 + self.args.max_hours * 3600; reason = None
        async with ClaudeSDKClient(opts) as c:
            await c.query(prompt)
            msgs = c.receive_messages().__aiter__()
            while reason is None:
                try:
                    m = await asyncio.wait_for(msgs.__anext__(), timeout=max(1, min(self.args.idle_minutes * 60, deadline - time.time())))
                except asyncio.TimeoutError:
                    if time.time() >= deadline: reason = "max-hours"; break
                    self.log(f"IDLE {self.args.idle_minutes} min with {len(self.active)} task(s) marked running; treating them as done")
                    self.active.clear(); m = None
                except StopAsyncIteration:
                    reason = "session ended"; break
                if isinstance(m, SystemMessage) and m.subtype == "init":
                    d = m.data or {}
                    cmds = d.get("slash_commands") or []
                    self.log("INIT model", d.get("model"), "permission", d.get("permissionMode"), "cwd", d.get("cwd"),
                             "| dev:orchestrate", "dev:orchestrate" in cmds, "| orchestrate", "orchestrate" in cmds,
                             "| plugins", [p.get("name") for p in d.get("plugins") or []])
                    if check: self.init = d
                if isinstance(m, TaskStartedMessage):
                    self.active.add(m.task_id); self.log("TASK start", m.description[:90], f"({len(self.active)} running)")
                elif isinstance(m, TaskNotificationMessage):
                    self.active.discard(m.task_id); self.log("TASK", m.status, f"({len(self.active)} running)")
                elif isinstance(m, TaskUpdatedMessage):
                    st = (getattr(m, "patch", None) or {}).get("status") if isinstance(getattr(m, "patch", None), dict) else None
                    if st in ("completed", "failed", "killed", "stopped", "cancelled"): self.active.discard(m.task_id)
                elif isinstance(m, AssistantMessage) and getattr(m, "parent_tool_use_id", None) is None:
                    txt = " ".join(b.text for b in m.content if isinstance(b, TextBlock)).strip()
                    if txt: self.log("SAY", txt[:160].replace("\n", " "))
                if not (isinstance(m, ResultMessage) or m is None): continue
                if isinstance(m, ResultMessage):
                    self.cost = m.total_cost_usd
                    self.log("TURN END", m.subtype, f"${m.total_cost_usd}", f"{len(self.active)} running", (m.result or "")[:120].replace("\n", " "))
                    if m.is_error and m.subtype != "success": reason = f"error: {m.subtype}"; break
                if check: reason = "check done"; break
                if self.active: continue
                if self.closed():
                    left = [] if self.args.no_presence or self.presence is not None else self.asks_left()
                    if not left:
                        reason = "cycle closed" + (f"; presence sent for {len(self.presence)} ask(s)" if self.presence else ""); break
                    self.presence = left; self.log("PRESENT", f"{len(left)} ask(s) left for the user:", ", ".join(left))
                    await c.query(PRESENT); continue
                if self.nudges >= self.args.nudges: reason = f"waiting on the user after {self.nudges} nudges"; break
                self.nudges += 1; self.log("NUDGE", self.nudges, NUDGE)
                await c.query(NUDGE)
        return reason, round((time.time() - t0) / 60)

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("scratch")
    ap.add_argument("--bank", action="append", default=[], help="an earlier arm whose user answers join the bank")
    ap.add_argument("--model"); ap.add_argument("--effort")
    ap.add_argument("--budget", type=float, help="USD cap for the session (max_budget_usd)")
    ap.add_argument("--max-hours", type=float, default=8)
    ap.add_argument("--idle-minutes", type=float, default=45, help="silence after which running tasks are presumed done")
    ap.add_argument("--nudges", type=int, default=3)
    ap.add_argument("--allow-prompts", action="store_true")
    ap.add_argument("--no-presence", action="store_true", help="at close, leave the asks left for the user unput")
    ap.add_argument("--check", action="store_true"); ap.add_argument("--answer")
    ap.add_argument("--resume", action="store_true", help="continue an arm already run (its cycle open and stopped): a new "
                    "session with --prompt; the earlier run.json is kept as run-<n>.json")
    ap.add_argument("--prompt", help="the first prompt (default: run the next cycle; with --resume: continue the change)")
    args = ap.parse_args()
    scratch = os.path.abspath(os.path.expanduser(args.scratch))
    meta = json.load(open(f"{scratch}/replay/replay.json"))
    bank = bank_from_answers_org(f"{scratch}/replay/answers.org")
    for b in args.bank: bank += bank_from_arm(os.path.abspath(os.path.expanduser(b)))
    if args.answer is not None:
        q = json.loads(args.answer) if args.answer.startswith("{") else {"question": args.answer, "options": []}
        print(json.dumps(dict(zip(("answer", "source", "matched"), choose(q, bank))), indent=1)); return
    tree, want = meta.get("skills_tree"), meta.get("skills_commit")
    if not tree: sys.exit("replay.json names no skills tree: prepare the arm with --skills TREE")
    if subprocess.run(["git", "-C", tree, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip() != want:
        sys.exit(f"{tree} has moved from {want}")
    if subprocess.run(["git", "-C", tree, "status", "--porcelain"], capture_output=True, text=True).stdout.strip():
        sys.exit(f"{tree} has uncommitted changes")
    if args.resume and os.path.exists(f"{scratch}/replay/run.json"):
        n = 1
        while os.path.exists(f"{scratch}/replay/run-{n}.json"): n += 1
        os.rename(f"{scratch}/replay/run.json", f"{scratch}/replay/run-{n}.json")
    if not args.check and os.path.exists(f"{scratch}/replay/run.json"):
        sys.exit(f"{scratch} has run already (run.json); prepare a new arm, or --resume")
    if not args.check and not args.resume and ev.load_arm(scratch)["cycle"]:
        sys.exit(f"{scratch}: the replay home already has a cycle of its own; prepare a new arm")
    model = args.model or ("haiku" if args.check else None) or next((m for m in (main_model_of(os.path.abspath(os.path.expanduser(b))) for b in args.bank) if m), None)
    from claude_agent_sdk import ClaudeAgentOptions
    copy = skills_copy(tree, want, scratch); before = digest(copy)
    overrides = {os.path.basename(os.path.dirname(p)): "off" for p in glob.glob(f"{copy}/*/SKILL.md")}
    # the check runs beside the home, not in it, so its transcript is not counted as the arm's
    opts = ClaudeAgentOptions(cwd=f"{scratch}/replay" if args.check else meta["replay_home"], model=model, effort=args.effort, permission_mode="auto",
                              setting_sources=["user", "project", "local"], settings=session_settings(overrides),
                              hooks=None,
                              plugins=[{"type": "local", "path": skill_dev_wrapper(copy)}], max_budget_usd=args.budget,
                              cli_path=shutil.which("claude"))
    run = Run(scratch, meta, bank, args)
    opts.can_use_tool = run.can_use_tool
    opts.hooks = session_hooks(run.log)
    prompt = ("Reply with OK." if args.check else args.prompt or
              (f"/dev:orchestrate Continue the change {meta['change']}." if args.resume
               else f"/dev:orchestrate Run the next cycle for the change {meta['change']}."))
    run.log("START", "check" if args.check else "run", scratch, "| skills", meta.get("skills_branch"), want[:7],
            "| model", model or "user default", "| bank", len(bank), "entries:", ", ".join(sorted({b['origin'] for b in bank})))
    caf = subprocess.Popen(["caffeinate", "-i", "-w", str(os.getpid())]) if shutil.which("caffeinate") and not args.check else None
    started = now()
    reason, minutes = asyncio.run(run.go(opts, prompt, check=args.check))
    run.log("STOP", reason, f"{minutes} min", f"${run.cost}", f"answers {run.answers}, nudges {run.nudges}, prompts denied {run.denied}")
    changed = skills_changed(copy, before, tree, want)
    if changed: run.log("SKILLS CHANGED during the run:", "; ".join(changed[:20]))
    if caf: caf.terminate()
    if args.check:
        d = getattr(run, "init", {}) or {}
        cmds = d.get("slash_commands") or []
        ok = "dev:orchestrate" in cmds and "orchestrate" not in cmds
        print("check:", "OK" if ok else "FAILED", "| dev:orchestrate loaded:", "dev:orchestrate" in cmds, "| installed orchestrate hidden:", "orchestrate" not in cmds)
        sys.exit(0 if ok else 1)
    json.dump({"unattended": True, "started": started, "stopped": now(), "reason": reason, "minutes": minutes,
               "cost_usd": run.cost, "model": model, "skills_commit": want, "answers": run.answers, "nudges": run.nudges,
               "prompts_denied": run.denied, "presence_at_close": run.presence, "skills_copy": copy,
               "skills_changed": changed, "bank": [b["origin"] for b in bank]},
              open(f"{scratch}/replay/run.json", "w"), indent=1)
    arms = [scratch] + [os.path.abspath(os.path.expanduser(b)) for b in args.bank]
    with open(f"{scratch}/replay/eval.org", "w") as f:
        subprocess.run([sys.executable, f"{HERE}/replay-eval.py", *arms], stdout=f, stderr=subprocess.STDOUT)
    run.log("EVAL", f"{scratch}/replay/eval.org")
    # auto mode's refusals are not permission prompts (can_use_tool never sees them): replay-eval counts them
    # from the transcripts, main thread and sub-agents
    try:
        refused = json.load(open(f"{scratch}/replay/eval.json")).get("details", {}).get("auto_mode_refusals", [])
    except (OSError, ValueError): refused = None
    if refused is not None:
        r = json.load(open(f"{scratch}/replay/run.json")); r["auto_mode_refusals"] = len(refused)
        json.dump(r, open(f"{scratch}/replay/run.json", "w"), indent=1)
        if refused: run.log("AUTO MODE refused", len(refused), "call(s):", "; ".join(x["command"][:100] for x in refused[:5]))

if __name__ == "__main__":
    main()
