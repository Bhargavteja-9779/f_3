# Review R03 — Statistician (group C)

**Role.** R3 Statistician: units of analysis, seeds/folds, confidence intervals, test choice and assumptions, multiplicity, effect sizes, power with few environments, p-hacking signs, and agreement with the pre-registration and its amendments (experiments/PREREGISTRATION.md).

## Summary of the paper's claim
The manuscript evaluates prediction intervals for grain yield in untested environments, treating the environment as the unit of analysis, on a locked forward-in-time G2F maize test year (19 environments of 2017) and on 18 SoyNAM soybean environments evaluated leave-one-environment-out. It reports that row-level conformal and Bayesian intervals under-cover new environments badly, that the REML standard error of prediction is roughly right on average but covers ≥90% of entries in only about 70% of environments, and that environment-level conformal calibration, especially a tolerance construction (E-TOL/E-TOL-CV), raises the share of covered environments at the cost of wider intervals. It also says that a few phenotyped entries of the new trial ("check-informed" intervals) narrow the tolerance intervals, and that enviromic weighting and normalisation do not help.

## Issues

### R03-1 — MAJOR — The 19 G2F test environments are not independent units; the CIs and tests treat them as if they were
- **Location:** Methods 2.5; Results 3.1–3.2, 3.5, 3.6; Table 2; Abstract (the "95% CI 60–97%").
- **Evidence:**
  - All 19 test environments come from one year (2017). Their outcomes share two things:
    - A common year shift. Mean yield is 156.6 in 2017, against 145.7, 136.2 and 128.8 in 2014–2016 (data/processed/g2f.npz). The authors themselves name this shift as the cause of the shortfall (Results 3.8, Discussion 4.4).
    - One common calibration threshold per seed. In the forward design the training set is fixed, so every test environment is judged against the same T.
  - The Clopper–Pearson intervals on `env_guarantee_rate` and the environment-block bootstrap (scripts/aggregate.py, `clopper_pearson(k, n)` with n = 19) assume 19 independent Bernoulli or i.i.d. draws. That assumption fails here.
  - Even under perfect exchangeability, the rate conditional on one calibration set varies around 1 − δ. For split E-TOL with about 19 calibration environments, that rate follows roughly a Beta(18, 2) law, with SD about 0.065. This variation comes on top of the binomial noise.
  - Seen this way, the forward test is one year: n = 1 for the "new year" question.
- **Why it matters:** The "95% CI 60–97%" in the Abstract and all the Holm-adjusted p-values on the test year are too narrow. The confirmatory claim about new-year behaviour rests on a single realisation of the year effect.
- **Exact fix:**
  1. Add a rolling-origin, leave-one-year-out evaluation on G2F (train ≤ y−1, test y, for y = 2015, 2016, 2017; or all four leave-one-year-out folds). This gives at least 3 independent new-year replicates.
  2. Report rates per year and pooled with a two-level (year, then environment) bootstrap.
  3. State explicitly that the CP and bootstrap intervals are conditional on the year and on the calibration set.
  4. Do the same on SoyNAM with leave-one-year-out (see R03-7).
- **Needs new experiment:** yes.

### R03-2 — MAJOR — The primary per-environment hypothesis (H2) has almost no power and its failure criterion can hardly be met
- **Location:** Pre-registration §8 (H2: "fails if the E-TOL-CV env_guarantee_rate Clopper–Pearson upper limit is < 0.90"); Results 3.2; Amendments 1–2 use the same rule.
- **Evidence:**
  - With n = 19, the CP upper limit drops below 0.90 only when k ≤ 13 (13/19 = 68%, upper limit 0.874). At k = 14 (74%) the upper limit is 0.909, and that is exactly the observed E-TOL-CV result (results/metrics.json: 0.737, CI 0.488–0.909).
  - So H2 "passes" at the same rate as LMM-SEP (68%) plus one environment, and fails only at the level of the mixed model that the paper argues is inadequate.
  - With n = 18 (SoyNAM) the threshold is k ≤ 12 (67%).
  - No power or minimum-detectable-difference calculation appears in the pre-registration or the manuscript.
