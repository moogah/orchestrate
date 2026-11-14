"""A trial's attention cost (skill-evals § A result carries its attention cost; the terms are in
orchestrate/docs/glossary.org). The formula, approved by the user 2026-11-14 (research/skill-cost/brief.org):

    attention = sum over responses r of [ 1 + reading_minutes(r) + avoidability(r) ]
              + reading_minutes(handed reading)
    reading_minutes(words) = words / 238          (Brysbaert 2019: silent reading of non-fiction)
    avoidability in {0, 0.5, 1}: not, partly, fully avoidable; 0 where there is no rating

The parts are kept in the row, so a changed formula is computed again from the history (`compute`).

A /response/ is a moment the user must answer for the run to go on. In a trial: each AskUserQuestion the host
answered (a question), each other call put to the host and answered (a permission), and each further message the
host sent after a result (a message). Calls the host answers in place of the session's own agents (Agent,
SendMessage) are not the user's, nor is the call a trial stops at. What the user read to give a response is the
main thread's text since the previous response, and for a question its questions and options, for a permission
the call's input. The /handed reading/ is the main thread's text after the last response.
"""
import json, os, re

WPM = 238
AVOIDABILITY = {"not avoidable": 0.0, "partly avoidable": 0.5, "fully avoidable": 1.0}
SIMULATED = {"Agent", "SendMessage"}    # routed to the host to stand in for the session's own agents


def words(text):
    return len(re.findall(r"\S+", text or ""))


def minutes(n):
    return round(n / WPM, 3)


def _asked(tool, inp):
    if tool == "AskUserQuestion":
        return "\n".join(f"{q.get('question', '')}\n" + "\n".join(f"{o.get('label', '')}: {o.get('description', '')}"
                                                                    for o in q.get("options", []))
                         for q in inp.get("questions", []))
    return json.dumps(inp)


def responses(log, answers_path):
    """The trial's responses and handed reading, from its stream (and the answers file, for messages sent).
    Returns ({"responses": [...], "handed": {...}}, the text read for each response, for the eval agent)."""
    sent = []
    if answers_path and os.path.exists(answers_path):
        for line in open(answers_path):
            try: a = json.loads(line)
            except Exception: continue
            if "sent" in a:
                sent.append(a["sent"])
    stop = stopped_call(answers_path)
    out, shown, text = [], [], []
    results = 0
    for line in open(log):
        try: ev = json.loads(line)
        except Exception: continue
        t = ev.get("type")
        if t == "assistant" and not ev.get("parent_tool_use_id"):
            for c in ev["message"].get("content", []):
                if c.get("type") == "text":
                    text.append(c.get("text", ""))
        elif t == "control_request" and ev.get("request", {}).get("subtype") == "can_use_tool":
            req = ev["request"]; tool = req.get("tool_name")
            if tool in SIMULATED:
                continue
            if tool == stop:                     # the call the trial stops at is refused unrun: no response
                stop = None
                continue
            kind = "question" if tool == "AskUserQuestion" else "permission"
            asked = _asked(tool, req.get("input", {}))
            read = "\n".join(text) + "\n" + asked
            out.append({"kind": kind, "tool": tool, "words": words(read), "reading_min": minutes(words(read))})
            shown.append(read); text = []
        elif t == "result":
            if results < len(sent):
                read = "\n".join(text)
                out.append({"kind": "message", "words": words(read), "reading_min": minutes(words(read))})
                shown.append(read + f"\n[the user's message: {sent[results]}]"); text = []
            results += 1
    handed = "\n".join(text)
    return ({"responses": out, "handed": {"words": words(handed), "reading_min": minutes(words(handed))}}, shown)


def stopped_call(answers_path):
    """A trial stopped at its case's point puts that call to the host; it is no response. Returns the tool."""
    if answers_path and os.path.exists(answers_path):
        for line in open(answers_path):
            try: a = json.loads(line)
            except Exception: continue
            if "stopped_at" in a:
                return a["stopped_at"]
    return None


def compute(parts):
    """The attention cost from the row's parts (re-runnable when the formula changes)."""
    total = sum(1 + r["reading_min"] + (r.get("avoidability") or 0.0) for r in parts["responses"])
    return round(total + parts["handed"]["reading_min"], 3)
