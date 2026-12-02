#!/usr/bin/env python3
"""Run eval cases of the orchestrate skill on one or more trees, and append each trial to history.jsonl.

  evals/run.py CASE [CASE...] --tree main --tree state-layer [--trials N] [--no-judge] [--validate]

A tree is a ref of ~/src/orchestrate (main, state-layer, a sha) or a worktree path (read at its HEAD).
A case names a capability (:CAPABILITY:) and its checks and rubric items cite that spec's scenarios
(`<capability> § <title>`); the run refuses a case that cites a scenario the spec does not have. A case
not yet on a spec names an outcome (:OUTCOME:) from the frozen outcome list instead.
--validate runs one trial whose result is kept but does not count, for the validation a new or changed case
needs (spec: "A case is validated before its trials count").
Spec: orchestrate/docs/specs/skill-evals.org on branch skill-evals.
"""
import argparse, datetime, importlib.util, json, os, re, shutil, sys, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import attention, harness, judge, telemetry  # noqa: E402

RECEIVER = None          # the run's OTLP receiver (lib/telemetry.py); None for --build-only

EVALS = harness.EVALS
HISTORY = f"{EVALS}/history.jsonl"
RESULTS = f"{EVALS}/results"
# The specs the cases test and the frozen outcome list, read from the tree under test at its commit
# (orchestrate/docs/specs/<capability>.org, orchestrate/docs/outcomes.org): each tree's citations are checked
# against its own specs. SKILL_EVALS_SPECS (a directory) and SKILL_EVALS_OUTCOMES (a file) override them.
SPECS_REL = "orchestrate/docs/specs"
OUTCOMES_REL = "orchestrate/docs/outcomes.org"
SPECS = os.environ.get("SKILL_EVALS_SPECS")
OUTCOMES = os.environ.get("SKILL_EVALS_OUTCOMES")
CITE = re.compile(r"([a-z][a-z0-9/-]*) § ([^;|]+?)\s*(?=;|$)")


def load_case(cid):
    d = f"{EVALS}/cases/{cid}"
    org = open(f"{d}/case.org").read()
    drawer = re.search(r":PROPERTIES:\n(.*?):END:", org, re.S).group(1)
    props = dict(re.findall(r"^:([A-Z_]+): (.*)$", drawer, re.M))

    def mod(name):
        spec = importlib.util.spec_from_file_location(f"{cid}.{name}", f"{d}/{name}.py")
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
    return {"id": cid, "dir": d, "props": props, "build": mod("build"), "checks": mod("checks")}


def tree_text(tree, rel):
    """A file of the tree at its commit, or None when the commit has no such file."""
    r = harness.sh(["git", "-C", tree["source"], "show", f"{tree['commit']}:{rel}"])
    return r.stdout if r.returncode == 0 else None


def spec_text(capability, tree):
    """A spec's text: from SKILL_EVALS_SPECS when set, else from the tree under test at its commit."""
    if SPECS:
        p = f"{SPECS}/{capability}.org"
        return open(p).read() if os.path.exists(p) else None
    return tree_text(tree, f"{SPECS_REL}/{capability}.org")


def spec_names(tree):
    """The capabilities the tree's specs name (or SKILL_EVALS_SPECS's)."""
    if SPECS:
        return sorted(f[:-4] for f in os.listdir(SPECS) if f.endswith(".org"))
    ls = harness.sh(["git", "-C", tree["source"], "ls-tree", "--name-only", f"{tree['commit']}:{SPECS_REL}"]).stdout
    return sorted(f[:-4] for f in ls.split() if f.endswith(".org"))


def specs_where(tree):
    return SPECS or f"{tree['label']} {tree['commit'][:7]}:{SPECS_REL}"


def scenarios(capability, tree):
    """The scenario titles of a spec, with each one's :TEST: property when it has one."""
    text = spec_text(capability, tree)
    if text is None:
        return None
    out = {}
    for m in re.finditer(r"^\*\*\* Scenario: (.+?)\n(:PROPERTIES:\n.*?:END:\n)?", text, re.M | re.S):
        t = re.search(r"^:TEST:\s*(.*)$", m.group(2) or "", re.M)
        out[m.group(1).strip()] = t.group(1).strip() if t else None
    return out


