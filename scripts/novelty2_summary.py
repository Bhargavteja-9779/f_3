#!/usr/bin/env python3
"""Seed-averaged per-environment summaries (as scripts/aggregate.py) for results/novelty2/<tag>_raw.json, with
Clopper-Pearson CIs and paired Wilcoxon/Hodges-Lehmann comparisons of interval score at k=5.
Writes results/novelty2/<tag>_summary.json. Usage: python scripts/novelty2_summary.py tg [ts ...]"""
import json, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
from scipy.stats import beta, wilcoxon
OUT = Path(__file__).resolve().parents[1] / "results/novelty2"


def cp(k, n, a=0.05):
    return [float(beta.ppf(a / 2, k, n - k + 1)) if k > 0 else 0.0, float(beta.ppf(1 - a / 2, k + 1, n - k)) if k < n else 1.0]


def hl(d):
    w = (d[:, None] + d[None, :]) / 2; return float(np.median(w[np.triu_indices(len(d))]))


for tag in sys.argv[1:]:
    rows = json.load(open(OUT / f"{tag}_raw.json"))["rows"]
    pe = defaultdict(lambda: defaultdict(list))
    for r in rows:
        for key, d in r["res"].items():
            for e, p in d.items():
                pe[key][e].append(p)
    S = {}
    for key, d in pe.items():
        envs = sorted(d); cov = np.array([np.mean([p["coverage"] for p in d[e]]) for e in envs])
        wid = np.array([np.mean([p["width"] for p in d[e]]) for e in envs]); IS = np.array([np.mean([p["interval_score"] for p in d[e]]) for e in envs])
        k = int((cov >= 0.9 - 1e-9).sum())
        S[key] = dict(n_env=len(envs), env_guarantee_rate=k / len(envs), env_guarantee_rate_ci=cp(k, len(envs)),
                      coverage_env_mean=float(cov.mean()), coverage_env_min=float(cov.min()), width_env_mean=float(wid.mean()),
                      interval_score_env_mean=float(IS.mean()), _IS=dict(zip(envs, IS.tolist())))
    comps = {}
    ref = "C3-S0-TOL|k=5"
    for other in ["C1-S0-TOL|k=5", "C2-S0-TOL|k=5", "C3-S0-TOL|k=0", "C1-S0-TOL|k=0", "C2-S0-TOL|k=0"]:
        if other in S and ref in S:
            envs = sorted(S[ref]["_IS"]); dlt = np.array([S[ref]["_IS"][e] - S[other]["_IS"][e] for e in envs])
            p = float(wilcoxon(dlt).pvalue) if np.any(dlt != 0) else 1.0
            comps[f"{ref}~{other}"] = dict(hodges_lehmann=hl(dlt), p=p)
    for v in S.values():
        v.pop("_IS")
    json.dump(dict(summary=S, comparisons=comps), open(OUT / f"{tag}_summary.json", "w"), indent=1)
    print(f"== {tag}")
    for key in sorted(S):
        if "TOL" in key and ("k=0" in key or "k=5" in key or "k=3" in key):
            v = S[key]; print(f"{key:18s} rate={v['env_guarantee_rate']:.2f} [{v['env_guarantee_rate_ci'][0]:.2f},{v['env_guarantee_rate_ci'][1]:.2f}] cov={v['coverage_env_mean']:.3f} min={v['coverage_env_min']:.2f} w={v['width_env_mean']:.0f} IS={v['interval_score_env_mean']:.0f}")
    for c, v in comps.items():
        print(f"  {c}: HL={v['hodges_lehmann']:.1f} p={v['p']:.4f}")
