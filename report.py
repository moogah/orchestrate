#!/usr/bin/env python3
"""Read evals/history.jsonl.

  evals/report.py coverage                 the outcome list's coverage: each outcome's cases, or "not covered"
  evals/report.py compare [--run RUN_ID]   per case, each tree side by side: checks, rubric, wall time, tokens, cost
  evals/report.py promotions               per rubric item: agreement and pass rate on a tree, and whether it may be promoted

The thresholds are the spec's (orchestrate/docs/specs/skill-evals.org * Decided).
"""
import argparse, collections, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import harness  # noqa: E402
import run  # noqa: E402

AGREE, PASS_RATE, MIN_TRIALS = 0.9, 0.9, 10


def history(counting_only=True):
    if not os.path.exists(run.HISTORY):
        return []
    rows = [json.loads(l) for l in open(run.HISTORY) if l.strip()]
    return [r for r in rows if r.get("counts") or not counting_only]


def coverage():
    text = open(run.OUTCOMES).read()
    outcomes = re.findall(r"^\*\* (O-[A-Z]+-\d+)\. (.*)$", text, re.M)
    cases = collections.defaultdict(list)
    for d in sorted(os.listdir(f"{run.EVALS}/cases")):
        if os.path.exists(f"{run.EVALS}/cases/{d}/case.org"):
            cases[run.load_case(d)["props"]["OUTCOME"]].append(d)
    n = 0
    for oid, title in outcomes:
        cs = cases.get(oid)
        n += bool(cs)
        print(f"{oid:9} {'covered by ' + ', '.join(cs) if cs else 'not covered'}")
    print(f"\n{n} of {len(outcomes)} outcomes covered; an outcome with no case is not counted as passing.")


def verdict(checks):
    vals = [c["pass"] for c in checks]
    return "fail" if False in vals else "pass"


def compare(run_id):
    rows = [r for r in history(counting_only=not run_id) if not run_id or r["run_id"] == run_id]
    by = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in rows:
        by[r["case"]][f"{r['tree']['label']}@{r['tree']['commit'][:7]}"].append(r)
    for case, trees in by.items():
        print(f"\n{case}")
        for tree, rs in trees.items():
            fails = collections.Counter(c["id"].split()[0] for r in rs for c in r["checks"] if c["pass"] is False)
            na = collections.Counter(c["id"].split()[0] for r in rs for c in r["checks"] if c["pass"] is None)
            rub = collections.defaultdict(list)
            for r in rs:
                for x in r["rubric"]:
                    rub[x["item"]].append(x["verdict"])
            wall = sum(r["wall_s"] for r in rs) / len(rs)
            tok = sum(r["tokens_total"] for r in rs) / len(rs)
            cost = sum((r["cost_usd"] or 0) + sum(j.get("cost_usd") or 0 for j in r["judge"]) for r in rs)
            stale = sorted({s for r in rs for s in r["stale"]})
            print(f"  {tree:28} trials {len(rs)} (counting {sum(r['counts'] for r in rs)}): structure "
                  f"{sum(verdict(r['checks']) == 'pass' for r in rs)}/{len(rs)} pass"
                  + (f", failing {dict(fails)}" if fails else "") + (f", n/a {dict(na)}" if na else ""))
            if rub:
                print("    rubric " + "  ".join(f"{k} {v.count('pass')}/{len(v)}" for k, v in sorted(rub.items())))
            print(f"    mean {wall:.0f} s, {tok:,.0f} tokens; ${cost:.2f} with judging"
                  + (f"; fixture may be stale: {', '.join(stale)}" if stale else ""))


def promotions():
    items = collections.defaultdict(lambda: {"agree": [], "pass": []})
    for r in history():
        for x in r["rubric"]:
            k = (r["case"], x["item"], r["tree"]["label"])
            items[k]["agree"].append(x["agree"]); items[k]["pass"].append(x["verdict"] == "pass")
    for (case, item, tree), v in sorted(items.items()):
        n = len(v["agree"]); a = sum(v["agree"]) / n; p = sum(v["pass"]) / n
        ok = n >= MIN_TRIALS and a >= AGREE and p >= PASS_RATE
        print(f"{case:18} {item:6} {tree:12} n={n:3} agree={a:.0%} pass={p:.0%} "
              + ("may be promoted" if ok else f"stays advisory (needs n>={MIN_TRIALS}, agree>={AGREE:.0%}, pass>={PASS_RATE:.0%})"))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["coverage", "compare", "promotions"])
    ap.add_argument("--run")
    a = ap.parse_args()
    {"coverage": coverage, "compare": lambda: compare(a.run), "promotions": promotions}[a.what]()