- **Why it matters:**
  - Text such as "the pre-registered failure criterion for H2 … was not met" (Results 3.2) and "consistent with its 90% target" (SoyNAM, 3.2) reads as support. In fact the design could not have rejected anything except gross failure.
  - In the same way, "did not differ" and "statistically indistinguishable" statements (3.1: E-CVplus vs LMM-SEP; 3.4: LightGBM E-CVplus vs LMM-SEP, "statistically indistinguishable", p = 0.829) are absence-of-evidence claims at n = 19.
- **Exact fix:**
  1. Add a power and minimum-detectable-effect analysis for n = 18–19 environments.
  2. Rephrase every H2 statement as "not falsified by an underpowered test".
  3. Replace equivalence wording with equivalence tests (TOST with a declared margin, e.g. ±0.05 coverage) or remove it.
  4. In the Abstract, state that the evidence for the per-environment guarantee is weak.
- **Needs new experiment:** no (computation and rewording). More environments (R03-1) would be needed to strengthen the claim.

### R03-3 — MAJOR — The Abstract picks the best variant for each predictor instead of the pre-registered primary configuration
- **Location:** Abstract ("raised this share to 84% (95% CI 60–97%) around the primary ridge predictor, 100% around gradient boosting and, in a post hoc analysis, 95% around the mixed-model predictions").
- **Evidence:**
  - Pre-registration §5 names E-TOL-CV (and E-CVplus, EWN-TOL-CV) as the primary proposed configurations. The Abstract uses:
    - for ridge, split E-TOL (0.842), not the primary E-TOL-CV (0.737; CI 0.488–0.909);
    - for LightGBM, E-TOL-CV (1.000), not E-TOL (0.947);
    - for the mixed model, LMM-E-TOL-CV (0.947), not LMM-E-TOL (0.895).
  - In each case the higher of the two variants is the one quoted (results/metrics.json).
  - The primary E-TOL-CV result on the locked test year (74%) does not appear in the Abstract.
- **Why it matters:** Choosing the most favourable variant after seeing results is a textbook form of selective reporting. Readers of the Abstract will overestimate how well the method performed.
- **Exact fix:**
  1. Report the pre-registered primary E-TOL-CV result (74%, CI 49–91%) first.
  2. Report the same variant across predictors.
  3. Label LightGBM as secondary and the LMM-centred result as post hoc.
- **Needs new experiment:** no.

### R03-4 — MAJOR — A pre-registered primary paired test on the locked test set is computed but not reported
- **Location:** Pre-registration §7 ("E-TOL-CV vs LMM-SEP" on per-environment coverage); Results 3.2; Supplement (no statistics table).
- **Evidence:**
  - results/statistics.json → release_g2f_forward / rn_ridge / absolute / coverage_vs_env_level gives E-TOL-CV vs LMM-SEP coverage as: HL = 0.020, 95% CI −0.008 to 0.067, p = 0.179, Holm p = 0.358, not significant.
  - This test is not reported in the main text or in the Supplement.
  - The SoyNAM version of the same test, which is significant ("0.04, 95% CI 0.02 to 0.16, adjusted p = 0.003"), is reported in 3.2.
  - tables/table_statistics.md (all tests) exists but is not part of the Supplementary Material (Tables S1–S5 do not include it).
- **Why it matters:** Reporting the significant member and omitting the non-significant member of a pre-registered pair is outcome-dependent reporting. It also hides that, on the primary test set, the proposed method's per-environment coverage was not shown to beat the mixed model's.
- **Exact fix:**
  1. Report this test in 3.2.
  2. Add the complete tables/table_statistics.csv as a Supplementary Table listing every pre-registered test, family, n, HL, CI, raw and Holm p.
- **Needs new experiment:** no.

