"""One outer evaluation: train on training environments, build every interval method, evaluate on test environments."""
import math
import numpy as np
from scipy.stats import norm
from . import models as M
from . import conformal as C
from .features import ECScaler, design
from .lmm import LMMREML
from .evaluation import per_env_metrics, summarise, point_metrics

K_ENV = 5          # environment-grouped folds for CV+ / out-of-fold residuals / tuning
CAL_FRAC = 0.30    # fraction of training environment groups used for calibration in split methods
ROW_CAL_FRAC = 0.30
K_ROW = 5

BASELINES = ["LMM-SEP", "LMM-SEP-het", "BayesRidge", "Param2L", "QGBM", "R-SCP", "R-CVplus", "R-CQR"]
PROPOSED = ["E-SCP", "E-CVplus", "E-CQR", "E-TOL", "E-TOL-CV", "EN-SCP", "EN-TOL", "EW-SCP", "EW-TOL",
            "EWN-SCP", "EWN-TOL", "EN-TOL-CV", "EW-TOL-CV", "EWN-TOL-CV"]


# Learner-independent baselines (LMM-SEP, quantile-boosting family) depend only on the data split, target and seed.
# They are cached within a process so that running several base learners does not refit them (identical results).
_CACHE = {}


def _mixture_halfwidth(v0, s2_list, alpha, iters=60):
    """Half-width h with mean_j P(|N(0, v0 + s2_j)| <= h) = 1 - alpha, per row (bisection)."""
    sd = np.sqrt(np.maximum(v0[:, None] + np.asarray(s2_list)[None, :], 1e-12))
    lo, hi = np.zeros(len(v0)), 10 * sd.max(1)
    for _ in range(iters):
        mid = (lo + hi) / 2
        cov = (2 * norm.cdf(mid[:, None] / sd) - 1).mean(1)
        lo, hi = np.where(cov < 1 - alpha, mid, lo), np.where(cov < 1 - alpha, hi, mid)
    return (lo + hi) / 2


def _key(kind, train_envs, test_envs, target, seed, alpha, delta):
    return (kind, tuple(np.sort(train_envs)), tuple(np.sort(test_envs)), target, seed, alpha, delta)


def _fit_predict(learner, params, seed, X, y, tr, te_list):
    m = M.make(learner, params, seed).fit(X[tr], y[tr])
    return m, [m.predict(X[t]) for t in te_list]


