#!/usr/bin/env python3
"""Build manuscript/Supplementary_Material.docx (Tables S1-S5, Figures S1-S5) from machine-generated files only.

Numbering follows manuscript/supp_numbering.json (the main text cites the same keys via {{supp/...}}).
Sources: S1 results/test_access_log.csv; S2 the tuning grids in src/gxecp/models.py; S3 tables/table_point_accuracy.csv;
S4 tables/table_sensitivity_<dataset>.csv; S5 tables/tableS_enviromic.csv; figures figures/figS*.png.
Missing inputs are reported as pending; with --final a pending item makes the build fail. --pdf also writes a PDF."""
import json, re, subprocess, sys, tempfile
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from gxecp.models import RIDGE_GRID, LGB_GRID, TUNING_BUDGET  # noqa: E402

sys.path.insert(0, str(ROOT / "scripts"))
from build_docx import style, line_numbers_and_footer, csv_table  # noqa: E402

OUT = ROOT / "manuscript/Supplementary_Material.docx"
NUM = json.load(open(ROOT / "manuscript/supp_numbering.json"))
LEARNER = {"rn_ridge": "Reaction-norm ridge", "main_ridge": "Main-effects ridge", "lgbm": "LightGBM", "lmm": "REML mixed model"}
pending = []


def md_table(df):
    return df.to_markdown(index=False, tablefmt="pipe") if len(df) else "*[pending]*"


def csv_or_pending(rel):
    p = ROOT / rel
    if not p.exists():
        pending.append(rel)
        return f"*[pending: {rel}]*"
    return csv_table(re.match(r"(.+)", rel))  # same renderer as the main-text tables


def table_access():
    d = pd.read_csv(ROOT / "results/test_access_log.csv", dtype=str)
    d["timestamp_utc"] = d["timestamp_utc"].str.slice(0, 19).str.replace("T", " ")
    d.insert(0, "No.", range(1, len(d) + 1))
    seen, notes = set(), []
    for _, r in d.iterrows():
        ts, ex = r["timestamp_utc"], r["experiment"]
        if ts.startswith("2026-12-01 21:25"):
            n = "Failed start: processed arrays missing, stopped before any data were read"
        elif ts.startswith("2026-12-03 19:32:40"):
            n = "Post hoc (Deviation D4); reason mislabelled, stopped before any fold, relaunched"
        elif ex.endswith("_null"):
            n = "Post hoc (Deviation D4): predictor-free reference, after reviews"
        elif ex in seen:
            n = "Restart of the same run after an interruption; finished units and fold checkpoints reused"
        else:
            n = "First run"
        seen.add(ex); notes.append(n)
    d["Note"] = notes
    d = d.rename(columns={"timestamp_utc": "Time (UTC)", "commit": "Code commit", "method_version": "Version",
                          "experiment": "Run", "reason": "Logged reason"})
    return (f"**Table S{NUM['access_table']}.** Every logged access to locked evaluation data (G2F 2017 test year and "
            f"SoyNAM), in time order ({len(d)} rows). A row is written before any locked data are loaded, so runs that "
            "stopped early, and runs resumed from fold checkpoints after an interruption, each appear as separate rows; "
            "Restarts were caused by the end of a computing session, a restart of the compute worker or an out-of-memory "
            "stop; a restarted run skipped finished units and resumed from fold checkpoints. Code commits differ between "
            "rows by additions registered before the corresponding runs (Amendment 2 pipeline, secondary analyses), by "
            "two numerically equivalent speed changes (ridge tuning with Gram-matrix reuse, checked by an equivalence "
            "test; LightGBM thread count, identical predictions) and, for the last rows, by the post hoc null "
            "reference (Deviation D4); no method or hyper-parameter grid used by an earlier run was changed.\n\n" + md_table(d))


def table_hyper():
    rows = [{"Predictor": "Ridge (reaction-norm and main-effects)", "Configuration": f"{i + 1}",
             "Settings": f"penalty α = {a:g}"} for i, a in enumerate(RIDGE_GRID)]
    rows += [{"Predictor": "LightGBM (point and quantile)", "Configuration": f"{i + 1}",
              "Settings": ", ".join(f"{k} = {v}" for k, v in g.items())} for i, g in enumerate(LGB_GRID)]
    return (f"**Table S{NUM['hyper_table']}.** Hyper-parameter configurations. Each predictor was tuned over its "
            f"{TUNING_BUDGET} configurations by five-fold environment-grouped cross-validation within the training "
            "environments of each outer fold (selection by mean squared error). The mixed model has no tuned "
            "hyper-parameters (variance components by REML).\n\n" + md_table(pd.DataFrame(rows)))


def table_learner():
    p = ROOT / "tables/table_point_accuracy.csv"
    d = pd.read_csv(p)
    d["learner"] = d["learner"].map(LEARNER).fillna(d["learner"])
    d = d.rename(columns={"experiment": "Run", "learner": "Predictor", "target": "Target", "rmse": "RMSE",
                          "within_env_r": "Within-env. r", "lmm_rmse": "LMM RMSE", "lmm_within_env_r": "LMM within-env. r"})
    return (f"**Table S{NUM['learner_table']}.** Point accuracy of the predictors and of the REML mixed model on the "
            "same folds (mean over folds and seeds): root mean squared error in yield units and the Pearson correlation "
            "between predicted and observed yield within environments. Centred: environment means removed before "
            "evaluation.\n\n" + md_table(d))