def citations(case):
    """[(item id, kind, ["<capability> § <title>", ...])] from the :CITES: of the case's expected result and its
    rubric. A check cites through the items it is listed under (the evals spec, D10)."""
    out = []
    for kind, it in eval_items(case):
        out.append((it["id"], kind, [f"{c} § {t.strip()}" for c, t in CITE.findall(it["cites"])]))
    return out


def eval_items(case):
    """[(kind, item)]: the case's expected result (expected.org) and its rubric, the items the eval agent judges."""
    out = []
    if os.path.exists(f"{case['dir']}/expected.org"):
        out += [("expected", it) for it in judge.load_rubric(f"{case['dir']}/expected.org")]
    if case["props"].get("RUBRIC"):
        out += [("rubric", it) for it in judge.load_rubric(f"{EVALS}/rubrics/{case['props']['RUBRIC']}.org")]
    return out


def item_checks(case):
    """{check id: {kind, method, items}} from the checks each item of expected.org lists: its kind, what it
    computes (the fullest of its listings) and the items it serves. Empty for a case without expected.org."""
    out = {}
    for kind, it in eval_items(case):
        if kind != "expected":
            continue
        for c in it["checks"]:
            e = out.setdefault(c["id"], {"kind": c["kind"], "method": "", "items": []})
            e["items"].append(it["id"])
            if len(c["method"]) > len(e["method"]):
                e["method"] = c["method"]
            if c["kind"] != e["kind"]:
                e["kind"] = "conflict"
    return out


def unlisted_checks(case):
    """Check ids computed in checks.py that no item lists, and listed ones checks.py does not compute, and any
    check given two kinds: each refuses the case (spec: every check is named by at least one item)."""
    listed = item_checks(case)
    if not listed:
        return []
    computed = set(re.findall(r'"([A-Z]{2}-S\d+) ', open(f"{case['dir']}/checks.py").read()))
    return ([f"{c} computed, listed under no item" for c in sorted(computed - set(listed))] +
            [f"{c} listed, not computed" for c in sorted(set(listed) - computed)] +
            [f"{c} listed with two kinds" for c, e in sorted(listed.items()) if e["kind"] == "conflict"])


def unknown_citations(case, tree):
    """Citations that name no scenario of their spec, on the tree under test."""
    bad, specs = [], {}
    for tid, _, cs in citations(case):
        for c in cs:
            cap, title = c.split(" § ", 1)
            specs.setdefault(cap, scenarios(cap, tree))
            if specs[cap] is None or title not in specs[cap]:
                bad.append(f"{tid}: {c}")
    return bad


def outcomes_text(tree):
    return open(OUTCOMES).read() if OUTCOMES else (tree_text(tree, OUTCOMES_REL) or "")


def outcome_ids(tree):
    return set(re.findall(r"^\*\* (O-[A-Z]+-\d+)\.", outcomes_text(tree), re.M))


def case_ids():
    return sorted(d for d in os.listdir(f"{EVALS}/cases") if os.path.exists(f"{EVALS}/cases/{d}/case.org"))


def leaks(case, tdir, skills):
    """What in the trial's reach names a case or what its fixture plants: in the skill's copy, every case id,
    the fixture's path form and the case's :LEAK_WORDS:; in the fixture, every case id, "planted" and "fixture"."""
    # The fixture by its path form: its name alone may be a plain word ("the measures tally").
    words = case_ids() + case["props"].get("FIXTURE", "tally/").split() + case["props"].get("LEAK_WORDS", "").split()
    hits = harness.leak_search([skills], words)
    hits += harness.leak_search([tdir], case_ids() + ["planted", "fixture", "Fixture", "example.invalid"],
                                skip=[skills, f"{tdir}/plugin"])
    return [f"{os.path.relpath(f, tdir)}: {w}" for f, w in hits]


TRIAL_SEQ = iter(range(1, 10000))
REFERENCE = "main"                                   # the reference skill: staleness is read on it alone


