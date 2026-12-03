"""Amendment 1: check-informed (sparse-testing) intervals for untested environments.

Scenario: in a new trial, k entries (chosen at random among the trial's entries) are already phenotyped — e.g. an
early-harvested subset or entries shared with other trials. Their residuals estimate the environment offset, which
explains ~46% of the out-of-environment MSE on the G2F development data (results/diagnostics/enviromic_diag.json).
Intervals are produced for the remaining (unrevealed) plots only.

Methods (k revealed plots, alpha, delta):
- CHK-E-CVplus / CHK-E-TOL-CV: environment-out-of-fold residuals r_i of training environments; in each training
  environment k plots are revealed at random (one draw, same rule as at test time), offset b_j = mean of revealed
  residuals; scores on unrevealed plots s_i = |r_i - b_j|. Pooled (equal environment weight) and tolerance thresholds
  as in conformal.py. Test environment: interval = yhat + b_t +- threshold. Exchangeability of environments (and of
  the reveal rule) is preserved, so the guarantees of the unrevealed-plot versions carry over.
- CHK-LMM: REML mixed model; the new environment's random effect is predicted by BLUP from the k revealed residuals,
  b = s2ENV / (s2ENV + s2e / k) * mean(resid_revealed); predictive variance PEV + s2ENV * (1 - shrink) + s2e
  (shrink = s2ENV / (s2ENV + s2e / k)); PEV of the fixed+genetic part from Henderson's equations.
- CHK-R-CVplus: row-level CV+ threshold (rows exchangeable) applied around yhat + b_t (offset-corrected row-level
  practice).
Reference without reveal (same unrevealed plots): E-TOL-CV and LMM-SEP.
"""
import math
import numpy as np
from scipy.stats import norm
from . import models as M
from . import conformal as C
from .features import ECScaler, design
from .lmm import LMMREML
from .evaluation import per_env_metrics, summarise

K_ENV = 5


def reveal_mask(env, k, rng):
    """Boolean mask of revealed rows: k random rows per environment (all but one if the environment is small)."""
    m = np.zeros(len(env), bool)
    for e in np.unique(env):
        idx = np.where(env == e)[0]
        kk = min(k, len(idx) - 1)
        if kk > 0:
            m[rng.choice(idx, kk, replace=False)] = True
    return m


def check_mask(env, geno, k, rng, gcount):
    """POST HOC (Amendment 4, E20): reveal the k entries of each environment whose genotypes were tested in the most
    training environments (widely grown checks/standards); ties broken at random. Same rule in every environment."""
    m = np.zeros(len(env), bool)
    for e in np.unique(env):
        idx = np.where(env == e)[0]
        kk = min(k, len(idx) - 1)
        if kk > 0:
            key = np.array([gcount.get(int(g), 0) for g in geno[idx]]) + rng.uniform(0, 0.5, len(idx))
            m[idx[np.argsort(-key)[:kk]]] = True
    return m


def offsets(resid, env, revealed):
    b = {}
    for e in np.unique(env):
        r = resid[(env == e) & revealed]
        b[e] = float(r.mean()) if len(r) else 0.0
    return b


