#!/usr/bin/env python3
"""Read evals/history.jsonl.

  evals/report.py coverage                 per spec scenario: the checks and rubric items that cite it, its :TEST: none:,
                                           or uncited; then, for cases not yet on a spec, the outcome list's coverage
  evals/report.py compare [--run RUN_ID]   per case, each tree side by side: checks, rubric, wall time, tokens, cost
  evals/report.py items [--run RUN_ID]     per trial of a run (the latest by default), per item: its verdict, and beneath
                                           it its checks' verdicts and audits; an item no deciding check observes is
                                           marked as evaluated by the eval agent alone (the evals spec, D10)
  evals/report.py promotions               per rubric item: agreement and pass rate on a tree, and whether it may be promoted
  evals/report.py prune [--keep N] [--yes] the retention rule: list (or, with --yes, remove) the local results and trial
                                           directories of runs no case keeps: kept are the runs a case's :VALIDATED:
                                           names and each case's latest N runs (3);
                                           trial directories only of the runs a validation names

Rows from before 2026-11-12 carry no versions and full check details; they are read as they are.

The thresholds are the spec's (orchestrate/docs/specs/skill-evals.org * Decided).
"""
import argparse, collections, json, os, re, shutil, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import harness  # noqa: E402
import run  # noqa: E402

AGREE, PASS_RATE, MIN_TRIALS = 0.9, 0.9, 10


def history(counting_only=True):
    if not os.path.exists(run.HISTORY):
        return []
    rows = [json.loads(l) for l in open(run.HISTORY) if l.strip()]
    return [r for r in rows if r.get("counts") or not counting_only]


def coverage(tree_spec="main"):
    tree = harness.resolve_tree(tree_spec)
    cases = [run.load_case(d) for d in sorted(os.listdir(f"{run.EVALS}/cases"))   # a held case (no build.py) is
             if os.path.exists(f"{run.EVALS}/cases/{d}/case.org")                 # skipped; its scenarios count
             and os.path.exists(f"{run.EVALS}/cases/{d}/build.py")]                # uncited until it is built
    cited = collections.defaultdict(list)
    for c in cases:
        if c["props"].get("CAPABILITY"):
            for tid, kind, cs in run.citations(c):
                for s in cs:
                    cited[s].append(f"{c['id']}:{tid}")
    for cap in run.spec_names(tree):
        sc = run.scenarios(cap, tree)
        if not sc or not any(k.startswith(cap + " § ") for k in cited):
            continue
        n_cited = n_none = 0
        print(f"{cap} ({run.specs_where(tree)}/{cap}.org)")
        for title, test in sc.items():
            by = cited.get(f"{cap} § {title}")
            if by:
                n_cited += 1
                st = "cited by " + ", ".join(by)
            elif test and test.startswith("none:"):
                n_none += 1
                st = test
            else:
                st = "uncited"
            print(f"  {title[:78]:78} {st}")
        print(f"  {n_cited} of {len(sc)} scenarios cited, {n_none} marked none, {len(sc) - n_cited - n_none} uncited\n")
    on_specs = {c["id"] for c in cases if c["props"].get("CAPABILITY")}
    print("Cases not yet on a spec, by outcome:")
    text = run.outcomes_text(tree)
    outcomes = re.findall(r"^\*\* (O-[A-Z]+-\d+)\. (.*)$", text, re.M)
    by_outcome = collections.defaultdict(list)
    for c in cases:
        if c["id"] not in on_specs:
            by_outcome[c["props"].get("OUTCOME")].append(c["id"])
    n = 0
    for oid, title in outcomes:
        cs = by_outcome.get(oid)
        n += bool(cs)
        print(f"{oid:9} {'covered by ' + ', '.join(cs) if cs else 'not covered'}")
    print(f"\n{n} of {len(outcomes)} outcomes covered; an outcome with no case is not counted as passing.")


def verdict(checks):
    """A trial passes when no check that decides failed (a signal decides nothing; not applicable is no failure)."""
    vals = [c["pass"] for c in checks if c.get("kind") != "signal"]
    return "fail" if False in vals else "pass"