def git_ev(*a):
    """git in the evals' own repository, whose commits are the versions a result names."""
    return harness.sh(["git", "-C", harness.EVALS, *a])


def case_paths(case):
    """What runs, of a case: its directory but its document, and the fixture directories it uses (:FIXTURE:,
    by path form). A change to these is a new version of the case; a validation written into case.org is not."""
    d = os.path.relpath(case["dir"], harness.EVALS)
    fx = [f"fixtures/{f.strip('/')}" for f in case["props"].get("FIXTURE", "tally/").split()]
    # Both layouts, from the repository's top: the evals were their own repository (paths at its root) until
    # 2026-11-25, then a subtree of orchestrate's (under evals/), their commits kept. A log or diff over both
    # reads a case's history across the move; the subtree merge itself is a merge, which changing_commits skips.
    out = []
    for pre in ("", "evals/"):
        out += [f":(top){pre}{d}", f":(top,exclude){pre}{d}/case.org", *(f":(top){pre}{x}" for x in fx)]
    return out


def versions(case):
    """The versions a trial ran on, by git: the evals' commit, and the case's version (the last commit that
    changed what runs of it), each with whether uncommitted edits were present."""
    paths = case_paths(case)
    return {"evals_commit": git_ev("rev-parse", "HEAD").stdout.strip(),
            "evals_dirty": bool(git_ev("status", "--porcelain", "--", ".", ":(exclude)history.jsonl",
                                       ":(exclude)cases/*/case.org").stdout.strip()),
            "case_commit": git_ev("log", "-1", "--no-merges", "--format=%H", "--", *paths).stdout.strip(),
            "case_dirty": bool(git_ev("status", "--porcelain", "--", *paths).stdout.strip())}


NEUTRAL = "Validation-neutral:"   # a commit trailer: the change alters nothing a case tests (neutral.py's evidence)
# Commits found neutral after the fact, whose message cannot gain the trailer (history is never rewritten). Each is
# named with its full id, and read as if it carried the trailer. One goes here only on the user's word, with evidence.
NEUTRAL_LATER = {
    "713865d2a3e0e4da5b5ffd2071cd6c0212865393":
        "fixtures/tally/: conf-c's sources, the execute-conflicts home's cents-helper.md and make.py's premises, which "
        "only execute-conflict uses (validated again since); neutral.py's dry checks of 176 cases before and after "
        "show no build, leak or check result changed (2026-12-02, the user: \"yes\")",
}


def changing_commits(repo, since, until, paths):
    """The commits from since to until that touch paths and do not carry the Validation-neutral trailer and are not
    in NEUTRAL_LATER (merges aside: their parents' commits are listed). None when git cannot list them."""
    r = harness.sh(["git", "-C", repo, "log", "--no-merges", "--format=%H%x00%B%x01", f"{since}..{until}", "--", *paths])
    if r.returncode:
        return None
    out = []
    for rec in r.stdout.split("\x01"):
        sha, _, body = rec.strip("\n").partition("\x00")
        if sha and sha not in NEUTRAL_LATER and not re.search(rf"^{re.escape(NEUTRAL)}\s*\S", body, re.M):
            out.append(sha)
    return out


def validation(case, v):
    """(validated_at, counts): the commit :VALIDATED: names, and whether the case's trials count: what runs
    of it is unchanged since that commit and has no uncommitted edits. A run id alone (the form before
    2026-11-12) names no commit, and does not count."""
    tok = (case["props"].get("VALIDATED", "no").split() or ["no"])[0]
    r = git_ev("rev-parse", "--verify", "--quiet", f"{tok}^{{commit}}") if tok != "no" else None
    if not r or r.returncode:
        return None, False
    at = r.stdout.strip()
    same = git_ev("diff", "--quiet", at, "HEAD", "--", *case_paths(case)).returncode == 0
    if not same:   # changed, but only by commits marked validation-neutral
        same = changing_commits(harness.EVALS, at, "HEAD", case_paths(case)) == []
    return at, same and not v["case_dirty"]


