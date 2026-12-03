#!/usr/bin/env python3
"""Aggregate run outputs into results/raw_results.csv, results/metrics.json and results/statistics.json,
following the pre-registered analysis (PREREGISTRATION.md section 7)."""
import glob, json
import numpy as np, pandas as pd
from scipy.stats import wilcoxon, beta
from gxecp.utils import ROOT

ALPHA = 0.10
B = 5000
RES = ROOT / "results"


def load_raw():
    rows, info = [], []
    for fn in glob.glob(str(RES / "runs" / "*" / "*" / "seed_*" / "metrics.json")):
        if not (pd.io.common.file_exists(fn.replace("metrics.json", "DONE"))):
            continue
        m = json.load(open(fn)); c = m["config"]
        if c.get("quick"):
            continue
        if m["folds"] and "by_k" in m["folds"][0]:   # Amendment 1 reveal runs
            for f in m["folds"]:
                for k, meths in f["by_k"].items():
                    for meth, v in meths.items():
                        for env, pe in v["per_env"].items():
                            rows.append(dict(experiment=f"{c['experiment']}_k{k}", learner=c["learner"],
                                             target=c["target"], seed=m["seed"], fold=f["fold"], method=meth,
                                             env=env, **pe))
            continue
        for f in m["folds"]:
            info.append(dict(experiment=c["experiment"], learner=c["learner"], target=c["target"], seed=m["seed"],
                             fold=f["fold"], n_cal_env_split=f["info"].get("n_cal_env_split"),
                             **{k: v for k, v in f["point"].items()},
                             **({f"lmm_{k}": v for k, v in f.get("point_lmm", {}).items()}),
                             **({f"vc_{k}": v for k, v in f["info"].get("lmm_var_components", {}).items()})))
            for meth, v in f["methods"].items():
                for env, pe in v["per_env"].items():
                    rows.append(dict(experiment=c["experiment"], learner=c["learner"], target=c["target"],
                                     seed=m["seed"], fold=f["fold"], method=meth, env=env, **pe))
    return pd.DataFrame(rows), pd.DataFrame(info)


def boot_ci(x, stat=np.mean, b=B, seed=0):
    x = np.asarray(x, float)
    if len(x) < 2 or not np.all(np.isfinite(x)):
        return [float(stat(x)), float(stat(x))]
    rng = np.random.default_rng(seed)
    bs = [stat(x[rng.integers(0, len(x), len(x))]) for _ in range(b)]
    return [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]


def clopper_pearson(k, n, a=0.05):
    lo = beta.ppf(a / 2, k, n - k + 1) if k > 0 else 0.0
    hi = beta.ppf(1 - a / 2, k + 1, n - k) if k < n else 1.0
    return [float(lo), float(hi)]


def hodges_lehmann(d):
    d = np.asarray(d); w = (d[:, None] + d[None, :]) / 2
    return float(np.median(w[np.triu_indices(len(d))]))


def holm(pvals):
    p = np.asarray(pvals, float); o = np.argsort(p); m = len(p); adj = np.empty(m); run = 0
    for r, i in enumerate(o):
        run = max(run, (m - r) * p[i]); adj[i] = min(1.0, run)
    return adj.tolist()


def per_env_seed_avg(raw):
    """Average each environment's metrics over seeds (and folds, for designs where an env is tested once per seed)."""
    g = raw.groupby(["experiment", "learner", "target", "method", "env"])
    return g.agg(coverage=("coverage", "mean"), width=("width", "mean"), interval_score=("interval_score", "mean"),
                 n=("n", "first"), n_seeds=("seed", "nunique")).reset_index()


def summarise(pe):
    out = {}
    for (exp, lr, tg, meth), d in pe.groupby(["experiment", "learner", "target", "method"]):
        cov, wid, isc = d.coverage.values, d.width.values, d.interval_score.values
        k = int((cov >= 1 - ALPHA - 1e-9).sum()); n = len(cov)
        out.setdefault(exp, {}).setdefault(lr, {}).setdefault(tg, {})[meth] = dict(
            n_env=n, n_seeds=int(d.n_seeds.max()),
            coverage_env_mean=float(cov.mean()), coverage_env_mean_ci=boot_ci(cov),
            coverage_env_min=float(cov.min()), coverage_env_q10=float(np.quantile(cov, 0.1)),
            env_guarantee_rate=k / n, env_guarantee_rate_ci=clopper_pearson(k, n),
            width_env_mean=float(wid.mean()) if np.all(np.isfinite(wid)) else float("inf"),
            width_env_mean_ci=boot_ci(wid) if np.all(np.isfinite(wid)) else [float("inf")] * 2,
            interval_score_env_mean=float(isc.mean()) if np.all(np.isfinite(isc)) else float("inf"),
            interval_score_env_mean_ci=boot_ci(isc) if np.all(np.isfinite(isc)) else [float("inf")] * 2,
            frac_env_infinite=float(np.mean(~np.isfinite(wid))))
    return out


