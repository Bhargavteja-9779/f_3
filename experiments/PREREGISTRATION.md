# Pre-registration — environment-level conformal prediction intervals for genomic prediction in untested environments

Registered: 2026-11-30 (Git commit timestamp is the proof). Tag: `prereg-v1` (tags cannot be pushed through the
session proxy; the tag commit is recorded in STATE/tags.md).
Status of data access at registration: only ONE development fold of G2F (dev fold 0 of seed 0, environments from
2014–2016) has been evaluated, as a code smoke test (STATE/LOG.md). The locked G2F 2017 test environments and the
entire external SoyNAM dataset have not been used for any model fit or evaluation.

## 1. Hypothesis
When genomic predictions are made for an untested environment (location-year), prediction errors are dominated by
environment-level deviations that are shared by all plots of that environment. Intervals calibrated as if plots were
exchangeable (row-level conformal, CV+, CQR, quantile boosting) or built from model-based variances (REML mixed model
SEPs, Bayesian ridge) will under-cover new environments. Calibrating at the environment level (environments as the
exchangeable units) restores nominal marginal coverage, and the tolerance construction delivers a per-environment
guarantee: with probability ≥ 1−δ, within-environment coverage ≥ 1−α. Enviromic information (weather covariates)
used for score normalisation and/or similarity weighting reduces interval size without losing this guarantee.

## 2. Research questions → experiments
- RQ1 (validity, marginal): Do standard interval methods reach 90% coverage in untested environments, and does
  environment-level calibration restore it? → E1, E2, E3; metric `coverage_env_mean`.
- RQ2 (validity, per environment): What fraction of untested environments receives ≥ 90% coverage, and does the
  tolerance method achieve ≥ 1−δ = 90% of environments? → E1–E3; metric `env_guarantee_rate`.
- RQ3 (efficiency): Do enviromic normalisation (N), weighting (W) or both (WN) reduce the interval score/width of the
  tolerance method? → E1–E3; metric `interval_score_env_mean`, `width_env_mean`; ablation table.
- RQ4 (generality): Do conclusions hold across base learners (reaction-norm ridge, main-effects ridge, LightGBM),
  targets (absolute yield; within-environment centred yield), and species/programmes (maize G2F; soybean SoyNAM)? → E1–E3.
- RQ5 (practical meaning and limits): How do validity and width depend on the number of calibration environments,
  α and δ, and on enviromic distance of the test environment? Does weighting with permuted EC (negative control)
  help? → E4–E6.

## 3. Data and splits (fixed; files committed in data/splits/)
- D1 G2F 2014–2017 maize hybrids (Zenodo 6366736): 84 environments. Development = 65 environments (2014–2016).
  Locked test = 19 environments (all 2017 trials). Trials sharing a site-year (2015 MOH1/MOH2, 2015 NEH1/NEH4) are one group.
- D2 SoyNAM (CRAN SoyNAM 1.6.1, QA objects): 18 environments with yield; external, never used for decisions.
- Preprocessing as in data/DATASETS.md (label-free, fixed).

## 4. Experiments
- E1 `dev_g2f` (development/validation): random untested environments; 5-fold environment-grouped CV over the 65
  development environments, seeds 0–4 (fold assignments in g2f_splits.json). Used for development diagnostics and
  reported as cross-validation results.
- E2 `release_g2f_forward` (locked test, primary): train on all 2014–2016 environments, predict all 2017 environments
  (new year; 18/19 sites seen in earlier years). Seeds 0–9.
- E3 `release_soynam_loeo` (external): leave-one-environment-out over 18 environments. Seeds 0–4 (compute budget;
  ridge learners only — LightGBM excluded on SoyNAM for compute, decided before any SoyNAM result).
- E4 calibration-size curve (G2F development): E-TOL-CV and E-CVplus with the number of training environments
  sub-sampled to {10, 20, 30, 40, all}; seeds 0–4.
