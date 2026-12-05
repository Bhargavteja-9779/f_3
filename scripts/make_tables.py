#!/usr/bin/env python3
"""Generate all manuscript tables from results/metrics.json, results/statistics.json and results/point_accuracy.csv.
Outputs CSV + Markdown in tables/. No hand-typed numbers."""
import json
import numpy as np, pandas as pd
from gxecp.utils import ROOT

RES, TAB = ROOT / "results", ROOT / "tables"
ORDER = ["CHK-E-CVplus", "CHK-E-TOL-CV", "CHK-R-CVplus", "CHK-LMM", "E-TOL-CV (k=0)", "LMM-SEP (k=0)", "LMM-SEP", "BayesRidge", "Param2L", "QGBM", "R-SCP", "R-CVplus", "R-CQR",
         "E-SCP", "E-CVplus", "E-CQR", "E-TOL", "E-TOL-CV", "EN-SCP", "EN-TOL", "EW-SCP", "EW-TOL", "EWN-SCP",
         "EWN-TOL", "EN-TOL-CV", "EW-TOL-CV", "EWN-TOL-CV",
         "LMM-R-CVplus", "LMM-E-CVplus", "LMM-E-TOL", "LMM-E-TOL-CV"]
ORDER = ORDER + ["LMM-SEP-het"]
GROUP = {m: ("Model-based" if m in ("LMM-SEP", "LMM-SEP-het", "BayesRidge", "Param2L", "CHK-LMM", "LMM-SEP (k=0)") else
             "Row-level" if m in ("QGBM", "R-SCP", "R-CVplus", "R-CQR", "CHK-R-CVplus", "LMM-R-CVplus") else "Environment-level")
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
        if s.get("frac_env_infinite", 0) >= 1.0:  # unbounded in every environment: coverage is trivial, not shown (R09-2)
            na = "n/a (∞)"
            rows.append({"Method": m, "Family": GROUP[m], "Coverage (env mean)": na, "95% CI": "",
                         "Env. with cov. >= 0.90": na, "95% CI (CP)": "", "Min env. cov.": na,
                         "Mean width": "∞", "Interval score": "∞", "n env": s["n_env"], "seeds": s["n_seeds"]})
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


CORE = ["LMM-SEP", "BayesRidge", "Param2L", "QGBM", "R-SCP", "R-CVplus", "R-CQR",
        "E-SCP", "E-CVplus", "E-CQR", "E-TOL", "E-TOL-CV"]
ENVIROMIC = ["EN-SCP", "EN-TOL", "EW-SCP", "EW-TOL", "EWN-SCP", "EWN-TOL", "EN-TOL-CV", "EW-TOL-CV", "EWN-TOL-CV"]
DATASETS = [("release_g2f_forward", "G2F maize, locked test year 2017"), ("release_soynam_loeo", "SoyNAM soybean, external")]


def manuscript_table(M, methods, name, caption):
    """Compact editable table for the manuscript: one block per dataset (rows absent if not yet run)."""
    rows = []
    for exp, label in DATASETS:
        df = main_table(M, exp, methods=methods)
        for _, r in df.iterrows():
            rows.append({"Dataset": label, "Method": r["Method"], "Family": r["Family"],
                         "Coverage [95% CI]": f"{r['Coverage (env mean)']} {r['95% CI']}",
                         "Env. rate [95% CI]": f"{r['Env. with cov. >= 0.90']} {r['95% CI (CP)']}",
                         "Per-seed rate, mean [range]": seed_rate(exp, "rn_ridge", r["Method"]),
                         "Min. env. coverage": r["Min env. cov."], "Mean width": r["Mean width"],
                         "Interval score": r["Interval score"]})
    save(pd.DataFrame(rows), name, caption)


_PS = None


def seed_rate(exp, lr, meth, tg="absolute"):
    """Mean [min, max] over seeds of the per-seed share of environments with coverage >= 0.90 (review C2-4);
    '(=)' marks an identical rate in every seed."""
    global _PS
    if _PS is None:
        p = RES / "per_seed_rates.json"
        _PS = json.load(open(p)) if p.exists() else {}
    x = _PS.get(exp, {}).get(lr, {}).get(tg, {}).get(meth)
    if not x or x.get("mean") is None:
        return "n/a (∞)" if x else ""
    if x["max"] - x["min"] < 1e-12:
        return f"{x['mean']:.2f} (=)"
    return f"{x['mean']:.2f} [{x['min']:.2f}, {x['max']:.2f}]"


def posthoc_table(M):
    """Supplementary post hoc table (D4, D5, Amendment 4): key methods by design and centre."""
    runs = [("G2F 2017 (forward)", "release_g2f_forward", "rn_ridge"), ("G2F 2017 (forward)", "release_g2f_forward_null", "null"),
            ("G2F 2017 (forward)", "posthoc_g2f_forward_gblup", "gblup"),
            ("SoyNAM (leave-one-environment-out)", "release_soynam_loeo", "rn_ridge"),
            ("SoyNAM (leave-one-environment-out)", "release_soynam_loeo_null", "null"),
            ("SoyNAM (leave-one-environment-out)", "posthoc_soynam_loeo_gblup", "gblup"),
            ("SoyNAM 2013 (forward)", "posthoc_soynam_forward", "rn_ridge"), ("SoyNAM 2013 (forward)", "posthoc_soynam_forward", "null"),
            ("SoyNAM 2013 (forward)", "posthoc_soynam_forward", "gblup")]
    names = {"rn_ridge": "Reaction-norm ridge", "null": "Training mean (null)", "gblup": "GBLUP (REML)"}
    rows = []
    for lab, exp, lr in runs:
        for tg in ("absolute", "centred"):
            S = M.get(exp, {}).get(lr, {}).get(tg)
            if not S:
                continue
            for m in ["LMM-SEP", "LMM-SEP-het", "R-CVplus", "E-CVplus", "E-CQR", "E-TOL-CV"]:
                x = S.get(m)
                if not x:
                    continue
                inf = x.get("frac_env_infinite", 0) >= 1.0
                rows.append({"Design": lab, "Centre": names[lr], "Target": tg, "Method": m,
                             "Coverage": "n/a (∞)" if inf else f(x["coverage_env_mean"]),
                             "Env. rate [95% CI]": "n/a (∞)" if inf else f"{f(x['env_guarantee_rate'], 2)} {ci(x['env_guarantee_rate_ci'], 2)}",
                             "Mean width": "∞" if inf else f(x["width_env_mean"], 1),
                             "Interval score": "∞" if inf else f(x["interval_score_env_mean"], 1)})
    L = RES / "loyo_summary.json"
    if L.exists():
        Y = json.load(open(L))
        for lr in ("rn_ridge", "null"):
            for m in ("LMM-SEP", "E-CQR", "E-TOL", "E-TOL-CV"):
                for grp, x in sorted(Y.get(lr, {}).get(m, {}).items()):
                    rows.append({"Design": f"G2F leave-one-year-out: {grp}", "Centre": names[lr], "Target": "absolute",
                                 "Method": m, "Coverage": f(x["coverage_env_mean"]),
                                 "Env. rate [95% CI]": f"{f(x['env_guarantee_rate'], 2)} {ci(x['env_guarantee_rate_ci'], 2)}",
                                 "Mean width": f(x["width_env_mean"], 1), "Interval score": f(x["interval_score_env_mean"], 1)})
    T = RES / "posthoc_lmm_tol.json"  # post hoc C2-7: parametric per-environment interval from saved predictions
    if T.exists():
        Tj = json.load(open(T))
        for lab, exp in (("G2F development CV (2014-2016)", "dev_g2f"), ("G2F 2017 (forward)", "release_g2f_forward"),
                         ("SoyNAM (leave-one-environment-out)", "release_soynam_loeo"),
                         ("G2F leave-one-year-out: pooled", "posthoc_g2f_loyo")):
            x = Tj.get(exp, {}).get("pooled", {}).get("LMM-TOL")
            if x:
                rows.append({"Design": lab, "Centre": "REML mixed model", "Target": "absolute", "Method": "LMM-TOL (C2-7)",
                             "Coverage": f(x["coverage_env_mean"]),
                             "Env. rate [95% CI]": f"{f(x['env_guarantee_rate'], 2)} {ci(x['env_guarantee_rate_ci'], 2)}",
                             "Mean width": f(x["width_env_mean"], 1), "Interval score": f(x["interval_score_env_mean"], 1)})
    save(pd.DataFrame(rows), "tableS_posthoc", "Post hoc analyses (D4, D5, Amendment 4, C2-7)")


def secondary_tables(SS):
    """E4 calibration-size curve and E5 alpha x delta sensitivity (from results/secondary_summary.json)."""
    keys = [("coverage_env_mean", "Coverage", 3), ("env_guarantee_rate", "Env. rate", 2),
            ("coverage_env_min", "Min env. cov.", 2), ("width_env_mean", "Width", 1),
            ("interval_score_env_mean", "Interval score", 1)]
    if "calsize" in SS:
        rows = []
        for n, meths in SS["calsize"].items():
            for m, d in meths.items():
                r = {"Training env. groups": n, "Method": m}
                r.update({lab: f"{f(d[k]['mean'], dd)} (SD {f(d[k]['sd'], dd)})" for k, lab, dd in keys})
                rows.append(r)
        save(pd.DataFrame(rows), "table_calsize", "Calibration-size curve, G2F development CV (mean and SD over seed x fold)")
    for ds in ("g2f", "soynam"):
        g = SS.get(f"sens_{ds}")
        if not g:
            continue
        rows = []
        for ad, meths in g["grid"].items():
            a, dl = ad[1:].split("_d")
            for m, d in meths.items():
                r = {"alpha": a, "delta": dl, "Method": m}
                r.update({lab: f(d[k], dd) for k, lab, dd in keys if k in d})
                rows.append(r)
        save(pd.DataFrame(rows), f"table_sensitivity_{ds}", f"Sensitivity to alpha and delta ({ds}, reaction-norm ridge)")


def table3_check_informed(M):
    """Table 3 (manuscript): check-informed intervals with five revealed entries (Amendments 5-6) vs no revealed entries
    and the mixed-model intervals. Built from results/novelty3/x1_*_summary.json and metrics.json only."""
    designs = [("G2F 2017 (locked test year)", "tg", "release_g2f_forward_reveal_k5"),
               ("G2F leave-one-year-out (2014-2017)", "ly", None),
               ("SoyNAM (leave-one-environment-out)", "ts", "release_soynam_loeo_reveal_k5")]
    cent = [("C3|none|k=0|m=0", "GBLUP, no revealed entries"), ("C1|random|k=5|m=0", "Ridge + offset of 5 entries"),
            ("C2|random|k=5|m=0", "Training mean + offset of 5 entries"), ("C3|random|k=5|m=0", "GBLUP + offset of 5 entries (selected)")]
    rows = []
    def row(lab, name, x):
        rows.append({"Design": lab, "Interval": name, "Environments": x.get("n_env", ""),
                     "Mean coverage": f(x["coverage_env_mean"]),
                     "Env. rate [95% CI]": f"{f(x['env_guarantee_rate'], 2)} {ci(x['env_guarantee_rate_ci'], 2)}",
                     "Per-seed rate, mean [range]": x.get("_seed", ""),
                     "Mean width": f(x["width_env_mean"], 0), "Interval score": f(x["interval_score_env_mean"], 0)})
    for lab, key, exp in designs:
        P = RES / "novelty3" / f"x1_{key}_summary.json"
        if not P.exists():
            continue
        S = json.load(open(P))
        for k, name in cent:
            if k in S:
                row(lab, "E-TOL-CV: " + name, dict(S[k], _seed=seed_rate(f"n3_x1_{key}", "gblup_battery", k.replace("|", ":"))))
        if exp and exp in M:
            R = M[exp]["rn_ridge"]["absolute"]
            for m, name in (("LMM-SEP (k=0)", "Mixed-model SE, no revealed entries"), ("CHK-LMM", "Mixed model updated with 5 entries (BLUP)")):
                if m in R:
                    x = dict(R[m]); x.setdefault("n_env", S.get("C3|random|k=5|m=0", {}).get("n_env", ""))
                    x["_seed"] = seed_rate(exp, "rn_ridge", m)
                    row(lab, name, x)
    save(pd.DataFrame(rows), "table3_check_informed", "Table 3 (manuscript): check-informed intervals, alpha = delta = 0.10")


def main():
    M = json.load(open(RES / "metrics.json"))
    for exp in M:
        for lr in M[exp]:
            for tg in M[exp][lr]:
                df = main_table(M, exp, lr, tg)
                save(df, f"table_{exp}_{lr}_{tg}", f"{exp}: learner {lr}, target {tg}, alpha = 0.10, delta = 0.10")
    manuscript_table(M, CORE, "table2_main", "Table 2 (manuscript)")
    table3_check_informed(M)
    manuscript_table(M, ENVIROMIC, "tableS_enviromic", "Enviromic variants (supplementary)")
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
    posthoc_table(M)
    if (RES / "secondary_summary.json").exists():
        secondary_tables(json.load(open(RES / "secondary_summary.json")))
    print("tables written:", sorted(p.name for p in TAB.glob("*.md")))


if __name__ == "__main__":
    main()