def table_sens():
    parts = [f"**Table S{NUM['sens_table']}.** Sensitivity of the environment-level methods to the miscoverage level "
             "α and the tolerance level δ (reaction-norm ridge predictor, absolute yield)."]
    for ds, lab in [("g2f", "G2F maize, locked test year 2017"), ("soynam", "SoyNAM soybean, leave-one-environment-out")]:
        parts.append(f"*{lab}*\n\n" + csv_or_pending(f"tables/table_sensitivity_{ds}.csv"))
    return "\n\n".join(parts)


def table_enviromic():
    return (f"**Table S{NUM['enviromic_table']}.** Enviromic variants of the environment-level methods: N, "
            "normalisation of residual scores by an EC-based scale model; W, weighting calibration environments by "
            "enviromic similarity to the test environment; WN, both (reaction-norm ridge predictor, absolute yield; "
            "columns as in Table 2).\n\n" + csv_or_pending("tables/tableS_enviromic.csv"))


def table_stats():
    d = pd.read_csv(ROOT / "tables/table_statistics.csv", dtype=str)
    keep = d["Experiment"].isin(["release_g2f_forward", "release_soynam_loeo", "release_g2f_forward_lmmbase",
                                 "release_soynam_loeo_lmmbase", "release_g2f_forward_reveal_k5", "release_soynam_loeo_reveal_k5"])
    d = d[keep]
    return (f"**Table S{NUM['stats_table']}.** All paired tests on the locked G2F test year and SoyNAM, including the "
            "pre-registered primary test (E-TOL-CV against LMM-SEP, coverage, G2F, reaction-norm ridge, absolute yield) and "
            "all non-significant results: two-sided Wilcoxon signed-rank tests over test environments, Hodges–Lehmann "
            "estimates with bootstrap 95% intervals, Holm correction within each family.\n\n" + md_table(d))


def table_posthoc():
    return (f"**Table S{NUM['posthoc_table']}.** Post hoc analyses added after review (Section 2.7): predictor-free "
            "reference (training mean), REML-based GBLUP, the heteroscedastic mixed-model interval LMM-SEP-het, the "
            "SoyNAM forward split and G2F leave-one-year-out (by held-out year and pooled). Env. rate: share of "
            "environments with coverage of at least 0.90, with Clopper–Pearson 95% interval; n/a (∞): interval unbounded "
            "in every environment.\n\n" + csv_or_pending("tables/tableS_posthoc.csv"))


FIGS = [("dev_coverage_fig", "figS1_dev_coverage", "Mean coverage of all interval methods in development "
         "cross-validation over the 2014–2016 G2F environments (five environment-grouped folds, five seeds; "
         "reaction-norm ridge predictor, absolute yield). Error bars: 95% environment-block bootstrap intervals."),
        ("dev_env_coverage_fig", "figS2_dev_env_coverage", "Coverage of each development environment (averaged over "
         "seeds) for the methods of Supplementary Figure S1; black bars are medians and the dashed line is the 0.90 target."),
        ("centred_fig", "figS3_coverage_centred", "Mean coverage when environment means are removed before modelling "
         "(centred target), isolating the within-environment component of the error."),
        ("calsize_fig", "figS4_calibration_size", "Effect of the number of training environment groups on mean coverage, "
         "the share of held-out environments with coverage of at least 0.90, and mean width (development folds, "
         "sub-sampled training groups; mean ± SD over folds and seeds)."),
        ("reveal_dev_fig", "figS5_check_informed_dev", "Check-informed intervals as a function of the number k of "
         "revealed entries in development cross-validation (G2F 2014–2016), as in Figure 5.")]


def main():
    final = "--final" in sys.argv
    body = ["# Supplementary Material\n",
            "Prediction intervals for yield in untested environments need calibration across environments: a pre-registered evaluation in maize and soybean.\n",
            "# Supplementary Tables\n", table_access(), table_hyper(), table_learner(), table_sens(), table_enviromic(),
            table_stats(), table_posthoc(), "# Supplementary Figures\n"]
    figs = sorted(FIGS, key=lambda f: NUM[f[0]])
    for key, stem, legend in figs:
        png = ROOT / "figures" / f"{stem}.png"
        if png.exists():
            body.append(f"![]({png}){{width=6.5in}}\n\n**Figure S{NUM[key]}.** {legend}")
        else:
            pending.append(str(png.relative_to(ROOT)))
            body.append(f"**Figure S{NUM[key]}.** {legend} *[pending]*")
    if pending and final:
        sys.exit(f"pending supplementary items: {pending}")
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "supp.md"
        src.write_text("\n\n".join(body))
        subprocess.run(["pandoc", str(src), "-f", "markdown+pipe_tables", "-o", str(OUT)], check=True)
    import docx
    doc = docx.Document(OUT)
    style(doc)
    line_numbers_and_footer(doc)
    doc.save(OUT)
    print(f"wrote {OUT.relative_to(ROOT)}; pending: {pending or 'none'}")
    if "--pdf" in sys.argv:
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(OUT.parent), str(OUT)],
                       check=True, capture_output=True)
        print("wrote", OUT.with_suffix(".pdf").relative_to(ROOT))


if __name__ == "__main__":
    main()
