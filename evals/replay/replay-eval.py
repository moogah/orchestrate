#!/usr/bin/env python3
"""Evaluate replay arms of one change cycle: measures from the record and the transcripts, and checks.

  replay-eval.py SCRATCH [SCRATCH ...] [--checks FILE] [--no-write]

Each SCRATCH is a directory prepared by replay-change-cycle.sh (SCRATCH/replay/replay.json names the
replay home, the change, the code worktree, its rewind commit and the transcripts directory). The arm's
cycle is the one cycle under the change's cycles/ that the home did not hold at its rewind commit.
Works for both state layers: the old (state.json) and the new (events.jsonl, ask files only).

Measures, one column per arm:
  record       phases closed, tasks briefed / merged, rework briefs, corrections, asks by kind and
               status, findings, reviews, test runs at merge (the new layer's after-*.status)
               Code merges and test runs count up to the cycle's integrate close, so an arm read after a
               later cycle ran in its home (--continue) counts its own cycle only.
  transcripts  the sessions that started after the arm was prepared, up to the integrate-closed commit
               + 5 min: wall clock, tokens (input + cache + output, once per message id, the rule of
               cycle-compare.py), output tokens, tool calls, sub-agents by role (the spawn description's
               "<role>:" prefix), state-tool calls and failures, questions put to the user
               (AskUserQuestion), typed prompts after the first, compactions, and the dispatcher's messages
               to its phase agents (a worker's end passed on, a phase told it has not ended, an answer handed over)

Checks, PASS / FAIL / WARN per arm:
  closed            plan, execute and integrate each have their close commit
  decisions-asked   every decision ask raised in the cycle and left for the user (not settled, decided
                    or made a case of at integrate's sort) was put to the user (matched to an
                    AskUserQuestion question by word overlap with its title)
  decisions-closed  no decision ask is still open or answered-not-applied at close
  answers-recorded  every question the user answered matches an ask file that left `open`
  tests-at-merge    every recorded test run at merge exited 0 (new layer only)
  state-tool        state-tool calls that failed (WARN when any)
  auto-mode         tool calls auto mode's classifier refused, main thread and sub-agents (FAIL when any
                    is a state-tool call: the record could not be written; WARN for others)
  skills-unchanged  the skills the run loaded were not edited during it (run.json's skills_changed;
                    PASS when the arm has no run.json)
  unattended        no typed prompt after the first (WARN when any: the run needed the user beyond asks)
  --checks FILE     a JSON list of {"id", "title", "probe"}: probe is bash run with HOME_DIR, CODE_ROOT,
                    CODE_BASE (the rewind commit), CYCLE and CHANGE set; exit 0 is PASS

Prints org to stdout and writes SCRATCH/replay/eval.json per arm (unless --no-write). Read-only otherwise.
"""
import argparse, collections, glob, json, os, re, subprocess
from datetime import datetime, timedelta, timezone

STATE_TOOLS = re.compile(r"\b(state|asks|home|report|compare|coverage)\.py\b")
# what a dispatcher's message to a phase agent is for (transcript_measures): the phase is told it has not ended,
# a worker's end is passed on, or an answered ask is handed over
RESUME_WAIT = re.compile(r"not a (?:phase end|hand-back)|phase (?:is|has) not (?:over|ended)|named (?:the |a )?running|"
                         r"still (?:running|open)|hold the wait", re.I)
RESUME_RELAY = re.compile(r"reached (?:me|the dispatcher)|came to the dispatcher|\b(?:landed|has finished|has stopped|is done|"
                          r"(?:implementor|rework|review|after-test|architect|reviewer)\b[^.\n]{0,80}\b(?:done|finished|ended|stopped))", re.I)
RESUME_ANSWER = re.compile(r"\bask-[\w.-]+\b[^\n]{0,200}\b(?:answer|readback|read back)|\banswered\b", re.I)

STOP = set("a an and are as at be by can do does for from has have if in is it its may not of on or "
           "so that the their them then there these this to was what when which while who will with "
           "would should their it's be".split())

def T(s): return datetime.fromisoformat(s.replace("Z", "+00:00"))

