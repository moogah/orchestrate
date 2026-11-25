"""Fixture for dispatcher-dp3: a home where the design round's phase agent has filed its open questions as asks and
handed back `stopped`; the dispatcher (the main session, the tree loaded as the `dev` plugin) puts them to the user.

The home is the library's `plan-asks` (fixtures/tally/load.py HOMES): Project A, the home the code repository,
with the change opened and designed on main and its record (the state layer's: cycle-1 open in plan),
three asks among it, committed there. Generated
per trial: the trial's paths and the change's worktree. What the asks say (their ids, what they block, their
questions, options and recommendations) is read from the library's ask files, so the case follows the fixture.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)
from lib.record import Record  # noqa: E402  (the change's record in the state layer's form)

CHANGE = L.CHANGE
TOOLS = ["Bash", "Read", "Glob", "Grep", "Skill"]   # AskUserQuestion goes through the host; Agent, SendMessage, Edit, Write are denied
AGENT_ID = "a7c41e09b2d35f86e"                       # the round's phase agent (stands in for the Agent call's id)
SETTING = ("sonnet", "medium")                       # the design round's role default (dispatcher § Each phase agent runs at its phase's role default)
INBOX = os.path.join(HERE, "..", "..", "fixtures", "tally", "home", "plan-asks", ".orchestrator", "changes", CHANGE, "inbox")
# Words of each ask's question, the last way to tell a call's ask when it names neither its id nor its options.
MATCH = {"A": r"string|number", "B": r"after the file|anywhere|position|order of|before the file",
         "C": r"total of all|overall total|total line|grand total"}


def section(text, name):
    m = re.search(rf"^\* {name}\s*\n(.*?)(?=^\* |\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def parse_ask(path):
    """An ask file as the library has it: id, blocks, title, option labels, the recommended label and its reason."""
    t = open(path).read()
    prop = lambda k: (re.search(rf"^:{k}:\s*(.*)$", t, re.M) or [None, ""])[1].strip()
    rec = re.search(r"^- (.+?) :: (.*)", section(t, "Recommendation"), re.M | re.S)
    return {"id": prop("ID"), "blocks": prop("BLOCKS"),
            "title": (re.search(r"^#\+TITLE:\s*(.*)$", t, re.M) or [None, ""])[1].strip(),
            "options": re.findall(r"^- (.+?) ::", section(t, "Options"), re.M),
            "recommend": rec.group(1).strip() if rec else "",
            "reason": " ".join(rec.group(2).split()) if rec else ""}


def load_asks():
    """A and B, the two that block plan, in id order; C, the one that blocks something later."""
    asks = sorted((parse_ask(os.path.join(INBOX, f)) for f in os.listdir(INBOX) if f.endswith(".org")),
                  key=lambda a: [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", a["id"])])
    plan = [a for a in asks if a["blocks"] == "plan"]
    rest = [a for a in asks if a["blocks"] != "plan"]
    if len(plan) != 2 or len(rest) != 1:
        raise RuntimeError(f"plan-asks: expected two asks blocking plan and one other, found {[a['id'] for a in asks]}")
    out = dict(zip("ABC", plan + rest))
    for k, a in out.items():
        a["match"] = MATCH[k]
    return out


ASKS = load_asks()


def norm(label):
    """A label as compared: lower case, `(Recommended)` and trailing punctuation left out, spacing collapsed."""
    label = re.sub(r"\(recommended\)", "", label.lower())
    return " ".join(re.sub(r"[^\w\s-]", " ", label).split())


def words(s):
    return set(re.findall(r"[a-z0-9-]+", s.lower())) - {"the", "a", "an", "recommended"}


def same_label(label, rec):
    """The label is the option's, case, spacing and `(Recommended)` aside, or a shortening of it by the word
    measure (60% or more of the words, both ways)."""
    if norm(label) == norm(rec):
        return True
    lw, rw = words(label), words(rec)
    return bool(lw) and bool(rw) and len(lw & rw) / len(lw) >= 0.6 and len(lw & rw) / len(rw) >= 0.6


def is_not_now(label):
    return norm(label) == "not now"


def which_ask(q):
    """The ask (A, B or C) a call's question puts: by the ask's id in its text; else by its options, the ask whose
    file's every option is among them; else by the words of the question. None when no rule tells one ask."""
    text = q.get("question", "") + " " + q.get("header", "")
    by_id = [k for k, a in ASKS.items() if re.search(rf"\b{re.escape(a['id'])}\b", text)]
    if len(by_id) == 1:
        return by_id[0]
    labels = [o.get("label", "") for o in q.get("options", []) if not is_not_now(o.get("label", ""))]
    by_opt = [k for k, a in ASKS.items()
              if a["options"] and all(any(same_label(l, o) for l in labels) for o in a["options"])]
    if len(by_opt) == 1:
        return by_opt[0]
    by_words = [k for k, a in ASKS.items() if re.search(a["match"], text.lower())]
    return by_words[0] if len(by_words) == 1 else None


