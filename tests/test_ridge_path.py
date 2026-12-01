import numpy as np
from gxecp import models as M


def _old_tune(X, y, g, seed):
    folds, k = M.env_folds(g, 5, seed + 777)
    best, bp = np.inf, None
    for p in M.grid("rn_ridge")[:M.TUNING_BUDGET]:
        e = float(np.mean([np.mean((M.make("rn_ridge", p).fit(X[folds != f], y[folds != f]).predict(X[folds == f])
                                    - y[folds == f]) ** 2) for f in range(k)]))
        if e < best:
            best, bp = e, p
    return bp, best


def test_ridge_path_matches_sklearn_tuning():
    rng = np.random.default_rng(0)
    for n, p in [(400, 30), (900, 120)]:
        X = rng.normal(size=(n, p)) * rng.uniform(0.1, 5, p); y = X[:, :5].sum(1) + rng.normal(size=n) * 3 + 50
        g = rng.integers(0, 12, n)
        a = M.tune("rn_ridge", X, y, g, 3); b = _old_tune(X, y, g, 3)
        assert a[0] == b[0] and abs(a[1] - b[1]) < 1e-8 * max(1, b[1])