def paired(pe, exp, lr, tg, a, b, metric):
    d = pe[(pe.experiment == exp) & (pe.learner == lr) & (pe.target == tg)]
    x = d[d.method == a].set_index("env")[metric]; y = d[d.method == b].set_index("env")[metric]
    common = x.index.intersection(y.index); diff = (x[common] - y[common]).values
    if len(diff) < 3 or not np.all(np.isfinite(diff)):
        return dict(a=a, b=b, metric=metric, n=len(diff), p=None, note="insufficient or infinite")
    p = float(wilcoxon(diff, zero_method="wilcox").pvalue) if np.any(diff != 0) else 1.0
    return dict(a=a, b=b, metric=metric, n=len(diff), median_diff=float(np.median(diff)),
                hodges_lehmann=hodges_lehmann(diff), hl_ci=boot_ci(diff, stat=hodges_lehmann, b=2000),
                mean_diff=float(diff.mean()), p=p)


def statistics(pe):
    st = {}
    for (exp, lr, tg), _ in pe.groupby(["experiment", "learner", "target"]):
        if "_reveal_k" in exp:
            fam = [paired(pe, exp, lr, tg, "CHK-E-TOL-CV", "E-TOL-CV (k=0)", "interval_score"),
                   paired(pe, exp, lr, tg, "CHK-E-TOL-CV", "CHK-LMM", "interval_score"),
                   paired(pe, exp, lr, tg, "CHK-E-TOL-CV", "CHK-LMM", "coverage")]
            ps = [f["p"] for f in fam if f.get("p") is not None]; adj = holm(ps) if ps else []; j = 0
            for f in fam:
                if f.get("p") is not None:
                    f["p_holm"] = adj[j]; j += 1
            st.setdefault(exp, {}).setdefault(lr, {})[tg] = {"check_informed": fam}
            continue
        if lr == "lmm":  # Amendment 2: same LMM centre, different width rules
            fam = [paired(pe, exp, lr, tg, "LMM-E-TOL-CV", "LMM-SEP", "coverage"),
                   paired(pe, exp, lr, tg, "LMM-E-TOL-CV", "LMM-SEP", "interval_score"),
                   paired(pe, exp, lr, tg, "LMM-E-CVplus", "LMM-SEP", "interval_score")]
            ps = [f["p"] for f in fam if f.get("p") is not None]; adj = holm(ps) if ps else []; j = 0
            for f in fam:
                if f.get("p") is not None:
                    f["p_holm"] = adj[j]; j += 1
            st.setdefault(exp, {}).setdefault(lr, {})[tg] = {"lmm_centred": fam}
            continue
        fam1 = [paired(pe, exp, lr, tg, "E-CVplus", b, "coverage") for b in
                ["R-SCP", "R-CVplus", "R-CQR", "QGBM", "LMM-SEP", "BayesRidge", "Param2L"]]
        fam1.append(paired(pe, exp, lr, tg, "E-TOL-CV", "LMM-SEP", "coverage"))
        fam2 = [paired(pe, exp, lr, tg, "E-TOL-CV", b, "interval_score") for b in ["EN-TOL-CV", "EW-TOL-CV", "EWN-TOL-CV"]]
        fam3 = [paired(pe, exp, lr, tg, "E-TOL-CV", "LMM-SEP", "interval_score"),
                paired(pe, exp, lr, tg, "E-CVplus", "LMM-SEP", "interval_score")]
        for fam in (fam1, fam2, fam3):
            ps = [f["p"] for f in fam if f.get("p") is not None]
            adj = holm(ps) if ps else []
            j = 0
            for f in fam:
                if f.get("p") is not None:
                    f["p_holm"] = adj[j]; j += 1
        st.setdefault(exp, {}).setdefault(lr, {})[tg] = {"coverage_vs_env_level": fam1, "enviromic_efficiency": fam2,
                                                         "vs_lmm_interval_score": fam3}
    return st


def point_summary(info):
    """Mean point accuracy per experiment/learner/target (over folds, then seeds), plus the REML mixed model."""
    out = {}
    cols = [c for c in ["rmse", "within_env_r_mean", "lmm_rmse", "lmm_within_env_r_mean"] if c in info]
    for (exp, lr, tg), g in info.groupby(["experiment", "learner", "target"]):
        m = g.groupby("seed")[cols].mean().mean()
        out.setdefault(exp, {}).setdefault(lr, {})[tg] = {c: (None if pd.isna(m[c]) else float(m[c])) for c in cols}
        if "n_cal_env_split" in g and g["n_cal_env_split"].notna().any():  # calibration environments in split methods
            out[exp][lr][tg]["n_cal_env_split_min"] = int(g["n_cal_env_split"].min())
            out[exp][lr][tg]["n_cal_env_split_max"] = int(g["n_cal_env_split"].max())
    return out


def main():
    raw, info = load_raw()
    if raw.empty:
        print("no finished runs"); return
    raw.to_csv(RES / "raw_results.csv", index=False)
    info.to_csv(RES / "point_accuracy.csv", index=False)
    json.dump(point_summary(info), open(RES / "point_summary.json", "w"), indent=1)
    pe = per_env_seed_avg(raw); pe.to_csv(RES / "per_env_seed_avg.csv", index=False)
    json.dump(summarise(pe), open(RES / "metrics.json", "w"), indent=1)
    json.dump(statistics(pe), open(RES / "statistics.json", "w"), indent=1)
    print(f"aggregated {len(raw)} rows; experiments: {sorted(raw.experiment.unique())}")


if __name__ == "__main__":
    main()