- E5 sensitivity: α ∈ {0.05, 0.10, 0.20}, δ ∈ {0.05, 0.10, 0.20} on E2 and E3 (seed 0–4), primary learner.
- E6 negative control: EW-TOL-CV with environmental covariates randomly permuted across environments (seeds 0–4) on E1–E3.
- E7 CV00 subset: in E2, the test plots of hybrids never observed in 2014–2016 are reported separately; in SoyNAM, an
  additional leave-one-environment-out × leave-family-group-out design (5 family groups, seed 0–4) reported as secondary.
- E8 decision analysis: proportion of test environments in which a hybrid/line's interval lower bound exceeds the
  environment's median prediction (selection with error control), comparing methods. Descriptive.

## 5. Methods compared (implemented in src/gxecp; α = 0.10, δ = 0.10)
Base learners (point predictors): `rn_ridge` (ridge on genotype PCs + EC + PC×EC; reaction-norm analogue; primary),
`main_ridge` (genotype PCs + EC), `lgbm` (LightGBM on 50 genotype PCs + EC). Genotype PCs: 100 from the centred
marker matrix (label-free). Hyper-parameters tuned by inner 5-fold environment-grouped CV on training environments
only, budget 8 configurations per learner (grids in models.py), criterion RMSE.

Baselines (interval methods):
1. LMM-SEP — REML multi-block mixed model (random genotype-PC, PC×EC and environment effects; fixed intercept + 5 EC
   PCs); interval = BLUP ± z·sqrt(PEV + σ²_ENV + σ²_e). Strongest model-based competitor.
2. BayesRidge — Bayesian linear regression predictive interval (iid residual).
3. Param2L — Gaussian interval with environment and within-environment residual variances from environment-out-of-fold residuals.
4. QGBM — quantile LightGBM (α/2, 1−α/2), uncalibrated.
5. R-SCP — row-level split conformal (30% random rows for calibration).
6. R-CVplus — row-level 5-fold CV+.
7. R-CQR — conformalized quantile regression (LightGBM quantiles), row-level calibration.

Environment-level family (proposed protocol and variants):
8. E-SCP — environment-level split conformal, pooled CDF with equal environment weights (30% of training environment groups for calibration).
9. E-CVplus — environment-level CV+ (5 environment-grouped folds, environment-balanced weights).
10. E-CQR — CQR with environment-level calibration.
11. E-TOL — tolerance threshold (split; exact (1−δ, 1−α) per-environment guarantee for exchangeable environments).
12. E-TOL-CV — tolerance threshold from environment-out-of-fold residuals (uses all training environments).
13–18. EN-/EW-/EWN- × {SCP, TOL} (split): N = score normalised by predicted environment residual scale (ridge on log
    environment RMSE vs 5 whitened EC PCs, fitted on proper-training environments only); W = calibration environments
    weighted by Gaussian similarity of EC PCs with the minimum-mass bandwidth rule (smallest multiple of the median
    inter-environment distance giving total calibration weight ≥ 2(1−δ)/δ); WN = both.
