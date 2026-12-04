#!/usr/bin/env python3
"""Summarise pre-registered secondary analyses (results/secondary/*) into results/secondary_summary.json.
E4 calsize: mean (SD) over seed x fold of each summary metric, per number of training environment groups.
E6 permec: per-environment interval score of EW-TOL-CV with permuted EC vs E-TOL-CV (seed-averaged), Wilcoxon + HL.
E5 sens: alpha x delta grid, metrics averaged over seeds (G2F forward) or per environment then over environments (SoyNAM).
E7 cv00 / E8 decision: averaged over seeds (and environments / family groups)."""
import glob, json, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
from scipy.stats import wilcoxon
ROOT = Path(__file__).resolve().parents[1]
SEC = ROOT / "results" / "secondary"
sys.path.insert(0, str(ROOT / "scripts"))
from aggregate import hodges_lehmann, boot_ci, clopper_pearson  # noqa: E402

METRICS = ["coverage_env_mean", "env_guarantee_rate", "coverage_env_min", "width_env_mean", "interval_score_env_mean"]


def load(sub):
    return [json.load(open(f)) for f in sorted(glob.glob(str(SEC / sub / "*.json")))]


def mean_sd(rows, key):
    out = defaultdict(lambda: defaultdict(list))
    for r in rows:
        for m, s in r["results"].items():
            for k in METRICS:
                if k in s and s[k] is not None:
                    out[r[key]][m].append(s[k]) if False else out[r[key]][(m, k)].append(s[k])
    return {str(g): {m: {k: dict(mean=float(np.mean(out[g][(m, k)])), sd=float(np.std(out[g][(m, k)], ddof=1))
                                 if len(out[g][(m, k)]) > 1 else 0.0, n=len(out[g][(m, k)]))
                         for k in METRICS if (m, k) in out[g]}
                     for m in {mm for mm, _ in out[g]}} for g in out}


def per_env_mean(rows, method, metric, block="results"):
    """Seed-average of a per-environment metric (per_env is {env: {coverage, width, interval_score, n}})."""
    acc = defaultdict(list)
    for r in rows:
        for e, v in r[block][method]["per_env"].items():
            acc[e].append(v[metric])
    return {k: float(np.mean(v)) for k, v in acc.items()}


def paired(a, b):
    ks = sorted(set(a) & set(b), key=str); d = np.array([a[k] - b[k] for k in ks])
    if len(d) < 5:
        return None
    lo, hi = boot_ci(d, stat=lambda x: hodges_lehmann(x))
    return dict(n=len(d), hl=float(hodges_lehmann(d)), hl_ci=[float(lo), float(hi)], mean_diff=float(d.mean()),
                p=float(wilcoxon(d).pvalue))


def main():
    out = {}
    cs = load("calsize")
    if cs:
        for r in cs:  # pre-registered grid {10,20,30,40,all}; 'all' = every training group of that fold
            if r["n_groups"] not in (10, 20, 30, 40):
                r["n_groups"] = "all"
        out["calsize"] = mean_sd(cs, "n_groups"); out["calsize_units"] = len(cs)
    pm = load("permec_dev")
    if pm:
        out["permec_dev_units"] = len(pm)
        isp = per_env_mean(pm, "EW-TOL-CV-permEC", "interval_score")
        ist = per_env_mean(pm, "E-TOL-CV", "interval_score")
        out["permec_dev"] = {"permEC_vs_E-TOL-CV_interval_score": paired(isp, ist),
                             "coverage_permEC_env_mean": float(np.mean(list(per_env_mean(pm, "EW-TOL-CV-permEC", "coverage").values())))}
    for ds in ["g2f", "soynam"]:
        rows = load(f"sens_{ds}")
        if not rows:
            continue
        res = {"units": len(rows), "grid": {}}
        grid = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))
        for r in rows:
            for ad, meths in r["grid"].items():
                for m, s in meths.items():
                    for k in METRICS:
                        grid[ad][m][k].append(s[k])
        res["grid"] = {ad: {m: {k: float(np.mean(v)) for k, v in d.items()} for m, d in ms.items()} for ad, ms in grid.items()}
        if ds == "soynam":  # LOEO: one env per unit -> aggregate as in the main analysis (seed-averaged env coverage)
            for ad, ms in res["grid"].items():
                a = float(ad.split("_")[0][1:])
                for m in ms:
                    cov = defaultdict(list)
                    for r in rows:
                        cov[r["test_envs"][0]].append(r["grid"][ad][m]["coverage_env_mean"])
                    c = np.array([np.mean(v) for v in cov.values()])
                    ms[m]["env_guarantee_rate"] = float(np.mean(c >= 1 - a - 1e-12)); ms[m]["coverage_env_min"] = float(c.min())
        isp = per_env_mean(rows, "EW-TOL-CV-permEC", "interval_score", "permec")
        ist = per_env_mean(rows, "E-TOL-CV", "interval_score", "permec")
        res["permec"] = paired(isp, ist)
        dec = defaultdict(lambda: defaultdict(list))
        for r in rows:
            for m, s in r["decision"].items():
                for k in ("selected_share", "precision"):
                    if s[k] is not None:
                        dec[m][k].append(s[k])
        res["decision"] = {m: {k: float(np.mean(v)) for k, v in d.items()} for m, d in dec.items()}
        if ds == "g2f":
            c0 = defaultdict(lambda: defaultdict(list))
            for r in rows:
                res["cv00_n_plots"] = r.get("cv00_n_plots")
                for m, s in r.get("cv00", {}).items():
                    for k in METRICS:
                        c0[m][k].append(s[k])
            res["cv00"] = {m: {k: float(np.mean(v)) for k, v in d.items()} for m, d in c0.items()}
        out[f"sens_{ds}"] = res
    cv = load("cv00_soynam")
    if cv:
        out["cv00_soynam"] = mean_sd(cv, "seed") if False else {
            m: {k: float(np.mean([r["results"][m][k] for r in cv])) for k in METRICS}
            for m in cv[0]["results"]}
        out["cv00_soynam_units"] = len(cv)
    sh = load("shift_dev")
    if sh:  # E15 (Amendment 3): split files hold per-split summaries only; estimand = mean over fold-seed splits
        keys = ["coverage_env_mean", "env_guarantee_rate", "width_env_mean", "interval_score_env_mean", "coverage_env_min"]
        summ = {"n_splits": len(sh)}
        for m_ in sh[0]["results"]:
            summ[m_] = {meth: {k: float(np.mean([r["results"][m_][meth][k] for r in sh])) for k in keys}
                        for meth in sh[0]["results"][m_]}
        json.dump(summ, open(ROOT / "results/secondary/shift_dev_summary.json", "w"), indent=1)
    json.dump(out, open(ROOT / "results" / "secondary_summary.json", "w"), indent=1)
    print("wrote results/secondary_summary.json:", list(out))


if __name__ == "__main__":
    main()
