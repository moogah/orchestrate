"""The eval agent: judges what a step left against items (a case's expected result, a rubric), item by item, and
audits each of the case's checks, in a fresh session of its own.

It never runs as the agent that ran the step and changes nothing: it gets the evidence in its prompt, has no
tools, and answers in JSON. An audit never changes a check's verdict; it is recorded beside it. Model and effort
are fixed here (spec * Decided).
"""
import json, os, re, shutil, tempfile
from . import harness

MODEL, EFFORT = "claude-opus-5-5", "high"
# The eval agent has no tools; its mode is stated all the same, not taken from the user's settings (D16).
JUDGE_SETTINGS = {**harness.skill_overrides_off(), "permissions": {"defaultMode": "dontAsk"}}


def load_rubric(path):
    """An org rubric: each `** <id>. <question>` heading with a property drawer and a `- Pass ::` line."""
    text = open(path).read()
    items = []
    for m in re.finditer(r"^\*\* (\S+?)\. (.+?)\n(.*?)(?=^\*\* |\Z)", text, re.S | re.M):
        body = m.group(3)
        props = dict(re.findall(r"^:([A-Z_]+): (.*)$", body, re.M))
        pas = re.search(r"^- Pass :: (.*?)(?=^- [A-Z][A-Za-z/]* ::|\Z)", body, re.S | re.M)
        na = re.search(r"^- N/A :: (.*?)(?=^- [A-Z][A-Za-z/]* ::|\Z)", body, re.S | re.M)
        chk = re.search(r"^- Checks ::\n(.*?)(?=^- [A-Z][A-Za-z/]* ::|\Z)", body, re.S | re.M)
        checks = [{"id": c, "kind": k, "method": " ".join(w.split())} for c, k, w in
                  re.findall(r"^  - ([A-Z]{2}-S\d+) \((decide|signal)\) :: (.*?)(?=^  - |\Z)", chk.group(1) if chk else "",
                             re.S | re.M)]
        items.append({"id": m.group(1), "question": m.group(2).strip(),
                      "pass": " ".join(pas.group(1).split()) if pas else "",
                      "na": " ".join(na.group(1).split()) if na else "",
                      "set": props.get("SET", "advisory"), "rests_on": props.get("RESTS_ON", ""),
                      "cites": props.get("CITES", ""), "checks": checks})
    return items


PROMPT = """You are an eval agent. You judge one artifact that an agent wrote, against a rubric, item by item.
You did not write the artifact and you change nothing. Judge only what the artifact says; do not guess
what its author meant. Use no tools.

Context for the judgement (what the step was given, and what the case planted or expects):
<context>
{context}
</context>

The artifact:
<artifact>
{artifact}
</artifact>

The rubric. For each item answer "pass", "fail", "n/a" ("n/a" only where the item says when it applies
and it does not) or "cannot tell" (when the artifact does not show whether the item holds). Give a short quote
from the artifact that decides the verdict (empty if nothing in the artifact bears on it) and one sentence of
reason.
{items}

Answer with one JSON object and nothing else:
{{"items": [{{"id": "<item id>", "verdict": "pass|fail|n/a|cannot tell", "quote": "...", "reason": "..."}}]}}"""


def judge_once(items, artifact, context, log):
    listing = "\n".join(f"- {it['id']}: {it['question']}\n  Pass when: {it['pass']}" +
                        (f"\n  N/A when: {it['na']}" if it["na"] else "") for it in items)
    prompt = PROMPT.format(context=context, artifact=artifact, items=listing)
    cwd = tempfile.mkdtemp(prefix="judge-", dir=harness.TRIAL_ROOT)
    r = harness.launch(log, cwd, prompt, tools=[], model=MODEL, effort=EFFORT, max_turns=2, timeout=600,
                       settings=JUDGE_SETTINGS)
    shutil.rmtree(cwd, ignore_errors=True)
    s = harness.read_stream(log)
    text = s["final_text"] or ""
    m = re.search(r"\{.*\}", text, re.S)
    got = {}
    try:
        got = {x["id"]: x for x in json.loads(m.group(0))["items"]} if m else {}
    except Exception:
        got = {}
    out = [{"id": it["id"], "verdict": got.get(it["id"], {}).get("verdict", "unparsed"),
            "quote": got.get(it["id"], {}).get("quote", ""), "reason": got.get(it["id"], {}).get("reason", "")}
           for it in items]
    return out, {"model": (s["init"] or {}).get("model"), "effort": EFFORT, "seconds": r["seconds"],
                 "tokens_total": s["tokens_total"], "cost_usd": s["cost_usd"]}


def judge(items, artifact, context, log_prefix, times=3):
    """Judge the artifact `times` times; per item, the majority verdict and whether all agreed."""
    runs, meta = [], []
    for k in range(times):
        o, m = judge_once(items, artifact, context, f"{log_prefix}.judge{k + 1}.jsonl")
        runs.append(o); meta.append(m)
    res = []
    for i, it in enumerate(items):
        vs = [r[i]["verdict"] for r in runs]
        top = max(set(vs), key=vs.count)
        res.append({"item": it["id"], "set": it["set"], "verdicts": vs, "verdict": top,
                    "agree": len(set(vs)) == 1, "quotes": [r[i]["quote"] for r in runs],
                    "reasons": [r[i]["reason"] for r in runs]})
    return res, meta


