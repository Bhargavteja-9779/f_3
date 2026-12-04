#!/usr/bin/env python3
"""POST HOC E19 (Amendment 4): width-matched comparison from saved predictions (no refitting).
LMM-SEP half-widths are rescaled to nominal levels; E-TOL-CV thresholds are rescaled by factors. For each version:
per-environment coverage (averaged over seeds), share of environments with coverage >= 0.90, mean width.
Also reports the LMM-SEP version whose mean width equals that of E-TOL-CV (linear interpolation) and its rate.
Output: results/width_frontier.json"""
import glob, json
from pathlib import Path
import numpy as np, pandas as pd, yaml
from scipy.stats import norm
ROOT = Path(__file__).resolve().parents[1]
LEVELS = [0.80, 0.85, 0.90, 0.925, 0.95, 0.975, 0.99]
FACTORS = [0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3]
RUNS = [("release_g2f_forward", "rn_ridge"), ("release_g2f_forward", "null_ref"), ("release_soynam_loeo", "rn_ridge"),
        ("release_soynam_loeo", "null_ref")]


def unit_dirs(exp, learner):
    e = exp + ("_null" if learner == "null_ref" else ""); lr = "null" if learner == "null_ref" else learner
    out = []
    for c in glob.glob(str(ROOT / "results/runs" / e / "*/seed_*/config.yaml")):
        cfg = yaml.safe_load(open(c))
        if cfg["learner"] == lr and cfg["target"] == "absolute" and (Path(c).parent / "DONE").exists():
            out.append(Path(c).parent / "predictions.csv.gz")
    return out


def curve(files, method, scales):
    res = []
    for sc in scales:
        cov = {}; wid = []
        for f in files:
            p = pd.read_csv(f, usecols=["env", "y", "yhat", f"{method}_lo", f"{method}_hi"])
            lo, hi = p[f"{method}_lo"].to_numpy(), p[f"{method}_hi"].to_numpy()
            c = (lo + hi) / 2 if method == "LMM-SEP" else p["yhat"].to_numpy()
            h = (hi - lo) / 2 * sc
            ok = np.abs(p["y"].to_numpy() - c) <= h
            for e, v in pd.Series(ok).groupby(p["env"].to_numpy()).mean().items():
                cov.setdefault(e, []).append(v)
            wid.append(float(np.mean(2 * h)))
        cv = np.array([np.mean(v) for v in cov.values()])
        res.append(dict(scale=sc, env_guarantee_rate=float((cv >= 0.9 - 1e-12).mean()),
                        coverage_env_mean=float(cv.mean()), width_mean=float(np.mean(wid)), n_env=len(cv)))
    return res


def main():
    out = {}
    z95 = norm.ppf(0.95)
    for exp, lr in RUNS:
        files = unit_dirs(exp, lr)
        if not files:
            continue
        lmm = curve(files, "LMM-SEP", [norm.ppf(0.5 + L / 2) / z95 for L in LEVELS])
        for r, L in zip(lmm, LEVELS):
            r["nominal"] = L
        tol = curve(files, "E-TOL-CV", FACTORS)
        w_tol = [r for r in tol if r["scale"] == 1.0][0]["width_mean"]
        ws = np.array([r["width_mean"] for r in lmm]); rs = np.array([r["env_guarantee_rate"] for r in lmm])
        matched = float(np.interp(w_tol, ws, rs))
        out.setdefault(exp, {})[lr] = dict(n_seeds=len(files), lmm_sep=lmm, e_tol_cv=tol, e_tol_cv_width=w_tol,
                                          lmm_sep_rate_at_e_tol_cv_width=matched,
                                          lmm_sep_nominal_at_e_tol_cv_width=float(np.interp(w_tol, ws, LEVELS)))
        print(exp, lr, "E-TOL-CV width %.1f rate %.2f | LMM-SEP width-matched rate %.2f (nominal %.3f)" % (
            w_tol, [r for r in tol if r["scale"] == 1.0][0]["env_guarantee_rate"], matched,
            out[exp][lr]["lmm_sep_nominal_at_e_tol_cv_width"]))
    json.dump(out, open(ROOT / "results/width_frontier.json", "w"), indent=1)


if __name__ == "__main__":
    main()
