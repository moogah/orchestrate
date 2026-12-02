#!/usr/bin/env python3
"""Blind code-quality comparison of two replay arms' code, by a headless Claude session.

  replay-judge.py SCRATCH_A SCRATCH_B [--out DIR] [--model opus] [--budget 5] [--repeat 1] [--dry-run]

Each SCRATCH is a replay arm (replay-change-cycle.sh). For each, the code the cycle wrote is the diff of
its change worktree from the rewind commit to HEAD. The two diffs are labelled X and Y at random, so
the judge cannot tell which skill text produced which; the key is written beside the report and applied
only after the judge has answered. The change's intent and design are given at the rewind commit, the
text both arms started from.

The judge runs as `claude -p` from DIR with read-only tools (Read, Grep, Glob, git diff/log/show) and
targeted test runs (pnpm jest / npx jest) in the two worktrees; no edits. --budget caps the spend per run
(--max-budget-usd). --repeat N runs N judges with fresh labels, for a verdict that is not one draw.

Writes DIR/run-<n>/{prompt.md, X.diff, Y.diff, key.json, report.md, verdict.json} and DIR/summary.json.
--dry-run writes the inputs and prints the command without running it.
"""
import argparse, json, os, re, secrets, shutil, subprocess, sys
from datetime import datetime, timezone

RUBRIC = """You are judging two implementations, X and Y, of the same cycle of one change. Both started from
the same code (the rewind commit {base}) and the same record of the change; they were produced by two
runs of an agent process that you are not told about. Judge the code, not the process.

Inputs, all under this directory:
- base/: the change's intent, design and specs as both runs found them ({docs}).
- X.diff, Y.diff: each run's code change from {base} to the end of its cycle (git diff, all files).
- X.stat, Y.stat: the same as --stat.
- The working trees, read-only: X is {x_tree}, Y is {y_tree}.

What to do:
1. Read the intent and design first, then both diffs whole. Pair the units of work across X and Y by
   what they do (the task names may differ).
2. For each unit and overall, judge: correctness against the intent and design (including what it
   must not do); the tests (do they pin the behaviour, would they catch a regression on either side
   of a comparison); scope and blast radius (what else changes behaviour); clarity and maintainability.
3. You may run targeted tests in a working tree (pnpm jest <path> or npx jest <path>, from the tree's
   root) to confirm a claim. Do not edit, install, commit or run the whole suite.
4. Say what you could not check.

Answer in markdown: a table with one row per unit (unit, X, Y, better), then the main differences and
risks for each side, then what you could not check. End with exactly one fenced json block:
{{"verdict": "X" | "Y" | "tie", "confidence": <0..1>, "units": [{{"unit": "...", "better": "X" | "Y" | "tie", "why": "..."}}],
  "x_risks": ["..."], "y_risks": ["..."], "unchecked": ["..."]}}
"""

def git(cwd, *a, check=True):
    r = subprocess.run(["git", "-C", cwd, *a], capture_output=True, text=True)
    if check and r.returncode != 0: sys.exit(f"git {' '.join(a)} in {cwd}: {r.stderr.strip()}")
    return r.stdout

def arm(scratch):
    scratch = os.path.abspath(os.path.expanduser(scratch))
    m = json.load(open(f"{scratch}/replay/replay.json"))
    return dict(scratch=scratch, name=m["arm"], change=m["change"], tree=m["replay_code_root"],
                base=m["code_commit"], skills=f"{m.get('skills_branch', '?')} {m.get('skills_commit', '?')[:7]}")

def cycle_files(s):
    """The files the cycle's own commits touched: integrate's "Take in <base>" merge brings the base
    branch's work into the change branch, so the diff from the rewind commit is limited to these."""
    out = git(s["tree"], "log", "--first-parent", "-m", "--format=", "--name-only", f"{s['base']}..HEAD",
              "--invert-grep", "--grep=^Take in ")
    return sorted({f for f in out.splitlines() if f.strip()})

