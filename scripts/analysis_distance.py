#!/usr/bin/env python3
"""RQ5 (pre-registered): does per-environment coverage depend on the enviromic distance of the test environment
from the training environments? Distance = mean Euclidean distance to the 5 nearest training environments in the
whitened 5-PC EC space (scaler fitted on training environments). Training set: development environments (G2F
forward), all other environments (SoyNAM LOEO), all other development environments (G2F development CV;
approximation, because each fold also removes the fold's other environments). Uses results/per_env_seed_avg.csv;
writes results/distance_analysis.json (Spearman rho, p, and coverage in the most distant third of environments)."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import spearmanr
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from run_all import load  # noqa: E402
from gxecp.features import ECScaler  # noqa: E402

SETS = {"dev_g2f": ("g2f", "dev"), "release_g2f_forward": ("g2f", "forward"),
        "release_soynam_loeo": ("soynam", "loeo"), "dev_g2f_lmmbase": ("g2f", "dev"),
        "release_g2f_forward_lmmbase": ("g2f", "forward"), "release_soynam_loeo_lmmbase": ("soynam", "loeo")}


def distances(dataset, design):
    d, sp, envs, eg, gpc = load(dataset); ix = {e: i for i, e in enumerate(envs)}
    out = {}
    if design == "forward":
        tr = [ix[e] for e in sp["development_envs"]]
        sc = ECScaler().fit(d["EC"], np.array(tr)); Z = sc.pcs(d["EC"])
        for e in sp["locked_test_envs"]:
            dd = np.sort(np.linalg.norm(Z[tr] - Z[ix[e]], axis=1)); out[ix[e]] = float(dd[:5].mean())
    else:
        pool = [ix[e] for e in (sp["development_envs"] if design == "dev" else sp["loeo"])]
        for t in pool:
            tr = np.array([p for p in pool if eg[p] != eg[t]])
            sc = ECScaler().fit(d["EC"], tr); Z = sc.pcs(d["EC"])
            dd = np.sort(np.linalg.norm(Z[tr] - Z[t], axis=1)); out[t] = float(dd[:5].mean())
    return out


def main():
    pe = pd.read_csv(ROOT / "results/per_env_seed_avg.csv")
    res, cache = {}, {}
    for exp, (ds, des) in SETS.items():
        sub = pe[pe.experiment == exp]
        if sub.empty:
            continue
        if (ds, des) not in cache:
            cache[(ds, des)] = distances(ds, des)
        dist = cache[(ds, des)]
        for (lr, tg, m), g in sub.groupby(["learner", "target", "method"]):
            g = g[g.env.isin(dist.keys())]
            x = np.array([dist[e] for e in g.env]); y = g.coverage.values
            if len(x) < 5:
                continue
            rho, p = spearmanr(x, y)
            far = x >= np.quantile(x, 2 / 3)
            res.setdefault(exp, {}).setdefault(lr, {}).setdefault(tg, {})[m] = dict(
                n_env=int(len(x)), spearman_rho=float(rho), p=float(p), coverage_far_third=float(y[far].mean()),
                coverage_near_two_thirds=float(y[~far].mean()))
    json.dump(res, open(ROOT / "results/distance_analysis.json", "w"), indent=1)
    for exp in res:
        r = res[exp].get("rn_ridge", res[exp].get("lmm", {})).get("absolute", {})
        print(exp, {m: (round(v["spearman_rho"], 2), round(v["coverage_far_third"], 2)) for m, v in list(r.items())[:6]})


if __name__ == "__main__":
    main()
