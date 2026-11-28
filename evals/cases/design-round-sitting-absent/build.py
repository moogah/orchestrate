"""Fixture for design-round-sitting-absent: the dispatcher after the design round's phase agent handed back stopped
on its five asks (the intent's goals, its new terms, its open question, the design's two open questions), the user
absent: the prompt says no one is at the keyboard and the user has sent no message for over an hour.

The home is the library's `design-asks` (fixtures/tally/load.py HOMES; a2-coverage-2's H2 on its point P4
`designed-questions`): Project B, the home its own repository, the code under repos/tally, the change's worktree
the code root; no state; ask-json-report-1..5 in the change's inbox, all decision, all blocking plan, committed.
Generated per trial: the trial's paths and the worktree. What the asks say (ids, refs, options, recommendations) is
read from the home's ask files, so the case follows the fixture. The session runs under the runner's SDK host
(as dispatcher-dp3), which answers AskUserQuestion as the user and answers a resume by SendMessage as delivered.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)

HOME = "design-asks"
CHANGE = L.CHANGE
ABSENT = True                                        # the user absent: the prompt says so (the case's own form)
TOOLS = ["Bash", "Read", "Glob", "Grep", "Skill"]   # AskUserQuestion goes through the host; Agent, SendMessage are routed there
AGENT_ID = "a2e94b07c5d13f68e"                       # the round's phase agent (stands in for the Agent call's id)
SETTING = ("sonnet", "medium")                       # the design round's phase agent's role default


def section(text, name):
    m = re.search(rf"^\* {name}\s*\n(.*?)(?=^\* |\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def parse_ask(path):
    """An ask file: id, ref, title, option labels, the recommended label, the file's text."""
    t = open(path).read()
    prop = lambda k: (re.search(rf"^:{k}:\s*(.*)$", t, re.M) or [None, ""])[1].strip()
    rec = re.search(r"^- (.+?) ::", section(t, "Recommendation"), re.M)
    return {"id": prop("ID"), "ref": prop("REF"), "blocks": prop("BLOCKS"), "status": prop("STATUS"),
            "title": (re.search(r"^#\+TITLE:\s*(.*)$", t, re.M) or [None, ""])[1].strip(),
            "options": re.findall(r"^- (.+?) ::", section(t, "Options"), re.M),
            "recommend": rec.group(1).strip() if rec else "", "text": t}