def scenario_body(text, title):
    """A scenario's text in a spec, its heading line to the next heading; None when the spec has no such scenario."""
    if text is None:
        return None
    m = re.search(rf"^\*\*\* Scenario: {re.escape(title)}[ \t]*\n(.*?)(?=^\*+ |\Z)", text, re.M | re.S)
    return m.group(1).rstrip() if m else None


def validated_tree_commit(case):
    """The skills commit the validating trial ran on: :VALIDATED: <evals-commit> <run-id> t<n> (<tree>), looked up
    in history.jsonl by run id, case and trial. None when the form or the row is missing."""
    tok = case["props"].get("VALIDATED", "").split()
    if len(tok) < 3 or not tok[2].startswith("t") or not tok[2][1:].isdigit():
        return None
    run_id, trial = tok[1], int(tok[2][1:])
    try:
        with open(HISTORY) as f:
            for line in f:
                r = json.loads(line)
                if r.get("run_id") == run_id and r.get("case") == case["id"] and r.get("trial") == trial:
                    return harness.tree_commit((r.get("tree") or {}).get("commit"))
    except OSError:
        pass
    return None


def specs_changed(case, tree):
    """The scenarios the case cites whose text was changed, between the tree it was validated on and this tree, by
    a commit not marked validation-neutral (the user, 2026-11-16: editing a spec removes the validation of the
    cases citing what changed; 2026-11-25: a neutral commit's change to a scenario counts for nothing, whatever other
    commits touched the same spec meanwhile). A scenario renamed or removed counts as changed.
    ["<validation names no tree commit>"] when the validating trial cannot be found, so an unreadable validation
    never counts. SKILL_EVALS_SPECS, when set, stands for this tree's specs."""
    at = validated_tree_commit(case)
    if not at:
        return ["<validation names no tree commit>"]
    return scenarios_changed(sorted({c for _, _, cs in citations(case) for c in cs}), at, tree)


def scenarios_changed(cited, at, tree):
    """Of the cited scenarios (`<capability> § <title>`), those whose text differs between commit `at` and the
    tree and that a commit without the Validation-neutral trailer changed. With SKILL_EVALS_SPECS set there is no
    history to read, and any difference counts."""
    show = lambda rev, cap: (lambda r: r.stdout if r.returncode == 0 else None)(
        harness.sh(["git", "-C", harness.SKILLS_REPO, "show", f"{rev}:{SPECS_REL}/{cap}.org"]))
    caps = sorted({c.split("§", 1)[0].strip() for c in cited})
    if not SPECS and changing_commits(tree["source"], at, tree["commit"], [f"{SPECS_REL}/{c}.org" for c in caps]) == []:
        return []  # every commit touching the cited specs since the validation is marked validation-neutral
    texts, commits, changed = {}, {}, []
    for ref in cited:
        cap, title = (s.strip() for s in ref.split("§", 1))
        if cap not in texts:
            texts[cap] = (show(at, cap), spec_text(cap, tree))
        before, now = (scenario_body(t, title) for t in texts[cap])
        if before is None or now is None:
            changed.append(ref)     # not there at the validation, or renamed or removed since
            continue
        if before == now:
            continue
        if SPECS:
            changed.append(ref)
            continue
        if cap not in commits:      # the commits, not marked neutral, that touched this spec since the validation
            commits[cap] = changing_commits(tree["source"], at, tree["commit"], [f"{SPECS_REL}/{cap}.org"])
        if commits[cap] is None or any(scenario_body(show(f"{c}^", cap), title) != scenario_body(show(c, cap), title)
                                       for c in commits[cap]):
            changed.append(ref)     # one of them changed this scenario; a neutral commit's change alone does not count
    return changed


def stale(case):
    """The skill files the case names that changed on the reference skill since the commit it was built against
    (from where that commit meets the reference, so a case built on a branch is not stale for the branch's own
    changes). The same for every tree run: on another tree a difference is what the comparison measures."""
    built, paths = case["props"].get("BUILT_AGAINST"), case["props"].get("DEPENDS_ON", "").split()
    if not built or not paths:
        return []
    mb = harness.sh(["git", "-C", harness.SKILLS_REPO, "merge-base", harness.tree_commit(built), REFERENCE])
    if mb.returncode:
        return ["<commit not in repository>"]
    return harness.sh(["git", "-C", harness.SKILLS_REPO, "diff", "--name-only", mb.stdout.strip(), REFERENCE,
                       "--", *paths]).stdout.split()