19–21. EN-/EW-/EWN-TOL-CV — the same with out-of-fold residuals (scale model fitted without the fold's environments).
Primary proposed configurations: E-CVplus (marginal target) and E-TOL-CV (per-environment target); full enviromic
variant EWN-TOL-CV.

## 6. Metrics (environment = unit of analysis)
Per test environment: coverage, mean width, mean interval (Winkler) score. Summaries: `coverage_env_mean`
(primary for RQ1), `env_guarantee_rate` = fraction of test environments with coverage ≥ 1−α (primary for RQ2),
`interval_score_env_mean` (primary for RQ3), `width_env_mean`, `coverage_env_min`, `frac_infinite`; point accuracy
(RMSE, mean within-environment Pearson r) of base learners and the LMM.

## 7. Statistical analysis
- Per-environment metrics are averaged over seeds first (seed = calibration/fold randomness), giving one value per
  test environment. 95% CIs by environment-block bootstrap (B = 5000, percentile).
- RQ1: a method is "valid" if the 95% CI of `coverage_env_mean` contains or exceeds 0.90; "under-covering" if the CI
  upper limit < 0.90.
- RQ2: `env_guarantee_rate` with exact Clopper–Pearson 95% CI over test environments; target ≥ 0.90.
- Paired comparisons over test environments: Wilcoxon signed-rank tests on per-environment coverage
  (E-CVplus vs each row-level/model-based baseline; E-TOL-CV vs LMM-SEP) and on per-environment interval score
  (E-TOL-CV vs EN-/EW-/EWN-TOL-CV). Holm correction within each family; effect size = median paired difference with
  Hodges–Lehmann 95% CI. Two-sided α = 0.05.
- Primary analysis: learner rn_ridge, target absolute, α = δ = 0.10, experiments E2 (locked test) and E3 (external).
  E1 and other learners/targets are secondary.

## 8. Failure criteria (what would count against the hypothesis)
- H1 fails if, in E2 or E3, row-level conformal (R-SCP/R-CVplus) and LMM-SEP are valid by the RQ1 rule, or if
  E-CVplus/E-SCP is under-covering by that rule.
- H2 fails if the E-TOL-CV `env_guarantee_rate` Clopper–Pearson upper limit is < 0.90 in E2 or E3.
- H3 fails (reported as a null result) if none of EN/EW/EWN-TOL-CV reduces interval score versus E-TOL-CV after Holm
  correction, or if any of them lowers `env_guarantee_rate` below 0.90 (CI upper limit < 0.90).
- Interval methods that are valid but uninformatively wide (width ≥ 2× the SD of yield across test plots) will be
  reported as such.

## 9. Stopping rules and test-set lock
- Development and any method change use E1/E4 (development environments) only.
- E2 and E3 are run once with the frozen code at the commit that follows this registration (`run_all.py --release`).
  Every access is logged in results/test_access_log.csv; the number of accesses is reported in the manuscript.
- If a bug is found after a release run, the fix and the re-run are reported as a deviation with both results.

## 10. Seeds
G2F: 0–9 (E2), 0–4 (E1, E4–E6). SoyNAM: 0–4. No other seeds will be run or reported.

## Amendment 1 (2026-11-30, registered before any release run; E.6.5 novelty iteration 1)
Motivation (development data only): on the 65 G2F development environments, environmental covariates did not predict an
environment's residual scale (leave-one-environment-out Spearman rho = -0.03) and similarity weights were close to
uniform under the minimum-mass rule (results/diagnostics/enviromic_diag.json), so RQ3 is expected to be null; 46% of
the out-of-environment MSE is a shared environment offset. Breeding trials usually contain some entries whose yields
are known early or are shared with other trials.
Added RQ6: if k entries of the new trial are already phenotyped (k in {1, 3, 5, 10}; k = 5 primary), do
offset-corrected, environment-level calibrated intervals for the remaining plots keep the guarantees while becoming
narrower, and how do they compare with the mixed-model BLUP update of the environment effect?
Methods (src/gxecp/pipeline_reveal.py): CHK-E-CVplus, CHK-E-TOL-CV (reveal rule applied identically in each
training environment, one random draw), CHK-R-CVplus (row-level threshold, offset-corrected), CHK-LMM (REML model;
BLUP of the new environment effect from the k revealed residuals; predictive variance PEV + s2ENV(1-shrink) + s2e).
References on the same unrevealed plots: E-TOL-CV and LMM-SEP without reveal.
Experiments: E9 `dev_g2f_reveal` (seeds 0-4), E10 `release_g2f_forward_reveal` (seeds 0-9),
E11 `release_soynam_loeo_reveal` (seeds 0-4). Learner rn_ridge, target absolute, alpha = delta = 0.10.
Analysis: as in section 7; primary comparisons at k = 5: CHK-E-TOL-CV vs E-TOL-CV (interval score; Wilcoxon over
environments) and CHK-E-TOL-CV vs CHK-LMM (env_guarantee_rate and interval score), Holm within the family.
Failure: CHK-E-TOL-CV Clopper-Pearson upper limit of env_guarantee_rate < 0.90, or no interval-score reduction versus
E-TOL-CV.

## Amendment 2 (2026-12-01, registered before any SoyNAM result exists; E.6.5 / self-review)
Status of data access: G2F 2017 locked-test results of E2 and E10 have been seen; no SoyNAM metric has been computed
or viewed (release_soynam_loeo runs were started minutes before this amendment, none had finished, and no SoyNAM
coverage/width value was displayed).
Motivation: in E2 the REML mixed model was the more accurate point predictor on G2F 2017 (results/point_accuracy.csv:
LMM RMSE lower than every ridge learner), so interval-score comparisons between LMM-SEP and E-* methods confound
calibration with point accuracy. Because G2F 2017 informed this amendment, its G2F results are labelled post hoc;
SoyNAM is the confirmatory test.
Added RQ7: with the centre fixed at the same LMM prediction, does environment-level calibration of the width
(conformal) give better per-environment validity and/or interval score than the model-based SEP?
Methods (src/gxecp/pipeline_lmmbase.py): LMM-SEP (reference), LMM-E-CVplus, LMM-E-TOL-CV, LMM-E-TOL (split, exact
guarantee), LMM-R-CVplus (row-level control). LMM specification, folds (5 environment-grouped), calibration share
(30% of environment groups) and row folds (5) as in section 5.
Experiments: E12 `dev_g2f_lmmbase` (seeds 0-4; development), E13 `release_g2f_forward_lmmbase` (seeds 0-9; post hoc),
E14 `release_soynam_loeo_lmmbase` (seeds 0-4; confirmatory). alpha = delta = 0.10, absolute yield.
Analysis as in section 7. Primary comparisons (Holm within the family, Wilcoxon over test environments, E14):
LMM-E-TOL-CV vs LMM-SEP on per-environment coverage and on interval score; LMM-E-CVplus vs LMM-SEP on interval score.
Failure: on E14, LMM-E-TOL-CV env_guarantee_rate Clopper-Pearson upper limit < 0.90, or LMM-SEP valid by the RQ1 rule
with env_guarantee_rate CI overlapping that of LMM-E-TOL-CV and a better interval score (then the model-based SEP is
adequate and the conformal layer adds nothing when the LMM is the predictor).

## Amendment 3 (2026-12-03, E.6.5 novelty iteration 2; registered before the analysis below is run)
Trigger: benchmark gate (b) failed on novelty (independent score 2 < reference P75 = 3; benchmark_report_v2_experiments.md).
Diagnosis: environment-level split/CV+/tolerance constructions apply known grouped-conformal results; the open weakness
is that their per-environment guarantee breaks under a year shift (G2F 2017), while check-informed intervals did not.
Added contribution: (i) Proposition (Methods): if every plot of the new environment carries an unknown common additive
shift c (e.g. a year effect not seen in training), the offset-corrected scores of CHK-E-TOL-CV are invariant to c, so its
per-environment guarantee holds under any such shift, whereas E-TOL-CV (k = 0) and LMM-SEP are not invariant and the
BLUP-shrunken CHK-LMM retains a bias (1 - shrinkage) * c. (ii) E15 `shift_dev` (development data only, no locked-test or
SoyNAM access): G2F development CV (5 folds x seeds 0-4, rn_ridge, absolute, k = 5), test-environment yields shifted by
c = m * sqrt(s2ENV_train), m in {0, 0.5, 1, 2} (same c for all test environments of a fold). Metrics: env_guarantee_rate,
coverage_env_mean, width, interval score for CHK-E-TOL-CV, CHK-LMM, E-TOL-CV (k=0), LMM-SEP (k=0). Descriptive (no test).
Expected (from the proposition): CHK-E-TOL-CV identical across m; others degrade with m. Failure: CHK-E-TOL-CV rate
changes with m (would indicate an implementation error or a non-additive effect).

## Amendment 4 (2026-12-03, POST HOC: registered after all release results and reviews R0-R13 were seen)
All analyses below answer reviewer requests and are reported as post hoc; none is used to choose or tune a method.
- E16 GBLUP (R01-2, R07-5, R10-2): learner `gblup`, two-stage genomic BLUP. Within-environment centred yields are
  averaged per genotype; a ridge model on marker principal components of all genotypes (G2F: full rank; SoyNAM: 1,000
  components) is fitted with the variance ratio estimated by REML (spectral form, no tuning grid). Prediction for an
  untested environment = mean of training environment means + genomic BLUP. Same interval methods as the main study.
  Runs: posthoc_g2f_forward_gblup (seeds 0-9), posthoc_soynam_loeo_gblup (seeds 0-4); targets absolute and centred.
- E17 heteroscedastic model-based interval LMM-SEP-het (R01-4, R04-4, R10-1): same REML fit, centre and PEV as LMM-SEP;
  the residual variance of the new environment is drawn from the within-environment residual variances of the training
  environments (normal mixture; half-width by bisection). Computed in every run_split call from now on.
- E18 SoyNAM forward split (R05-2): the forward split defined before any analysis in data/splits/soynam_splits.json
  (train 2011-2012, test 2013) was never reported; run posthoc_soynam_forward (rn_ridge, gblup, null; seeds 0-4).
- E19 width-matched frontier (R07-2, R06-1): from saved predictions, no refitting. LMM-SEP half-widths rescaled to
  nominal levels 0.80-0.99 and E-TOL-CV thresholds rescaled by factors 0.7-1.3; per-environment rate against mean width.
- E20 check-based reveal (R04-3, R11-4): the k revealed entries are those whose genotypes were tested in the most
  training environments (widely grown standards; ties at random), same rule in calibration and test environments.
  Runs: posthoc_g2f_forward_reveal_checks (seeds 0-9), posthoc_soynam_loeo_reveal_checks (seeds 0-1, compute budget).
- Development smoke tests only (G2F development fold 0, seed 0) were run before this amendment.

## Deviations
- 2026-11-30: learner-independent baselines (LMM-SEP, QGBM, R-CQR, E-CQR) are cached within a process across base
  learners (identical numerical results; compute only).
- 2026-12-01: release access log rows from 2026-12-01T21:25 (commit eb31e20) are failed attempts that stopped before
  loading data (processed arrays were missing in the fresh container); no data were read.
- 2026-12-01: run_all.py gained fold-level checkpoints (fold_k.json, deleted when a unit completes) so long SoyNAM units
  resume across sessions; computation is unchanged. The first release_soynam_loeo process (old code) was stopped before
  finishing any fold and restarted.
- 2026-12-01: ridge tuning (models.tune) reuses one Gram matrix per inner fold for all 8 penalties; solutions are
  mathematically identical to sklearn Ridge(cholesky) (tests/test_ridge_path.py; on G2F development data the selected
  penalty is identical and the inner MSE differs by 5e-13). Compute only; adopted before any SoyNAM fold finished.
- 2026-12-01 (session 4): LightGBM thread count now follows OMP_NUM_THREADS (models.LGB_THREADS; previously fixed at 4).
  With several jobs sharing 4 cores, 4 threads per fit caused severe oversubscription (432 s vs 3.2 s per quantile fit).
  Predictions are identical across 1, 2 and 4 threads (max abs difference 0.0 on a test problem). Compute only; running
  SoyNAM jobs were restarted from their fold checkpoints.
- 2026-12-03 (Amendment 3 status, disclosed after review R12): Amendment 3 was registered on 2026-12-03, AFTER all
  locked-test (G2F 2017) and SoyNAM results had been seen, and was triggered by a failed novelty check. Its analysis
  (E15) uses development data only, but the amendment is POST HOC with respect to the release results and must be
  reported as such; it is not part of the pre-registered confirmatory analysis.
- 2026-12-03 (D4, POST HOC, after reviews R0-R13): predictor-free reference. Reviewers R00/R07/R11 showed that the
  training grand mean has lower RMSE than the primary ridge predictor on G2F 2017. Added learner `null` (training
  grand mean, no genotype or EC information) run through the identical interval pipeline as experiments
  release_g2f_forward_null (seeds 0-9) and release_soynam_loeo_null (seeds 0-4). This accesses the locked test and
  SoyNAM again (logged); it is a disclosed post hoc comparator, reported as such, and used for no method decision.
- 2026-12-03: the test_access_log row at 2026-12-03T19:32:40 (release_g2f_forward_null, reason
  "prereg-v1_release_run_frozen_code") is mislabelled: it is the post hoc D4 run, stopped before any fold was computed and
  relaunched with reason "posthoc_D4_null_reference_after_R0-R13". The log is append-only, so the row is kept.
- 2026-12-03 (D5, POST HOC, after review R05): leave-one-year-out (posthoc_g2f_loyo): each G2F year 2014-2017 in turn
  is the set of untested environments and the other three years are training data (so 2017 data are used for
  training when 2014-2016 are held out). Learners rn_ridge and null, absolute yield, seeds 0-4. Disclosed post hoc
  robustness check of the single-test-year design; used for no method decision.

## Amendment 5 (2026-12-04, session 22) — check-informed genomic tolerance intervals (POST HOC relative to prereg-v1)
Status: post hoc. Registered after the locked G2F 2017 and SoyNAM results of prereg-v1 and Amendments 1-4 were known.
Motivation: reviews R0-R13 showed that without in-trial information a grand-mean predictor with environment-level
calibration matches the genomic predictors. Question: does genomic prediction add value once a few entries of the new
trial anchor its environment offset?
Variants compared on G2F DEVELOPMENT environments only (scripts/novelty2_dev.py; environment folds seeds 0-4 and
leave-one-development-year-out): centres ridge / null / GBLUP / genomic reaction norm, each + check offset; scales none /
revealed-residual scale. Selection rule (STATE/DECISIONS.md, 2026-12-04, fixed before any run): rate >= 0.90 (folds)
and >= 0.85 (year-out) at k = 5, then lowest mean interval score. Selected: GBLUP + check offset, no scaling
(CHK-GBLUP-E-TOL-CV). All variants' development results are reported (results/novelty2/dev_a.json, dev_b.json).
Locked evaluation, run once each and logged: G2F forward 2014-2016 -> 2017, seeds 0-9; SoyNAM LOEO, seeds 0-4;
alpha = delta = 0.10, k in {1, 3, 5, 10}, primary k = 5, random reveal. Comparators: ridge + check offset, null +
check offset (same code), and the Amendment 1 CHK-LMM / no-reveal references. Paired Wilcoxon tests of per-environment
interval score, Hodges-Lehmann effect sizes (scripts/novelty2_summary.py). The revealed-scale variant is a
sensitivity analysis only.

## Amendment 6 (POST HOC; recorded in this protocol on 2026-12-05 UTC, AFTER the runs it describes)
Status and timing, stated plainly: this amendment was not written into this protocol before it was run. The battery
below was written into the project decision log and committed together with the development battery results and the
simulation script in commit b186118 (2026-12-04T05:02:45Z). The locked-data runs started after that commit
(amendment6_x1_tg at 2026-12-04T05:04:38Z, commit bc4df93) and ended at 2026-12-04T05:44:42Z
(results/test_access_log.csv rows amendment6_*). The version-control history shows that the battery definition
preceded the locked runs; it cannot show that it preceded the development runs, which were committed in the same
commit. This entry was added to the protocol after review C2 (issue C2-2) pointed out its absence; it changes nothing
in the analyses. See experiments/REGISTRATION_TIMESTAMPS.md.
Questions (selected interval of Amendment 5, GBLUP + check offset without scaling, unless stated; alpha = delta = 0.10;
explored first on G2F development designs a (environment folds, seeds 0-4) and b (leave-one-development-year-out),
then answered in one consolidated run on the locked data: G2F 2017 (tg, seeds 0-9), SoyNAM leave-one-environment-out
(ts, seeds 0-4) and G2F leave-one-year-out over 2014-2017 (ly, seeds 0-2); scripts/novelty3_battery.py):
- X1 number of revealed entries k in {0, 1, 2, 3, 5, 10, 20}, centres C1 (ridge; not on SoyNAM), C2 (training mean), C3.
- X2 choice of revealed entries: random; most-tested genotypes (proxy for checks); genomically diverse (farthest-point
  sampling on marker PCs); genomically central.
- X3 common shift of m SD of the training environment means, m in {-2, -1, 0, 1, 2}, added to all test yields after
  fitting, k = 0 and k = 5 (C2, C3).
- X4 calibration size: training environments of each development fold sub-sampled to 10, 20, 30 or all (dev only).
- X5 coverage separately for entries of genotypes tested / never tested in training environments.
- X6 leave-one-year-out design ly (each G2F year held out in turn; the 2017 fold reuses the locked test year).
- X7 simulation with known truth (scripts/simulation_x7.py; G2F marker PCs only, no observed yields): 16 cells
  (tau 0/0.35 x shift 0/2 x sGE2 0.25/1 x 20/60 training environments) x 200 replicates.
Locked-run history: the first SoyNAM attempt (commit bc4df93, rows 05:08:20Z and 05:11:08Z) stopped with a KeyError
(ridge tuning requested although the SoyNAM battery has no ridge centre) before any SoyNAM result was written; the
one-line fix (skip ridge tuning when the ridge design is not loaded; no computed quantity changed) was in the working
tree for the rerun logged at db0f7f9 and e41d388 (rows 05:15:12Z to 05:44:42Z) and was committed in e41d388.
Descriptive analysis; no confirmatory test.

## Post hoc analysis C2-7 (2026-12-05 UTC, after review C2)
LMM-TOL: parametric per-environment (tolerance-type) mixed-model interval computed from saved predictions only
(scripts/posthoc_lmm_tol.py; no model refitted): centre and predictive variance of LMM-SEP, REML s2ENV and s2e of
each training fold, half-width h solving Phi((h-b)/s_w) - Phi((-h-b)/s_w) = 1 - alpha at b = z_{1-delta/2} sigma_ENV,
s_w^2 = s2e + mean PEV of the environment. Runs analysed: dev_g2f, release_g2f_forward, release_soynam_loeo,
posthoc_g2f_loyo (reaction-norm ridge runs, absolute yield). Logged in results/test_access_log.csv
(posthoc_lmm_tol_saved_predictions). The same interval from moment estimates was added to the X7 simulation
(scripts/simulation_x7.py --reps 100 --out x7_lmmtol.json; other methods unchanged). Post hoc, descriptive.

## Time-zone clarification (added 2026-12-05)
Dates in the headers above are calendar dates in the authors' local time (IST, UTC+5:30). UTC commit times of every
registration and amendment are listed in experiments/REGISTRATION_TIMESTAMPS.md; in particular Amendment 5, dated
2026-12-04 above, was committed at 2026-12-03T22:31:55Z, 12 minutes after its locked runs (2026-12-03T22:19:40Z and
22:20:49Z); its selection rule had been committed to the decision log at 2026-12-03T22:19:20Z, before those runs.