### R03-5 — MODERATE — The estimand of `env_guarantee_rate` does not match the guarantee, and seed variability is hidden
- **Location:** Methods 2.5 ("Per-environment values were first averaged over seeds"); scripts/aggregate.py `per_env_seed_avg`.
- **Evidence:**
  - The tolerance guarantee concerns one realisation: P(coverage_new ≥ 1 − α) ≥ 1 − δ over a calibration draw. The code instead thresholds the seed-averaged coverage.
  - Reviewer recomputation from results/raw_results.csv for G2F rn_ridge:
    - The per-seed rate for E-TOL ranges from 0.737 to 0.947 (mean 0.832; seed-averaged 0.842).
    - For main_ridge E-TOL it ranges from 0.737 to 0.947 (seed-averaged 0.789).
    - For LMM-E-TOL it ranges from 0.737 to 0.947.
  - This seed-to-seed spread is never shown.
- **Why it matters:**
  - Averaging over seeds smooths coverage and is a different estimand from the one the guarantee covers.
  - Showing only the average hides that a breeder running the method once could get 74%.
- **Exact fix:**
  1. Define the rate per seed (the event the guarantee concerns).
  2. Report its mean and its range or IQR over seeds.
  3. Keep the seed-averaged version only as a secondary summary.
- **Needs new experiment:** no.

### R03-6 — MODERATE — Multiplicity control covers only small families, while many uncorrected secondary p-values support claims
- **Location:** Results 3.3, 3.4, 3.6, 3.8; Methods 2.5.
- **Evidence:**
  - Holm correction is applied within families of 2–8 tests per experiment × learner × target cell (results/statistics.json).
  - No correction is made across datasets, predictors, targets, k values or sensitivity grids, although dozens of p-values are reported. Examples:
    - the distance analysis "negative for the mixed model (ρ = −0.26, p = 0.04)", used to support "a useful warning flag";
    - the permuted-EC negative control "p = 0.17";
    - centred-yield comparisons;
    - LightGBM comparisons.
  - Results 3.4 calls a non-significant LightGBM difference "statistically indistinguishable".
- **Why it matters:** Readers cannot tell which findings are confirmatory and which are exploratory. Borderline results such as p = 0.04 are being interpreted.
- **Exact fix:**
  1. Label every p-value as confirmatory or exploratory.
  2. Correct the exploratory set (BH-FDR across all secondary tests), or drop p-values for secondary analyses and report effect sizes with CIs only.
  3. Remove "warning flag" claims that rest on p = 0.04.
- **Needs new experiment:** no.

### R03-7 — MODERATE — SoyNAM is a different prediction problem with a near-null genomic predictor, yet it is called the "confirmatory" and "external" test
- **Location:** Methods 2.1.2, 2.2; Results 3.2, 3.4, 3.5; Discussion 4.1.
- **Evidence:**
  - The SoyNAM environments span 2011 (2), 2012 (9) and 2013 (7) (data/processed/soynam.npz env_year). Leave-one-environment-out therefore trains on same-year environments, so it tests a new location in a seen year, not a new year like the G2F forward test.
  - The reaction-norm ridge penalty sat at the top of the grid in 90/90 folds. rn_ridge and main_ridge give identical E-TOL-CV results (0.977/0.977).
  - Mean within-environment correlation is 0.08–0.10.
- **Why it matters:** The external confirmation of the per-environment benefit (94% vs 72%) is obtained in an easier scenario (no year shift), around a predictor that carries almost no genomic signal. It cannot confirm a G2F result about new years.
- **Exact fix:**
  1. Add a SoyNAM leave-one-year-out analysis (3 folds), labelled as a deviation.
  2. Extend the ridge grid as a labelled sensitivity analysis.
  3. Describe SoyNAM in Abstract and Discussion as "new location within seen years".
- **Needs new experiment:** yes.

### R03-8 — MAJOR — The unit of observation is described wrongly ("plots"), so the coverage estimand is unclear
- **Location:** Methods 2.1.1 ("plot-level grain yield records"); throughout ("covered x% of the plots"); Limitations 4.4 ("all intervals were evaluated at the plot level").
- **Evidence:**
  - data/DATASETS.md says the G2F trait is `Ismean.x`, the "record mean grain yield" of a hybrid in an environment.
  - For SoyNAM, "duplicates averaged".
  - The responses are therefore entry means, not plots, and the number of plots behind each mean is neither reported nor used.
