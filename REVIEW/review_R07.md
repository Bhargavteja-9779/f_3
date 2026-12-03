# Review R07 — Competing researcher (group E)

**Role.** Competing researcher: I argue that the reported gains come from interval width, choice of predictor/data, tuning, or weak/unfair baselines, and I specify the control experiments that would expose it.

## Summary of the paper's claim
The manuscript evaluates prediction intervals for yield of tested genotypes in untested environments (CV0) on G2F maize (65 development environments 2014–2016, locked 2017 test year with 19 environments) and SoyNAM soybean (18 environments, leave-one-environment-out). It claims that row-level conformal methods under-cover badly, that the REML mixed-model SEP is right on average but covers ≥90% of plots in only 68% (G2F) / 72% (SoyNAM) of environments, and that environment-level calibration with a conformal tolerance threshold (E-TOL / E-TOL-CV) raises this per-environment rate (84% E-TOL, 74% E-TOL-CV on G2F 2017; 94% on SoyNAM). A check-informed variant (k revealed entries) is claimed to narrow intervals and be invariant to common year shifts.

## Evidence I generated (from existing result files only; scripts in my scratchpad, nothing in the repository was changed)
All computed from `results/runs/<exp>/<hash>/seed_*/predictions.csv.gz` (per-environment coverage averaged over seeds, as in the paper) and `data/processed/*.npz`.

| Comparison (rate = share of envs with coverage ≥ 0.90) | G2F 2017 (rn_ridge) | G2F dev CV (rn_ridge) | SoyNAM LOEO (rn_ridge) |
|---|---|---|---|
| E-TOL-CV as published: rate / mean width | 0.737 / 170 | 0.892 / 174 | 0.944 / 4802 |
| LMM-SEP at nominal 95% (z = 1.96, no tuning, no oracle): rate / width | **0.789 / 168** | 0.800 / 163 | 0.833 / 4854 |
| LMM-SEP at nominal 97.5%: rate / width | 0.947 / 193 | 0.892 / 187 | 0.889 / 5551 |
| Param2L rescaled to E-TOL-CV mean width | 0.737 | 0.892 | 0.889 |
| E-CVplus rescaled to E-TOL-CV mean width | 0.737 | 0.923 | 0.889 |
| R-CVplus (row-level!) rescaled to E-TOL-CV mean width | 0.737 | 0.908 | 0.889 |
| LightGBM (secondary): E-TOL-CV vs Param2L / R-CVplus rescaled | 1.00 vs 1.00 / 1.00 | – | – |

| Trivial predictor (no markers, no EC), tolerance-calibrated on training envs | RMSE | width | rate |
|---|---|---|---|
| G2F 2017: training grand mean | **44.2** (rn_ridge 55.3, LMM 44.3, LightGBM 41.8) | 184.5 | **0.947** (mean cov 0.976, min 0.84) |
| G2F 2017: hybrid's training mean (fallback grand mean) | 44.1 | 192.8 | 0.947 |
| SoyNAM LOEO: training grand mean | **1140** (rn_ridge 1108, LMM 1215) | 4676 | 1.000 (mean cov 0.980) |

## Issues

