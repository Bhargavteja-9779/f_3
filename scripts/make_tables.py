#!/usr/bin/env python3
"""Generate all manuscript tables from results/metrics.json, results/statistics.json and results/point_accuracy.csv.
Outputs CSV + Markdown in tables/. No hand-typed numbers."""
import json
import numpy as np, pandas as pd
from gxecp.utils import ROOT

RES, TAB = ROOT / "results", ROOT / "tables"
ORDER = ["CHK-E-CVplus", "CHK-E-TOL-CV", "CHK-R-CVplus", "CHK-LMM", "E-TOL-CV (k=0)", "LMM-SEP (k=0)", "LMM-SEP", "BayesRidge", "Param2L", "QGBM", "R-SCP", "R-CVplus", "R-CQR",
         "E-SCP", "E-CVplus", "E-CQR", "E-TOL", "E-TOL-CV", "EN-SCP", "EN-TOL", "EW-SCP", "EW-TOL", "EWN-SCP",
         "EWN-TOL", "EN-TOL-CV", "EW-TOL-CV", "EWN-TOL-CV"]
GROUP = {m: ("Model-based" if m in ("LMM-SEP", "BayesRidge", "Param2L", "CHK-LMM", "LMM-SEP (k=0)") else
             "Row-level" if m in ("QGBM", "R-SCP", "R-CVplus", "R-CQR", "CHK-R-CVplus") else "Environment-level")
         for m in ORDER}


def f(x, d=3):
    return "inf" if not np.isfinite(x) else f"{x:.{d}f}"


def ci(c, d=3):
    return f"[{f(c[0], d)}, {f(c[1], d)}]"


def main_table(M, exp, lr="rn_ridge", tg="absolute", methods=ORDER):
    rows = []
    for m in methods:
        s = M.get(exp, {}).get(lr, {}).get(tg, {}).get(m)
        if not s:
            continue
        rows.append({"Method": m, "Family": GROUP[m], "Coverage (env mean)": f(s["coverage_env_mean"]),
                     "95% CI": ci(s["coverage_env_mean_ci"]),
                     "Env. with cov. >= 0.90": f(s["env_guarantee_rate"], 2),
                     "95% CI (CP)": ci(s["env_guarantee_rate_ci"], 2),
                     "Min env. cov.": f(s["coverage_env_min"], 2),
                     "Mean width": f(s["width_env_mean"], 1), "Interval score": f(s["interval_score_env_mean"], 1),
                     "n env": s["n_env"], "seeds": s["n_seeds"]})
    return pd.DataFrame(rows)


def save(df, name, caption):
    TAB.mkdir(exist_ok=True)
    df.to_csv(TAB / f"{name}.csv", index=False)
    with open(TAB / f"{name}.md", "w") as fh:
        fh.write(f"**{caption}**\n\n" + df.to_markdown(index=False) + "\n")


def main():
    M = json.load(open(RES / "metrics.json"))
    for exp in M:
        for lr in M[exp]:
            for tg in M[exp][lr]:
                df = main_table(M, exp, lr, tg)
                save(df, f"table_{exp}_{lr}_{tg}", f"{exp}: learner {lr}, target {tg}, alpha = 0.10, delta = 0.10")
    # learner/target robustness: key methods only
    M = {k: v for k, v in M.items()}
    key = ["LMM-SEP", "R-CVplus", "R-CQR", "E-CVplus", "E-TOL-CV", "EWN-TOL-CV"]
    rows = []
    for exp in M:
        for lr in M[exp]:
            for tg in M[exp][lr]:
                for m in key:
                    s = M[exp][lr][tg].get(m)
                    if s:
                        rows.append({"Experiment": exp, "Learner": lr, "Target": tg, "Method": m,
                                     "Coverage": f(s["coverage_env_mean"]), "Env. rate": f(s["env_guarantee_rate"], 2),
                                     "Width": f(s["width_env_mean"], 1), "Interval score": f(s["interval_score_env_mean"], 1)})
    save(pd.DataFrame(rows), "table_robustness", "Key methods across experiments, learners and targets")
    pa = pd.read_csv(RES / "point_accuracy.csv")
    g = pa.groupby(["experiment", "learner", "target"]).agg(
        rmse=("rmse", "mean"), within_env_r=("within_env_r_mean", "mean"),
        lmm_rmse=("lmm_rmse", "mean"), lmm_within_env_r=("lmm_within_env_r_mean", "mean")).reset_index()
    save(g.round(3), "table_point_accuracy", "Point accuracy of base learners and the REML mixed model (mean over folds and seeds)")
    if (RES / "statistics.json").exists():
        S = json.load(open(RES / "statistics.json")); rows = []
        for exp in S:
            for lr in S[exp]:
                for tg in S[exp][lr]:
                    for fam, tests in S[exp][lr][tg].items():
                        for t in tests:
                            rows.append({"Experiment": exp, "Learner": lr, "Target": tg, "Family": fam,
                                         "A": t["a"], "B": t["b"], "Metric": t["metric"], "n env": t["n"],
                                         "Median diff (A-B)": f(t.get("median_diff", np.nan)),
                                         "HL estimate": f(t.get("hodges_lehmann", np.nan)),
                                         "HL 95% CI": ci(t["hl_ci"]) if "hl_ci" in t else "",
                                         "p": f(t["p"], 4) if t.get("p") is not None else "NA",
                                         "p (Holm)": f(t["p_holm"], 4) if "p_holm" in t else "NA"})
        save(pd.DataFrame(rows), "table_statistics", "Paired Wilcoxon signed-rank tests over test environments")
    print("tables written:", sorted(p.name for p in TAB.glob("*.md")))


if __name__ == "__main__":
    main()
