#!/usr/bin/env python3
"""Post hoc D5: leave-one-year-out summary per held-out year and pooled (results/loyo_summary.json).
Per environment, coverage/width/interval score are averaged over seeds; the per-environment rate is the share of
environments with seed-averaged coverage >= 0.90 (same rule as aggregate.py). Clopper-Pearson CI for the pooled rate."""
import glob, json, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
from scipy.stats import beta
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
METHODS = ["R-CVplus", "LMM-SEP", "E-CVplus", "E-CQR", "E-TOL", "E-TOL-CV"]


def cp(k, n, a=0.05):
    return [float(beta.ppf(a / 2, k, n - k + 1)) if k else 0.0, float(beta.ppf(1 - a / 2, k + 1, n - k)) if k < n else 1.0]


def main():
    envs = list(np.load(ROOT / "data/processed/g2f.npz", allow_pickle=True)["envs"])
    acc = defaultdict(lambda: defaultdict(list))  # (learner, method, env) -> metric lists
    for f in glob.glob(str(ROOT / "results/runs/posthoc_g2f_loyo/*/seed_*/metrics.json")):
        if not (Path(f).parent / "DONE").exists():
            continue
        m = json.load(open(f)); lr = m["config"]["learner"]
        for fold in m["folds"]:
            for meth in METHODS:
                for e, v in fold["methods"].get(meth, {}).get("per_env", {}).items():
                    for k in ("coverage", "width", "interval_score"):
                        acc[(lr, meth, int(e))][k].append(v[k])
    out = {}
    for (lr, meth, e), d in acc.items():
        yr = str(envs[e])[:4]
        rec = {k: float(np.mean(v)) for k, v in d.items()}
        for grp in (yr, "pooled"):
            out.setdefault(lr, {}).setdefault(meth, {}).setdefault(grp, []).append(rec)
    summ = {}
    for lr, mm in out.items():
        for meth, gg in mm.items():
            for grp, recs in gg.items():
                cov = np.array([r["coverage"] for r in recs]); w = np.array([r["width"] for r in recs])
                isc = np.array([r["interval_score"] for r in recs]); k = int((cov >= 0.9 - 1e-12).sum())
                fin = np.isfinite(w)
                summ.setdefault(lr, {}).setdefault(meth, {})[grp] = dict(
                    n_env=len(recs), env_guarantee_rate=k / len(recs), env_guarantee_rate_ci=cp(k, len(recs)),
                    coverage_env_mean=float(cov.mean()), width_env_mean=float(w[fin].mean()) if fin.any() else float("inf"),
                    frac_env_infinite=float(1 - fin.mean()),
                    interval_score_env_mean=float(isc[np.isfinite(isc)].mean()) if np.isfinite(isc).any() else float("inf"))
    json.dump(summ, open(ROOT / "results/loyo_summary.json", "w"), indent=1)
    for lr in summ:
        for meth in ("LMM-SEP", "E-CQR", "E-TOL", "E-TOL-CV"):
            print(lr, meth, {g: round(v["env_guarantee_rate"], 2) for g, v in sorted(summ[lr][meth].items())})


if __name__ == "__main__":
    main()
