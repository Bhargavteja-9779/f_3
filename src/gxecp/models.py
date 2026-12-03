"""Base learners (point predictors and quantile learners). Hyper-parameters are tuned by inner
environment-grouped cross-validation on the training environments with the same budget for every learner."""
import os
import numpy as np
from sklearn.linear_model import Ridge, BayesianRidge
import lightgbm as lgb

RIDGE_GRID = [0.1, 1, 10, 100, 1e3, 1e4, 1e5, 1e6]          # 8 configurations
LGB_GRID = [dict(num_leaves=nl, learning_rate=lr, n_estimators=ne, min_child_samples=mcs)
            for nl, lr, ne, mcs in [(15, 0.05, 300, 20), (31, 0.05, 300, 20), (15, 0.03, 600, 50), (31, 0.03, 600, 50),
                                    (63, 0.05, 300, 50), (7, 0.1, 300, 20), (15, 0.1, 150, 100), (31, 0.02, 900, 100)]]
TUNING_BUDGET = 8  # configurations per learner
# LightGBM threads: follow OMP_NUM_THREADS when set (avoids oversubscription when several jobs share the CPU; predictions
# are identical across thread counts, checked 2026-12-01), else 4 as in all earlier runs.
LGB_THREADS = int(os.environ.get("GXECP_LGB_THREADS", os.environ.get("OMP_NUM_THREADS", 4)))


class RidgeModel:
    def __init__(self, alpha=1.0):
        self.alpha = alpha

    def fit(self, X, y):
        # centring only: block scaling is done in features.design so that genotype PCs keep their
        # eigenvalue-proportional variances (ridge on PCs == GBLUP-type shrinkage)
        self.mx_ = X.mean(0)
        self.m_ = Ridge(alpha=self.alpha, solver="cholesky").fit(X - self.mx_, y)
        return self

    def predict(self, X):
        return self.m_.predict(X - self.mx_)


class LGBModel:
    def __init__(self, seed=0, objective="regression", alpha=None, **kw):
        self.kw, self.seed, self.objective, self.alpha = kw, seed, objective, alpha

    def fit(self, X, y):
        p = dict(self.kw, random_state=self.seed, n_jobs=LGB_THREADS, verbose=-1, subsample=0.8, subsample_freq=1,
                 colsample_bytree=0.8, objective=self.objective)
        if self.alpha is not None:
            p["alpha"] = self.alpha
        self.m_ = lgb.LGBMRegressor(**p).fit(X, y)
        return self

    def predict(self, X):
        return self.m_.predict(X)


class BayesRidgeModel:
    """Bayesian linear regression (GBLUP-like with iid residual); predictive SD used as a parametric baseline."""

    def fit(self, X, y):
        self.mx_, self.sx_ = X.mean(0), X.std(0) + 1e-9
        self.m_ = BayesianRidge(max_iter=300).fit((X - self.mx_) / self.sx_, y)
        return self

    def predict(self, X, return_std=False):
        return self.m_.predict((X - self.mx_) / self.sx_, return_std=return_std)


class NullModel:
    """Predictor-free reference (post hoc, R0-R13 review): predicts the training grand mean for every record."""

    def fit(self, X, y):
        self.mu_ = float(np.mean(y))
        return self

    def predict(self, X):
        return np.full(len(X), self.mu_)


def make(learner, params, seed=0):
    if learner == "null":
        return NullModel()
    if learner in ("rn_ridge", "main_ridge"):
        return RidgeModel(**params)
    if learner == "lgbm":
        return LGBModel(seed=seed, **params)
    raise ValueError(learner)


def grid(learner):
    if learner == "null":
        return [dict()]
    if learner in ("rn_ridge", "main_ridge"):
        return [dict(alpha=a) for a in RIDGE_GRID]
    if learner == "lgbm":
        return LGB_GRID
    raise ValueError(learner)


def env_folds(env_groups, k, seed):
    """Assign training environment groups to k folds (deterministic given seed)."""
    ug = np.unique(env_groups)
    rng = np.random.default_rng(seed)
    perm = rng.permutation(ug)
    k = min(k, len(ug))
    fold_of = {g: i % k for i, g in enumerate(perm)}
    return np.array([fold_of[g] for g in env_groups]), k


def _ridge_path_mse(Xtr, ytr, Xva, yva, alphas):
    """Validation MSE of RidgeModel for several penalties from one Gram matrix (same solution as
    sklearn Ridge(solver='cholesky') on centred X: w = (Xc'Xc + a I)^-1 Xc'(y - ybar), intercept ybar)."""
    mx = Xtr.mean(0); Xc = Xtr - mx; ym = ytr.mean()
    G = Xc.T @ Xc; b = Xc.T @ (ytr - ym); Xv = Xva - mx
    out = []
    for a in alphas:
        w = np.linalg.solve(G + a * np.eye(G.shape[0]), b)
        out.append(float(np.mean((Xv @ w + ym - yva) ** 2)))
    return out


def tune(learner, X, y, env_groups, seed, k=5):
    """Inner environment-grouped CV; criterion: RMSE on held-out environments."""
    folds, k = env_folds(env_groups, k, seed + 777)
    best, best_p = np.inf, None
    if learner in ("rn_ridge", "main_ridge"):  # one Gram matrix per fold for all 8 penalties (identical solutions)
        ps = grid(learner)[:TUNING_BUDGET]
        errs = np.array([_ridge_path_mse(X[folds != f], y[folds != f], X[folds == f], y[folds == f],
                                         [p["alpha"] for p in ps]) for f in range(k)]).mean(0)
        for p, e in zip(ps, errs):
            if e < best:
                best, best_p = float(e), p
        return best_p, best
    for p in grid(learner)[:TUNING_BUDGET]:
        err = []
        for f in range(k):
            tr, va = folds != f, folds == f
            m = make(learner, p, seed).fit(X[tr], y[tr])
            err.append(np.mean((m.predict(X[va]) - y[va]) ** 2))
        e = float(np.mean(err))
        if e < best:
            best, best_p = e, p
    return best_p, best