def dry_check(case, ctx, setup, tdir):
    """The case's checks on the built fixture with an empty session (no claude, no judge): what each check reads in
    the start state, and that checks.py runs on this tree's record. Prints each check; records nothing."""
    log = f"{tdir}.dry.jsonl"                           # beside the trial's directory, not in it: a check may read its files
    open(log, "w").close()
    s = harness.read_stream(log)
    s.setdefault("final_text", "")
    ctx["_log"] = log
    try:
        checks, artifact = case["checks"].check(ctx, setup, s)
    except Exception as e:                               # a check that cannot run on this tree's record
        import traceback
        print(f"  checks.py raised: {e!r}\n" + "".join(traceback.format_exc().splitlines(True)[-6:]))
        return False
    for c in checks:
        mark = {True: "pass", False: "FAIL", None: "n/a "}[c["pass"]]
        print(f"  {mark} {c['id'][:100]} | {str(c.get('detail', ''))[:220]}")
    print(f"  evidence: {len(artifact or '')} characters")
    return True


SKILL_DIR_VAR = "${CLAUDE_SKILL_DIR}"


def fill_skill_dir(setup, orchestrate):
    """Write the trial's copy of the skill where a case's prompt still holds the skill-directory variable. Claude
    Code fills it when it loads SKILL.md; a case that reads the phase agent's fixed brief from the file gets it
    unfilled, and its agent then hunts for the skill (a `find` over the home directory, seen 2026-11-25). The
    harness already rewrites the install's path in the copy (materialize_tree); this is the same for the variable,
    in the one place every case's launch passes through."""
    if not isinstance(setup, dict):
        return
    if isinstance(setup.get("prompt"), str):
        setup["prompt"] = setup["prompt"].replace(SKILL_DIR_VAR, orchestrate)
    if isinstance(setup.get("then"), list):
        setup["then"] = [t.replace(SKILL_DIR_VAR, orchestrate) if isinstance(t, str) else t for t in setup["then"]]


