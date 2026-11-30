import json, math
import numpy as np
import pytest
from gxecp import conformal as C
from gxecp.evaluation import interval_score, per_env_metrics, summarise
from gxecp.utils import SPLITS


def test_splits_no_overlap():
    s = json.load(open(SPLITS / "g2f_splits.json"))
    assert not set(s["development_envs"]) & set(s["locked_test_envs"])
    for seed, folds in s["dev_random_env_folds"].items():
        allf = [e for f in folds for e in f]
        assert len(allf) == len(set(allf)) == len(s["development_envs"])
        g = s["site_year_groups"]
        for f in folds:  # site-year groups never split across folds
            for e in f:
                assert all((x in f) for x in s["development_envs"] if g[x] == g[e])
    so = json.load(open(SPLITS / "soynam_splits.json"))
    assert not set(so["forward_train_envs"]) & set(so["forward_test_envs"])


def test_weighted_quantile_matches_split_conformal():
    rng = np.random.default_rng(0); s = rng.random(99)
    a = C.split_conformal_threshold(s, 0.1)
    b = C.weighted_upper_quantile(s, np.ones(99), 1.0, 0.9)
    assert a == b
    assert math.isinf(C.split_conformal_threshold(s[:5], 0.1))


def _sim_envs(rng, m, n=30, env_sd=2.0, shift=0.0):
    env = np.repeat(np.arange(m), n)
    mu = rng.normal(shift, env_sd, m)[env]
    sd = rng.uniform(0.5, 2.0, m)[env]
    return env, np.abs(mu + rng.normal(0, 1, len(env)) * sd)   # |residual| scores with env offsets


def test_tolerance_guarantee_holds_in_simulation():
    """P(within-env coverage >= 1-alpha) >= 1-delta for exchangeable environments."""
    rng = np.random.default_rng(1); alpha, delta, hits = 0.1, 0.1, []
    for _ in range(600):
        env, s = _sim_envs(rng, 20)
        te_env, te_s = _sim_envs(rng, 1)
        thr = C.env_tolerance_threshold(s, env, alpha, delta)
        hits.append(np.mean(te_s <= thr) >= 1 - alpha)
    assert np.mean(hits) >= 1 - delta - 0.03


def test_env_pooled_marginal_coverage_in_simulation():
    rng = np.random.default_rng(2); cov = []
    for _ in range(600):
        env, s = _sim_envs(rng, 20)
        _, te_s = _sim_envs(rng, 1)
        cov.append(np.mean(te_s <= C.env_pooled_threshold(s, env, 0.1)))
    assert np.mean(cov) >= 0.9 - 0.02


def test_row_level_undercovers_with_env_effects():
    """Sanity check of the motivating failure: row-level calibration on rows of seen environments."""
    rng = np.random.default_rng(3); cov = []
    for _ in range(300):
        env, s = _sim_envs(rng, 20)
        # model 'knows' seen environments: residuals in seen envs lose the env offset
        s_seen = np.abs(rng.normal(0, 1, len(env)) * rng.uniform(0.5, 2.0, 20)[env])
        _, te_s = _sim_envs(rng, 1)
        cov.append(np.mean(te_s <= C.split_conformal_threshold(s_seen, 0.1)))
    assert np.mean(cov) < 0.85


def test_interval_score_and_metrics():
    y = np.array([0.0, 1.0, 5.0]); lo = np.zeros(3); hi = np.full(3, 2.0)
    isc = interval_score(y, lo, hi, 0.1)
    assert np.allclose(isc, [2, 2, 2 + 20 * 3])
    pe = per_env_metrics(y, lo, hi, np.array([0, 0, 1]), 0.1)
    sm = summarise(pe, 0.1)
    assert sm["coverage_env_mean"] == pytest.approx(0.5) and sm["env_guarantee_rate"] == pytest.approx(0.5)


def test_cv_plus_reduces_to_symmetric_when_one_fold():
    P = np.zeros((1, 4)); f = np.zeros(50, int); r = np.linspace(0, 1, 50)
    lo, hi = C.cv_plus(P, f, r, np.ones(50), 0.1)
    assert np.allclose(-lo, hi)


def test_ridge_determinism():
    from gxecp.models import make
    rng = np.random.default_rng(0); X = rng.normal(size=(200, 10)); y = X[:, 0] + rng.normal(size=200)
    a = make("rn_ridge", {"alpha": 1.0}).fit(X, y).predict(X); b = make("rn_ridge", {"alpha": 1.0}).fit(X, y).predict(X)
    assert np.array_equal(a, b)