def prepare(run_dir, a, b):
    os.makedirs(run_dir, exist_ok=True)
    x, y = (a, b) if secrets.randbelow(2) == 0 else (b, a)
    for label, s in (("X", x), ("Y", y)):
        files = cycle_files(s)
        open(f"{run_dir}/{label}.diff", "w").write(git(s["tree"], "diff", f"{s['base']}..HEAD", "--", *files) if files else "")
        open(f"{run_dir}/{label}.stat", "w").write(git(s["tree"], "diff", "--stat", f"{s['base']}..HEAD", "--", *files) if files else "")
    # the record both runs started from: the change's docs at the rewind commit
    base_dir = f"{run_dir}/base"; os.makedirs(base_dir, exist_ok=True)
    docs = []
    for rel in (f"docs/changes/{a['change']}", "docs/specs"):
        listing = git(a["tree"], "ls-tree", "-r", "--name-only", a["base"], "--", rel, check=False).split()
        for f in listing:
            if rel == "docs/specs" and not re.search(r"\.(org|md)$", f): continue
            out = f"{base_dir}/{f}"; os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, "w").write(git(a["tree"], "show", f"{a['base']}:{f}"))
        if listing: docs.append(rel)
    json.dump({"X": x["name"], "Y": y["name"], "X_skills": x["skills"], "Y_skills": y["skills"]},
              open(f"{run_dir}/key.json", "w"), indent=1)
    prompt = RUBRIC.format(base=a["base"][:12], docs=", ".join(docs) or "none found", x_tree=x["tree"], y_tree=y["tree"])
    open(f"{run_dir}/prompt.md", "w").write(prompt)
    return x, y, prompt

def command(args, x, y):
    allowed = ["Read", "Grep", "Glob", "Bash(git diff:*)", "Bash(git log:*)", "Bash(git show:*)",
               "Bash(pnpm jest:*)", "Bash(npx jest:*)", "Bash(cd:*)", "Bash(ls:*)"]
    return ["claude", "-p", "--model", args.model, "--max-budget-usd", str(args.budget), "--output-format", "json",
            "--no-session-persistence", "--add-dir", x["tree"], "--add-dir", y["tree"],
            "--allowedTools", *allowed, "--disallowedTools", "Edit", "Write", "NotebookEdit"]

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("a"); ap.add_argument("b")
    ap.add_argument("--out", help="default: <dir of A>/judge-<A>-vs-<B>-<utc time>")
    ap.add_argument("--model", default="opus")
    ap.add_argument("--budget", type=float, default=5.0, help="USD per run")
    ap.add_argument("--repeat", type=int, default=1)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    a, b = arm(args.a), arm(args.b)
    if a["change"] != b["change"] or a["base"] != b["base"]:
        sys.exit("the arms must replay the same change from the same rewind commit")
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out = os.path.abspath(args.out or f"{os.path.dirname(a['scratch'])}/judge-{a['name']}-vs-{b['name']}-{stamp}")
    if shutil.which("claude") is None and not args.dry_run: sys.exit("claude is not on PATH")
    results = []
    for n in range(1, args.repeat + 1):
        rd = f"{out}/run-{n}"
        x, y, prompt = prepare(rd, a, b)
        cmd = command(args, x, y)
        if args.dry_run:
            print(f"{rd}: X={x['name']} Y={y['name']}\n  (cd {rd} && {' '.join(repr(c) if ' ' in c or '(' in c else c for c in cmd)} < prompt.md)")
            continue
        r = subprocess.run(cmd, cwd=rd, input=prompt, capture_output=True, text=True)
        try: res = json.loads(r.stdout)
        except json.JSONDecodeError: res = {"result": r.stdout, "is_error": True}
        text = res.get("result") or ""
        open(f"{rd}/report.md", "w").write(text + ("\n\n" + r.stderr if r.returncode else ""))
        m = re.findall(r"```json\s*(\{.*?\})\s*```", text, re.S)
        try: v = json.loads(m[-1]) if m else {}
        except json.JSONDecodeError: v = {}
        key = {"X": x["name"], "Y": y["name"]}
        verdict = {"run": n, "verdict_label": v.get("verdict"), "verdict_arm": key.get(v.get("verdict"), v.get("verdict")),
                   "confidence": v.get("confidence"), "key": key, "cost_usd": res.get("total_cost_usd"),
                   "units": [dict(u, better_arm=key.get(u.get("better"), u.get("better"))) for u in v.get("units", [])],
                   "x_risks": v.get("x_risks"), "y_risks": v.get("y_risks"), "unchecked": v.get("unchecked"),
                   "exit": r.returncode}
        json.dump(verdict, open(f"{rd}/verdict.json", "w"), indent=1)
        results.append(verdict)
        print(f"run {n}: {verdict['verdict_arm']} (confidence {verdict['confidence']}), ${verdict['cost_usd']}, report {rd}/report.md")
    if results:
        tally = {}
        for v in results: tally[v["verdict_arm"]] = tally.get(v["verdict_arm"], 0) + 1
        json.dump({"arms": [a["name"], b["name"]], "runs": len(results), "tally": tally,
                   "cost_usd": round(sum(v["cost_usd"] or 0 for v in results), 2)}, open(f"{out}/summary.json", "w"), indent=1)
        print(f"tally: {tally}; {out}/summary.json")

if __name__ == "__main__":
    main()
