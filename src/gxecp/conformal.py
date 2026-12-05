"""Interval methods for genomic prediction in untested environments.

Notation: residual score s_i = |y_i - f(x_i)| (or s_i / sigma(e_i) when normalised); e(i) = environment of row i.
alpha: target miscoverage of prediction intervals; delta: tolerated fraction of environments whose within-environment
coverage may fall below 1 - alpha (TOL methods).

Environment-level methods treat environments (location-years), not plots, as the exchangeable units.
- env_pooled_threshold: each calibration environment receives total weight 1 (spread over its plots) and the test
  environment weight 1 at +inf (pooled-CDF construction for two-layer hierarchical data; Dunn et al.). Gives marginal
  coverage over a new environment and its plots under exchangeable environments.
- env_tolerance_threshold (TOL): T_j = ceil((1-alpha) n_j)-th smallest score of calibration environment j, i.e. the
  smallest threshold covering >= 1-alpha of environment j. Threshold = ceil((1-delta)(m+1))-th smallest T_j.
  Because T_1..T_m, T_new are exchangeable, P(T_new <= threshold) >= 1-delta, i.e. with probability >= 1-delta the
  empirical coverage within the new environment is >= 1-alpha (exact, finite-sample, for a fixed fitted model).
- Weighted variants replace equal environment weights with enviromic-similarity weights (weighted conformal under
  covariate shift; exact only for the true likelihood ratio, approximate here).
"""
import math
import numpy as np


# ---------------------------------------------------------------- quantile helpers
def weighted_upper_quantile(values, weights, w_test, level):
    """Smallest v such that sum_{values<=v} w / (sum w + w_test) >= level; +inf if unattainable."""
    values = np.asarray(values, float); weights = np.asarray(weights, float)
    o = np.argsort(values); v, w = values[o], weights[o]
    cw = np.cumsum(w) / (w.sum() + w_test)
    idx = np.searchsorted(cw, level - 1e-12, side="left")
    return float(v[idx]) if idx < len(v) else math.inf


def split_conformal_threshold(scores, alpha):
    """Standard row-level split-conformal quantile: ceil((1-alpha)(n+1))-th smallest score."""
    n = len(scores); k = math.ceil((1 - alpha) * (n + 1))
    return float(np.sort(scores)[k - 1]) if k <= n else math.inf


def env_pooled_threshold(scores, env, alpha, env_weight=None, w_test=1.0):
    """Pooled-CDF environment-level quantile. env_weight: dict env -> weight (default 1 for all)."""
    envs, inv, counts = np.unique(env, return_inverse=True, return_counts=True)
    ew = np.ones(len(envs)) if env_weight is None else np.array([env_weight[e] for e in envs], float)
    w = ew[inv] / counts[inv]
    return weighted_upper_quantile(scores, w, w_test, 1 - alpha)


def per_env_T(scores, env, alpha):
    envs = np.unique(env); T = []
    for e in envs:
        s = np.sort(scores[env == e]); k = math.ceil((1 - alpha) * len(s))
        T.append(s[max(k, 1) - 1])
    return envs, np.array(T)


def env_tolerance_threshold(scores, env, alpha, delta, env_weight=None, w_test=1.0):
    envs, T = per_env_T(scores, env, alpha)
    ew = np.ones(len(envs)) if env_weight is None else np.array([env_weight[e] for e in envs], float)
    return weighted_upper_quantile(T, ew, w_test, 1 - delta)


# ---------------------------------------------------------------- CV+ (jackknife+-style) intervals
def cv_plus(pred_test_by_fold, fold_of_test_cal, resid_cal, w_cal, alpha):
    """CV+ interval (Barber et al. 2021) with optional calibration weights.
    pred_test_by_fold: (K, n_test) predictions of each fold model at test points.
    fold_of_test_cal: (n_cal,) fold index of each calibration row; resid_cal: |y - f_{-k(i)}(x_i)|.
    w_cal: (n_cal,) weights (rows of one environment sum to 1 for environment-level CV+), test weight 1."""
    # Column-wise evaluation (memory-only change, numerically identical): the (n_cal, n_test) matrix of the original
    # implementation needed >5 GB per array on the SoyNAM forward split.
    n_test = pred_test_by_fold.shape[1]
    lo, hi = np.empty(n_test), np.empty(n_test)
    for t in range(n_test):
        p = pred_test_by_fold[fold_of_test_cal, t]     # (n_cal,)
        hi[t] = weighted_upper_quantile(p + resid_cal, w_cal, 1.0, 1 - alpha)
        lo[t] = -weighted_upper_quantile(-(p - resid_cal), w_cal, 1.0, 1 - alpha)
    return lo, hi


# ---------------------------------------------------------------- enviromic weights and scale model
def similarity_weights(z_cal_envs, z_test_env, bandwidth):
    d2 = ((z_cal_envs - z_test_env) ** 2).sum(1)
    return np.exp(-d2 / (2 * bandwidth ** 2))


def min_mass_bandwidth(z_cal_envs, z_test_env, delta, base, mult=(0.5, 0.75, 1, 1.5, 2, 3, 5, 10)):
    """Smallest bandwidth (multiple of `base`) such that total calibration weight >= 2 (1-delta)/delta,
    i.e. twice the mass needed for a finite weighted (1-delta) quantile when the test environment has weight 1.
    Label-free: uses environmental covariates only."""
    need = 2 * (1 - delta) / delta
    for m in mult:
        w = similarity_weights(z_cal_envs, z_test_env, m * base)
        if w.sum() >= need:
            return m * base
    return mult[-1] * base


def median_bandwidth(Z):
    if len(Z) < 2:
        return 1.0
    d = np.sqrt(((Z[:, None, :] - Z[None, :, :]) ** 2).sum(-1))
    return float(np.median(d[np.triu_indices(len(Z), 1)])) + 1e-9


class EnvScaleModel:
    """Predicts an environment's residual scale from its EC principal components: ridge regression of
    log(env RMSE) on EC PCs, fitted on out-of-fold residuals of training environments only."""

    def __init__(self, lam=1.0):
        self.lam = lam

    def fit(self, z_env, rmse_env):
        y = np.log(np.maximum(rmse_env, 1e-6))
        Z = np.hstack([np.ones((len(z_env), 1)), z_env])
        P = self.lam * np.eye(Z.shape[1]); P[0, 0] = 0
        self.b_ = np.linalg.solve(Z.T @ Z + P, Z.T @ y)
        return self

    def predict(self, z_env):
        Z = np.hstack([np.ones((len(z_env), 1)), z_env])
        return np.exp(Z @ self.b_)


def env_rmse(resid, env):
    envs = np.unique(env)
    return envs, np.array([np.sqrt(np.mean(resid[env == e] ** 2)) for e in envs])