### R07-1 — FATAL — The primary point predictor is worse than an intercept-only model in the primary test, and no trivial baseline is reported
- **Location:** Sections 2.3, 3.4, 3.5; Table 2; Abstract ("around the primary ridge predictor").
- **Evidence:** `results/point_summary.json`: release_g2f_forward rn_ridge RMSE 55.3, main_ridge 61.1, while `data_summary.json` gives SD of yield across 2017 test plots = 40.1. The genomic×enviromic reaction-norm model therefore has *negative* skill relative to the (oracle) 2017 grand mean, and a non-oracle predictor — the 2014–2016 grand mean — has RMSE 44.2, equal to REML (44.3) and better than both ridge models. On SoyNAM the training grand mean (1140) beats the LMM (1215) and is within 3% of ridge (1108); centred-yield RMSE 675 vs centred SD 683 means the ridge explains ≈2% of within-environment variance. Wrapping E-TOL-CV-style calibration around the grand mean gives 95% per-environment rate on G2F 2017 (vs 74% for the primary predictor) at width 184.5 (vs 170) and 100% on SoyNAM at a *narrower* width (4676 vs 4802).
- **Why it matters:** The paper is framed as uncertainty quantification for *genomic* prediction, but on both datasets the intervals are effectively tolerance intervals for an unpredictable environment mean; genomic and enviromic information contributes nothing to (or degrades) the interval. The headline per-environment shortfall of E-TOL-CV on 2017 (74%) is caused by a bad centre (three 2017 environments under-predicted by 83–113 units; WIH1 covered 0.22), not by any property of the calibration. A reader cannot judge any method without the trivial reference.
- **Exact fix:** Add experiment `release_g2f_forward_null` and `release_soynam_loeo_null`: learner = intercept-only (training grand mean) and learner = genotype-mean (genotype's mean over training envs, fallback grand mean); same splits, seeds, α = δ = 0.10; methods E-TOL, E-TOL-CV, E-CVplus, LMM-SEP; report RMSE, coverage_env_mean, env_guarantee_rate, width, interval score in Table 2 next to rn_ridge. State in the Abstract and Discussion that the primary predictor did not beat a constant in the test year. Re-designate the primary predictor or drop the "genomic prediction" framing of the gain.
- **Needs new experiment:** yes.

### R07-2 — MAJOR — The per-environment "guarantee" advantage is a width effect; at matched width the baselines do as well on the primary test
- **Location:** Abstract; 3.2; 3.5; Discussion 4.1 ("only the tolerance construction gives a calibrated answer").
- **Evidence:** Table above. On the locked G2F test, simply reporting the breeder's standard LMM-SEP at 95% instead of 90% nominal (no tuning, no data-driven choice) gives width 168 and rate 79%, *higher* than E-TOL-CV (74% at 170). Rescaling Param2L, E-CVplus or even row-level R-CVplus to E-TOL-CV's width reproduces exactly its 73.7% rate on 2017 and 89–92% in dev CV. Only on SoyNAM is E-TOL-CV more width-efficient (94% vs 83–89%), i.e. one environment out of 18, and that SoyNAM threshold is the maximum of 17 values (see R07-4). LMM-SEP at 97.5% reaches 95% (2017) and 89% (dev) of environments.
- **Why it matters:** The paper compares methods with very different widths on a coverage-only per-environment metric and attributes the difference to the calibration unit. The real contribution can only be that E-TOL selects a sufficient width *without* an ad hoc inflation factor; that is a much weaker claim and must be tested as such.
- **Exact fix:** Add `width_matched` analysis (no new fitting needed): for each experiment (E1, E2, E3, E13, E14) and each baseline B ∈ {LMM-SEP, Param2L, E-CVplus, R-CVplus}, report (a) B at nominal 1−α' for α' ∈ {0.05, 0.025} and (b) B rescaled around its own centre to the mean width of E-TOL-CV; report env_guarantee_rate with Clopper–Pearson CI and a paired McNemar/ exact test on the per-environment indicator versus E-TOL-CV. Also plot env_guarantee_rate against mean width for all methods (a "rate–width frontier"). Rewrite claims to "at equal width…".
- **Needs new experiment:** no (re-analysis of existing predictions).

### R07-3 — MAJOR — Outcome switching in the Abstract: the pre-registered H2 statistic is E-TOL-CV, but the Abstract reports E-TOL for the primary predictor and E-TOL-CV for LightGBM
- **Location:** Abstract sentence "raised this share to 84% (95% CI 60–97%) around the primary ridge predictor, 100% around gradient boosting and, in a post hoc analysis, 95% around the mixed-model predictions".
- **Evidence:** `experiments/PREREGISTRATION.md` §8: "H2 fails if the E-TOL-CV env_guarantee_rate Clopper–Pearson upper limit is < 0.90". Results 3.2: E-TOL-CV = 74% (49–91%) on the primary analysis. The Abstract uses E-TOL (84%) for the primary predictor, then E-TOL-CV (100%) for the secondary LightGBM, then the post hoc LMM-centred number (95%). In each case the higher of the available numbers is shown; the pre-registered primary result (74%) is absent from the Abstract.
- **Why it matters:** Classic selective reporting (pattern H3); the abstract overstates support for H2. Highlighting a secondary learner (LightGBM 100%) chosen because it happened to have the best test-year RMSE is post hoc predictor selection.
- **Exact fix:** Abstract must report the pre-registered primary result first: "E-TOL-CV: 74% (49–91%) of 2017 environments, below the 90% target"; label LightGBM as secondary and LMM-centred as post hoc, and put E-TOL alongside, not instead.
- **Needs new experiment:** no.

### R07-4 — MAJOR — On SoyNAM the "tolerance interval" is the maximum of 17 environment thresholds; the confirmation is a worst-case rule, not evidence for the method
- **Location:** 2.4 (E-TOL-CV definition), 3.2, 3.5, Discussion 4.1.
- **Evidence:** `src/gxecp/conformal.py::env_tolerance_threshold` takes the ⌈(1−δ)(m+1)⌉-th order statistic. Under LOEO, m = 17, so ⌈0.9·18⌉ = 17 = the maximum T_j. With δ = 0.05 the threshold is infinite (paper 3.8). The 94% (SoyNAM, rn_ridge) and 100% (LMM-E-TOL-CV) rates therefore come from "use the worst past environment's 90% residual quantile", which explains the LMM-E-TOL-CV width of 7368 vs 4119 kg ha⁻¹. The CV00 SoyNAM result (96%) is the same max rule.
- **Why it matters:** Any rule of the form "max over past environments" would trivially reach high per-environment coverage; SoyNAM therefore cannot discriminate the conformal construction from a naive conservative rule, yet it is presented as the external confirmation of the per-environment benefit.
- **Exact fix:** State explicitly that with 18 environments E-TOL-CV reduces to the max order statistic; add the naive "max-of-past-environments" baseline (`NAIVE-MAX`: ŷ ± max_j T_j with T_j from out-of-fold residuals) and an LMM-SEP at 97.5% in Table 2 for SoyNAM; downgrade SoyNAM from "confirms" to "consistent with, but uninformative about, the construction".
- **Needs new experiment:** no (NAIVE-MAX equals E-TOL-CV here; demonstrate numerically).

### R07-5 — MAJOR — SoyNAM predictors are degenerate (penalty at the grid edge in 90/90 folds; within-environment r ≈ 0.08–0.10), so the external validation does not test genomic prediction; no full-marker GBLUP/BGLR baseline
- **Location:** 2.3, 3.4 ("tuned reaction-norm penalty reached the largest value of the grid in 90 of 90 folds"), Table 2.
- **Evidence:** `results/grid_edge.json`: release_soynam_loeo rn_ridge absolute at_max 90/90, main_ridge 90/90, reveal 90/90 (grid tops at 1e6). `point_summary.json`: within_env_r_mean 0.084 (rn_ridge), 0.098 (LMM). Published SoyNAM genomic prediction of yield within environments is substantially higher (Xavier et al. 2016 report moderate accuracies); the 100-PC representation of 4,082 SNPs across 39 families most likely retains mainly family-mean structure and discards within-family Mendelian sampling. The "LMM" is also built on the same 100 PCs, not on a genomic relationship matrix.
- **Why it matters:** "No GBLUP/BGLR baseline" — the comparator called "mixed model" is a PC-restricted ridge, so the claim that the REML SEP is "the interval most breeders already have" is not established; and the SoyNAM result cannot speak to intervals around a working genomic predictor. A grid-edge optimum also means the ridge was not tuned to convergence.
- **Exact fix:** (i) Extend the ridge grid to 1e8 and report where the optimum lies; (ii) add `release_soynam_loeo_gblup`: single-kernel GBLUP with full VanRaden G from all 4,082 SNPs plus environment random effect (and a G+G×E reaction-norm kernel model, Jarquín 2014) fitted by REML (or BGLR, 12k iterations, 2k burn-in), producing its PEV-based SEP interval and serving as the centre for E-TOL-CV/E-CVplus; report within-environment correlation, RMSE, coverage, env_guarantee_rate, width, interval score. Same for G2F 2017 (`release_g2f_forward_gblup`).
- **Needs new experiment:** yes.

### R07-6 — MODERATE — The check-informed "invariance" (Amendment 3) is an algebraic identity, the "simulation" cannot fail, and the CHK-LMM comparator is handicapped by shrinkage
- **Location:** 2.4 Amendment 3; 3.6; 4.3 ("has not been described").
- **Evidence:** Subtracting the revealed-mean residual from every score removes any additive constant by construction; `results/secondary/shift_dev_summary.json` shows CHK-E-TOL-CV identical to 3 decimals at m = 0, 0.5, 1, 2 — a check of code, not evidence. The competitor CHK-LMM shrinks the offset towards zero with σ²_ENV estimated from training years, which is exactly the property that fails under a year shift; an unshrunk offset correction with Gaussian width σ̂_e·√(1+1/k)·z plus PEV is the natural parametric competitor and is missing. Within-environment centring with known check means is standard practice (check-adjusted means).
- **Why it matters:** Novelty claim (pattern A1) and an unfair comparator.
- **Exact fix:** Present the property as a remark, not a finding; add `CHK-LMM-unshrunk` (offset = mean revealed residual, variance PEV + σ²_e(1+1/k), and a version with σ̂²_within estimated per training env OOF) to E9–E11 and E15; tone down the novelty sentence.
- **Needs new experiment:** yes (cheap).

### R07-7 — MODERATE — Pre-registered "uninformatively wide" rule silently not applied; every interval method fails it
- **Location:** PREREGISTRATION §8 last bullet; Methods 2.5 restates the rule; Results never apply it.
- **Evidence:** `results/data_summary.json`: width rule 80.2 (G2F absolute) and 2170 kg ha⁻¹ (SoyNAM). E-TOL 175, E-TOL-CV 170, LMM-SEP 140, E-CVplus 141 (G2F); E-TOL-CV 4810, LMM-SEP 4119, LMM-E-TOL-CV 7368 (SoyNAM). All are 1.7–4.4× the threshold. The G2F intervals span ±85 units around a mean of ~151 (±56%).
- **Why it matters:** The pre-registration commits to labelling these as uninformatively wide; omitting it inflates the practical value claimed in Discussion.
- **Exact fix:** Add a column "≥ 2×SD (pre-registered uninformative)" to Table 2 and S-tables, and state in Results/Abstract that every method, including the proposed ones, exceeds it for absolute yield.
- **Needs new experiment:** no.

### R07-8 — MODERATE — Unequal treatment of predictors: LMM uses 5 EC PCs as fixed effects while ridge uses all 56 EC plus 20×56 products; LGBM chosen and highlighted after the test
- **Location:** 2.3, 2.4; 3.4.
- **Evidence:** `src/gxecp/pipeline.py` LMM-SEP block (fixed effects intercept + 5 EC PCs; G and G×EC random on 100/20 PCs); ridge tuned on an 8-value grid; LightGBM 8 configs. Test-year RMSE: LGBM 41.8 < LMM 44.3 < rn_ridge 55.3 — the over-parameterised EC design of rn_ridge is the likely cause of its large 2017 bias (+24.5 mean offset vs +17 raw year shift).
- **Why it matters:** The ranking of interval methods "around the primary predictor" is driven by which predictor happens to extrapolate EC well to a new year.
- **Exact fix:** Report an ablation `release_g2f_forward` with rn_ridge restricted to 5 EC PCs (same as LMM) and with no EC; report the predictor-by-method table; justify the predictor hierarchy by development CV only.
- **Needs new experiment:** yes.

### MINOR
- R07-9 MINOR: Interval score comparisons with Hodges–Lehmann CIs such as "−37.6, 95% CI −117.3 to −30.5" have point estimates near a CI edge; check the bootstrap.
- R07-10 MINOR: "Yield units" for G2F are not stated (data/DATASETS.md flags bu/ac as UNVERIFIED).
- R07-11 MINOR: Tuning budget of 8 configurations for LightGBM is small; report the grid and whether optima hit edges for LGBM.
- R07-12 MINOR: Selection-rule result (3.4% selected, 33% precision) lacks a random-selection reference.

## Scores (1–10)
Novelty 3 · Rigour 4 · Statistics 5 · Reproducibility 8 · Clarity 6 · Journal fit 6

## Recommendation
**Reject** (resubmission possible). The central practical claim — that environment-level tolerance calibration provides per-environment protection that existing intervals lack — does not survive two cheap controls: on the locked test, the standard LMM interval at 95% nominal matches or beats E-TOL-CV at equal width, and an intercept-only predictor with the same calibration beats the primary genomic predictor. The SoyNAM confirmation reduces to a max-of-17 rule around a predictor with no within-environment skill.
