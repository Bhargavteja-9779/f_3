# Review R03: statistics, conformal theory and mixed models

**Manuscript:** "Calibrating prediction intervals across environments for genomic prediction of yield in untested environments" (Frontiers in Plant Science, Original Research)
**Reviewer profile:** statistician working on conformal prediction and linear mixed models.
**Material read:** manuscript/build/manuscript.md, experiments/PREREGISTRATION.md (including Amendments 1 and 2 and the Deviations list), src/gxecp/*.py, scripts/aggregate.py, scripts/aggregate_secondary.py (summary only), results/metrics.json, results/statistics.json, results/raw_results.csv, results/per_env_seed_avg.csv, results/point_summary.json, results/secondary_summary.json, results/test_access_log.csv, results/data_summary.json, data/processed/*.npz, REVIEW/real_reviewer_patterns.md, and the read-only `git log` of src/ and of the pre-registration.
**Recommendation:** Reject in its current form. A resubmission is encouraged after a substantial reanalysis.

## Summary of the submission

The authors argue that prediction intervals for yield in untested environments should be calibrated with environments, not plots, as the exchangeable units. They propose E-SCP and E-CVplus (environment-balanced conformal), E-TOL and E-TOL-CV (a "tolerance" threshold: an upper order statistic of per-environment 90%-coverage thresholds), enviromic weighting and normalisation, check-informed variants and mixed-model-centred variants. The evaluation covers a locked G2F 2017 year (19 environments) and SoyNAM (18 environments, leave-one-environment-out). The pre-registration is real and was largely followed. Several null results are reported honestly: H1 fails on SoyNAM, H3 is null, and the Amendment 2 failure condition is met. The headline numbers I spot-checked match results/metrics.json and results/statistics.json exactly (see the end of this report).

The core idea is correct and useful: when environments are the exchangeable units, a row-level conformal interval is invalid. My concerns are of four kinds.
- The empirical comparison omits the one baseline that decides whether genomic prediction contributes anything to these intervals for absolute yield. In my quick reanalysis, that baseline matches or beats the proposed method.
- The theoretical guarantee is mislabelled as training-conditional, and the evaluation tests a conditional quantity that the method does not guarantee.
- The "exact" guarantee is broken in the implementation.
- Inference treats 18–19 environments from a single year, or from heavily overlapping training sets, as iid, with almost no power to falsify H2.

---

## FATAL

### R03-1 (FATAL): No climatological baseline. An interval that uses neither genotypes nor environmental covariates matches or beats the proposed intervals for absolute yield

**Location:** Abstract; Sections 2.3–2.4, 3.1–3.2 and 4.1; Table 2.

**Evidence.**
- The point predictors are worse than, or no better than, a constant for absolute yield in the new environments.
  - results/point_summary.json: G2F 2017 test RMSE is 55.3 (rn_ridge), 61.1 (main_ridge), 44.3 (LMM) and 41.8 (LightGBM).
  - results/data_summary.json: the SD of yield across the 2017 test plots is 40.1.
  - SoyNAM: RMSE is 1108 (ridge) and 1215 (LMM), against a test SD of 1085. The mean within-environment r is 0.08–0.10.
- I computed a no-information baseline from data/processed/{g2f,soynam}.npz (under 1 s, no model fitting).
  - **Centre:** the mean of the training-environment means.
  - **Width:** the same E-TOL rule as the paper, applied to environment-out-of-sample thresholds. Each T_j is the ⌈0.9 n_j⌉-th smallest |y − mean of the other training-environment means| in environment j. The threshold is the ⌈0.9(m+1)⌉-th smallest T_j.
  - **G2F forward (train 2014–16, test 2017):** RMSE 46.0; mean coverage 0.962; share of environments ≥ 0.90 = **17/19 = 89.5%**; width **181**. Compare rn_ridge E-TOL-CV: 74%, width 170, interval score 229. Compare E-TOL: 84%, width 175.
  - **SoyNAM leave-one-environment-out:** RMSE 1126; mean coverage 0.980; share = **18/18 = 100%**; width **4693**. Compare E-TOL-CV: 94%, width 4810.
  - A pooled environment-balanced (E-SCP-like) version around the training mean gives width 150 and coverage 0.91 on G2F. Compare E-SCP: width 153, coverage 0.87.

  The code is short; it is listed under "Reproducing R03-1" below.

**Why it matters.**
- For absolute yield, everything the paper reports is about calibrating the uncertainty of the environment mean.
- An interval that knows nothing about genotypes or weather has the same or better per-environment validity, at a similar width.
- So the comparisons between "genomic G×E predictors" and the per-environment shortfall of LMM-SEP cannot be read as statements about genomic prediction intervals.
- The claim that "conformal calibration … reports [the predictor's] error honestly" (Section 4.1) is true, but uninformative when the predictor has no skill.
- This also explains several otherwise puzzling findings: centring on LightGBM or the LMM "fixes" the rate, enviromic weighting does not help, and the intervals cannot separate entries.

**Fix.**
- Add a climatological or naive baseline: the training mean, or EC-only environment-mean regression, with the same E-SCP/E-TOL/E-TOL-CV calibration. Report it in Table 2, labelled as added after unblinding.
- Report skill relative to it: an interval-score skill score, and RMSE relative to the naive predictor.
- Reframe the paper around the quantity where genomic information matters: within-environment (centred) yield, or genotype contrasts.
- Restrict the claims for absolute yield to "environment-level calibration of environment-mean uncertainty".

**New experiment needed:** yes. It is cheap (minutes).

---

## MAJOR

### R03-2 (MAJOR): The tolerance construction gives a marginal guarantee, not a training-conditional (PAC) one, and the evaluation tests the wrong quantity

**Location:** Introduction (line 20, which cites Vovk 2013, Park et al. 2020 and Bian & Barber 2023 as "training-conditional or tolerance-type"); Section 2.4 "Per-environment tolerance guarantee"; PREREGISTRATION §1 and §8 (H2); Sections 3.2 and 4.1 ("only the tolerance construction gives a calibrated answer").

**Evidence.**
- E-TOL (src/gxecp/conformal.py:46–57) is split conformal applied to the environment-level score T_j. The proof in the Methods is correct, but it gives P_{cal, new}(T_new ≤ T_(k)) ≥ 1 − δ. That probability is taken jointly over the calibration environments and the new environment.
- It is not a statement that holds with high probability over the calibration draw, which is what Vovk (2013), Park et al. (2020) and Bian & Barber (2023) mean by training-conditional.
- Conditional on the calibration set, the per-environment rate p_cal = P(T_new ≤ T_(k) | cal) is distributed as Beta(k, m − k + 1) under exchangeability.
  - With the 19 calibration environments of the G2F release split (results/point_summary.json: n_cal_env_split 19–20), k = 18: E[p_cal] = 0.90, P(p_cal < 0.85) = 0.20, and the 5% quantile is 0.77.
- All 19 test environments of a seed share one calibration set. The observed share is therefore an estimate of p_cal, a random conditional quantity, and it is not guaranteed to reach 0.90.
- A Clopper–Pearson interval on "k of 19 environments" with target 0.90 (Section 2.5; PREREGISTRATION §7, RQ2) tests a conditional claim that the method does not make. Under exactly exchangeable environments, a correct E-TOL fails such a test with non-trivial probability. Averaging over 10 seeds re-randomises only the split, not the test year.

**Why it matters.**
- The theoretical selling point ("finite-sample guarantee on the coverage of the new environment itself") is mis-stated.
- The pre-registered RQ2/H2 test does not test the stated guarantee.

**Fix.**
- Rewrite the claim as P(coverage_new ≥ 1 − α) ≥ 1 − δ, marginal over calibration and the new environment.
- Delete "training-conditional", or implement a genuine (δ, γ) version: choose the smallest order statistic k with BinomCDF(k − 1; m, 1 − δ) ≥ 1 − γ, as in Vovk 2013 or Park et al. 2020, and report its width cost.
- Evaluate the marginal guarantee by re-randomising calibration sets (many splits) in development cross-validation, rather than by Clopper–Pearson on one test year.

**New experiment needed:** yes for the PAC variant (cheap). Otherwise text only.

### R03-3 (MAJOR): The "exact finite-sample" guarantee of E-TOL and E-SCP is broken by the implementation

**Location:** src/gxecp/pipeline.py:58 (`M.tune(learner, Xtr, ytr, gtr, seed)` on all training environments), then :147–155 (calibration groups drawn after tuning, `f_p = M.make(learner, params, …)` with the already tuned `params`). Also conformal.py:46–51.

**Evidence.**
- Hyper-parameters are tuned by inner cross-validation over all training environment groups, including the groups later used for calibration. The proper-training model therefore depends on the calibration labels, so the calibration scores are not exchangeable with the test score. The guarantee requires a predictor that is independent of the calibration data.
- Separately, per_env_T and env_pooled_threshold work at the environment level. The calibration split, however, is drawn at the level of site-year groups (2015 MOH1/MOH2 and NEH1/NEH4, which have identical weather).
  - A twin pair therefore contributes two dependent T_j values to the order statistic, and two units of weight to E-SCP.
  - The paper itself states that these pairs are one exchangeable unit (Section 2.1.1).
- For a ridge penalty grid of 8 values, the practical effect is probably small. However, the manuscript says "The guarantee is exact in finite samples" (Section 2.4), and the pre-registration names E-TOL as having an "exact (1−δ, 1−α) per-environment guarantee".

**Fix.**
- Tune inside the proper-training groups only.
- Compute T_j and the pooled weights per group. For a group, use the ⌈(1 − α)n_g⌉-th smallest score pooled over the group, or treat the group as one unit.
- Rerun E-TOL and E-SCP on the development data. Report the release rerun as a deviation (PREREGISTRATION §9).

**New experiment needed:** yes (rerun).

### R03-4 (MAJOR): The headline per-environment results rest on constructions with no guarantee, and the text says the guarantee "carries over"

**Location:**
- Section 2.4 (E-TOL-CV, E-CVplus, CHK-*); Section 3.2 (the SoyNAM claim "consistent with its 90% target").
- Discussion 4.3: "the guarantee carries over unchanged".
- src/gxecp/pipeline_reveal.py:12–13 docstring: "the guarantees of the unrevealed-plot versions carry over".
- Section 4.5.

**Evidence.**
- **E-TOL-CV** (pipeline.py:116–118) mixes two things. Its thresholds come from residuals of five fold models, each trained on about 80% of the environments with hyper-parameters tuned on 100%. Its centre comes from the full model. This is the "jackknife" construction, not jackknife+ or CV+, and it has no finite-sample guarantee. Barber et al. (2021) show that the plain jackknife can under-cover arbitrarily.
- **E-CVplus** (conformal.py:61–72) uses environment-balanced weights inside a weighted CV+ quantile.
  - For K-fold CV+, Barber et al. guarantee only about 1 − 2α minus a term of order √(1/n_fold). With about 13 environments per fold, that bound is vacuous at the environment level.
  - No theorem is given for the environment-weighted version.
- **CHK-E-TOL-CV and CHK-E-CVplus** inherit E-TOL-CV's lack of a guarantee. No split CHK-E-TOL exists.
- On SoyNAM, every split method is infinite (see R03-9). The per-environment evidence on SoyNAM (94%, and 100% for LMM-E-TOL-CV) therefore comes only from constructions without a guarantee.

**Why it matters.** The conclusions ("only the tolerance construction gives a calibrated answer"; "keeps this property" with checks) attribute a guarantee to methods that do not have one.

**Fix.**
- State the guarantee status of every method in Table 1 (exact marginal / approximate / none).
- Either derive a CV+-type tolerance construction (for example, per-environment thresholds computed against fold-model predictions for the test environment, with the 2α-type loss stated), or present E-TOL-CV and CHK-* as heuristics validated empirically.
- Remove "carries over unchanged".

**New experiment needed:** no for the text. Yes if a guaranteed CHK or CV variant is added.

### R03-5 (MAJOR): Method switching in the Abstract and Conclusions. The pre-registered primary comparisons on the locked test year are null or adverse

**Location:** Abstract; Section 4.5; PREREGISTRATION §5 ("Primary proposed configurations: E-CVplus (marginal target) and E-TOL-CV (per-environment target)") and §7.

**Evidence.** The primary method on the primary test (rn_ridge, absolute, E2):
- E-TOL-CV covered **74%** of environments (49–91%). H2 survives only because the upper Clopper–Pearson limit is 0.91, one point above the threshold.
- The pre-registered paired test E-TOL-CV vs LMM-SEP on per-environment coverage gives HL 0.02 [−0.008, 0.067], Holm p = **0.36** (results/statistics.json, `coverage_vs_env_level`).
- Its interval score is **worse** than LMM-SEP (HL 29.8, p_Holm = 0.022).
- E-CVplus vs LMM-SEP coverage: p_Holm = 0.36.

The Abstract instead reports:
- E-TOL (84%; split version, not the primary method) "around the primary ridge predictor";
- E-TOL-CV around LightGBM (100%; secondary learner);
- the post hoc LMM-centred result (95%);
- E-TOL-CV on SoyNAM (94%), where the split version was not computable.

In each context, the variant shown is the most favourable one. The phrase "raised this share to 84%" implies a tested improvement over LMM-SEP (68%) that was never tested and that the pre-registered coverage test did not detect.

**Why it matters.** This is the selective-reporting pattern that pre-registration is meant to prevent. The tabulated numbers are honest, but the summary is not. Real-reviewer pattern E1 (claims must match evidence) applies directly.

**Fix.**
- Lead the Abstract and Conclusions with the pre-registered primary method and tests (E-TOL-CV and E-CVplus vs LMM-SEP on E2 and E3), including the nulls.
- Label E-TOL, LightGBM and LMM-centred results explicitly as secondary or post hoc.
- Do not put post hoc numbers in the Abstract, or put them in a clearly separated sentence.

**New experiment needed:** no.

### R03-6 (MAJOR): Environments are treated as iid in every CI and test, but the test environments share a year shock, a fitted model and a calibration set

**Location:** Section 2.5; all bootstrap CIs, Clopper–Pearson intervals and Wilcoxon tests (scripts/aggregate.py:44–57 and 96–105).

**Evidence.**
- **G2F test.** All 19 environments are from one year. The authors attribute the shortfall to "a shift between the training years and the test year that inflates the errors of all environments of 2017 together" (Section 3.8). That is a shared random effect, so the 19 per-environment outcomes are positively dependent.
  - They also share one fitted model and, per seed, one calibration split.
  - Per-environment coverage is bimodal: 14 environments sit near 1.0 and 5 sit between 0.22 and 0.87 (results/per_env_seed_avg.csv). This is the signature of a common offset.
- **SoyNAM leave-one-environment-out.** Each test environment's model shares 16 of 17 training environments with every other model. The 18 environments come from 3 years (Section 2.1.2).
- Environment-block bootstrap, Clopper–Pearson and the Wilcoxon signed-rank test all assume independent environments. For the "new year" question, the effective replication is one year.

**Why it matters.** All CIs and p-values for E2 are anti-conservative for the population of future years. "Validated on a locked forward test year" amounts to n = 1 at the level that matters for the forward claim.

**Fix.**
- Present E2 explicitly as a single-year case study.
- Add rolling-origin forward validation over several years (train ≤ t, test t + 1). G2F releases for 2018–2023 are public and the authors already cite them.
- Use year-block (two-stage) resampling for the CIs.
- For SoyNAM, report the year structure and resample by year × location.

**New experiment needed:** yes (more test years).

### R03-7 (MAJOR): Power. The failure criteria cannot fail, and rate differences between methods are never tested

**Location:** PREREGISTRATION §8 (H2; Amendment 1 and 2 failure rules); Sections 3.2, 3.5 and 3.6.

**Evidence.**
- With n = 19, the Clopper–Pearson upper limit falls below 0.90 only if at most 13 of 19 environments are covered (≤ 68%). With n = 18, only if at most 12 (≤ 67%).
- If the true per-environment rate were 0.75, H2 would be declared failed with probability 0.33 (n = 19). At 0.80, the probability is 0.16 (exact binomial).
- "The pre-registered failure criterion was not met" therefore carries very little evidential weight. The manuscript partly concedes this ("the evidence for the guarantee is weak").
- Rate comparisons that the text treats as differences (68% vs 84% or 95%; 72% vs 100%; 74% vs 95% with checks) are never tested. The pre-registered paired tests use mean per-environment coverage, a different estimand, and the coverage test for the primary pair was null (R03-5).
- No a priori power or sample-size reasoning is given.

**Fix.**
- Report power curves for H2 at n = 18 and n = 19.
- Test rate differences with an exact McNemar test on the paired per-environment indicators, or with a paired bootstrap of the indicator difference.
- Frame per-environment claims as non-inferiority with a stated margin, or describe them as descriptive.

**New experiment needed:** no (analysis only). More test environments (R03-6) would address the root cause.

### R03-8 (MAJOR): The unit of observation is the entry mean, not the plot, and the Limitations section states the opposite

**Location:** Sections 2.1, 2.4 and 2.5; all "fraction of plots" wording; Section 4.4 ("all intervals were evaluated at the plot level; intervals for entry means across replicates … need a separate calibration").

**Evidence.**
- data/processed/g2f.npz has 7731 records and 7731 unique (genotype, environment) pairs. The loader uses `Ismean.x`, documented in src/gxecp/data/g2f.py:8 as "plot-mean grain yield".
- src/gxecp/data/soynam.py:36 explicitly averages yield per (strain, environ). There are 56042 records and 56042 unique pairs.
- So every analysed record is one entry per environment, a mean over plots or replicates. The Limitations section states the reverse.
- The G2F yield unit is never given ("yield units"; Table 2 says "as distributed"). This blocks agronomic interpretation of widths such as 170 vs 133.

**Why it matters.**
- Residual variance and coverage depend on the number of replicates averaged, which may differ between environments and trials.
- The paper's argument about within-environment heterogeneity (Sections 3.4 and 4.1) may partly reflect differences in replication.

**Fix.**
- Describe the unit correctly ("entry means per environment").
- Report the number of replicates per environment.
- Give the G2F unit (for example, bu/ac or Mg/ha) and convert.
- Correct Limitation 7.
- Consider replicate number as a scale covariate.

**New experiment needed:** no (a sensitivity analysis is optional).

### R03-9 (MAJOR): On SoyNAM, several pre-registered methods are degenerate by design, and the degenerate results are counted as evidence

**Location:** Table 2; Sections 3.2, 3.3, 3.5 and 4.4 (fifth limitation); PREREGISTRATION §8 (H1, H3).

**Evidence.**
- **Split methods.** Leave-one-environment-out on 18 environments leaves 17 training environments. A 30% split gives 5 calibration environments, but the split methods need m ≥ 9 at α = δ = 0.10. E-SCP, E-TOL, E-CQR, all EN-, EW- and EWN- split variants and LMM-E-TOL are therefore +∞ in every environment.
  - This was foreseeable from the design at registration.
  - Under H1 ("fails … if E-CVplus/E-SCP is under-covering"), E-SCP passes trivially with an infinite interval.
- **Weighting.** The minimum-mass bandwidth rule requires a total calibration weight of 2(1 − δ)/δ = 18 (conformal.py:81–90). The SoyNAM training sets contain only 17 environments, so the rule can never be satisfied.
  - The bandwidth falls back to 10× the median distance, giving near-uniform weights.
  - EW-TOL-CV is identical to E-TOL-CV: width 4809.6 vs 4809.6; HL 0.0, p = 1 (statistics.json); permEC p = NaN (secondary_summary.json).
  - The manuscript instead attributes the weakness of the enviromic variants on SoyNAM to farm-level weather coordinates (Section 4.4).
  - The H3 test and the E6 negative control on SoyNAM are uninformative by construction.

**Fix.**
- Report these as design failures: "not estimable", not "coverage 1.00".
- Exclude infinite methods from the H1 decision.
- Correct the explanation for EW on SoyNAM.
- If the analysis is redone, use a calibration fraction or δ that is feasible for m = 17, or use leave-one-environment-out calibration (jackknife+-type) and declare it as a deviation.

**New experiment needed:** optional.

### R03-10 (MAJOR): The mixed-model comparator is too weak for forward prediction: no year variance and no heterogeneous residual variance

**Location:** Section 2.4 (LMM-SEP); src/gxecp/pipeline.py:91–110; src/gxecp/lmm.py.

**Evidence.**
- The LMM has random genotype-PC, PC × EC and environment effects with a single residual variance σ²_e. Its fixed effects are an intercept and 5 EC PCs.
- For prediction into a new year it has no year or location × year variance component. σ²_ENV is pooled over location-years from three years only.
- It also has no environment-specific residual variances, although the paper's own explanation for why LMM-SEP fails individual environments is that "environments with larger residual variance … are under-covered" (Section 4.1).
- The breeding literature the authors cite (Buntaran et al. 2021) uses random-coefficient models with location, year and location × year terms, and heterogeneous variances.
- With three training years, any σ²_year estimate is weak. That weakness is itself the honest model-based answer for forward prediction, and the comparison should show it.

**Why it matters.** The conclusion "the model-based standard error … does not protect individual environments" is drawn against a homoscedastic, year-free specification. This is pattern C2 in REVIEW/real_reviewer_patterns.md (missing G×E-aware parametric intervals).

**Fix.**
- Add LMM-SEP variants with (a) year plus location × year random effects and (b) heterogeneous residual variances, either per environment or as a function of the EC (a "dispersion model"). Predict the variance for a new environment from them.
- Report all of them, whatever the outcome.

**New experiment needed:** yes.

---

## MODERATE

### R03-11 (MODERATE): The per-environment rate is computed on seed-averaged coverage, and secondary analyses use a different definition

- **Location:** scripts/aggregate.py:71–87 (coverage is averaged over seeds, then thresholded at 0.90); secondary_summary.json (the rate is the mean of per-seed rates, for example 0.80 = 15.2/19); Section 3.8 ("80%"); Figure 6 legend.
- **Why it matters.** The guarantee concerns a single realisation, so the event "seed-averaged coverage ≥ 0.90" is not the guaranteed event. The two definitions differ materially:

  | Experiment and method | Seed-averaged coverage, then threshold | Mean of per-seed rates |
  |:--|:--|:--|
  | G2F, CHK-LMM | 0.737 | 0.653 |
  | SoyNAM, LMM-E-TOL-CV | 1.000 | 0.967 |
  | Development, E-TOL | 0.892 | 0.917 |
  | Development, LMM-E-TOL-CV | 0.877 | 0.905 |

- Sections 3.2 to 3.8 mix the two definitions.
- **Fix:** Use one definition throughout. I recommend the mean over seeds of the per-seed indicator rate, since it matches the guarantee. Report the other as a sensitivity analysis. Correct the Figure 6 legend.
- **New experiment needed:** no.

### R03-12 (MODERATE): Test families, unregistered tests, the effect-size CI method and the handling of ties

- The family `vs_lmm_interval_score` (E-TOL-CV/E-CVplus vs LMM-SEP on interval score; aggregate.py:132–133) is not in PREREGISTRATION §7. Yet its result (p = 0.022) is reported in Section 3.2 without being labelled exploratory.
- Holm correction is applied separately within each experiment × learner × target. There is no adjustment across the two primary experiments (E2, E3) to which H1 and H2 refer jointly.
- **HL CIs.** The pre-registration says "Hodges–Lehmann 95% CI", which conventionally means the Wilcoxon-inversion interval. The code uses a percentile bootstrap of the HL statistic with B = 2000.
  - With n = 18–19, this behaves poorly. Example: −37.6 [−117.3, −30.5], where the point estimate sits at the edge of the interval (Section 3.6).
  - Some CIs exclude 0 while the Holm p-value does not (38.4 [12.1, 50.7], p = 0.058) because the CIs are unadjusted. This should be stated.
  - The deviation is not declared.
- `wilcoxon(..., zero_method="wilcox")` drops zero differences. Per-environment coverage has many exact ties at 1.0, so dropping them inflates significance. Use "pratt" or "zsplit", or report both.
- **Fix:** Declare the deviations. Use the Wilcoxon-inversion HL interval. Label the families. Apply Holm (or a gatekeeping procedure) across E2 and E3 for the confirmatory hypotheses.
- **New experiment needed:** no.

### R03-13 (MODERATE): Pre-registered analyses are missing for SoyNAM, and a TODO placeholder remains

- manuscript/build/manuscript.md:131 contains `<!-- TODO: SoyNAM α/δ sensitivity (sens_soynam) -->`.
- E5 (α/δ grid on E3) is incomplete: results/secondary/sens_soynam has 58 of 90 units. E6 on E3 is not reported (and is degenerate; see R03-9).
- PREREGISTRATION §4 lists both experiments for E3. Neither is declared as a deviation.
- **Fix:** Complete and report them, or declare them as deviations.
- **New experiment needed:** yes (already running).

### R03-14 (MODERATE): Frozen-code claim and the access log

- PREREGISTRATION §9: "E2 and E3 are run once with the frozen code at the commit that follows this registration".
- results/test_access_log.csv shows SoyNAM release accesses under about 20 different commits, with src/ changed in between (eebd805, 426d14f). The Deviations list declares these changes as compute-only, and an equivalence test is provided for the ridge path.
- The log has 65 rows, but the manuscript and data_summary.json report 63.
- **Fix:** Record a hash of src/ with each access. Show that every result file was produced by byte-identical src/ (or by declared-equivalent code). Update the count, or freeze it at a stated date.
- **New experiment needed:** no.

### R03-15 (MODERATE): Check-informed intervals: the reveal assumption and a handicapped mixed-model competitor

- Exchangeability requires the k revealed entries to be a uniformly random subset in both training and test environments. pipeline_reveal.py:33–41 does draw them at random.
- The Introduction and Discussion, however, motivate the method with "check varieties" and "early-harvested entries". Checks are fixed, non-random genotypes that appear in training, and early-harvested entries are selected on maturity. The guarantee would not hold for them.
- In small environments, `min(k, n−1)` reveals all but one entry, so the evaluation of the unrevealed entries uses a single record.
- **CHK-LMM** (pipeline_reveal.py:95–99) has two problems:
  - It shrinks the mean of the revealed residuals using only σ²_ENV/(σ²_ENV + σ²_e/k). This ignores the genetic and G×E prediction-error component of those residuals, and their covariance with the target residuals.
  - Its predictive variance therefore omits a term. This handicaps the mixed-model competitor.
- CHK-R-CVplus is a split threshold on row-level out-of-fold residuals, not CV+.
- **Fix:** Restrict the claim to randomly revealed entries. Add a fixed-check scenario (the same k genotypes in every environment) as a robustness test. Derive the CHK-LMM conditional distribution from the full mixed model. Rename CHK-R-CVplus.
- **New experiment needed:** yes for the fixed-check scenario.

### R03-16 (MODERATE): The pre-registered width rule flags every valid interval, not only E-TOL-CV

- By the rule "mean width ≥ 2 × SD of test yield", the limits are 80 for G2F and 2170 for SoyNAM.
- On G2F, LMM-SEP (140), E-CVplus (139), E-SCP (153) and every E-TOL variant exceed 80.
- On SoyNAM, every method with mean coverage ≥ 0.85 exceeds 2170, including R-CVplus (3462) and LMM-SEP (4119).
- Section 4.4 mentions the rule only for E-TOL-CV.
- **Fix:** State that, by the pre-registered rule, no method gives informative absolute-yield intervals on either dataset. This reinforces R03-1.
- **New experiment needed:** no.

---

## MINOR (at most 10)

1. "Holm-adjusted p = 0.0000" (Section 3.1). Report p < 0.001. The exact Wilcoxon minimum for n = 19 is 3.8 × 10⁻⁶ before adjustment.
2. Abstract: "covered only 63–67% of the plots". These are means of per-environment coverage, not pooled plot coverage (`coverage_pooled` is computed but never reported). Reword.
3. Figure 6 legend: "share … averaged over seeds, as in the tables" does not match the table definition (R03-11).
4. The pre-registration says "effect size = median paired difference", but the HL pseudo-median is reported. Both are in statistics.json; say which one is used.
5. Section 2.4: "requires m ≥ ⌈1/δ⌉ − 1" is correct for E-TOL. Also give the analogous condition for E-SCP (m ≥ ⌈1/α⌉ − 1). It is the reason the SoyNAM E-SCP is infinite.
6. Section 2.4 cites the Dunn et al. pooled-CDF result for E-SCP. Say that validity holds for coverage averaged within the new environment (environment-weighted), which is the estimand in Table 2. My check of the pooled weighting (`env_pooled_threshold`) confirms that it is valid for that estimand under exchangeable environments.
7. Report the REML convergence rate. All fits converged according to point_accuracy.csv; saying so would reassure readers.
8. Section 3.4 SoyNAM: "RMSE 1108 and 1108", "0.977 and 0.977". Say that the two predictors are numerically almost identical because the penalty sits at the grid boundary, and do not present them as two predictors.
9. Data availability: the repository URL and DOI placeholders must be filled in before submission.
10. Table 1: add a column giving the guarantee status of each method (R03-4).

---

## Checks that passed

- **E-SCP pooled weighting.** Each calibration environment has total weight 1 and the test environment has weight 1 at +∞. This is valid for expected within-environment coverage under exchangeable environments: replacing F_new by a point mass at +∞ only raises the quantile, and E[F_new(q*)] = E[mean_j F_j(q*)] ≥ 1 − α. The implementation (conformal.py:23–43) matches the Methods.
- **E-TOL order statistics.** The code (`ceil((1−α)n_j)`, `ceil((1−δ)(m+1))` through `weighted_upper_quantile` with test weight 1) and the evaluation (`cov ≥ 1−α−1e−12`, inclusive bounds) agree with the equation in Section 2.4.
- **LMM-SEP formula.** The code (BLUP ± z√(PEV + σ²_ENV + σ²_e), PEV from the inverse of the full Henderson mixed-model equations including the fixed effects; lmm.py:269–281) matches the Methods.
- **Amendment timing.** Amendment 1 was committed (9faa2b0, 08:41:07) 25 s before the first G2F release access (08:41:32). Amendment 2 (ec85c43, 21:34) came after the first SoyNAM access (21:26:57) and before any SoyNAM fold could have finished, which is consistent with its statement. G2F E13 is correctly labelled post hoc.
- **Honest negatives.** H1 failure on SoyNAM, the H3 null and the Amendment 2 failure are all reported.

### Spot checks of reported numbers (all matched results/*.json)

| Claim | File value |
|:--|:--|
| R-SCP G2F 0.63 (0.49–0.76) | 0.634 [0.49, 0.76] |
| LMM-SEP 0.88 (0.79–0.95), 68% (43–87) | 0.881 [0.79, 0.95], 0.684 [0.43, 0.87] |
| E-TOL 84% (60–97), width 175 | 0.842 [0.60, 0.97], 175.4 |
| E-TOL-CV 74% (49–91), width 170 | 0.737 [0.49, 0.91], 170.3 |
| E-CVplus vs R-CVplus HL 0.18 (0.12–0.26) | 0.183 [0.124, 0.265] |
| E-TOL-CV vs LMM-SEP interval score 29.8 (14.5–40.2), p = 0.022 | 29.798 [14.526, 40.229], 0.0217 |
| SoyNAM E-TOL-CV 94% (73–100), min 0.89 | 0.944 [0.73, 1.00], 0.89 |
| LMM-E-TOL-CV G2F 95% (74–100); vs SEP 0.07 (0.03–0.13), p = 0.001 | 0.947; 0.065 [0.027, 0.134], 0.0013 |
| SoyNAM LMM-E-TOL-CV vs SEP interval score 2802 (1464–3248) | 2802.25 [1463.95, 3248.30] |
| CHK-E-TOL-CV k = 5 G2F 95%, width 170 → 133; interval score −37.6 (−117.3, −30.5) | 0.947, 132.7; −37.598 [−117.34, −30.49] |
| Enviromic, development: −8.3 / −4.7 / −14.3 | −8.333 / −4.732 / −14.330 |
| LightGBM E-CVplus interval score 161.7 vs LMM 175.6; −2.8 (−25.3 to 11.3), p = 0.829 | identical |
| δ = 0.05 G2F E-TOL-CV 79%; α = 0.05 LMM 79%, E-TOL-CV 80% | 0.789; 0.789; 0.800 (per-seed-mean definition; see R03-11) |

### Reproducing R03-1 (run with `python -I`, reads only data/processed)

```python
import numpy as np, math
def tol(T, d=0.1):
    T = np.sort(T); k = math.ceil((1 - d) * (len(T) + 1)); return T[k-1] if k <= len(T) else np.inf
d = np.load('data/processed/g2f.npz', allow_pickle=True); y, e, yr = d['y'].astype(float), d['e_idx'], d['year']
tr = np.unique(e[yr < 2017]); te = np.unique(e[yr == 2017]); mean = {u: y[e == u].mean() for u in tr}
mu = np.mean(list(mean.values())); T = []
for j in tr:
    mj = np.mean([mean[u] for u in tr if u != j]); s = np.sort(np.abs(y[e == j] - mj)); T.append(s[math.ceil(.9*len(s)) - 1])
thr = tol(np.array(T)); cov = np.array([np.mean(np.abs(y[e == t] - mu) <= thr) for t in te])
print(cov.mean(), (cov >= .9).mean(), 2*thr)   # 0.962, 0.895, 181.1
# SoyNAM: the same, leave-one-environment-out (the centre and T_j exclude the test environment) -> 0.980, 1.000, 4693
```

---

## Why there are this many issues

There are 1 FATAL, 9 MAJOR and 6 MODERATE issues. The engineering and pre-registration are better than average, and the numbers are reproducible. The problems lie in four places:
- the inferential framing (the type of guarantee, iid environments, power);
- a missing no-skill baseline that changes the interpretation of every absolute-yield result;
- a comparator that is weaker than standard practice;
- selective emphasis in the Abstract.

## Scores (1–10)

| Criterion | Score |
|:--|:--|
| Novelty | 5 |
| Rigour | 3 |
| Statistics | 3 |
| Reproducibility | 7 |
| Clarity | 6 |
| Journal fit | 6 |

**Recommendation: Reject** (resubmission encouraged after R03-1 to R03-10 are addressed).
