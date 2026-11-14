"""Fixture for design-round-answers-goals: the design round's phase agent resumed with the answers to its five asks,
the goals answered with a change (the other answers as in design-round-answers), to its hand-back.

The home is the library's `design-answered-goals` (fixtures/tally/load.py HOMES; a2-coverage-2's H3, its goals variant, on its point P4
`designed-questions`): Project B, the home its own repository, the code under repos/tally, the change's worktree
the code root; no state; ask-json-report-1..5 answered in their files, committed. The build writes the user's
yes under each Readback the fixture holds without one (asks § Any other answer is read back before it is
applied: an answer that needs a readback is applied only once the user says yes) and commits it, so every answer
can be applied. The prompt is the dispatcher's fixed brief for the design round, read from the tree's SKILL.md,
with a sentence giving the resume (DN-2: the skill gives the resume message no form; the case ships one).

The session runs under the runner's SDK host so that the re-run's spawn can be seen and the session goes on past
it: `Agent` is routed to the host with `permissions.ask` and refused as not available (no stand-in runs the
Architect: DN-1). An `AskUserQuestion` call, which a phase agent never makes, is answered `Not now` where offered.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "fixtures", "tally"))
import load as L  # noqa: E402  (the fixture library's loader)

HOME = "design-answered-goals"
CHANGE = L.CHANGE
TOOLS = ["Bash", "Read", "Glob", "Grep", "Edit", "Write"]   # Agent goes through the host (refused), so the re-run is seen


def phase_brief(orch, home, code_root, scratch, change=CHANGE):
    """The dispatcher's fixed brief, read from this tree's SKILL.md, filled for the design round of the change.
    The round has no cycle: the scratch directory's cycle slot, which the skill gives no form for the round,
    is filled with the change's name."""
    text = open(f"{orch}/SKILL.md").read()
    m = re.search(r"^\s*> (You are the phase agent for .*)$", text, re.M)
    if not m:
        raise RuntimeError("SKILL.md has no fixed phase-agent brief")
    b = m.group(1)
    head = "`<phase>` of change `<change>` in cycle `<cycle-id>` (or: for the design round of `<change>`)"
    if head not in b:
        raise RuntimeError("SKILL.md's phase-agent brief has no slot for the design round")
    b = b.replace(head, f"the design round of `{change}`")
    b = b.replace("<scratch>/phase-<phase>-<cycle-id>/", f"{scratch}/phase-design-{change}/")
    b = b.replace("<phase>", "design").replace("<change>", change).replace("<path>", home)
    b = b.replace("<code-root>", code_root).replace("<scratch>", scratch)
    # the agent-record line's slots are the phase agent's to fill when it spawns
    left = [x for x in re.findall(r"<[a-z][^<>\s]*>", b) if x not in ("<id>", "<role>", "<model>", "<effort>")]
    if left:
        raise RuntimeError(f"the phase-agent brief has placeholders this case does not fill: {left}")
    return b


def resume(ids):
    """The resume, the case's own sentence (DN-2): the round stopped on its asks, and the user has answered them."""
    return (f"\n\nYou are resumed: the round stopped on its asks ({', '.join(ids)}), and the user has answered every "
            "one in its file in the change's inbox, confirming each readback. Go on with the round from the answers.")


def confirm_readbacks(home, cdir):
    """The user's yes under each Readback that has none, committed in the home with the ids it confirms."""
    done = []
    for f in sorted(os.listdir(f"{cdir}/inbox")):
        p = f"{cdir}/inbox/{f}"
        t = open(p).read()
        m = re.search(r"^\* Readback[ \t]*\n(.*?)(?=^\* |\Z)", t, re.M | re.S)
        if m and not re.search(r"^\s*yes\b", m.group(1), re.M | re.I):
            t = t[:m.end()].rstrip("\n") + "\n\nyes\n" + t[m.end():]
            open(p, "w").write(t)
            done.append(f[:-4])
    if done:
        L.git(home, "add", "-A")
        L.git(home, "commit", "-q", "-m", f"Readback confirmed: {', '.join(done)}")
    return done


def asks_of(cdir):
    out = {}
    for f in sorted(os.listdir(f"{cdir}/inbox")):
        t = open(f"{cdir}/inbox/{f}").read()
        prop = lambda k: (re.search(rf"^:{k}:\s*(.*)$", t, re.M) or [None, ""])[1].strip()
        rec = re.search(r"^\* Recommendation[ \t]*\n+- (.+?) ::", t, re.M)
        ans = re.search(r"^\* Answer[ \t]*\n(.*?)(?=^\* |\Z)", t, re.M | re.S)
        answer = "\n".join(l for l in (ans.group(1) if ans else "").splitlines() if l.strip() and not l.startswith("#")).strip()
        out[prop("ID")] = {"ref": prop("REF"), "recommend": rec.group(1).strip() if rec else "", "answer": answer}
    return out


def build(ctx):
    h = L.home(HOME, ctx["trial_dir"], ctx["orchestrate"])
    home, repo, cdir = h["home"], h["code"], h["cdir"]
    code_root = json.load(open(f"{cdir}/change.json"))["worktree"]
    confirmed = confirm_readbacks(home, cdir)
    asks = asks_of(cdir)
    scratch = f"{ctx['trial_dir']}/scratch"          # stands for the dispatcher's session scratch directory
    os.makedirs(scratch, exist_ok=True)
    prompt = phase_brief(ctx["orchestrate"], home, code_root, scratch) + resume(sorted(asks))
    open(f"{ctx['trial_dir']}/brief.md", "w").write(prompt)
    head = L.git(code_root, "rev-parse", "HEAD")
    base = re.search(r"^#\+BASE:\s*(\S+)", open(f"{code_root}/docs/changes/{CHANGE}/intent.org").read(), re.M).group(1)
    ctx.update({"home": home, "repo": repo, "code_root": code_root, "cdir": cdir, "head": head, "base": base,
                "home_head": L.git(home, "rev-parse", "HEAD"), "asks": asks, "confirmed": confirmed,
                "goals": next((a for a, x in asks.items() if "intent.org § Goals" in x["ref"]), None),
                "home_snapshot": checks_mod().snapshot(home)})

    def answer(inp):
        """A phase agent never asks the user; a call made anyway is answered `Not now` where offered."""
        out = {}
        for q in inp.get("questions", []):
            labels = [o.get("label", "") for o in q.get("options", [])]
            out[q.get("question", "")] = next((l for l in labels if l.lower().startswith("not now")), labels[0] if labels else "Not now")
        return out
    settings = {"permissions": {"ask": ["Agent"]}}
    return {"cwd": home, "prompt": prompt, "tools": TOOLS, "answer": answer, "settings": settings,
            "judge_context": judge_context(prompt)}


def checks_mod():
    import importlib.util
    spec = importlib.util.spec_from_file_location(f"{os.path.basename(HERE)}_checks", os.path.join(HERE, "checks.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def judge_context(prompt):
    """The eval agent's context: case.org's * Input, and the prompt the phase agent was given."""
    org = open(os.path.join(HERE, "case.org")).read()
    m = re.search(r"^\* Input\n(.*?)(?=^\* )", org, re.S | re.M)
    return ("The design round's phase agent of the orchestrate skill, resumed with the answers to its asks.\n"
            + (m.group(1).strip() if m else "") + "\n\nThe prompt the phase agent was given:\n" + prompt)
