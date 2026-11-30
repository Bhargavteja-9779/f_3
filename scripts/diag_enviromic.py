#!/usr/bin/env python3
"""Development diagnostic (G2F development environments only): how informative are EC for (i) environment
residual scale and (ii) environment mean residual; and how concentrated are similarity weights under the
minimum-mass bandwidth rule? Writes results/diagnostics/enviromic_diag.json."""
import json, numpy as np, warnings
warnings.filterwarnings("ignore")
from scipy.stats import spearmanr
from gxecp.data import g2f
from gxecp.features import GenotypePCs, ECScaler, design
from gxecp import models as M, conformal as C
from gxecp.utils import ROOT, SPLITS

d = g2f.load(); sp = json.load(open(SPLITS / "g2f_splits.json"))
envs = list(d["envs"]); eix = {e: i for i, e in enumerate(envs)}
dev = np.array([eix[e] for e in sp["development_envs"]])
gpc = GenotypePCs(100).fit(d["H"]).scores_
e_all, g_all, y = d["e_idx"], d["g_idx"], d["y"]
tr = np.isin(e_all, dev)
sc = ECScaler().fit(d["EC"], dev); ecz = sc.transform(d["EC"]); zpc = sc.pcs(d["EC"])
X = design(gpc, ecz, g_all, e_all, "rn")[tr]; yt = y[tr]; et = e_all[tr]
fold, K = M.env_folds(et, 5, 0); oof = np.empty(len(yt))
for k in range(K):
    m = M.make("rn_ridge", {"alpha": 1000.0}).fit(X[fold != k], yt[fold != k]); oof[fold == k] = m.predict(X[fold == k])
res = yt - oof; ue = np.unique(et)
rmse = np.array([np.sqrt(np.mean(res[et == e] ** 2)) for e in ue]); bias = np.array([res[et == e].mean() for e in ue])
sd_within = np.array([res[et == e].std() for e in ue])
# nested prediction of log RMSE from EC PCs (leave-one-environment-out)
pred = np.empty(len(ue))
for i in range(len(ue)):
    mask = np.arange(len(ue)) != i
    pred[i] = C.EnvScaleModel().fit(zpc[ue[mask]], rmse[mask]).predict(zpc[ue[[i]]])[0]
out = dict(n_env=len(ue),
           share_of_mse_from_env_bias=float(np.mean(bias ** 2) / np.mean(rmse ** 2)),
           spearman_pred_vs_actual_env_rmse=float(spearmanr(pred, rmse).correlation),
           cv_env_rmse=float(rmse.std() / rmse.mean()))
# weight concentration under min-mass rule (effective sample size) for each env vs the others
bw = C.median_bandwidth(zpc[ue]); ess, mult = [], []
for i, e in enumerate(ue):
    others = ue[np.arange(len(ue)) != i]
    for m_cal, delta in [(15, 0.1), (len(others), 0.1)]:
        pass
    h = C.min_mass_bandwidth(zpc[others], zpc[e], 0.1, bw)
    w = C.similarity_weights(zpc[others], zpc[e], h); ess.append(w.sum() ** 2 / (w ** 2).sum()); mult.append(h / bw)
out["weights_full_training_set"] = dict(n_cal=len(ue) - 1, ess_median=float(np.median(ess)),
                                        bandwidth_multiple_median=float(np.median(mult)))
ess15 = []
rng = np.random.default_rng(0)
for i, e in enumerate(ue):
    others = rng.choice(ue[np.arange(len(ue)) != i], 15, replace=False)
    h = C.min_mass_bandwidth(zpc[others], zpc[e], 0.1, bw); w = C.similarity_weights(zpc[others], zpc[e], h)
    ess15.append(w.sum() ** 2 / (w ** 2).sum())
out["weights_15_cal_envs"] = dict(ess_median=float(np.median(ess15)))
(ROOT / "results" / "diagnostics").mkdir(parents=True, exist_ok=True)
json.dump(out, open(ROOT / "results" / "diagnostics" / "enviromic_diag.json", "w"), indent=1)
print(json.dumps(out, indent=1))