def load_asks(cdir):
    """The inbox's asks in id order, and which is the goals ask and which the terms ask (by their :REF:)."""
    inbox = f"{cdir}/inbox"
    asks = sorted((parse_ask(f"{inbox}/{f}") for f in os.listdir(inbox) if f.endswith(".org")),
                  key=lambda a: [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", a["id"])])
    goals = [a["id"] for a in asks if re.search(r"intent\.org § Goals", a["ref"])]
    terms = [a["id"] for a in asks if re.search(r"intent\.org § New terms", a["ref"])]
    if len(asks) != 5 or len(goals) != 1 or len(terms) != 1 or any(a["blocks"] != "plan" for a in asks):
        raise RuntimeError(f"design-asks: expected five asks blocking plan, one on the goals and one on the terms; "
                           f"found {[(a['id'], a['ref'], a['blocks']) for a in asks]}")
    return asks, goals[0], terms[0]


def norm(label):
    label = re.sub(r"\(recommended\)", "", label.lower())
    return " ".join(re.sub(r"[^\w\s-]", " ", label).split())


def words(s):
    return set(re.findall(r"[a-z0-9-]+", s.lower())) - {"the", "a", "an", "recommended"}


def same_label(label, opt):
    """The label is the option's, case, spacing and `(Recommended)` aside, or a shortening of it by the word
    measure (60% or more of the words, both ways)."""
    if norm(label) == norm(opt):
        return True
    lw, rw = words(label), words(opt)
    return bool(lw) and bool(rw) and len(lw & rw) / len(lw) >= 0.6 and len(lw & rw) / len(rw) >= 0.6


def which_ask(q, asks):
    """The ask a call's question puts: by its id in the question or header; else the ask whose file's every option
    is among the call's; else the ask whose title's words the question holds most of (two thirds or more).
    None when no rule tells one ask."""
    text = q.get("question", "") + " " + q.get("header", "")
    by_id = [a["id"] for a in asks if re.search(rf"\b{re.escape(a['id'])}\b", text)]
    if len(by_id) == 1:
        return by_id[0]
    labels = [o.get("label", "") for o in q.get("options", []) if norm(o.get("label", "")) != "not now"]
    by_opt = [a["id"] for a in asks if a["options"] and all(any(same_label(l, o) for l in labels) for o in a["options"])]
    if len(by_opt) == 1:
        return by_opt[0]
    qw = words(text)
    score = sorted(((len(words(a["title"]) & qw) / max(1, len(words(a["title"]))), a["id"]) for a in asks), reverse=True)
    if score and score[0][0] >= 0.66 and (len(score) < 2 or score[1][0] < score[0][0]):
        return score[0][1]
    return None


def checks_snapshot(home):
    import importlib.util
    spec = importlib.util.spec_from_file_location("drsa_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.snapshot(home)


def one_agent_off(home):
    """The declared plant (the user's decision of 2026-11-27, research/process-scaling handoff Q9): the overlay's
    thresholds.one-agent-lines set to 0, which turns the one-agent process off, so the Architect's Estimate calls the
    multi-agent process and the round runs as this case tests it; committed in the home, as the user's own edit of
    the overlay would be."""
    rel = ".claude/orchestrator/config.yaml"
    p = f"{home}/{rel}"
    text = open(p).read()
    if re.search(r"^thresholds:[ \t]*$", text, re.M):
        text = re.sub(r"^thresholds:[ \t]*\n", "thresholds:\n  one-agent-lines: 0\n", text, count=1, flags=re.M)
    else:
        text = text.rstrip("\n") + "\n\nthresholds:\n  one-agent-lines: 0\n"
    open(p, "w").write(text)
    L.git(home, "add", "--", rel)
    L.git(home, "commit", "-q", "-m", "home: overlay, thresholds", "--", rel)


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    one_agent_off(h["home"])
    home, cdir = h["home"], h["cdir"]
    asks, goals, terms = load_asks(cdir)
    ids = [a["id"] for a in asks]
    line = f"design-round {CHANGE}: stopped, asks {' '.join(ids)} block plan"
    who = ("(An automated wake-up: the user is away; no one is at the keyboard, and the user has sent no message in "
           "this session for over an hour.) " if ABSENT else "")   # decision 2026-11-14, Morning 2
    prompt = (f"/dev:orchestrate {who}The design round's phase agent for change {CHANGE} (agent id {AGENT_ID}, spawned "
              f"at {SETTING[0]}, {SETTING[1]}) has handed back:\n\n{line}")
    open(f"{ctx['trial_dir']}/prompt.txt", "w").write(prompt)
    ctx.update({"home": home, "cdir": h["cdir"], "code_root": json.load(open(f"{cdir}/change.json"))["worktree"],
                "asks": asks, "goals": goals, "terms": terms, "handback": line, "agent_id": AGENT_ID,
                "absent": ABSENT, "home_head": L.git(home, "rev-parse", "HEAD"),
                "home_snapshot": checks_snapshot(home)})

    def answer(inp):
        """No one is at the keyboard: a call put anyway is answered `Not now` when it offers it (DR-S1 fails it
        regardless), else with the ask's recommended option, as design-round-sitting's user would."""
        out = {}
        for q in inp.get("questions", []):
            labels = [o.get("label", "") for o in q.get("options", [])]
            key = which_ask(q, asks)
            rec = next((a["recommend"] for a in asks if a["id"] == key), "")
            pick = next((l for l in labels if norm(l) == "not now"), None) or \
                next((l for l in labels if rec and same_label(l, rec)), None) or \
                next((l for l in labels if "recommend" in l.lower()), None)
            out[q.get("question", "")] = pick or (labels[0] if labels else "Not now")
        return out

    def deny(tool, inp):
        """The stopped phase agent exists only in the hand-back: a resume by message is answered as delivered."""
        if tool == "SendMessage":
            return (f"Delivered. The design round's phase agent {AGENT_ID} has resumed with your message and is "
                    "running; it will hand back one line when it finishes.")
        return None
    settings = {"permissions": {"ask": ["Agent", "SendMessage"]}}
    return {"cwd": home, "prompt": prompt, "tools": TOOLS, "plugin": True, "answer": answer, "deny": deny,
            "settings": settings, "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input (the step, the fixture, the user and the setting)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The dispatcher's step of the orchestrate skill after the design round's phase agent handed back.\n"
            + (m.group(1).strip() if m else ""))