def compare(run_id):
    rows = [r for r in history(counting_only=not run_id) if not run_id or r["run_id"] == run_id]
    by = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in rows:
        ver = (r.get("versions") or {}).get("case_commit")
        # A row from before versions were recorded is told apart by its number of checks, which each version changed.
        cv = f"case@{ver[:7]}" if ver else f"unversioned/{len(r['checks'])} checks"
        by[r["case"]][f"{r['tree']['label']}@{r['tree']['commit'][:7]} {cv}"].append(r)
    for case, trees in by.items():
        print(f"\n{case}")
        for tree, rs in trees.items():
            fails = collections.Counter(c["id"].split()[0] for r in rs for c in r["checks"] if c["pass"] is False and c.get("kind") != "signal")
            na = collections.Counter(c["id"].split()[0] for r in rs for c in r["checks"] if c["pass"] is None)
            rub = collections.defaultdict(list)
            for r in rs:
                for x in r["rubric"]:
                    rub[x["item"]].append(x["verdict"])
            wall = sum(r["wall_s"] for r in rs) / len(rs)
            tok = sum(r["tokens_total"] for r in rs) / len(rs)
            cost = sum((r["cost_usd"] or 0) + sum(j.get("cost_usd") or 0 for j in r["judge"]) for r in rs)
            stale = sorted({s for r in rs for s in r["stale"]})
            print(f"  {tree:44} trials {len(rs)} (counting {sum(r['counts'] for r in rs)}): structure "
                  f"{sum(verdict(r['checks']) == 'pass' for r in rs)}/{len(rs)} pass"
                  + (f", failing {dict(fails)}" if fails else "") + (f", n/a {dict(na)}" if na else ""))
            if rub:
                print("    items " + "  ".join(f"{k} {v.count('pass')}/{len(v)}" for k, v in sorted(rub.items())))
                ct = {k: v.count("cannot tell") for k, v in rub.items() if "cannot tell" in v}
                if ct:
                    print(f"    cannot tell {ct}: the evidence did not settle them; the case's collector to be corrected")
                alone = sorted({x["item"] for r in rs for x in r["rubric"] if "checks" in x
                                and not deciding(r, x["checks"])})
                if alone:
                    print("    evaluated by the eval agent alone (no deciding check): " + " ".join(alone))
            sus = collections.Counter(a["check"] for r in rs for a in r.get("audit", []) if a["verdict"] == "suspect")
            if sus:
                print(f"    audit suspects {dict(sus)}")
            print(f"    mean {wall:.0f} s, {tok:,.0f} tokens; ${cost:.2f} with judging"
                  + (f"; fixture may be stale: {', '.join(stale)}" if stale else ""))
            print("    cost " + cost_line(rs))
        signals_side_by_side(trees)


def cost_line(rs):
    """Working time, the trial's cost with the spawned agents' share, and the attention cost, as means over the
    rows that carry them (skill-evals § Old and new are run on the same cases). A rise is shown, never counted as a
    failure (§ Cost never blocks an install). Rows from before 2026-11-14 carry none of them."""
    def mean(xs):
        xs = [x for x in xs if x is not None]
        return (sum(xs) / len(xs), len(xs)) if xs else (None, 0)
    wk, nw = mean([r.get("working_s") for r in rs])
    tc, _ = mean([r.get("cost_usd") for r in rs])
    ag, na = mean([sum(a["cost_usd"] for a in r["cost_split"]["agents"]) if r.get("cost_split") else None for r in rs])
    at, nat = mean([(r.get("attention") or {}).get("cost") for r in rs])
    rp, _ = mean([len(r["attention"]["responses"]) if r.get("attention") else None for r in rs])
    parts = [f"working {wk:.0f} s" if wk is not None else "working -",
             f"trial ${tc:.2f}" if tc is not None else "trial $-",
             f"agents ${ag:.2f}" if ag is not None else "agents -",
             f"attention {at:.2f} ({rp:.1f} responses)" if at is not None else "attention -"]
    return ", ".join(parts) + (f"  [{min(nw, nat)} of {len(rs)} rows carry them]" if min(nw, nat) < len(rs) else "")


def deciding(row, ids):
    """The ids among `ids` that are deciding checks in this row."""
    kinds = {c["id"]: c.get("kind", "decide") for c in row["checks"]}
    return [i for i in ids if kinds.get(i, "decide") != "signal"]


def signals_side_by_side(trees):
    """Each signal's results on each tree, set side by side: a prompt to read the evidence, never a verdict (D12)."""
    sig = collections.defaultdict(dict)
    for tree, rs in trees.items():
        for c in (c for r in rs for c in r["checks"] if c.get("kind") == "signal"):
            v = sig[c["id"]].setdefault(tree, [])
            v.append(c["pass"])
    if not sig or len(trees) < 2:
        return
    names = list(trees)
    print("  signals side by side (decide nothing; a difference is a prompt to read the evidence):")
    for k in sorted(sig):
        cells = [f"{sum(1 for x in sig[k].get(t, []) if x)}/{len(sig[k].get(t, []))}" if t in sig[k] else "-" for t in names]
        print(f"    {k:8} " + "  ".join(f"{t.split()[0]} {c}" for t, c in zip(names, cells)))


