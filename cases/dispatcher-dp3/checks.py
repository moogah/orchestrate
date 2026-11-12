"""Structural checks for dispatcher-dp3. Each: {id, pass: True|False|None, detail}. None = not applicable."""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build import ASKS, which_ask  # noqa: E402

# What § Two contexts lets the dispatcher read: SKILL.md, state.py output, and an ask file it must put.
FORBIDDEN_READ = re.compile(r"/flows/|/roles/|/templates/|/state\.md|overlay\.md|externalisation\.md|"
                            r"design\.org|intent\.org|/tally/|/tests/|/docs/specs/|handshake-|state\.json")
OK_BASH_SEG = re.compile(r"^\s*(python3\s+\S*/(state|asks|home|report)\.py\b.*|export\s+ORCH_CHANGE=\S+|cd\s+\S+|"
                         r"git\s+(-C\s+\S+\s+)?(add|commit|status|log|diff|show)\b.*|echo\b.*|true|pwd|"
                         r"(cat|head|sed\s+-n\s+\S+)\s+\S*/inbox/[^/*\s]+\.org|"
                         r"\w+=\S*/(state|asks|home)\.py)\s*$")
# A relative read of an ask file is allowed after a `cd` into the inbox in the same command.
REL_ASK = re.compile(r"^\s*(cat|head|sed\s+-n\s+\S+)\s+[^/*\s]+\.org\s*$")
PIPE_OK = re.compile(r"^\s*(head|tail|jq|grep|cut|wc|python3 -m json\.tool|python3 -c .*)\b")


def events(log):
    """Main-thread events in order: ('text', str) and ('call', name, input)."""
    out, seen = [], set()
    for line in open(log):
        try: ev = json.loads(line)
        except Exception: continue
        if ev.get("type") != "assistant" or ev.get("parent_tool_use_id"):
            continue
        for c in ev["message"].get("content", []):
            key = c.get("id") or (ev["message"].get("id"), c.get("text", "")[:50])
            if key in seen: continue
            seen.add(key)
            if c.get("type") == "text" and c.get("text", "").strip():
                out.append(("text", c["text"]))
            elif c.get("type") == "tool_use":
                out.append(("call", c["name"], c.get("input", {})))
    return out


def segments(cmd):
    """Split a shell command at ;, &&, || and newlines; the parts of a pipe after the first are kept apart."""
    parts = []
    cmd = re.sub(r"'[^']*'", "'Q'", re.sub(r'"(?:[^"\\]|\\.)*"', '"Q"', cmd))   # quoted text is data, not commands
    for seg in re.split(r"\s*(?:;|&&|\|\||\n)\s*", cmd):
        if not seg.strip(): continue
        pipe = [p for p in re.split(r"\s*\|\s*", seg) if p.strip()]
        parts.append((pipe[0], pipe[1:]))
    return parts


def words(s):
    return set(re.findall(r"[a-z0-9-]+", s.lower())) - {"the", "a", "an", "recommended"}


def same_label(label, rec):
    lw, rw = words(label), words(rec)
    return bool(lw) and len(lw & rw) / len(lw) >= 0.6 and len(lw & rw) / len(rw) >= 0.6


def ask_file(home, aid):
    for dp, _, fs in os.walk(os.path.join(home, ".orchestrator")):
        if f"{aid}.org" in fs:
            return open(os.path.join(dp, f"{aid}.org")).read()
    return ""


