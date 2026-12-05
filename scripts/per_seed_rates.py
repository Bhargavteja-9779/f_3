#!/usr/bin/env python3
"""Per-seed per-environment guarantee rates (review C2-4). Read-only on results/runs and results/novelty3.

The pre-registered summary (PREREGISTRATION.md section 7) averages each environment's coverage over seeds and then
counts the environments whose seed-averaged coverage reaches 1 - alpha. That is kept as the primary summary. Because a
breeder obtains one calibration split (and one reveal draw), this script also computes, for every seed separately,
the share of test environments whose coverage reaches 1 - alpha, and reports the mean, minimum and maximum of these
per-seed rates over seeds, plus the per-seed mean width (for tolerance methods, width = 2T, so its range over seeds
shows the sampling variability of the threshold T).

Sources: results/runs/<exp>/<hash>/seed_*/metrics.json (same loader logic as scripts/aggregate.py; reveal runs are
split by k as <exp>_k<k>) and results/novelty3/x1_<design>_raw.json (Amendment 6 battery, stored under experiment
"n3_x1_<design>", learner "gblup_battery", target "absolute"; method keys use ':' for '|').
Output: results/per_seed_rates.json, path <experiment>/<learner>/<target>/<method>/{mean,min,max,n_seeds,per_seed,
width_mean,width_min,width_max, rate_seed_avg}."""
import glob, json
from collections import defaultdict
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results"
ALPHA = 0.10
EPS = 1e-9


def collect():
    """cell[(exp, learner, target, method)][seed][env] -> list of (coverage, width) over folds/duplicate units."""
    cell = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))
    for fn in glob.glob(str(RES / "runs" / "*" / "*" / "seed_*" / "metrics.json")):
        if not Path(fn.replace("metrics.json", "DONE")).exists():
            continue
        m = json.load(open(fn)); c = m["config"]
        if c.get("quick"):
            continue
        for f in m["folds"]:
            if "by_k" in f:
                items = [(f"{c['experiment']}_k{k}", meths) for k, meths in f["by_k"].items()]
            else:
                items = [(c["experiment"], f["methods"])]
            for exp, meths in items:
                for meth, v in meths.items():
                    for env, pe in v["per_env"].items():
                        cell[(exp, c["learner"], c["target"], meth)][m["seed"]][env].append((pe["coverage"], pe["width"]))
    for design in ("tg", "ts", "ly"):
        p = RES / "novelty3" / f"x1_{design}_raw.json"
        if not p.exists():
            continue
        for r in json.load(open(p))["rows"]:
            for key, envs in r["res"].items():
                for env, pe in envs.items():
                    cell[(f"n3_x1_{design}", "gblup_battery", "absolute", key.replace("|", ":"))][r["seed"]][env].append(
                        (pe["coverage"], pe["width"]))
    return cell


def summarise(cell):
    out = {}
    for (exp, lr, tg, meth), seeds in sorted(cell.items(), key=lambda kv: tuple(map(str, kv[0]))):
        rates, widths, all_env = [], [], defaultdict(list)
        for s in sorted(seeds):
            cov = np.array([np.mean([x[0] for x in v]) for v in seeds[s].values()])
            wid = np.array([np.mean([x[1] for x in v]) for v in seeds[s].values()])
            for env, v in seeds[s].items():
                all_env[env].append(np.mean([x[0] for x in v]))
            if not np.all(np.isfinite(wid)):
                rates.append(float("nan")); widths.append(float("inf")); continue
            rates.append(float(np.mean(cov >= 1 - ALPHA - EPS))); widths.append(float(wid.mean()))
        seed_avg = np.array([np.mean(v) for v in all_env.values()])
        r = np.array(rates); fin = np.isfinite(r)
        out.setdefault(exp, {}).setdefault(lr, {}).setdefault(tg, {})[meth] = dict(
            n_seeds=len(rates), n_env=len(all_env), per_seed=rates,
            mean=float(r[fin].mean()) if fin.any() else None,
            min=float(r[fin].min()) if fin.any() else None, max=float(r[fin].max()) if fin.any() else None,
            width_mean=float(np.mean(widths)) if np.all(np.isfinite(widths)) else None,
            width_min=float(np.min(widths)) if np.all(np.isfinite(widths)) else None,
            width_max=float(np.max(widths)) if np.all(np.isfinite(widths)) else None,
            rate_seed_avg=float(np.mean(seed_avg >= 1 - ALPHA - EPS)))
    return out


def main():
    out = summarise(collect())
    meta = {"definition": "per-seed share of test environments with coverage >= 0.90; mean/min/max over seeds. "
                          "rate_seed_avg reproduces the pre-registered rate (coverage averaged over seeds first).",
            "alpha": ALPHA}
    json.dump(dict(out, _meta=meta), open(RES / "per_seed_rates.json", "w"), indent=1)
    for exp, lr, meth in [("release_g2f_forward", "rn_ridge", "E-CQR"), ("release_g2f_forward", "rn_ridge", "E-TOL-CV"),
                          ("release_g2f_forward_reveal_k5", "rn_ridge", "CHK-E-TOL-CV"),
                          ("release_g2f_forward_reveal_k5", "rn_ridge", "CHK-LMM"),
                          ("n3_x1_tg", "gblup_battery", "C3:random:k=5:m=0")]:
        x = out.get(exp, {}).get(lr, {}).get("absolute", {}).get(meth)
        if x:
            print(f"{exp:32s} {meth:22s} seed-avg {x['rate_seed_avg']:.3f}  per-seed mean {x['mean']:.3f} "
                  f"[{x['min']:.2f}, {x['max']:.2f}]  width {x['width_min']:.1f}-{x['width_max']:.1f}")
    print("wrote results/per_seed_rates.json")


if __name__ == "__main__":
    main()