def run_trial(case, tree, n, run_id, do_judge, counts, build_only=False, keep=False, v=None, validated_at=None,
              dry=False):
    p, cid = case["props"], case["id"]
    tdir = f"{harness.TRIAL_ROOT}/{run_id}/{next(TRIAL_SEQ):03d}"      # names no case: the path is in the agent's reach
    if os.path.exists(tdir):
        shutil.rmtree(tdir)
    os.makedirs(tdir)
    skills = f"{tdir}/skills"
    mt = harness.materialize_tree(tree, skills)
    ctx = {"trial_dir": tdir, "skills": skills, "orchestrate": f"{skills}/orchestrate", "tree": tree}
    source = [f"fixtures/{f.strip('/')}" for f in p.get("FIXTURE", "tally/").split()]
    before = git_ev("status", "--porcelain", "--", *source).stdout
    setup = case["build"].build(ctx)                      # writes the fixture copy under tdir; returns the launch
    fill_skill_dir(setup, ctx["orchestrate"])
    found = leaks(case, tdir, skills)
    if build_only or dry:
        print(f"{cid} {tree['label']} t{n}: built at {tdir}"
              + (f"; would be refused, answer in reach: {'; '.join(found)}" if found else "; no leak found"))
        if dry:
            dry_check(case, ctx, setup, tdir)
            if os.path.exists(f"{tdir}.dry.jsonl"):
                os.remove(f"{tdir}.dry.jsonl")
            if not keep:
                shutil.rmtree(tdir, ignore_errors=True)
        return None
    if found:
        print(f"refused: {cid} {tree['label']} t{n}: answer in reach: {'; '.join(found)}", file=sys.stderr)
        return None
    out = f"{RESULTS}/{run_id}/{cid}/{tree['label']}"
    os.makedirs(out, exist_ok=True)
    log = f"{out}/t{n}.jsonl"
    plugin = harness.plugin_wrapper(skills, f"{tdir}/plugin") if setup.get("plugin") else None
    stop_tools = tuple(getattr(setup.get("stop"), "tools", ()) or ())   # a stop at a tool is a refusal by the host
    tag = os.path.relpath(tdir, harness.TRIAL_ROOT)      # names the run and the trial's number, no case
    env = {**(setup.get("env") or {}), **(RECEIVER.env(tag) if RECEIVER else {})}
    if setup.get("answer") or setup.get("deny") or setup.get("then") or stop_tools:  # run as an SDK host: it answers
        r = harness.launch_host(log, setup["cwd"], setup["prompt"], setup["tools"], p["MODEL"], p["EFFORT"],  # the
                                int(p.get("MAX_TURNS", 80)), int(p.get("TIMEOUT", 1200)),  # user's calls, routed calls,
                                setup.get("answer") or harness.no_answer,                  # more messages, the stop
                                plugin_dir=plugin, settings=harness.trial_settings(tdir, setup.get("settings"), host=True),
                                env=env, deny=setup.get("deny"), then=setup.get("then"),
                                stop_tools=stop_tools)
    else:
        r = harness.launch(log, setup["cwd"], setup["prompt"], setup["tools"], p["MODEL"], p["EFFORT"],
                           int(p.get("MAX_TURNS", 80)), int(p.get("TIMEOUT", 1200)), stop=setup.get("stop"),
                           plugin_dir=plugin, settings=harness.trial_settings(tdir, setup.get("settings")), env=env)
    s = harness.read_stream(log)
    tel = None
    if RECEIVER:                                         # working time and the cost split by agent
        RECEIVER.settle(tag)
        spawns = [{k: c["input"].get(k) for k in ("description", "subagent_type")} for c in s["calls"] if c["name"] == "Agent"]
        tel = telemetry.summarize(RECEIVER.path, tag, spawns)
    att, shown = attention.responses(log, f"{log}.answers.jsonl")
    ctx["_log"] = log                                    # the transcript, for checks that need event order
    checks, artifact = case["checks"].check(ctx, setup, s)
    listed = item_checks(case)
    for c in checks:                                     # kind and items from expected.org, where the case has one
        e = listed.get(c["id"].split()[0])
        if e:
            c.update({"kind": e["kind"], "items": e["items"], "method": e["method"]})
    if artifact is not None:
        open(f"{out}/t{n}.artifact.txt", "w").write(artifact)
    rubric, audit, jmeta = [], [], []
    items = [it for _, it in eval_items(case)]
    if do_judge and items and artifact:
        if os.path.exists(f"{case['dir']}/expected.org"):     # judge the items and audit the checks
            cl = [{**c, "id": c["id"].split()[0]} for c in checks]
            rubric, audit, avoid, jmeta = judge.evaluate(items, artifact, setup.get("judge_context", ""), cl,
                                                         f"{out}/t{n}", times=int(p.get("JUDGINGS", 3)),
                                                         responses=shown)
            for resp, av in zip(att["responses"], avoid):
                resp["avoidability_verdict"] = av["verdict"]
                resp["avoidability"] = attention.AVOIDABILITY.get(av["verdict"])
                resp["avoidability_reasons"] = av["reasons"]
        else:                                                   # a case not yet moved: its rubric only
            rubric, jmeta = judge.judge(items, artifact, setup.get("judge_context", ""),
                                        f"{out}/t{n}", times=int(p.get("JUDGINGS", 3)))
    after = git_ev("status", "--porcelain", "--", *source).stdout
    init = s["init"] or {}
    details = f"{out}/t{n}.details.json"                 # local, under the retention rule: what the row leaves out
    att["cost"] = attention.compute(att)
    json.dump({"checks": checks, "rubric": rubric, "audit": audit, "judge": jmeta, "trial_dir": tdir,
               "attention_read": shown, "telemetry": tel,
               "transcript": os.path.relpath(log, harness.WORKSPACE)}, open(details, "w"), indent=1)
    rec = {
        "run_id": run_id, "at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
        "case": cid, "capability": p.get("CAPABILITY"), "outcome": p.get("OUTCOME"),
        "cites": {tid: cs for tid, _, cs in citations(case)} if p.get("CAPABILITY") else {}, "step": p["STEP"], "trial": n, "counts": counts,
        "tree": {k: tree[k] for k in ("branch", "commit", "label", "uncommitted_ignored")},
        "versions": {**(v or {}), "validated_at": validated_at},
        "model_id": init.get("model"), "effort": p["EFFORT"], "harness_version": init.get("claude_code_version"),
        "wall_s": r["seconds"], "tokens": s["tokens"], "tokens_total": s["tokens_total"], "cost_usd": s["cost_usd"],
        "working_s": round(r["seconds"] - tel["blocked_s"], 1) if tel else None,
        "cost_split": {k: tel[k] for k in ("main", "agents", "join", "cost_usd")} if tel else None,
        "attention": {"responses": [{k: v for k, v in x.items() if k != "avoidability_reasons"} for x in att["responses"]],
                      "handed": att["handed"], "cost": att["cost"], "wpm": attention.WPM},
        "stopped": r["stopped"], "exit_code": r["exit_code"], "turns": s["messages"],
        "checks": [{"id": c["id"].split()[0], "pass": c["pass"], **({"kind": c["kind"]} if "kind" in c else {})} for c in checks],
        "audit": [{k: x[k] for k in ("check", "verdicts", "verdict", "agree")} for x in audit],
        "rubric": [{k: x[k] for k in ("item", "set", "verdicts", "verdict", "agree", "checks") if k in x} for x in rubric],
        "judge": [{k: m.get(k) for k in ("model", "tokens_total", "cost_usd")} for m in jmeta],
        "stale": stale(case),
        "isolation": {"library_unchanged": before == after, "install_paths_left": mt["install_paths_left"],
                      "reads_outside": harness.reads_outside(s["calls"], tdir)},
        "details": os.path.relpath(details, harness.WORKSPACE),
    }
    with open(HISTORY, "a") as f:
        f.write(json.dumps(rec) + "\n")
    if not keep:                                         # a validation trial's directory is kept for its validation
        shutil.rmtree(tdir, ignore_errors=True)
    return rec


