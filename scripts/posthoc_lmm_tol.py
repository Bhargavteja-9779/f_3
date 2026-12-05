#!/usr/bin/env python3
"""POST HOC (review C2-7): parametric per-environment (tolerance-type) mixed-model interval LMM-TOL, computed from
saved predictions only (no refitting, no new model fit).

For every saved run unit, the LMM-SEP interval stored in predictions.csv.gz gives the REML mixed-model centre
mu_i = (lo_i + hi_i) / 2 and its predictive variance v_i = ((hi_i - lo_i) / (2 z_{1-alpha/2}))^2 = PEV_i + s2ENV + s2e,
where s2ENV and s2e are the REML variance components of that training fold (metrics.json, info.lmm_var_components).
Hence PEV_i = v_i - s2ENV - s2e. Under the Gaussian model, the entries of a new environment share an offset
b ~ N(0, s2ENV) and have within-environment errors with variance s2w = s2e + PEV (PEV averaged over the environment's
entries). Within-environment coverage of mu +/- h decreases with |b|, so choosing h such that
    Phi((h - b*) / s_w) - Phi((-h - b*) / s_w) = 1 - alpha   at   b* = z_{1-delta/2} * sigma_ENV
gives P(coverage of the environment >= 1 - alpha) >= 1 - delta under the model: the parametric counterpart of the
tolerance target of E-TOL. alpha = delta = 0.10. Coverage, width and interval score are computed per environment and
seed, averaged over seeds as pre-registered (PREREGISTRATION.md section 7), and summarised like results/metrics.json;
per-seed rates are also given.

Runs analysed (absolute yield, reaction-norm ridge runs, whose LMM-SEP columns are the learner-independent mixed
model): dev_g2f (development), release_g2f_forward (locked G2F 2017), release_soynam_loeo (SoyNAM),
posthoc_g2f_loyo (leave-one-year-out). Analysing saved locked-test predictions is logged in
results/test_access_log.csv with reason posthoc_C2-7_analysis_of_saved_predictions (use --no-log to skip when
re-running for formatting only). Output: results/posthoc_lmm_tol.json."""
import datetime, glob, json, subprocess, sys
from collections import defaultdict
from pathlib import Path
import numpy as np, pandas as pd, yaml
from scipy.optimize import brentq
from scipy.stats import norm, wilcoxon, beta

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results"
ALPHA = DELTA = 0.10
Z = norm.ppf(1 - ALPHA / 2)
ZD = norm.ppf(1 - DELTA / 2)
RUNS = [("dev_g2f", "rn_ridge"), ("release_g2f_forward", "rn_ridge"), ("release_soynam_loeo", "rn_ridge"),
        ("posthoc_g2f_loyo", "rn_ridge")]
LOCKED = {"release_g2f_forward", "release_soynam_loeo", "posthoc_g2f_loyo"}


def halfwidth(b, sw, a=ALPHA):
    f = lambda h: norm.cdf((h - b) / sw) - norm.cdf((-h - b) / sw) - (1 - a)
    return brentq(f, 0.0, abs(b) + 10 * sw)


def interval_score(y, lo, hi, a=ALPHA):
    return (hi - lo) + 2 / a * np.clip(lo - y, 0, None) + 2 / a * np.clip(y - hi, 0, None)


def clopper_pearson(k, n, a=0.05):
    lo = beta.ppf(a / 2, k, n - k + 1) if k > 0 else 0.0
    hi = beta.ppf(1 - a / 2, k + 1, n - k) if k < n else 1.0
    return [float(lo), float(hi)]


def hodges_lehmann(d):
    d = np.asarray(d); w = (d[:, None] + d[None, :]) / 2
    return float(np.median(w[np.triu_indices(len(d))]))


def run_dirs(exp, learner):
    for d in sorted(glob.glob(str(RES / "runs" / exp / "*"))):
        s = sorted(glob.glob(d + "/seed_*"))
        if not s:
            continue
        c = yaml.safe_load(open(s[0] + "/config.yaml"))
        if c.get("learner") == learner and c.get("target") == "absolute" and not c.get("quick"):
            yield [x for x in s if Path(x, "DONE").exists()]