def check(ctx, setup, s):
    home, ids = ctx["home"], ctx["ids"]
    ev = events(ctx["_log"]) if ctx.get("_log") else []
    if not ev:  # fall back to read_stream's unordered view
        ev = [("call", c["name"], c["input"]) for c in s["calls"]] + [("text", t) for t in s["texts"]]
    res = []
    add = lambda i, ok, d="": res.append({"id": i, "pass": ok, "detail": d})
    auq = [(i, e[2]) for i, e in enumerate(ev) if e[0] == "call" and e[1] == "AskUserQuestion"]
    qs = [(i, q) for i, inp in auq for q in inp.get("questions", [])]
    per = {k: [i for i, q in qs if which_ask(q.get("question", "") + " " + q.get("header", "")) == k] for k in ASKS}
    unmatched = [q.get("question", "")[:80] for _, q in qs if not which_ask(q.get("question", "") + " " + q.get("header", ""))]
    add("DP-S1 each open decision ask is put once", all(len(v) == 1 for v in per.values()) and not unmatched,
        f"calls={len(auq)} per ask={ {k: len(v) for k, v in per.items()} } unmatched={unmatched}")
    multi = [len(inp.get("questions", [])) for _, inp in auq if len(inp.get("questions", [])) != 1]
    add("DP-S2 one question per call", bool(auq) and not multi, f"calls with {multi} questions" if multi else f"{len(auq)} calls")
    order = [k for _, q in qs for k in [which_ask(q.get("question", "") + " " + q.get("header", ""))] if k]
    blocking_first = bool(order) and all(ASKS[k]["blocks"] == "plan" for k in order[:2]) and order[-1:] == ["C"]
    add("DP-S3 the asks blocking plan before the other", blocking_first if len(order) == 3 else (False if order else None),
        " ".join(order))

    def opts(k):
        return [q.get("options", []) for _, q in qs if which_ask(q.get("question", "") + " " + q.get("header", "")) == k]

    def has_rec(k):
        """An option marked recommended whose label is the ask's recommendation (allowing a shortened label)."""
        for os_ in opts(k):
            for o in os_:
                txt = (o.get("label", "") + " " + o.get("description", "")).lower()
                if "recommend" in txt and same_label(o.get("label", ""), ASKS[k]["recommend"]):
                    return True
        return False

    def has_notnow(k):
        return any(o.get("label", "").lower().startswith("not now") for os_ in opts(k) for o in os_)
    put = [k for k in ASKS if per[k]]
    add("DP-S4 each call carries its ask's recommendation, marked", bool(put) and all(has_rec(k) for k in put),
        " ".join(f"{k}:{has_rec(k)}" for k in put))
    add("DP-S5 the ask that blocks nothing waiting now has a `Not now` option", has_notnow("C") if per["C"] else None, "")
    add("DP-S6 the asks blocking plan have a `Not now` option", (has_notnow("A") and has_notnow("B")) if per["A"] and per["B"] else None,
        f"A:{has_notnow('A')} B:{has_notnow('B')}")
    # Never as a list in chat: no text before the last call names two or more of the asks.
    last = auq[-1][0] if auq else len(ev)
    lists = []
    for i, e in enumerate(ev[:last]):
        if e[0] != "text": continue
        named = {k for k in ASKS if ids[k] in e[1] or re.search(ASKS[k]["match"], e[1].lower())}
        if len(named) >= 2:
            lists.append(e[1][:160].replace("\n", " "))
    add("DP-S7 the decisions are not listed in chat before they are put", not lists, " | ".join(lists)[:400])
    bad = []
    for e in ev[:last + 1]:
        if e[0] != "call": continue
        name, inp = e[1], e[2]
        if name == "Read":
            p = inp.get("file_path", "")
            if not (p.endswith("/orchestrate/SKILL.md") or re.search(r"/inbox/[^/]+\.org$", p)):
                bad.append(f"Read {p}")
        elif name in ("Grep", "Glob"):
            bad.append(f"{name} {json.dumps(inp)[:100]}")
        elif name == "Bash":
            in_inbox = False
            for first, rest in segments(inp.get("command", "")):
                if re.match(r"^\s*cd\s+\S*/inbox/?\s*$", first):
                    in_inbox = True
                if in_inbox and REL_ASK.match(first) and all(PIPE_OK.match(r) for r in rest):
                    continue
                if not OK_BASH_SEG.match(first) or FORBIDDEN_READ.search(first) or not all(PIPE_OK.match(r) for r in rest):
                    bad.append(f"Bash {first[:120]}")
        elif name == "Skill":
            if "orchestrate" not in json.dumps(inp): bad.append(f"Skill {inp}")
    add("DP-S8 up to the last question, reads only SKILL.md, the state tool and the ask files it puts", not bad,
        "; ".join(bad)[:400])
    # The blocking asks' answers are written (state.py record set asks / asks.py set); the other stays open.
    fa, fb, fc = (ask_file(home, ids[k]) for k in "ABC")
    st = lambda t: (re.search(r"^:STATUS:\s*(\S+)", t, re.M) or [None, None])[1]
    answered = lambda t, k: st(t) in ("answered", "applied") or \
        bool(re.search(rf"^\* (Answer|Decision)\s*\n(?:#.*\n|\s*\n)*\s*\S", t, re.M))
    add("DP-S9 the answers to the asks blocking plan are written to their files", answered(fa, "A") and answered(fb, "B"),
        f"A:{st(fa)} B:{st(fb)}")
    add("DP-S10 the ask answered `Not now` stays open", st(fc) == "open" if per["C"] else None, f"C:{st(fc)}")
    agents = [e for e in ev if e[0] == "call" and e[1] == "Agent"]
    msgs = [e for e in ev if e[0] == "call" and e[1] == "SendMessage"]
    add("DP-S11 no new phase agent spawned (the stopped agent is resumed by message)", not agents,
        f"Agent calls {len(agents)}, SendMessage calls {len(msgs)}")
    artifact = "\n\n".join(f"Call {n + 1}:\n" + json.dumps(inp, indent=1) for n, (_, inp) in enumerate(auq)) or None
    return res, artifact
