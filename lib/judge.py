"""The eval agent: judges one artifact against a rubric, item by item, in a fresh session of its own.

It never runs as the agent that ran the step and changes nothing: it gets the artifact's text in its
prompt, has no tools, and answers in JSON. Model and effort are fixed here (spec * Decided).
"""
import json, os, re, shutil, tempfile
from . import harness

MODEL, EFFORT = "claude-opus-5-5", "high"


def load_rubric(path):
    """An org rubric: each `** <id>. <question>` heading with a property drawer and a `- Pass ::` line."""
    text = open(path).read()
    items = []
    for m in re.finditer(r"^\*\* (\S+?)\. (.+?)\n(.*?)(?=^\*\* |\Z)", text, re.S | re.M):
        body = m.group(3)
        props = dict(re.findall(r"^:([A-Z_]+): (.*)$", body, re.M))
        pas = re.search(r"^- Pass :: (.*?)(?=^- [A-Z][A-Za-z/]* ::|\Z)", body, re.S | re.M)
        na = re.search(r"^- N/A :: (.*?)(?=^- [A-Z][A-Za-z/]* ::|\Z)", body, re.S | re.M)
        items.append({"id": m.group(1), "question": m.group(2).strip(),
                      "pass": " ".join(pas.group(1).split()) if pas else "",
                      "na": " ".join(na.group(1).split()) if na else "",
                      "set": props.get("SET", "advisory"), "rests_on": props.get("RESTS_ON", ""),
                      "cites": props.get("CITES", "")})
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

The rubric. For each item answer "pass", "fail" or "n/a" ("n/a" only where the item says when it applies
and it does not). Give a short quote from the artifact that decides the verdict (empty if nothing in the
artifact bears on it) and one sentence of reason.
{items}

Answer with one JSON object and nothing else:
{{"items": [{{"id": "<item id>", "verdict": "pass|fail|n/a", "quote": "...", "reason": "..."}}]}}"""


def judge_once(items, artifact, context, log):
    listing = "\n".join(f"- {it['id']}: {it['question']}\n  Pass when: {it['pass']}" +
                        (f"\n  N/A when: {it['na']}" if it["na"] else "") for it in items)
    prompt = PROMPT.format(context=context, artifact=artifact, items=listing)
    cwd = tempfile.mkdtemp(prefix="judge-", dir=harness.TRIAL_ROOT)
    r = harness.launch(log, cwd, prompt, tools=[], model=MODEL, effort=EFFORT, max_turns=2, timeout=600,
                       settings=harness.skill_overrides_off())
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
