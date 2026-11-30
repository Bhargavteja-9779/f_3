"""Pre-registered secondary analyses E4-E8 (PREREGISTRATION.md section 4)."""
import math
import numpy as np
from scipy.stats import norm
from . import models as M
from . import conformal as C
from .features import ECScaler, design
from .lmm import LMMREML
from .evaluation import per_env_metrics, summarise

K_ENV = 5


def core_pieces(data, gpc, train_envs, test_envs, learner, seed, env_group=None, n_ec_pc=5, with_lmm=True,
                exclude_test_genotypes=False):
    """Fit once: tuned model, full-model test predictions, environment-OOF residuals/fold predictions, LMM moments."""
    e_all, g_all, y = data["e_idx"], data["g_idx"], data["y"].astype(float)
    if env_group is None:
        env_group = np.arange(len(data["envs"]))
    tr = np.isin(e_all, train_envs); te = np.isin(e_all, test_envs)
    if exclude_test_genotypes:  # CV00: genotypes of the test set are removed from training
        tr &= ~np.isin(g_all, np.unique(g_all[te]))
    tri, tei = np.where(tr)[0], np.where(te)[0]
    sc = ECScaler().fit(data["EC"], np.asarray(train_envs), n_pc=n_ec_pc)
    ecz = sc.transform(data["EC"]); zpc = sc.pcs(data["EC"])
    kind = {"rn_ridge": "rn", "main_ridge": "main", "lgbm": "tree"}[learner]
    X = design(gpc, ecz, g_all, e_all, kind)
    Xtr, ytr, etr, gtr = X[tri], y[tri], e_all[tri], env_group[e_all[tri]]
    Xte, yte, ete = X[tei], y[tei], e_all[tei]
    params, _ = M.tune(learner, Xtr, ytr, gtr, seed)
    yhat = M.make(learner, params, seed).fit(Xtr, ytr).predict(Xte)
    fold, K = M.env_folds(gtr, K_ENV, seed)
    oof = np.empty(len(ytr)); Pte = np.empty((K, len(yte)))
    for k in range(K):
        mk = M.make(learner, params, seed).fit(Xtr[fold != k], ytr[fold != k])
        oof[fold == k] = mk.predict(Xtr[fold == k]); Pte[k] = mk.predict(Xte)
    out = dict(yte=yte, ete=ete, yhat=yhat, Pte=Pte, fold=fold, r_oof=np.abs(ytr - oof), etr=etr, zpc=zpc,
               g_te=g_all[tei])
    if with_lmm:
        Xrn = design(gpc, ecz, g_all, e_all, "rn"); ng, ne = gpc.shape[1], ecz.shape[1]
        u = np.unique(etr); eloc = {e: i for i, e in enumerate(u)}
        Ztr = np.hstack([Xrn[tri][:, :ng], Xrn[tri][:, ng + ne:], np.eye(len(u))[[eloc[e] for e in etr]]])
        Zte = np.hstack([Xrn[tei][:, :ng], Xrn[tei][:, ng + ne:], np.zeros((len(tei), len(u)))])
        boc = np.r_[np.zeros(ng, int), np.ones(Xrn.shape[1] - ng - ne, int), np.full(len(u), 2)]
        Ftr = np.hstack([np.ones((len(tri), 1)), zpc[etr]]); Fte = np.hstack([np.ones((len(tei), 1)), zpc[ete]])
        lmm = LMMREML().fit(Ftr, Ztr, boc, ytr)
        out["lmm_mu"], out["lmm_var"] = lmm.predict(Fte, Zte, return_var=True, new_env_block=2)
    return out


def intervals(p, alpha, delta, permute_ec=None):
    """E-CVplus, E-TOL-CV, EW-TOL-CV (optionally with permuted EC = negative control), LMM-SEP."""
    w_bal = 1.0 / np.unique(p["etr"], return_counts=True)[1][np.unique(p["etr"], return_inverse=True)[1]]
    iv = {"E-CVplus": C.cv_plus(p["Pte"], p["fold"], p["r_oof"], w_bal, alpha)}
    thr = C.env_tolerance_threshold(p["r_oof"], p["etr"], alpha, delta)
    iv["E-TOL-CV"] = (p["yhat"] - thr, p["yhat"] + thr)
    zpc = p["zpc"].copy()
    if permute_ec is not None:
        zpc = zpc[permute_ec]
    envs_tr = np.unique(p["etr"]); bw = C.median_bandwidth(zpc[envs_tr])
    lo, hi = np.empty(len(p["yte"])), np.empty(len(p["yte"]))
    for t in np.unique(p["ete"]):
        m = p["ete"] == t
        h = C.min_mass_bandwidth(zpc[envs_tr], zpc[t], delta, bw)
        w = dict(zip(envs_tr, C.similarity_weights(zpc[envs_tr], zpc[t], h)))
        th = C.env_tolerance_threshold(p["r_oof"], p["etr"], alpha, delta, env_weight=w)
        lo[m], hi[m] = p["yhat"][m] - th, p["yhat"][m] + th
    iv["EW-TOL-CV" + ("-permEC" if permute_ec is not None else "")] = (lo, hi)
    if "lmm_mu" in p:
        z = norm.ppf(1 - alpha / 2); sd = np.sqrt(p["lmm_var"])
        iv["LMM-SEP"] = (p["lmm_mu"] - z * sd, p["lmm_mu"] + z * sd)
    return iv


def evaluate(p, iv, alpha, mask=None):
    mask = np.ones(len(p["yte"]), bool) if mask is None else mask
    res = {}
    for n, (lo, hi) in iv.items():
        pe = per_env_metrics(p["yte"][mask], lo[mask], hi[mask], p["ete"][mask], alpha)
        res[n] = {"summary": summarise(pe, alpha), "per_env": pe}
    return res