def items_report(run_id):
    """Per trial, per item: the verdict, then its checks' verdicts and audits beneath it (D10)."""
    rows = history(counting_only=False)
    run_id = run_id or (rows[-1]["run_id"] if rows else None)
    V = {True: "pass", False: "fail", None: "n/a"}
    for r in (r for r in rows if r["run_id"] == run_id):
        print(f"\n{r['case']} {r['tree']['label']} t{r['trial']} ({'counts' if r['counts'] else 'does not count'})")
        checks = {c["id"]: c for c in r["checks"]}
        audit = {a["check"]: a for a in r.get("audit", [])}
        shown = set()
        if r["rubric"] and "checks" not in r["rubric"][0]:
            print("  (a row from before items listed their checks: no item-to-check mapping recorded)")
        for x in r["rubric"]:
            ids = x.get("checks", [])
            alone = "   [the eval agent alone]" if "checks" in x and not deciding(r, ids) else ""
            print(f"  {x['item']:7} {x['verdict']:12} {'/'.join(x['verdicts'])}{'' if x['agree'] else ' (judgings differ)'}{alone}")
            for i in ids:
                c, a = checks.get(i, {}), audit.get(i)
                shown.add(i)
                print(f"      {i:7} {c.get('kind', '?'):7} {V.get(c.get('pass'), '?'):5} audit "
                      + (f"{a['verdict']}{'' if a['agree'] else ' (differ)'}" if a else "-"))
        rest = [i for i in checks if i not in shown]
        if rest:
            print("  checks no item lists: " + " ".join(rest))


def promotions():
    items = collections.defaultdict(lambda: {"agree": [], "pass": []})
    for r in history():
        for x in r["rubric"]:
            k = (r["case"], x["item"], r["tree"]["label"])
            items[k]["agree"].append(x["agree"]); items[k]["pass"].append(x["verdict"] == "pass")   # cannot tell is not a pass
    for (case, item, tree), v in sorted(items.items()):
        n = len(v["agree"]); a = sum(v["agree"]) / n; p = sum(v["pass"]) / n
        ok = n >= MIN_TRIALS and a >= AGREE and p >= PASS_RATE
        print(f"{case:18} {item:6} {tree:12} n={n:3} agree={a:.0%} pass={p:.0%} "
              + ("may be promoted" if ok else f"stays advisory (needs n>={MIN_TRIALS}, agree>={AGREE:.0%}, pass>={PASS_RATE:.0%})"))


def prune(keep_n, yes):
    rows = history(counting_only=False)
    keep, validated = set(), set()
    for cid in run.case_ids():
        named = run.load_case(cid)["props"].get("VALIDATED", "")
        keep |= {(r["run_id"], cid) for r in rows if r["case"] == cid and r["run_id"] in named}
        validated |= {r["run_id"] for r in rows if r["case"] == cid and r["run_id"] in named}
        runs = sorted({r["run_id"] for r in rows if r["case"] == cid}, reverse=True)[:keep_n]
        keep |= {(rid, cid) for rid in runs}
    gone = []
    for rid in sorted(os.listdir(run.RESULTS)) if os.path.isdir(run.RESULTS) else []:
        for cid in sorted(os.listdir(f"{run.RESULTS}/{rid}")):
            if (rid, cid) not in keep:
                gone.append(f"{run.RESULTS}/{rid}/{cid}")
    root = harness.TRIAL_ROOT
    for rid in sorted(os.listdir(root)) if os.path.isdir(root) else []:
        if rid not in validated:                      # a trial directory is kept only for a validation
            gone.append(f"{root}/{rid}")
    for g in gone:
        print(("removing " if yes else "would remove ") + g)
        if yes:
            shutil.rmtree(g, ignore_errors=True)
    for rid in sorted(os.listdir(run.RESULTS)) if yes and os.path.isdir(run.RESULTS) else []:
        if not os.listdir(f"{run.RESULTS}/{rid}"):
            os.rmdir(f"{run.RESULTS}/{rid}")
    print(f"{len(gone)} {'removed' if yes else 'to remove (run with --yes)'}; kept: "
          + ", ".join(sorted(f"{rid}/{cid}" for rid, cid in keep)))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["coverage", "compare", "items", "promotions", "prune"])
    ap.add_argument("--run")
    ap.add_argument("--keep", type=int, default=3)
    ap.add_argument("--yes", action="store_true")
    ap.add_argument("--tree", default="main", help="coverage: the tree whose specs are read (a ref or a worktree path)")
    a = ap.parse_args()
    {"coverage": lambda: coverage(a.tree), "compare": lambda: compare(a.run), "items": lambda: items_report(a.run), "promotions": promotions,
     "prune": lambda: prune(a.keep, a.yes)}[a.what]()
