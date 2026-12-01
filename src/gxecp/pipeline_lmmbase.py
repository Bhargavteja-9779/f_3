"""Amendment 2: environment-level conformal calibration around the REML mixed-model (LMM) point predictor.

Motivation (self-identified before any SoyNAM result was seen): on the G2F 2017 test, the LMM's BLUP is a more
accurate point predictor than the ridge learners that the conformal methods wrapped, so comparisons of interval score
between LMM-SEP and E-* methods mix calibration with point accuracy. Here every interval is centred on the same LMM
prediction; only the width rule differs:
- LMM-SEP: model-based z * sqrt(PEV + s2ENV + s2e) (reference, identical to pipeline.py).
- LMM-E-CVplus: environment-level CV+ (5 environment-grouped folds, LMM refitted by REML in each fold,
  environment-balanced weights).
- LMM-E-TOL-CV: tolerance threshold from environment-out-of-fold LMM residuals, centred on the full-data LMM.
- LMM-E-TOL: split version (LMM refitted on proper-training environment groups; 30% groups for calibration;
  exact finite-sample (1-delta, 1-alpha) per-environment guarantee).
- LMM-R-CVplus: row-level CV+ (5 random row folds) around the LMM (rows treated as exchangeable).
The LMM specification (random genotype-PC, PC x EC and environment effects; intercept + 5 EC PCs fixed) and the
fold/calibration rules are those of pipeline.py.
"""
import numpy as np
from scipy.stats import norm
from . import models as M
from . import conformal as C
from .features import ECScaler, design
from .lmm import LMMREML
from .evaluation import per_env_metrics, summarise, point_metrics

K_ENV, CAL_FRAC, K_ROW = 5, 0.30, 5
METHODS = ["LMM-SEP", "LMM-E-CVplus", "LMM-E-TOL-CV", "LMM-E-TOL", "LMM-R-CVplus"]


class _LMMPredictor:
    """Fits the pre-registered LMM on a subset of training rows and predicts any rows (new-environment block = 0)."""

    def __init__(self, gpc, ecz, zpc, g_all, e_all):
        self.Xrn = design(gpc, ecz, g_all, e_all, "rn"); self.ng, self.ne = gpc.shape[1], ecz.shape[1]
        self.zpc, self.e_all = zpc, e_all

    def _Z(self, rows, envs_fit):
        eloc = {e: i for i, e in enumerate(envs_fit)}
        E = np.zeros((len(rows), len(envs_fit)))
        for r, e in enumerate(self.e_all[rows]):
            if e in eloc:
                E[r, eloc[e]] = 1.0
        X = self.Xrn[rows]
        return np.hstack([X[:, :self.ng], X[:, self.ng + self.ne:], E])

    def fit(self, rows, y):
        self.envs_ = np.unique(self.e_all[rows])
        boc = np.r_[np.zeros(self.ng, int), np.ones(self.Xrn.shape[1] - self.ng - self.ne, int),
                    np.full(len(self.envs_), 2)]
        F = np.hstack([np.ones((len(rows), 1)), self.zpc[self.e_all[rows]]])
        self.m_ = LMMREML().fit(F, self._Z(rows, self.envs_), boc, y)
        return self

    def predict(self, rows, return_var=False):
        F = np.hstack([np.ones((len(rows), 1)), self.zpc[self.e_all[rows]]])
        return self.m_.predict(F, self._Z(rows, self.envs_), return_var=return_var, new_env_block=2)


def run_split_lmmbase(data, gpc, train_envs, test_envs, seed, alpha=0.1, delta=0.1, env_group=None, n_ec_pc=5):
    rng = np.random.default_rng(seed)
    e_all, g_all, y = data["e_idx"], data["g_idx"], data["y"].astype(float)
    if env_group is None:
        env_group = np.arange(len(data["envs"]))
    tri = np.where(np.isin(e_all, train_envs))[0]; tei = np.where(np.isin(e_all, test_envs))[0]
    sc = ECScaler().fit(data["EC"], np.asarray(train_envs), n_pc=n_ec_pc)
    P = _LMMPredictor(gpc, sc.transform(data["EC"]), sc.pcs(data["EC"]), g_all, e_all)
    ytr, etr, gtr, yte, ete = y[tri], e_all[tri], env_group[e_all[tri]], y[tei], e_all[tei]
    z = norm.ppf(1 - alpha / 2); iv = {}
    full = P.fit(tri, ytr); mu, var = full.predict(tei, return_var=True)
    vc = dict(s2e=float(full.m_.s2e_), s2ENV=float(full.m_.s2b_[2]), converged=full.m_.reml_converged_)
    iv["LMM-SEP"] = (mu - z * np.sqrt(var), mu + z * np.sqrt(var))
    # environment-grouped out-of-fold residuals and fold predictions (CV+)
    fold, K = M.env_folds(gtr, K_ENV, seed)
    oof = np.empty(len(ytr)); Pte = np.empty((K, len(yte)))
    for k in range(K):
        mk = P.fit(tri[fold != k], ytr[fold != k])
        oof[fold == k] = mk.predict(tri[fold == k]); Pte[k] = mk.predict(tei)
    r_oof = np.abs(ytr - oof)
    w_bal = 1.0 / np.unique(etr, return_counts=True)[1][np.unique(etr, return_inverse=True)[1]]
    iv["LMM-E-CVplus"] = C.cv_plus(Pte, fold, r_oof, w_bal, alpha)
    thr = C.env_tolerance_threshold(r_oof, etr, alpha, delta)
    iv["LMM-E-TOL-CV"] = (mu - thr, mu + thr)
    # split: proper / calibration environment groups
    ug = np.unique(gtr); cal_groups = rng.choice(ug, max(1, int(round(CAL_FRAC * len(ug)))), replace=False)
    cal = np.isin(gtr, cal_groups)
    mp = P.fit(tri[~cal], ytr[~cal]); mu_p = mp.predict(tei)
    thr = C.env_tolerance_threshold(np.abs(ytr[cal] - mp.predict(tri[cal])), etr[cal], alpha, delta)
    iv["LMM-E-TOL"] = (mu_p - thr, mu_p + thr)
    # row-level CV+ (rows exchangeable)
    rf = rng.integers(0, K_ROW, len(ytr)); oof_r = np.empty(len(ytr)); Pr = np.empty((K_ROW, len(yte)))
    for k in range(K_ROW):
        mk = P.fit(tri[rf != k], ytr[rf != k])
        oof_r[rf == k] = mk.predict(tri[rf == k]); Pr[k] = mk.predict(tei)
    iv["LMM-R-CVplus"] = C.cv_plus(Pr, rf, np.abs(ytr - oof_r), np.ones(len(ytr)), alpha)
    out = {"info": dict(n_train=len(tri), n_test=len(tei), learner="lmm", seed=seed, target="absolute",
                        lmm_var_components=vc, n_cal_env_split=int(len(np.unique(etr[cal])))),
           "point": point_metrics(yte, mu, ete), "methods": {}}
    for n in METHODS:
        pe = per_env_metrics(yte, iv[n][0], iv[n][1], ete, alpha)
        out["methods"][n] = {"summary": summarise(pe, alpha), "per_env": pe}
    return out