- **Why it matters:**
  - Coverage of entry means and coverage of single plots are different estimands with different noise variances. The Limitations statement is factually wrong.
  - Unequal replication makes residual variance differ between entries and between environments. That bears directly on the per-environment coverage the paper studies (pattern B6).
- **Exact fix:**
  1. Correct the description throughout.
  2. Report the number of replicates behind each record and, where available, environment-level repeatability or h².
  3. State the target of the interval: an entry mean in the environment.
- **Needs new experiment:** no.

### R03-9 — MINOR — Infinite intervals are counted as coverage 1.00
- **Location:** Table 2 (SoyNAM E-SCP, E-TOL, E-CQR and the N/W variants: coverage 1.000, width inf); Results 3.8 (δ = 0.05: "100% covered, trivially").
- **Fix:** Show these as "not formed" rather than as coverage 1.00.
- **Needs new experiment:** no.

### R03-10 — MINOR — Hodges–Lehmann estimates differ strongly from mean differences, and skew is not discussed
- **Evidence:** For example, E-CVplus vs LMM-SEP interval score on G2F: HL 2.6, mean difference 28.1, CI −6.5 to 41.5 (results/statistics.json).
- **Fix:** Report the mean paired difference with a bootstrap CI alongside the HL estimate.
- **Needs new experiment:** no.

### R03-11 — MINOR — The G2F yield unit is never stated
- **Evidence:** The Abstract says "yield units". data/DATASETS.md says bu/acre is UNVERIFIED.
- **Fix:** Verify the unit and state it.
- **Needs new experiment:** no.

### R03-12 — MINOR — Seed handling matches the pre-registration
- **Evidence:** G2F release seeds 0–9 and SoyNAM seeds 0–4 are all marked DONE (results/runs/*/seed_*/DONE). This is noted as a positive finding.

### Cross-reference
- The decisive statistical baseline problem is filed as **R11-1 (FATAL)**: a predictor-free reference interval does as well as or better than the proposed intervals.
- The pre-registration deviation and access-log problems are filed under **R12**. Neither is repeated here.

## Comparison against the pre-registration (every deviation must be disclosed)

| Pre-registered element | What was done | Disclosed in manuscript? |
|---|---|---|
| §9: E2/E3 "run once with the frozen code" | release_soynam_loeo was logged 23 times, release_soynam_loeo_reveal 20 times, release_soynam_loeo_lmmbase 4 times, across 20+ commits (results/test_access_log.csv) | Partly: Methods gives the count of 63, but Supplementary Table S1 lists only 38 rows (R12-1) |
| §5 primary configurations (E-TOL-CV) | The Abstract headlines E-TOL, E-TOL-CV or LMM-E-TOL-CV, whichever is best | No (R03-3) |
| §7 primary test E-TOL-CV vs LMM-SEP coverage, E2 | Computed (Holm p = 0.36); not reported | No (R03-4) |
| §8 width rule ("uninformatively wide") | Reported only in Limitations; the Abstract and Conclusions recommend the uninformative intervals | Partly |
| Amendment 3 "registered before the analysis below is run" | Registered 2026-12-03, after all locked results had been seen; trigger: "benchmark gate failed on novelty" | No: the manuscript calls it a "pre-registered simulation" (R12-3) |
| Pre-registration "Deviations" list (caching, Gram reuse, thread count, restart of the SoyNAM process, failed access rows) | Not in the manuscript; partly in the caption of Table S1 | Partly |

## Scores (1–10)
| Criterion | Score |
|---|---|
| Novelty | 4 |
| Rigour | 4 |
| Statistics | 3 |
| Reproducibility | 7 |
| Clarity | 6 |
| Journal fit | 7 |

## Recommendation
**Major revision**, bordering on Reject. The statistical evidence for the main positive claim is one year of 19 dependent environments. That test has no power to fail, and it is reported selectively.