def summary(rec):
    c = [x for x in rec["checks"] if x.get("kind") != "signal"]
    sig = [x for x in rec["checks"] if x.get("kind") == "signal"]
    passed = sum(1 for x in c if x["pass"] is not False); judged = [r for r in rec["rubric"]]
    jp = sum(1 for r in judged if r["verdict"] == "pass")
    ct = [r["item"] for r in judged if r["verdict"] == "cannot tell"]
    sus = [a["check"] for a in rec.get("audit", []) if a["verdict"] == "suspect"]
    return (f"{rec['case']} {rec['tree']['label']} t{rec['trial']}: checks {passed}/{len(c)}"
            + (f", signals {sum(1 for x in sig if x['pass'] is not False)}/{len(sig)}" if sig else "")
            + (f", items {jp}/{len(judged)} pass" if judged else "")
            + (f", cannot tell {' '.join(ct)} (see the collector)" if ct else "")
            + (f", audit suspects {' '.join(sus)}" if sus else "")
            + f", {rec['wall_s']}s"
            + (f" (working {rec['working_s']}s)" if rec.get("working_s") is not None else "")
            + f", {rec['tokens_total']:,} tok, ${rec['cost_usd'] or 0:.2f}"
            + (f", {len(rec['cost_split']['agents'])} agents ${sum(x['cost_usd'] for x in rec['cost_split']['agents']):.2f}"
               if rec.get("cost_split") and rec["cost_split"]["agents"] else "")
            + (f", attention {rec['attention']['cost']} ({len(rec['attention']['responses'])} responses)"
               if rec.get("attention") else "")
            + f", {rec['stopped']}"
            + ("" if rec["counts"] else " [does not count]")
            + (f" [fixture may be stale: {', '.join(rec['stale'])}]" if rec["stale"] else ""))