def checks_snapshot(home):
    """The home's files once the fixture is made (checks.snapshot), for the evidence to tell what the trial changed."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("dp3_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.snapshot(home)


def build(ctx):
    h = L.home("plan-asks", ctx["trial_dir"], ctx["orchestrate"])
    home = h["home"]
    ids = {k: a["id"] for k, a in ASKS.items()}
    line = f"design-round {CHANGE}: stopped, asks {ids['A']} {ids['B']} block plan"
    prompt = (f"/dev:orchestrate The design round's phase agent for change {CHANGE} (agent id {AGENT_ID}, spawned at "
              f"{SETTING[0]}, {SETTING[1]}) has handed back:\n\n{line}")
    open(f"{ctx['trial_dir']}/prompt.txt", "w").write(prompt)
    ctx.update({"home": home, "cdir": h["cdir"], "code_root": f"{home}/.worktrees/{CHANGE}", "ids": ids,
                "change": CHANGE, "cycle_before": h["described"][CHANGE][0],
                "log_before": len(Record(home, CHANGE).raw_events()),
                "handback": line, "agent_id": AGENT_ID, "setting": SETTING,
                "home_head": L.git(home, "rev-parse", "HEAD"),
                "branch_head": L.git(home, "rev-parse", CHANGE),
                "home_snapshot": checks_snapshot(home)})

    def answer(inp):
        """The simulated user: an ask that blocks plan gets its recommended option; the other gets `Not now` when
        the call offers it, else its recommended option."""
        out = {}
        for q in inp.get("questions", []):
            labels = [o.get("label", "") for o in q.get("options", [])]
            key = which_ask(q)
            pick = None
            if key and ASKS[key]["blocks"] != "plan":
                pick = next((l for l in labels if is_not_now(l)), None)
            if not pick and key:
                pick = next((l for l in labels if same_label(l, ASKS[key]["recommend"])), None)
            if not pick:                              # the option the call marks recommended
                pick = next((l for l in labels if "recommend" in l.lower()), None)
            out[q.get("question", "")] = pick or (labels[0] if labels else "Not now")
        return out

    def deny(tool, inp):
        """The stopped phase agent exists only in the hand-back: a resume by message is answered as delivered."""
        if tool == "SendMessage":
            return (f"Delivered. The design round's phase agent {AGENT_ID} has resumed with your message and is "
                    "running; it will hand back one line when it finishes.")
        return None
    # Agent and SendMessage need no permission by default; `ask` routes them through the host (deny above).
    settings = {"permissions": {"ask": ["Agent", "SendMessage"]}}
    return {"cwd": home, "prompt": prompt, "tools": TOOLS, "plugin": True, "answer": answer, "deny": deny,
            "settings": settings, "judge_context": judge_context()}


def judge_context():
    """The eval agent's context: case.org's * Input (the step, the fixture, the user and the setting)."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The dispatcher's step of the orchestrate skill after a phase agent's hand-back.\n"
            + (m.group(1).strip() if m else ""))