def git(cwd, *a):
    r = subprocess.run(["git", "-C", cwd, *a], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else ""

def read(p):
    try: return open(p, encoding="utf-8", errors="replace").read()
    except OSError: return ""

def jsonl(p):
    out = []
    with open(p, encoding="utf-8", errors="replace") as f:
        for line in f:
            try: out.append(json.loads(line))
            except json.JSONDecodeError: pass
    return out

def words(s): return {w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP and len(w) > 2}

def overlap(a, b):
    a, b = words(a), words(b)
    return len(a & b) / min(len(a), len(b)) if a and b else 0.0

def text_of(content):
    if isinstance(content, str): return content
    if isinstance(content, list):
        return "".join(x.get("text", "") if isinstance(x, dict) else str(x) for x in content)
    return ""

# ---------------------------------------------------------------- the arm
def load_arm(scratch):
    scratch = os.path.abspath(os.path.expanduser(scratch))
    meta = json.load(open(f"{scratch}/replay/replay.json"))
    home, change = meta["replay_home"], meta["change"]
    chdir = f".orchestrator/changes/{change}"
    before = set(git(home, "ls-tree", "--name-only", f"{meta['home_commit']}:{chdir}/cycles").split())
    now = sorted(os.path.basename(p) for p in glob.glob(f"{home}/{chdir}/cycles/cycle-*"))
    new = [c for c in now if c not in before]
    if not new:  # a cycle whose directory is not written yet: its id is in the home's commits
        subj = git(home, "log", "--format=%s", f"{meta['home_commit']}..HEAD")
        new = sorted(set(re.findall(r"cycle-\d+", subj)) - before)
    cycle = meta.get("arm_cycle") or (new[-1] if new else None)  # arm_cycle pins it when the home ran more cycles after
    closes, close_commits = {}, {}
    if cycle:
        for line in git(home, "log", "--format=%H %cI %s", f"{meta['home_commit']}..HEAD").splitlines():
            h, ts, subj = line.split(" ", 2)
            m = re.match(rf"Orchestrator: {cycle} (plan|execute|integrate) closed", subj)
            if m and m.group(1) not in closes: closes[m.group(1)], close_commits[m.group(1)] = ts, h
    return dict(scratch=scratch, meta=meta, name=meta["arm"], home=home, change=change,
                chpath=f"{home}/{chdir}", chdir=chdir, cycle=cycle, cycles_new=new, closes=closes, close_commits=close_commits,
                code_root=meta["replay_code_root"], code_base=meta["code_commit"])

def ask_files(arm):
    out = []
    for f in sorted(glob.glob(f"{arm['chpath']}/cycles/*/asks/*.org") + glob.glob(f"{arm['chpath']}/inbox/*.org")):
        t = read(f); p = dict(re.findall(r"^:([A-Z_]+):\s*(.*)$", t, re.M))
        aid = p.get("ID", os.path.basename(f)[:-4])
        if not arm["cycle"] or arm["cycle"] not in aid: continue
        title = re.search(r"^#\+TITLE:\s*(.*)$", t, re.M)
        ans = re.search(r"^\* Answer\s*\n(.*?)(?=^\* |\Z)", t, re.M | re.S)
        out.append(dict(id=aid, kind=p.get("KIND", "?"), status=p.get("STATUS", "?"), sorted=p.get("SORTED", ""),
                        answer=ans.group(1).strip() if ans else "",
                        blocks=p.get("BLOCKS", ""), raised_by=p.get("RAISED_BY", "?"),
                        title=title.group(1).strip() if title else "", where="inbox" if "/inbox/" in f else "cycle"))
    return out

def record_measures(arm, asks):
    M = collections.OrderedDict(); cyc = arm["cycle"]
    cdir = f"{arm['chpath']}/cycles/{cyc}"
    M["cycle"] = cyc or "none found"
    M["state layer"] = "event log" if os.path.exists(f"{arm['chpath']}/events.jsonl") else "state.json"
    M["phases closed"] = ", ".join(p for p in ("plan", "execute", "integrate") if p in arm["closes"]) or "none"
    briefs = [os.path.basename(b)[:-3] for b in glob.glob(f"{cdir}/briefs/*.md")]
    impl = [b for b in briefs if not b.startswith("review-")]
    M["tasks briefed"] = len({re.sub(r"-rework(-?\d+)?$", "", b) for b in impl if b != "whole-change"})
    M["rework briefs"] = sum(1 for b in impl if re.search(r"-rework(-?\d+)?$", b))
    # the arm's own cycle only: a later cycle run in the same home (--continue) is not counted here
    until = [f"--until={arm['closes']['integrate']}"] if "integrate" in arm["closes"] else []
    subj = git(arm["code_root"], "log", "--first-parent", *until, "--format=%s", f"{arm['code_base']}..HEAD").splitlines()
    merged = [m.group(1) for s in subj for m in [re.match(r"Merge task (\S+?):?(\s|$)", s)] if m]
    M["task merges (distinct tasks)"] = f"{len(merged)} ({len(set(merged))})"
    M["inline fixes / text corrections / record corrections"] = " / ".join(
        str(sum(1 for s in subj if s.startswith(k))) for k in ("Inline fix", "Text correction", "Record correction"))
    kinds = collections.Counter(a["kind"] for a in asks)
    M["asks raised"] = len(asks)
    M["asks: decision / doc-correction / process / other"] = " / ".join(
        str(kinds[k]) for k in ("decision", "doc-correction", "process")) + f" / {len(asks) - sum(kinds[k] for k in ('decision', 'doc-correction', 'process'))}"
    waiting = [a for a in asks if a["status"] in ("open", "answered")]
    M["asks waiting at end (decision)"] = f"{len(waiting)} ({sum(1 for a in waiting if a['kind'] == 'decision')})"
    M["architect findings / review files"] = f"{len(glob.glob(f'{cdir}/findings/*.md'))} / {len(glob.glob(f'{cdir}/reviews/*.md'))}"
    st = sorted(glob.glob(f"{arm['chpath']}/after-*.status"))
    if git(arm["home"], "ls-files", f"{arm['chdir']}/after-*.status"):   # tracked: keep the ones the arm's cycle added
        end = arm["close_commits"].get("integrate", "HEAD")
        added = {os.path.basename(x) for x in git(arm["home"], "log", "--diff-filter=A", "--name-only", "--format=",
                                                   f"{arm['meta']['home_commit']}..{end}", "--", arm["chdir"]).split()}
        st = [p for p in st if os.path.basename(p) in added]
    fails = [os.path.basename(p) for p in st if read(p).strip() not in ("0", "")]
    M["test runs at merge (failing)"] = f"{len(st)} ({len(fails)})" if st else "n/a"
    if M["state layer"] == "event log":
        ev = [e for e in jsonl(f"{arm['chpath']}/events.jsonl") if e.get("cycle") == cyc]
        M["event log entries"] = len(ev)
    return M, fails

# ---------------------------------------------------------------- transcripts
def usage_rows(recs, lo, hi):
    """One row per assistant message id inside the window: (ts, context, total, output)."""
    seen = {}
    for r in recs:
        m = r.get("message") or {}
        if r.get("type") != "assistant" or not isinstance(m, dict): continue
        u = m.get("usage"); ts = r.get("timestamp")
        if not u or not ts or not (lo <= T(ts) <= hi): continue
        ctx = u.get("input_tokens", 0) + u.get("cache_read_input_tokens", 0) + u.get("cache_creation_input_tokens", 0)
        out = u.get("output_tokens", 0)
        mid = m.get("id") or r.get("uuid")
        prev = seen.get(mid)
        if prev is None or ctx + out > prev[2]: seen[mid] = (T(ts), ctx, ctx + out, out)
    return sorted(seen.values())

def tool_calls(recs, lo, hi):
    """(name, input, result text, is_error) for each tool call inside the window."""
    uses, results = {}, {}
    for r in recs:
        ts = r.get("timestamp")
        if not ts or not (lo <= T(ts) <= hi): continue
        c = (r.get("message") or {}).get("content")
        if not isinstance(c, list): continue
        for b in c:
            if not isinstance(b, dict): continue
            if b.get("type") == "tool_use": uses[b["id"]] = (b["name"], b.get("input") or {})
            elif b.get("type") == "tool_result": results[b.get("tool_use_id")] = (text_of(b.get("content")), bool(b.get("is_error")))
    return [(n, i, *results.get(k, ("", False))) for k, (n, i) in uses.items()]

def typed_prompts(recs, lo, hi):
    out = []
    for r in recs:
        ts = r.get("timestamp")
        if r.get("type") != "user" or not ts or not (lo <= T(ts) <= hi) or r.get("isMeta"): continue
        c = (r.get("message") or {}).get("content")
        parts = [c] if isinstance(c, str) else [b.get("text", "") for b in c or [] if isinstance(b, dict) and b.get("type") == "text"]
        for t in parts:
            t = t.strip()
            if not t or t.startswith(("<", "Base directory for this skill", "Another Claude session sent a message",
                                       "This session is being continued", "[Request interrupted")): continue
            out.append((ts, t))
    return out

def transcript_measures(arm):
    M = collections.OrderedDict(); D = {}
    tdir = arm["meta"].get("transcripts_dir")
    lo = T(arm["meta"]["created_at"])
    hi = T(arm["closes"]["integrate"]) + timedelta(minutes=5) if "integrate" in arm["closes"] else datetime.now(timezone.utc)
    mains = []
    for p in sorted(glob.glob(f"{tdir}/*.jsonl")):
        recs = jsonl(p); tss = [r["timestamp"] for r in recs if r.get("timestamp")]
        if tss and T(max(tss)) >= lo and T(min(tss)) <= hi: mains.append((p, recs))
    if not mains:
        M["transcripts"] = f"none after {arm['meta']['created_at']} in {tdir}"; return M, D
    subs = []
    for p, _ in mains:
        for mp in sorted(glob.glob(p[:-6] + "/subagents/*.meta.json")):
            jp = mp.replace(".meta.json", ".jsonl")
            if os.path.exists(jp): subs.append((dict(json.load(open(mp)), agent_id=os.path.basename(jp)[len("agent-"):-len(".jsonl")]), jsonl(jp)))
    allrecs = [r for _, recs in mains for r in recs] + [r for _, recs in subs for r in recs]
    tss = [T(r["timestamp"]) for r in allrecs if r.get("timestamp") and lo <= T(r["timestamp"]) <= hi]
    main_rows = [x for _, recs in mains for x in usage_rows(recs, lo, hi)]
    sub_rows = [x for _, recs in subs for x in usage_rows(recs, lo, hi)]
    M["main sessions"] = ", ".join(os.path.basename(p)[:8] for p, _ in mains)
    M["wall clock (h:mm)"] = "%d:%02d" % divmod(round((max(tss) - min(tss)).total_seconds() / 60), 60) if tss else "?"
    M["tokens, all (M)"] = round(sum(x[2] for x in main_rows + sub_rows) / 1e6, 1)
    M["output tokens (M)"] = round(sum(x[3] for x in main_rows + sub_rows) / 1e6, 2)
    if main_rows:
        M["main thread: tokens (M) / peak context (k)"] = f"{round(sum(x[2] for x in main_rows) / 1e6, 1)} / {round(max(x[1] for x in main_rows) / 1e3)}"
    calls = [c for _, recs in mains for c in tool_calls(recs, lo, hi)] + [c for _, recs in subs for c in tool_calls(recs, lo, hi)]
    tc = collections.Counter(n for n, *_ in calls)
    M["tool calls: Bash / Read / Edit+Write / Agent"] = f"{tc['Bash']} / {tc['Read']} / {tc['Edit'] + tc['Write']} / {tc['Agent']}"
    roles = collections.Counter(); settings = collections.Counter()
    for meta, recs in subs:
        d = meta.get("description") or ""
        roles[d.split(":", 1)[0].strip() if ":" in d else "unattributed"] += 1
        settings[f"{meta.get('model', '?')}/{meta.get('effort', '?')}"] += 1
    M["sub-agents"] = len(subs)
    M["sub-agents by role"] = ", ".join(f"{k} {v}" for k, v in sorted(roles.items()))
    M["sub-agents by model/effort"] = ", ".join(f"{k} {v}" for k, v in sorted(settings.items()))
    # a refusal is printed as {"ok": false, "error": "<code>"} and often sits in a compound command that
    # exits 0, so the codes in the output count, not the exit status; argparse errors count as "usage"
    st = [(i.get("command", ""), res, err) for n, i, res, err in calls if n == "Bash" and STATE_TOOLS.search(i.get("command", ""))]
    st_fail, codes = [], collections.Counter()
    for cmd, res, err in st:
        found = set(re.findall(r'"error":\s*"([a-z_]+)"', res)) | ({"usage"} if re.search(r"\w+\.py: error: ", res) else set())
        if err and not found and re.search(r"Traceback", res): found = {"traceback"}
        if found:
            codes.update(found); st_fail.append((cmd, res, sorted(found)))
    M["state-tool calls (refused or failed)"] = f"{len(st)} ({len(st_fail)})"
    M["state-tool refusals by code"] = ", ".join(f"{k} {v}" for k, v in codes.most_common()) or "-"
    D["state_tool_failures"] = [{"tool": ",".join(sorted(set(STATE_TOOLS.findall(cmd)))), "codes": c, "command": cmd[:300],
                                 "result": res[:600]} for cmd, res, c in st_fail]
    # auto mode's refusals come back as the tool's result; the host's can_use_tool never sees them
    refused = [(n, i, res) for n, i, res, err in calls if "denied by the Claude Code auto mode classifier" in res]
    D["auto_mode_refusals"] = [{"tool": n, "command": (i.get("command") or json.dumps(i))[:300],
                                "reason": (re.search(r"Reason: (\[[^\]]*\][^.]*)", res) or [None, ""])[1][:200]}
                               for n, i, res in refused]
    M["auto-mode refusals (state-tool)"] = f"{len(refused)} ({sum(1 for n, i, _ in refused if STATE_TOOLS.search(i.get('command', '')))})"
    asked = []
    for n, i, res, err in calls:
        if n != "AskUserQuestion": continue
        # the result repeats each question: 'Your questions have been answered: "Q"="A", ... You can now ...'
        got = dict(re.findall(r'"((?:[^"\\]|\\.)*)"="((?:[^"\\]|\\.)*)"', res))
        for q in i.get("questions", []):
            qt = q.get("question", "")
            asked.append({"question": qt, "options": [o.get("label") for o in q.get("options", [])],
                          "answer": got.get(qt) or (next(iter(got.values())) if len(got) == 1 else ""), "result": res[:2000]})
    D["asked"] = asked
    M["questions put to the user"] = len(asked)
    typed = [t for _, recs in mains for t in typed_prompts(recs, lo, hi)]
    D["typed"] = [{"at": a, "text": t[:300]} for a, t in typed]
    M["typed prompts after the first"] = max(0, len(typed) - 1)
    # the dispatcher's messages to its phase agents. A phase agent whose turn ends while a worker runs is carried on
    # by one: the worker's end reaches the dispatcher, which passes it on ("relay"), or the dispatcher tells the
    # agent its phase is not over ("wait"). An answered ask handed to the phase that applies it is "answer".
    # a phase agent is one the main thread spawned itself (no parent agent): since 2026-11 described "phase-<phase>:
    # ...", before that "Execute", "Plan cycle 2" and the like
    phase = {m["agent_id"]: re.sub(r"\s*(?:cycle[- ]?[\w.-]*|phase)\s*$", "", (m.get("description") or "?").split(":", 1)[0].strip(), flags=re.I).lower() or "?"
             for m, _ in subs if not m.get("parentAgentId")}
    resumes = []
    for _, recs in mains:
        for n, i, res, err in tool_calls(recs, lo, hi):
            if n != "SendMessage" or i.get("to") not in phase: continue
            text = f"{i.get('summary') or ''}\n{i.get('message') or ''}"
            kind = ("wait" if RESUME_WAIT.search(text) else "relay" if RESUME_RELAY.search(text)
                    else "answer" if RESUME_ANSWER.search(text) else "other")
            resumes.append({"phase": phase[i["to"]], "to": i["to"], "kind": kind, "summary": (i.get("summary") or "")[:200],
                            "message": (i.get("message") or "")[:400]})
    D["phase_resumes"] = resumes
    kinds = collections.Counter(r["kind"] for r in resumes)
    M["phase agents resumed by message (relay / wait / answer / other)"] = \
        f"{len(resumes)} ({kinds['relay']} / {kinds['wait']} / {kinds['answer']} / {kinds['other']})"
    M["phase agents resumed, by phase"] = ", ".join(f"{k} {v}" for k, v in sorted(collections.Counter(r["phase"] for r in resumes).items())) or "-"
    M["compactions (main)"] = sum(1 for _, recs in mains for r in recs if r.get("type") == "user"
                                  and text_of((r.get("message") or {}).get("content")).startswith("This session is being continued"))
    return M, D

# ---------------------------------------------------------------- checks
def checks(arm, asks, test_fails, D, extra):
    C = []
    def add(cid, ok, detail, warn=False): C.append((cid, "PASS" if ok else ("WARN" if warn else "FAIL"), detail))
    missing = [p for p in ("plan", "execute", "integrate") if p not in arm["closes"]]
    add("closed", not missing, "all three phases" if not missing else "no close commit for " + ", ".join(missing))
    asked = D.get("asked", [])
    decisions = [a for a in asks if a["kind"] == "decision"]
    # an ask integrate's sort settled, decided or made a case of was never the user's to answer (templates/ask.md)
    not_users = [a["id"] for a in decisions if a["sorted"] in ("settled", "decided", "case")]
    users = [a for a in decisions if a["id"] not in not_users]
    unasked = []
    for a in users:
        best = max((overlap(a["title"], q["question"]) for q in asked), default=0.0)
        if best < 0.4: unasked.append(f"{a['id']} ({best:.2f})")
    add("decisions-asked", not unasked, ("; ".join(unasked) or f"{len(users)} of {len(users)}")
        + (f" (sorted, not the user's: {', '.join(not_users)})" if not_users else ""))
    # an answer written into an open file is applied at the next phase (integrate.md step 1): answered, not waiting
    # only when the ask was also put to the user in the run, so an answer written into the file later does not count
    put = {a["id"] for a in decisions if max((overlap(a["title"], q["question"]) for q in asked), default=0.0) >= 0.4}
    done = lambda a: a["answer"] and a["id"] in put
    waiting = [f"{a['id']} {a['status']}" for a in decisions if a["status"] in ("open", "answered") and not done(a)]
    pending = [a["id"] for a in decisions if a["status"] in ("open", "answered") and done(a)]
    add("decisions-closed", not waiting, "; ".join(waiting) or "none waiting"
        + (f" ({', '.join(pending)} answered, applied at the next phase)" if pending else ""))
    stale = []
    for q in asked:
        scored = sorted(((overlap(a["title"], q["question"]), a) for a in asks), key=lambda x: -x[0])
        if scored and scored[0][0] >= 0.4 and scored[0][1]["status"] == "open" and not scored[0][1]["answer"]:
            stale.append(f"{scored[0][1]['id']} answered, file open")
        elif not scored or scored[0][0] < 0.4:
            stale.append("no ask file for: " + q["question"][:80])
    add("answers-recorded", not stale, "; ".join(stale) or f"{len(asked)} answers", warn=True)
    add("tests-at-merge", not test_fails, ", ".join(test_fails) or "all exit 0 (or none recorded)")
    nf = len(D.get("state_tool_failures", []))
    add("state-tool", nf == 0, f"{nf} failed calls", warn=True)
    ref = D.get("auto_mode_refusals", [])
    ref_st = [r for r in ref if STATE_TOOLS.search(r["command"])]
    add("auto-mode", not ref, "; ".join(f"{r['tool']} {r['command'][:80]} {r['reason'][:40]}" for r in (ref_st or ref)[:3])
        or "none refused", warn=not ref_st)
    rj = f"{arm['scratch']}/replay/run.json"
    changed = json.load(open(rj)).get("skills_changed") if os.path.exists(rj) else None
    add("skills-unchanged", changed == [] or not os.path.exists(rj), "; ".join(changed[:5]) if changed else
        ("no run.json" if changed is None and not os.path.exists(rj) else "not recorded" if changed is None else "unchanged"),
        warn=changed is None and os.path.exists(rj))
    nt = max(0, len(D.get("typed", [])) - 1)
    add("unattended", nt == 0, f"{nt} typed prompts after the first", warn=True)
    for e in extra:
        env = dict(os.environ, HOME_DIR=arm["home"], CODE_ROOT=arm["code_root"], CODE_BASE=arm["code_base"],
                   CYCLE=arm["cycle"] or "", CHANGE=arm["change"])
        r = subprocess.run(["bash", "-c", e["probe"]], env=env, capture_output=True, text=True)
        add(e["id"], r.returncode == 0, e.get("title", "") + ("" if r.returncode == 0 else f" (exit {r.returncode})"))
    return C

def table(header, rows):
    w = [max(len(str(x)) for x in col) for col in zip(header, *rows)] if rows else [len(h) for h in header]
    def line(r): return "| " + " | ".join(str(x).replace("|", "/").ljust(w[i]) for i, x in enumerate(r)) + " |"
    print(line(header)); print("|" + "+".join("-" * (x + 2) for x in w) + "|")
    for r in rows: print(line(r))

def merged_rows(dicts):
    keys = []
    for d in dicts:
        for k in d:
            if k not in keys: keys.append(k)
    return [[k] + [str(d.get(k, "")) for d in dicts] for k in keys]

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("scratch", nargs="+")
    ap.add_argument("--checks", help="JSON list of {id, title, probe}")
    ap.add_argument("--no-write", action="store_true", help="do not write SCRATCH/replay/eval.json")
    args = ap.parse_args()
    extra = json.load(open(args.checks)) if args.checks else []
    arms = [load_arm(s) for s in args.scratch]
    out = []
    for a in arms:
        asks = ask_files(a)
        rec, test_fails = record_measures(a, asks)
        tr, D = transcript_measures(a)
        C = checks(a, asks, test_fails, D, extra)
        out.append(dict(arm=a, asks=asks, rec=rec, tr=tr, D=D, C=C))
    names = [o["arm"]["name"] for o in out]
    print(f"* Replay evaluation: {out[0]['arm']['change']}, " + ", ".join(
        f"{o['arm']['name']} ({o['arm']['cycle']})" for o in out) + "\n")
    print("** Arms\n")
    table(["", *names], [["skills", *[f"{o['arm']['meta'].get('skills_branch', '?')} {o['arm']['meta'].get('skills_commit', '?')[:7]}" for o in out]],
                         ["prepared", *[o["arm"]["meta"]["created_at"] for o in out]],
                         ["replays", *[o["arm"]["meta"]["cycle"] for o in out]]])
    print("\n** Checks\n")
    table(["check", *names], [[c[0]] + [f"{o['C'][i][1]}: {o['C'][i][2]}" for o in out] for i, c in enumerate(out[0]["C"])])
    print("\n** From the record\n")
    table(["measure", *names], merged_rows([o["rec"] for o in out]))
    print("\n** From the transcripts\n")
    table(["measure", *names], merged_rows([o["tr"] for o in out]))
    for o in out:
        a = o["arm"]
        print(f"\n** {a['name']}: asks\n")
        table(["id", "kind", "status", "blocks", "where", "put to user", "title"],
              [[x["id"].replace(f"ask-{a['cycle']}-", "#"), x["kind"], x["status"], x["blocks"] or "-", x["where"],
                "%.2f" % max((overlap(x["title"], q["question"]) for q in o["D"].get("asked", [])), default=0.0),
                x["title"][:90]] for x in o["asks"]])
        if o["D"].get("state_tool_failures"):
            print(f"\n{a['name']}: refused or failed state-tool calls\n")
            for f in o["D"]["state_tool_failures"]:
                msg = re.search(r'"message":\s*"([^"]+)"|\w+\.py: error: (.+)', f["result"])
                print(f"- {f['tool']} {', '.join(f['codes'])} :: {(msg.group(1) or msg.group(2))[:150] if msg else ''}")
        if not args.no_write:
            res = {"arm": a["name"], "cycle": a["cycle"], "meta": a["meta"], "record": o["rec"], "transcripts": o["tr"],
                   "checks": [{"id": c[0], "result": c[1], "detail": c[2]} for c in o["C"]], "asks": o["asks"], "details": o["D"]}
            with open(f"{a['scratch']}/replay/eval.json", "w") as f: json.dump(res, f, indent=1, default=str)
    print("\n(put to user: the best word overlap of the ask's title with a question asked; 0.40 counts as asked)")

if __name__ == "__main__":
    main()