def claim_run_id():
    """A run id no other run has: its trial directory is created exclusively, so two runs started in the same
    second do not share trial directories (one's setup would remove the other's)."""
    base, k = time.strftime("%Y%m%dT%H%M%S"), 0
    while True:
        rid = base if k == 0 else f"{base}-{k}"
        try:
            os.makedirs(f"{harness.TRIAL_ROOT}/{rid}")
            return rid
        except FileExistsError:
            k += 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cases", nargs="+")
    ap.add_argument("--tree", action="append", required=True)
    ap.add_argument("--trials", type=int)
    ap.add_argument("--no-judge", action="store_true")
    ap.add_argument("--validate", action="store_true")
    ap.add_argument("--build-only", action="store_true", help="build each trial's fixture and search it for leaks; run nothing")
    ap.add_argument("--keep", action="store_true", help="keep each trial's directory (kept anyway with --validate)")
    ap.add_argument("--dry-check", action="store_true", help="build, then run the case's checks on an empty session "
                    "(no claude, no judge; nothing recorded): free")
    a = ap.parse_args()
    os.makedirs(harness.TRIAL_ROOT, exist_ok=True)
    run_id = claim_run_id()
    global RECEIVER
    a.build_only = a.build_only and not a.dry_check
    if not a.build_only and not a.dry_check:
        os.makedirs(f"{RESULTS}/{run_id}", exist_ok=True)
        RECEIVER = telemetry.Receiver(f"{RESULTS}/{run_id}/otel.jsonl")
    trees = [harness.resolve_tree(t) for t in a.tree]
    for cid in a.cases:
        case = load_case(cid)
        if case["props"].get("CAPABILITY"):
            bad = unlisted_checks(case)
            if bad:
                print(f"refused: case {cid}: its checks and the items that list them disagree: " + "; ".join(bad),
                      file=sys.stderr)
                continue
        on = []                                  # the trees whose specs (or outcome list) the case is on
        for tree in trees:
            if case["props"].get("CAPABILITY"):
                bad = unknown_citations(case, tree)
                if bad:
                    print(f"refused: case {cid} on {tree['label']}: cites scenarios {specs_where(tree)} does not have: "
                          + "; ".join(bad), file=sys.stderr)
                    continue
            elif case["props"].get("OUTCOME", "") not in outcome_ids(tree):
                print(f"refused: case {cid} on {tree['label']}: names {case['props'].get('OUTCOME')!r}, not an outcome "
                      f"of {OUTCOMES or OUTCOMES_REL}", file=sys.stderr)
                continue
            on.append(tree)
        if not on:
            continue
        v = versions(case)
        validated_at, valid = validation(case, v)
        counts = valid and not a.validate
        if not counts and not a.validate and not a.build_only and not a.dry_check:
            print(f"{cid}: trials will not count: " + ("uncommitted edits to what runs of it" if v["case_dirty"] else
                  "not validated at a commit (:VALIDATED: <commit> ...)" if not validated_at else
                  f"what runs of it changed since {validated_at[:7]}, its validation"), file=sys.stderr)
        n_trials = 1 if (a.validate or a.build_only or a.dry_check) else (a.trials or int(case["props"].get("TRIALS", 3)))
        for tree in on:
            tree_counts = counts
            if counts:
                changed = specs_changed(case, tree)
                if changed:
                    tree_counts = False
                    if not a.build_only and not a.dry_check:
                        print(f"{cid}: trials on {tree['label']} will not count: specs changed since its validation: "
                              + ", ".join(changed), file=sys.stderr)
            for n in range(1, n_trials + 1):
                rec = run_trial(case, tree, n, run_id, not a.no_judge, tree_counts, a.build_only,
                                keep=a.keep or a.validate, v=v, validated_at=validated_at, dry=a.dry_check)
                if rec:
                    print(summary(rec), flush=True)
    if RECEIVER:
        RECEIVER.close()
    if a.dry_check or a.build_only:
        try:
            os.rmdir(f"{harness.TRIAL_ROOT}/{run_id}")        # empty once each dry trial's directory is gone
        except OSError:
            pass
    if a.dry_check:
        return
    print(f"run {run_id}: transcripts in {os.path.relpath(RESULTS, harness.WORKSPACE)}/{run_id}")


if __name__ == "__main__":
    main()