def run_split(data, gpc, train_envs, test_envs, learner, seed, alpha=0.1, delta=0.1, target="absolute",
              env_group=None, methods=None, n_ec_pc=5):
    """data: dict from gxecp.data loaders; gpc: genotype PC scores; *_envs: arrays of environment indices.
    env_group: array (n_env,) group id per environment (trials sharing a site-year), default = environment."""
    rng = np.random.default_rng(seed)
    e_all, g_all, y_all = data["e_idx"], data["g_idx"], data["y"].astype(float)
    if env_group is None:
        env_group = np.arange(len(data["envs"]))
    tr = np.isin(e_all, train_envs); te = np.isin(e_all, test_envs)
    sc = ECScaler().fit(data["EC"], np.asarray(train_envs), n_pc=n_ec_pc)
    ecz = sc.transform(data["EC"]); zpc = sc.pcs(data["EC"])
    kind = {"rn_ridge": "rn", "main_ridge": "main", "lgbm": "tree", "null": "main", "gblup": "ids"}[learner]
    X = np.column_stack([g_all, e_all]).astype(float) if kind == "ids" else design(gpc, ecz, g_all, e_all, kind)
    y = y_all.copy()
    if target == "centred":
        for e in np.unique(e_all):
            m = e_all == e
            y[m] = y[m] - y[m].mean()
    tri, tei = np.where(tr)[0], np.where(te)[0]
    Xtr, ytr, etr, gtr = X[tri], y[tri], e_all[tri], env_group[e_all[tri]]
    Xte, yte, ete = X[tei], y[tei], e_all[tei]
    out = {"info": dict(n_train=len(tri), n_test=len(tei), n_train_env=len(np.unique(etr)),
                        n_test_env=len(np.unique(ete)), learner=learner, seed=seed, target=target)}
    params, inner_mse = M.tune(learner, Xtr, ytr, gtr, seed)
    out["info"]["params"] = params; out["info"]["inner_rmse"] = math.sqrt(inner_mse)
    z = norm.ppf(1 - alpha / 2)
    iv = {}

    # ---- full model
    f_full = M.make(learner, params, seed).fit(Xtr, ytr)
    yhat = f_full.predict(Xte)
    out["point"] = point_metrics(yte, yhat, ete)

    # ---- environment K-fold out-of-fold residuals and fold predictions
    fold, K = M.env_folds(gtr, K_ENV, seed)
    oof = np.empty(len(ytr)); Pte = np.empty((K, len(yte)))
    for k in range(K):
        mk = M.make(learner, params, seed).fit(Xtr[fold != k], ytr[fold != k])
        oof[fold == k] = mk.predict(Xtr[fold == k]); Pte[k] = mk.predict(Xte)
    r_oof = np.abs(ytr - oof)
    _, inv_e, cnt_e = np.unique(etr, return_inverse=True, return_counts=True)
    w_env_bal = 1.0 / cnt_e[inv_e]

    # Param2L: Gaussian interval with environment + within-environment variance from OOF residuals
    res = ytr - oof
    env_means = np.array([res[etr == e].mean() for e in np.unique(etr)])
    within = np.array([res[etr == e].var() for e in np.unique(etr)])
    s2 = env_means.var(ddof=1) + within.mean()
    iv["Param2L"] = (yhat - z * math.sqrt(s2), yhat + z * math.sqrt(s2))

    # BayesRidge (same design as ridge learners; iid residual)
    br = M.BayesRidgeModel().fit(Xtr if learner not in ("lgbm", "gblup") else design(gpc, ecz, g_all, e_all, "rn")[tri], ytr)
    Xb = Xte if learner not in ("lgbm", "gblup") else design(gpc, ecz, g_all, e_all, "rn")[tei]
    mu_b, sd_b = br.predict(Xb, return_std=True)
    iv["BayesRidge"] = (mu_b - z * sd_b, mu_b + z * sd_b)

    # LMM-SEP: REML multi-block mixed model (G + GxEC + ENV random, EC fixed); new-environment SEP interval
    lkey = _key("lmm", train_envs, test_envs, target, seed, alpha, delta)
    if "LMM-SEP" in (methods or BASELINES) and lkey in _CACHE:
        iv["LMM-SEP"], out["info"]["lmm_var_components"], out["point_lmm"], het = _CACHE[lkey]
        if het is not None:
            iv["LMM-SEP-het"] = het
    elif "LMM-SEP" in (methods or BASELINES):
        Xrn = design(gpc, ecz, g_all, e_all, "rn"); ng, ne = gpc.shape[1], ecz.shape[1]
        envs_tr_u = np.unique(etr); eloc = {e: i for i, e in enumerate(envs_tr_u)}
        Ztr = np.hstack([Xrn[tri][:, :ng], Xrn[tri][:, ng + ne:], np.eye(len(envs_tr_u))[[eloc[e] for e in etr]]])
        Zte = np.hstack([Xrn[tei][:, :ng], Xrn[tei][:, ng + ne:], np.zeros((len(tei), len(envs_tr_u)))])
        boc = np.r_[np.zeros(ng, int), np.ones(Xrn.shape[1] - ng - ne, int), np.full(len(envs_tr_u), 2)]
        # fixed effects: intercept + n_ec_pc whitened EC principal components (all 56 EC would saturate env means)
        Ftr = np.hstack([np.ones((len(tri), 1)), zpc[etr]]); Fte = np.hstack([np.ones((len(tei), 1)), zpc[ete]])
        lmm = LMMREML().fit(Ftr, Ztr, boc, ytr)
        mu_l, v_l = lmm.predict(Fte, Zte, return_var=True, new_env_block=2)
        iv["LMM-SEP"] = (mu_l - z * np.sqrt(v_l), mu_l + z * np.sqrt(v_l))
        out["info"]["lmm_var_components"] = dict(s2e=float(lmm.s2e_), s2G=float(lmm.s2b_[0]),
                                                 s2GE=float(lmm.s2b_[1]), s2ENV=float(lmm.s2b_[2]),
                                                 converged=lmm.reml_converged_)
        out["point_lmm"] = point_metrics(yte, mu_l, ete)
        # POST HOC (Amendment 4, E17): heteroscedastic model-based interval. The residual variance of the new
        # environment is unknown; it is drawn from the within-environment residual variances of the training
        # environments (in-sample LMM residuals incl. the environment BLUP), giving a normal mixture per row.
        r_in = ytr - lmm.predict(Ftr, Ztr)
        s2e_env = np.array([r_in[etr == e].var() for e in envs_tr_u])
        v0 = v_l - lmm.s2e_
        h = _mixture_halfwidth(v0, s2e_env, alpha)
        iv["LMM-SEP-het"] = (mu_l - h, mu_l + h)
        _CACHE[lkey] = (iv["LMM-SEP"], out["info"]["lmm_var_components"], out["point_lmm"], iv["LMM-SEP-het"])

    # E-CVplus: environment-level CV+ with environment-balanced weights
    lo, hi = C.cv_plus(Pte, fold, r_oof, w_env_bal, alpha)
    iv["E-CVplus"] = (lo, hi)

    # E-TOL-CV: out-of-fold per-environment thresholds, full-model centre
    thr = C.env_tolerance_threshold(r_oof, etr, alpha, delta)
    iv["E-TOL-CV"] = (yhat - thr, yhat + thr)

    # normalised / weighted CV variants (scale model fitted without the fold's environments)
    envs_tr = np.unique(etr)
    _, rm = C.env_rmse(ytr - oof, etr)
    sig_tr_env = np.empty(len(envs_tr))
    env_fold = np.array([fold[etr == e][0] for e in envs_tr])
    for k in range(K):
        smk = C.EnvScaleModel().fit(zpc[envs_tr[env_fold != k]], rm[env_fold != k])
        sig_tr_env[env_fold == k] = smk.predict(zpc[envs_tr[env_fold == k]])
    sm_all = C.EnvScaleModel().fit(zpc[envs_tr], rm)
    sig_row = sig_tr_env[np.searchsorted(envs_tr, etr)]
    bw = C.median_bandwidth(zpc[envs_tr])
    lo_n, hi_n = np.empty(len(yte)), np.empty(len(yte))
    lo_w, hi_w = np.empty(len(yte)), np.empty(len(yte))
    lo_wn, hi_wn = np.empty(len(yte)), np.empty(len(yte))
    for t in np.unique(ete):
        mt = ete == t; st = float(sm_all.predict(zpc[[t]])[0])
        h = C.min_mass_bandwidth(zpc[envs_tr], zpc[t], delta, bw)
        w = dict(zip(envs_tr, C.similarity_weights(zpc[envs_tr], zpc[t], h)))
        thr_n = C.env_tolerance_threshold(r_oof / sig_row, etr, alpha, delta)
        thr_w = C.env_tolerance_threshold(r_oof, etr, alpha, delta, env_weight=w)
        thr_wn = C.env_tolerance_threshold(r_oof / sig_row, etr, alpha, delta, env_weight=w)
        lo_n[mt], hi_n[mt] = yhat[mt] - thr_n * st, yhat[mt] + thr_n * st
        lo_w[mt], hi_w[mt] = yhat[mt] - thr_w, yhat[mt] + thr_w
        lo_wn[mt], hi_wn[mt] = yhat[mt] - thr_wn * st, yhat[mt] + thr_wn * st
    iv["EN-TOL-CV"], iv["EW-TOL-CV"], iv["EWN-TOL-CV"] = (lo_n, hi_n), (lo_w, hi_w), (lo_wn, hi_wn)

    # ---- environment split (proper / calibration environment groups)
    ug = np.unique(gtr); n_cal = max(1, int(round(CAL_FRAC * len(ug))))
    cal_groups = rng.choice(ug, n_cal, replace=False)
    cal = np.isin(gtr, cal_groups); prop = ~cal
    f_p = M.make(learner, params, seed).fit(Xtr[prop], ytr[prop])
    yhat_p = f_p.predict(Xte); s_cal = np.abs(ytr[cal] - f_p.predict(Xtr[cal])); e_cal = etr[cal]
    thr = C.env_pooled_threshold(s_cal, e_cal, alpha)
    iv["E-SCP"] = (yhat_p - thr, yhat_p + thr)
    thr = C.env_tolerance_threshold(s_cal, e_cal, alpha, delta)
    iv["E-TOL"] = (yhat_p - thr, yhat_p + thr)
    # scale model from inner OOF residuals within the proper set only
    pi = np.where(prop)[0]
    fold_p, Kp = M.env_folds(gtr[pi], K_ENV, seed + 1)
    oof_p = np.empty(len(pi))
    for k in range(Kp):
        mk = M.make(learner, params, seed).fit(Xtr[pi][fold_p != k], ytr[pi][fold_p != k])
        oof_p[fold_p == k] = mk.predict(Xtr[pi][fold_p == k])
    envs_p, rm_p = C.env_rmse(ytr[pi] - oof_p, etr[pi])
    sm_p = C.EnvScaleModel().fit(zpc[envs_p], rm_p)
    envs_c = np.unique(e_cal)
    sig_c = dict(zip(envs_c, sm_p.predict(zpc[envs_c])))
    s_cal_n = s_cal / np.array([sig_c[e] for e in e_cal])
    bw_p = C.median_bandwidth(zpc[envs_tr])
    for name in ["EN-SCP", "EN-TOL", "EW-SCP", "EW-TOL", "EWN-SCP", "EWN-TOL"]:
        iv[name] = (np.empty(len(yte)), np.empty(len(yte)))
    for t in np.unique(ete):
        mt = ete == t; st = float(sm_p.predict(zpc[[t]])[0])
        h = C.min_mass_bandwidth(zpc[envs_c], zpc[t], delta, bw_p)
        w = dict(zip(envs_c, C.similarity_weights(zpc[envs_c], zpc[t], h)))
        for name, sc_, wt, scale in [("EN-SCP", s_cal_n, None, st), ("EW-SCP", s_cal, w, 1.0), ("EWN-SCP", s_cal_n, w, st)]:
            th = C.env_pooled_threshold(sc_, e_cal, alpha, env_weight=wt)
            iv[name][0][mt], iv[name][1][mt] = yhat_p[mt] - th * scale, yhat_p[mt] + th * scale
        for name, sc_, wt, scale in [("EN-TOL", s_cal_n, None, st), ("EW-TOL", s_cal, w, 1.0), ("EWN-TOL", s_cal_n, w, st)]:
            th = C.env_tolerance_threshold(sc_, e_cal, alpha, delta, env_weight=wt)
            iv[name][0][mt], iv[name][1][mt] = yhat_p[mt] - th * scale, yhat_p[mt] + th * scale

    # ---- row-level methods (standard practice: rows treated as exchangeable)
    rcal = rng.random(len(ytr)) < ROW_CAL_FRAC
    f_r = M.make(learner, params, seed).fit(Xtr[~rcal], ytr[~rcal])
    thr = C.split_conformal_threshold(np.abs(ytr[rcal] - f_r.predict(Xtr[rcal])), alpha)
    yh_r = f_r.predict(Xte); iv["R-SCP"] = (yh_r - thr, yh_r + thr)
    rf = rng.integers(0, K_ROW, len(ytr)); oof_r = np.empty(len(ytr)); Pr = np.empty((K_ROW, len(yte)))
    for k in range(K_ROW):
        mk = M.make(learner, params, seed).fit(Xtr[rf != k], ytr[rf != k])
        oof_r[rf == k] = mk.predict(Xtr[rf == k]); Pr[k] = mk.predict(Xte)
    iv["R-CVplus"] = C.cv_plus(Pr, rf, np.abs(ytr - oof_r), np.ones(len(ytr)), alpha)

    # ---- quantile gradient boosting (QGBM raw; CQR with row-level or environment-level calibration)
    Xq_tr = design(gpc, ecz, g_all, e_all, "tree")[tri]; Xq_te = design(gpc, ecz, g_all, e_all, "tree")[tei]
    qp = dict(num_leaves=15, learning_rate=0.05, n_estimators=300, min_child_samples=20)
    def qfit(mask):
        lo_m = M.LGBModel(seed=seed, objective="quantile", alpha=alpha / 2, **qp).fit(Xq_tr[mask], ytr[mask])
        hi_m = M.LGBModel(seed=seed, objective="quantile", alpha=1 - alpha / 2, **qp).fit(Xq_tr[mask], ytr[mask])
        return lo_m, hi_m
    qkey = _key("quantile", train_envs, test_envs, target, seed, alpha, delta)
    if qkey in _CACHE:
        iv["QGBM"], iv["R-CQR"], iv["E-CQR"] = _CACHE[qkey]
    else:
        lo_m, hi_m = qfit(np.ones(len(ytr), bool))
        iv["QGBM"] = (lo_m.predict(Xq_te), hi_m.predict(Xq_te))
        lo_m, hi_m = qfit(~rcal)
        s = np.maximum(lo_m.predict(Xq_tr[rcal]) - ytr[rcal], ytr[rcal] - hi_m.predict(Xq_tr[rcal]))
        thr = C.split_conformal_threshold(s, alpha)
        iv["R-CQR"] = (lo_m.predict(Xq_te) - thr, hi_m.predict(Xq_te) + thr)
        lo_m, hi_m = qfit(prop)
        s = np.maximum(lo_m.predict(Xq_tr[cal]) - ytr[cal], ytr[cal] - hi_m.predict(Xq_tr[cal]))
        thr = C.env_pooled_threshold(s, e_cal, alpha)
        iv["E-CQR"] = (lo_m.predict(Xq_te) - thr, hi_m.predict(Xq_te) + thr)
        _CACHE[qkey] = (iv["QGBM"], iv["R-CQR"], iv["E-CQR"])

    # ---- evaluate
    keep = methods or (BASELINES + PROPOSED)
    out["methods"] = {}
    for name in keep:
        lo, hi = iv[name]
        pe = per_env_metrics(yte, lo, hi, ete, alpha)
        out["methods"][name] = {"summary": summarise(pe, alpha), "per_env": pe}
    out["predictions"] = {"row": tei, "env": ete, "y": yte, "yhat": yhat,
                          **{f"{n}_lo": iv[n][0] for n in keep}, **{f"{n}_hi": iv[n][1] for n in keep}}
    out["info"]["n_cal_env_split"] = int(len(np.unique(e_cal)))
    return out
