# Figure legends

**Figure 1.** Study design and interval constructions. (A) Evaluation splits. G2F maize: development cross-validation over the {{data/g2f/n_dev_env}} environments of 2014–2016 (five environment-grouped folds, five seeds) and a locked forward test on the {{data/g2f/n_test_env}} environments of 2017; SoyNAM soybean: leave-one-environment-out over {{data/soynam/n_env}} environments, used only for pre-registered release runs. (B) Row-level calibration pools residuals of all calibration records, so the residuals of a new environment, which share one environmental deviation, are compared with the much smaller spread of records from known environments. (C) Environment-level calibration treats environments as the exchangeable units; the tolerance construction (E-TOL) takes, for each calibration environment, the smallest threshold covering 90% of its records and uses an upper order statistic of these thresholds. Panels B and C use simulated residuals for illustration only.

**Figure 2.** Mean coverage across untested environments for all interval methods around the reaction-norm ridge predictor (absolute yield, target 0.90, dashed line). Points are means over test environments of the within-environment coverage (averaged over seeds); horizontal bars are 95% environment-block bootstrap confidence intervals (5,000 resamples). Colour and marker shape encode the method family (model-based, row-level conformal, environment-level conformal).

**Figure 3.** Coverage of each test environment (one point per environment, averaged over seeds) for the methods of Figure 2. Black bars are medians; the dashed line is the 0.90 target. The share of points at or above the line is the per-environment rate reported in Table 2.

**Figure 4.** Trade-off between mean interval width and the share of test environments whose coverage reached 0.90, reaction-norm ridge predictor. Methods towards the upper left are both sharp and reliable for individual environments.

**Figure 5.** Check-informed intervals as a function of the number k of revealed entries in the new trial (Amendment 1). Left: mean coverage with 95% bootstrap intervals (shaded); centre: share of environments with coverage of at least 0.90; right: mean interval score (lower is better). Dotted horizontal lines show E-TOL-CV and LMM-SEP without revealed entries (k = 0).

**Figure 6.** Per-environment coverage when every interval is centred on the same REML mixed-model prediction, so that methods differ only in how the width is set (Amendment 2). Points are test environments (coverage averaged over seeds), black bars are means, and the numbers above each column are the pre-registered per-environment rate: the share of environments whose seed-averaged coverage reached 0.90, as in the tables. For a single calibration split the LMM-E-TOL-CV rate averaged {{seedr/release_g2f_forward_lmmbase/lmm/absolute/LMM-E-TOL-CV/mean|.2f}} (range {{seedr/release_g2f_forward_lmmbase/lmm/absolute/LMM-E-TOL-CV/min|.2f}}–{{seedr/release_g2f_forward_lmmbase/lmm/absolute/LMM-E-TOL-CV/max|.2f}} over seeds) on the G2F test year, {{seedr/release_soynam_loeo_lmmbase/lmm/absolute/LMM-E-TOL-CV/mean|.2f}} ({{seedr/release_soynam_loeo_lmmbase/lmm/absolute/LMM-E-TOL-CV/min|.2f}}–{{seedr/release_soynam_loeo_lmmbase/lmm/absolute/LMM-E-TOL-CV/max|.2f}}) on SoyNAM and {{seedr/dev_g2f_lmmbase/lmm/absolute/LMM-E-TOL-CV/mean|.2f}} ({{seedr/dev_g2f_lmmbase/lmm/absolute/LMM-E-TOL-CV/min|.2f}}–{{seedr/dev_g2f_lmmbase/lmm/absolute/LMM-E-TOL-CV/max|.2f}}) in development; LMM-SEP is the same in every seed on the locked data. The G2F test-year panel is post hoc, because the test year motivated the amendment.

**Figure 7.** Effect of the number k of revealed (phenotyped) entries per new trial on check-informed intervals (post hoc, Amendment 6). Columns: locked G2F test year 2017, G2F leave-one-year-out over 2014–2017, and SoyNAM leave-one-environment-out. Top: mean interval score over test environments (lower is better). Bottom: share of test environments whose coverage of the unrevealed entries reached 0.90 (dashed line: target). Centres: reaction-norm ridge, training mean (null) and GBLUP, each shifted by the mean residual of the k revealed entries and calibrated with the environment-level tolerance rule (E-TOL-CV); k = 0 means no revealed entries. Revealed entries were chosen at random; the ridge centre was not run on SoyNAM in this battery.