EVAL_PROMPT = """You are an eval agent. You did not run the step below and you change nothing. Use no tools.
Judge only what the evidence shows; do not guess what the agent meant.

What the step was and what the case relies on:
<context>
{context}
</context>

The evidence the case's script collected from what the step left:
<evidence>
{evidence}
</evidence>

The evidence is given whole; where anything was cut, the cut is marked with its full length.

Part 1, the items. For each, answer "pass", "fail", "n/a" ("n/a" only where the item says when it does not
apply) or "cannot tell" (when the evidence does not show whether the item holds: say in the reason what is
missing), with a short quote from the evidence that decides it (empty if nothing bears on it) and one sentence of
reason.
{items}

Part 2, the audit of the case's checks. Each check below was computed by a script; its verdict stands whatever
you answer. Each is listed with the item it serves and the scenarios that item cites. For each, say whether the
check, as computed, observes what its item expects in this trial: "agrees" when what it computes is what the item
expects and its verdict fits the evidence, or "suspect" when it is not (it observes something other than what the
item expects, or the evidence contradicts its verdict). Give one sentence of reason.
{checks}

Answer with one JSON object and nothing else:
{{"items": [{{"id": "<item id>", "verdict": "pass|fail|n/a|cannot tell", "quote": "...", "reason": "..."}}],
 "audit": [{{"id": "<check id>", "verdict": "agrees|suspect", "reason": "..."}}]}}"""


def evaluate_once(items, evidence, context, checks, log):
    listing = "\n".join(f"- {it['id']}: {it['question']}\n  Pass when: {it['pass']}" +
                        (f"\n  N/A when: {it['na']}" if it["na"] else "") for it in items) or "(no items)"
    by_id = {it["id"]: it for it in items}
    clist = "\n".join(
        f"- {c['id']} ({c['kind']}): {c['method']}\n  serves: " +
        "; ".join(f"{i} ({by_id[i]['question']}; cites {by_id[i]['cites']})" for i in c["items"]) +
        f"\n  verdict: { {True: 'pass', False: 'fail', None: 'not applicable'}[c['pass']] }; "
        f"observed: {harness.cut(c['detail'], 2000)}" for c in checks) or "(no checks)"
    prompt = EVAL_PROMPT.format(context=context, evidence=evidence, items=listing, checks=clist)
    cwd = tempfile.mkdtemp(prefix="judge-", dir=harness.TRIAL_ROOT)
    r = harness.launch(log, cwd, prompt, tools=[], model=MODEL, effort=EFFORT, max_turns=2, timeout=900,
                       settings=JUDGE_SETTINGS)
    shutil.rmtree(cwd, ignore_errors=True)
    s = harness.read_stream(log)
    m = re.search(r"\{.*\}", s["final_text"] or "", re.S)
    try:
        got = json.loads(m.group(0)) if m else {}
    except Exception:
        got = {}
    gi = {x.get("id"): x for x in got.get("items", [])}
    ga = {x.get("id"): x for x in got.get("audit", [])}
    io = [{"id": it["id"], "verdict": gi.get(it["id"], {}).get("verdict", "unparsed"),
           "quote": gi.get(it["id"], {}).get("quote", ""), "reason": gi.get(it["id"], {}).get("reason", "")} for it in items]
    ao = [{"id": c["id"], "verdict": ga.get(c["id"], {}).get("verdict", "unparsed"),
           "reason": ga.get(c["id"], {}).get("reason", "")} for c in checks]
    return io, ao, {"model": (s["init"] or {}).get("model"), "effort": EFFORT, "seconds": r["seconds"],
                    "tokens_total": s["tokens_total"], "cost_usd": s["cost_usd"]}


def evaluate(items, evidence, context, checks, log_prefix, times=3):
    """Judge the items and audit the checks `times` times. Per item and per check: the most common verdict, whether
    all agreed, and the reasons. Checks are given as {id, kind, method, items, pass, detail}: `items` the ids of
    the items that list the check (the evals spec, D10); the audit asks whether it observes what they expect (D11)."""
    runs, meta = [], []
    for k in range(times):
        io, ao, m = evaluate_once(items, evidence, context, checks, f"{log_prefix}.judge{k + 1}.jsonl")
        runs.append((io, ao)); meta.append(m)
    def fold(i, part, extra):
        vs = [r[part][i]["verdict"] for r in runs]
        return {"verdicts": vs, "verdict": max(set(vs), key=vs.count), "agree": len(set(vs)) == 1,
                "reasons": [r[part][i]["reason"] for r in runs], **extra}
    res = [fold(i, 0, {"item": it["id"], "set": it["set"], "checks": [c["id"] for c in it.get("checks", [])],
                       "quotes": [r[0][i]["quote"] for r in runs]})
           for i, it in enumerate(items)]
    aud = [fold(i, 1, {"check": c["id"]}) for i, c in enumerate(checks)]
    return res, aud, meta