def run_split_reveal(data, gpc, train_envs, test_envs, learner, seed, ks=(1, 3, 5, 10), alpha=0.1, delta=0.1,
                     target="absolute", env_group=None, n_ec_pc=5, shifts=None, reveal_mode="random"):
    """shifts (Amendment 3, E15): list of m; test yields get + m*sqrt(s2ENV) after all fitting; results under by_shift."""
    e_all, g_all, y = data["e_idx"], data["g_idx"], data["y"].astype(float)
    if env_group is None:
        env_group = np.arange(len(data["envs"]))
    tri = np.where(np.isin(e_all, train_envs))[0]; tei = np.where(np.isin(e_all, test_envs))[0]
    sc = ECScaler().fit(data["EC"], np.asarray(train_envs), n_pc=n_ec_pc)
    ecz = sc.transform(data["EC"]); zpc = sc.pcs(data["EC"])
    kind = {"rn_ridge": "rn", "main_ridge": "main", "lgbm": "tree"}[learner]
    X = design(gpc, ecz, g_all, e_all, kind)
    Xtr, ytr, etr, gtr = X[tri], y[tri], e_all[tri], env_group[e_all[tri]]
    Xte, yte, ete = X[tei], y[tei], e_all[tei]
    params, _ = M.tune(learner, Xtr, ytr, gtr, seed)
    yhat = M.make(learner, params, seed).fit(Xtr, ytr).predict(Xte)
    fold, K = M.env_folds(gtr, K_ENV, seed)
    oof = np.empty(len(ytr))
    for k in range(K):
        mk = M.make(learner, params, seed).fit(Xtr[fold != k], ytr[fold != k]); oof[fold == k] = mk.predict(Xtr[fold == k])
    r_tr = ytr - oof
    rf = np.random.default_rng(seed + 55).integers(0, 5, len(ytr)); oof_r = np.empty(len(ytr))
    for k in range(5):
        mk = M.make(learner, params, seed).fit(Xtr[rf != k], ytr[rf != k]); oof_r[rf == k] = mk.predict(Xtr[rf == k])
    # LMM (same specification as LMM-SEP)
    Xrn = design(gpc, ecz, g_all, e_all, "rn"); ng, ne = gpc.shape[1], ecz.shape[1]
    u = np.unique(etr); eloc = {e: i for i, e in enumerate(u)}
    Ztr = np.hstack([Xrn[tri][:, :ng], Xrn[tri][:, ng + ne:], np.eye(len(u))[[eloc[e] for e in etr]]])
    Zte = np.hstack([Xrn[tei][:, :ng], Xrn[tei][:, ng + ne:], np.zeros((len(tei), len(u)))])
    boc = np.r_[np.zeros(ng, int), np.ones(Xrn.shape[1] - ng - ne, int), np.full(len(u), 2)]
    Ftr = np.hstack([np.ones((len(tri), 1)), zpc[etr]]); Fte = np.hstack([np.ones((len(tei), 1)), zpc[ete]])
    lmm = LMMREML().fit(Ftr, Ztr, boc, ytr)
    mu_l, v_l = lmm.predict(Fte, Zte, return_var=True, new_env_block=None)   # PEV + s2e (no env term yet)
    s2env, s2e = float(lmm.s2b_[2]), float(lmm.s2e_)
    z = norm.ppf(1 - alpha / 2)
    gcount = {}
    for g_, e_ in set(zip(g_all[tri].tolist(), e_all[tri].tolist())):
        gcount[g_] = gcount.get(g_, 0) + 1
    out = {"info": dict(learner=learner, seed=seed, target=target, params=params, s2ENV=s2env, s2e=s2e), "by_k": {}}
    yte0 = yte
    for m in (shifts if shifts is not None else [None]):
      yte = yte0 + (0.0 if m is None else m * math.sqrt(s2env))
      dest = out["by_k"] if m is None else out.setdefault("by_shift", {}).setdefault(str(m), {})
      for k in ks:
          rng = np.random.default_rng(seed * 1000 + k)
          if reveal_mode == "checks":
              rev_tr = check_mask(etr, g_all[tri], k, rng, gcount); rev_te = check_mask(ete, g_all[tei], k, rng, gcount)
          else:
              rev_tr = reveal_mask(etr, k, rng); rev_te = reveal_mask(ete, k, rng)
          b_tr = offsets(r_tr, etr, rev_tr)
          s = np.abs(r_tr - np.array([b_tr[e] for e in etr]))[~rev_tr]; es = etr[~rev_tr]
          thr_pool = C.env_pooled_threshold(s, es, alpha)
          thr_tol = C.env_tolerance_threshold(s, es, alpha, delta)
          rr = np.abs(ytr - oof_r - np.array([offsets(ytr - oof_r, etr, rev_tr)[e] for e in etr]))[~rev_tr]
          thr_row = C.split_conformal_threshold(rr, alpha)
          b_te = offsets(yte - yhat, ete, rev_te); bt = np.array([b_te[e] for e in ete])
          bl = offsets(yte - mu_l, ete, rev_te); nrev = {e: int(((ete == e) & rev_te).sum()) for e in np.unique(ete)}
          shrink = np.array([s2env / (s2env + s2e / max(nrev[e], 1)) if nrev[e] > 0 else 0.0 for e in ete])
          mu_c = mu_l + shrink * np.array([bl[e] for e in ete])
          sd_c = np.sqrt(v_l + s2env * (1 - shrink))
          ivs = {"CHK-E-CVplus": (yhat + bt - thr_pool, yhat + bt + thr_pool),
                 "CHK-E-TOL-CV": (yhat + bt - thr_tol, yhat + bt + thr_tol),
                 "CHK-R-CVplus": (yhat + bt - thr_row, yhat + bt + thr_row),
                 "CHK-LMM": (mu_c - z * sd_c, mu_c + z * sd_c)}
          # no-reveal references evaluated on the same unrevealed plots
          thr0 = C.env_tolerance_threshold(np.abs(r_tr), etr, alpha, delta)
          ivs["E-TOL-CV (k=0)"] = (yhat - thr0, yhat + thr0)
          sd0 = np.sqrt(v_l + s2env); ivs["LMM-SEP (k=0)"] = (mu_l - z * sd0, mu_l + z * sd0)
          keep = ~rev_te
          dest[str(k)] = {n: {"summary": summarise(pe := per_env_metrics(yte[keep], lo[keep], hi[keep], ete[keep], alpha), alpha),
                                     "per_env": pe} for n, (lo, hi) in ivs.items()}
    return out