**Figure 8.** Share of test environments with coverage ≥ 0.90 when the yields of all test environments were shifted after fitting by a common amount (in standard deviations of the training-environment means), with and without five revealed entries per trial (post hoc, Amendment 6). Solid lines: GBLUP or training-mean centre re-centred on five revealed entries; dotted lines: the same centres without revealed entries. Dashed line: target 0.90.

**Figure 9.** Simulation with known truth (post hoc, Amendment 6; the post hoc interval LMM-TOL is reported in the text only): share of new environments whose coverage reached 0.90 for check-informed intervals (GBLUP or training mean plus offset of five entries), E-TOL-CV around GBLUP without revealed entries, the mixed-model interval and the mixed model updated with five entries. Left: new environments drawn like the training environments; right: new environments shifted by two standard deviations of the environment means. Points are the eight simulation cells (environment-scale heterogeneity × G×E size × number of training environments), 200 replicates each; dashed line: target 0.90.

# Tables

**Table 1.** Interval methods compared. Prefixes N, W and WN denote enviromic normalisation, similarity weighting and both (Section 2.4); check-informed (CHK-) and mixed-model-centred (LMM-) variants are also defined in Section 2.4.

| Family | Method | Construction | Calibration unit |
|:--|:--|:--|:--|
| Model-based | LMM-SEP | REML mixed model, BLUP ± z·(PEV + σ²_ENV + σ²_e)^½ | none (model variance) |
| Model-based | BayesRidge | Bayesian ridge, independent residuals | none (model variance) |
| Model-based | Param2L | Gaussian, between- plus within-environment residual variance | environments |
| Row-level conformal | R-SCP | split conformal, 30% of records held out | records |
| Row-level conformal | R-CVplus | CV+, five folds of records | records |
| Row-level conformal | QGBM | quantile boosting, uncalibrated | none |
| Row-level conformal | R-CQR | conformalized quantile regression | records |
| Environment-level conformal | E-SCP | split conformal, 30% of environment groups, environment-balanced weights | environments |
| Environment-level conformal | E-CVplus | CV+, five environment-grouped folds | environments |
| Environment-level conformal | E-CQR | conformalized quantile regression | environments |
| Environment-level conformal | E-TOL | split tolerance threshold, finite-sample per-environment guarantee | environments |
| Environment-level conformal | E-TOL-CV | out-of-fold tolerance threshold | environments |

**Table 2.** Coverage, per-environment rate, width and interval score of the core methods (enviromic variants in Supplementary Table S{{supp/enviromic_table}}) on the locked G2F test year and on SoyNAM (reaction-norm ridge predictor, absolute yield, α = δ = 0.10). Coverage: mean over test environments with 95% environment-block bootstrap interval; rate: share of environments with coverage ≥ 0.90 with Clopper–Pearson 95% interval; minimum: lowest environment coverage; per-seed rate: mean and range over seeds of the share of environments covered in a single seed ((=), identical in every seed; the pre-registered rate is computed on seed-averaged coverage); width and interval score in the yield units of each dataset (G2F as distributed in the curated release; SoyNAM kg ha⁻¹). Generated by scripts/make_tables.py.

[[table: tables/table2_main.csv]]

**Table 3.** Check-informed intervals with five revealed entries per new trial (post hoc, Amendments 5 and 6; selection rule fixed on development data before the single locked run), compared with intervals without revealed entries and with the mixed model (α = δ = 0.10, absolute yield). Coverage: mean over test environments of the coverage of the unrevealed entries. Env. rate: share of test environments whose seed-averaged coverage reached 0.90, with Clopper–Pearson 95% CI; per-seed rate: mean and range over seeds (reveal draws) of the share for a single seed. Width and interval score in yield units (G2F) or kg ha⁻¹ (SoyNAM); lower interval score is better. Mixed-model rows use the reaction-norm ridge run (release experiments with k = 5); the ridge centre was not run on SoyNAM in this battery.

[[table: tables/table3_check_informed.csv]]