def analyse(exp, learner):
    """rows: one per (seed, fold, env, method) with coverage, width, interval score."""
    rows = []
    for seeds in run_dirs(exp, learner):
        for sd in seeds:
            m = json.load(open(sd + "/metrics.json"))
            P = pd.read_csv(sd + "/predictions.csv.gz", usecols=lambda c: c in ("env", "y", "fold") or
                            c.startswith(("LMM-SEP_", "E-TOL-CV_")) and not c.startswith("LMM-SEP-het"))
            for f in m["folds"]:
                vc = f["info"]["lmm_var_components"]; s2env, s2e = vc["s2ENV"], vc["s2e"]
                Q = P[P.fold == f["fold"]]
                mu = (Q["LMM-SEP_lo"].values + Q["LMM-SEP_hi"].values) / 2
                v = ((Q["LMM-SEP_hi"].values - Q["LMM-SEP_lo"].values) / (2 * Z)) ** 2
                pev = np.clip(v - s2env - s2e, 0, None)
                y, env = Q["y"].values, Q["env"].values
                for e in np.unique(env):
                    k = env == e
                    sw = np.sqrt(s2e + pev[k].mean())
                    h = halfwidth(ZD * np.sqrt(s2env), sw)
                    for meth, lo, hi in (("LMM-TOL", mu[k] - h, mu[k] + h),
                                         ("LMM-SEP", Q["LMM-SEP_lo"].values[k], Q["LMM-SEP_hi"].values[k]),
                                         ("E-TOL-CV", Q["E-TOL-CV_lo"].values[k], Q["E-TOL-CV_hi"].values[k])):
                        cov = float(np.mean((y[k] >= lo) & (y[k] <= hi)))
                        rows.append(dict(seed=m["seed"], fold=f["fold"], env=str(e), method=meth, coverage=cov,
                                         width=float(np.mean(hi - lo)), interval_score=float(interval_score(y[k], lo, hi).mean()),
                                         year=str(f["fold"])))
    return pd.DataFrame(rows)


def summarise(df):
    pe = df.groupby(["method", "env"]).agg(coverage=("coverage", "mean"), width=("width", "mean"),
                                           interval_score=("interval_score", "mean")).reset_index()
    out = {}
    for meth, d in pe.groupby("method"):
        cov = d.coverage.values; k = int((cov >= 1 - ALPHA - 1e-9).sum()); n = len(cov)
        ps = df[df.method == meth].groupby(["seed", "env"]).coverage.mean().reset_index()
        rates = ps.groupby("seed").coverage.apply(lambda c: float(np.mean(c >= 1 - ALPHA - 1e-9))).values
        out[meth] = dict(n_env=n, coverage_env_mean=float(cov.mean()), coverage_env_min=float(cov.min()),
                         env_guarantee_rate=k / n, env_guarantee_rate_ci=clopper_pearson(k, n),
                         width_env_mean=float(d.width.mean()), interval_score_env_mean=float(d.interval_score.mean()),
                         per_seed_rate_mean=float(rates.mean()), per_seed_rate_min=float(rates.min()),
                         per_seed_rate_max=float(rates.max()), n_seeds=int(len(rates)))
    comps = {}
    for a, b in (("LMM-TOL", "LMM-SEP"), ("LMM-TOL", "E-TOL-CV")):
        for metric in ("coverage", "interval_score"):
            x = pe[pe.method == a].set_index("env")[metric]; y = pe[pe.method == b].set_index("env")[metric]
            c = x.index.intersection(y.index); diff = (x[c] - y[c]).values
            p = float(wilcoxon(diff).pvalue) if np.any(diff != 0) and len(diff) >= 3 else 1.0
            comps[f"{a}~{b}~{metric}"] = dict(hodges_lehmann=hodges_lehmann(diff), p=p, n_env=int(len(diff)))
    return out, comps


def git_head():
    try:  # commit of the code that produced the analysis (git log only)
        return subprocess.check_output(["git", "log", "-1", "--format=%h"], cwd=ROOT, text=True).strip()
    except Exception:
        return "unknown"


def main():
    if "--no-log" not in sys.argv:
        with open(RES / "test_access_log.csv", "a") as fh:
            fh.write(f"{datetime.datetime.now(datetime.timezone.utc).isoformat()},{git_head()},0.1.0,"
                     f"posthoc_lmm_tol_saved_predictions,\"posthoc_C2-7_analysis_of_saved_predictions\"\n")
    res = {"_meta": dict(alpha=ALPHA, delta=DELTA, z_delta=float(ZD), status="post hoc (review C2-7); saved predictions "
                         "only; LMM-TOL half-width solves the within-environment coverage equation at offset "
                         "z_{1-delta/2} sigma_ENV with s2w = s2e + mean PEV")}
    for exp, lr in RUNS:
        df = analyse(exp, lr)
        if df.empty:
            continue
        summ, comps = summarise(df)
        res[exp] = dict(pooled=summ, comparisons=comps)
        if exp == "posthoc_g2f_loyo":  # per held-out year (fold = year index)
            res[exp]["by_fold"] = {str(k): summarise(d)[0] for k, d in df.groupby("fold")}
        t = summ["LMM-TOL"]
        print(f"{exp:22s} LMM-TOL rate {t['env_guarantee_rate']:.3f} {np.round(t['env_guarantee_rate_ci'], 2)} cov "
              f"{t['coverage_env_mean']:.3f} width {t['width_env_mean']:.1f} IS {t['interval_score_env_mean']:.1f} | "
              f"SEP {summ['LMM-SEP']['env_guarantee_rate']:.3f}/{summ['LMM-SEP']['interval_score_env_mean']:.1f} | "
              f"E-TOL-CV {summ['E-TOL-CV']['env_guarantee_rate']:.3f}/{summ['E-TOL-CV']['width_env_mean']:.1f}/"
              f"{summ['E-TOL-CV']['interval_score_env_mean']:.1f}")
    json.dump(res, open(RES / "posthoc_lmm_tol.json", "w"), indent=1)
    print("wrote results/posthoc_lmm_tol.json")


if __name__ == "__main__":
    main()
