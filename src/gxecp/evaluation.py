"""Interval metrics; the environment is the unit of analysis."""
import numpy as np


def interval_score(y, lo, hi, alpha):
    """Winkler/interval score (Gneiting & Raftery 2007); lower is better. Infinite intervals -> inf."""
    w = hi - lo
    return w + (2 / alpha) * (lo - y) * (y < lo) + (2 / alpha) * (y - hi) * (y > hi)


def per_env_metrics(y, lo, hi, env, alpha):
    out = {}
    for e in np.unique(env):
        m = env == e
        cov = float(np.mean((y[m] >= lo[m]) & (y[m] <= hi[m])))
        width = float(np.mean(hi[m] - lo[m]))
        isc = float(np.mean(interval_score(y[m], lo[m], hi[m], alpha)))
        out[str(e)] = dict(n=int(m.sum()), coverage=cov, width=width, interval_score=isc)
    return out


def summarise(per_env, alpha):
    cov = np.array([v["coverage"] for v in per_env.values()])
    wid = np.array([v["width"] for v in per_env.values()])
    isc = np.array([v["interval_score"] for v in per_env.values()])
    n = np.array([v["n"] for v in per_env.values()])
    return dict(n_env=len(cov),
                coverage_env_mean=float(cov.mean()),
                coverage_pooled=float((cov * n).sum() / n.sum()),
                env_guarantee_rate=float(np.mean(cov >= 1 - alpha - 1e-12)),
                coverage_env_min=float(cov.min()),
                width_env_mean=float(np.mean(wid)) if np.all(np.isfinite(wid)) else float("inf"),
                interval_score_env_mean=float(np.mean(isc)) if np.all(np.isfinite(isc)) else float("inf"),
                frac_infinite=float(np.mean(~np.isfinite(wid))))


def point_metrics(y, yhat, env):
    rmse = float(np.sqrt(np.mean((y - yhat) ** 2)))
    rs = []
    for e in np.unique(env):
        m = env == e
        if m.sum() > 2 and np.std(yhat[m]) > 0 and np.std(y[m]) > 0:
            rs.append(np.corrcoef(y[m], yhat[m])[0, 1])
    return dict(rmse=rmse, within_env_r_mean=float(np.mean(rs)) if rs else float("nan"))
