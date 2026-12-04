# Review R04: ML methodologist and code auditor (group D)

**Role.** I audited `src/gxecp/` (conformal.py, pipeline.py, pipeline_reveal.py, pipeline_lmmbase.py, models.py, lmm.py, features.py, evaluation.py, analyses.py), `run_all.py`, `scripts/aggregate.py` and `scripts/run_secondary.py`. I checked them against Sections 2.3-2.5 and the claims in Sections 3-4 of `manuscript/build/manuscript.md`. Line numbers are those of the current working tree.

**What the paper claims.** Row-level conformal intervals and Gaussian intervals under-cover yield in untested environments. Environment-level conformal calibration fixes the marginal shortfall, and a tolerance construction (E-TOL, E-TOL-CV) bounds the probability that the new environment itself is under-covered, at the cost of wider intervals. Revealing k random entries of the new trial ("check-informed") narrows the intervals. The paper states that this check-informed version keeps the guarantee and is provably invariant to an arbitrary common shift of the new environment (Amendment 3).

## Summary verdict
The core conformal helpers are correct: the weighted quantile, the ⌈(1-δ)(m+1)⌉ order statistic, and the requirement of m ≥ 9 environments for δ = 0.1 all match the text. Environment grouping and EC standardisation are done inside each outer split. I found no use of test environments in tuning, early stopping or scaling. Unit fold 0 reproduced bit-for-bit (see R08).

The problems lie in what the code is said to guarantee:
- The theoretical claims attached to the check-informed method, which is the paper's main new element after Amendment 3, rest on a guarantee that the implemented estimator does not have.
- The "pre-registered" simulation that supports those claims is an algebraic identity.
- Several method names and the tuning claims in Methods do not match the code.

## Issues

### R04-1 MAJOR: The check-informed "guarantee carries over unchanged" claim is false for the implemented estimator
- **Location:** Methods 2.4 (Check-informed; Amendment 3, "if the per-environment tolerance guarantee of CHK-E-TOL-CV holds..."); Discussion 4.3 ("so the guarantee carries over unchanged"; "its per-environment guarantee extends ..."); `src/gxecp/pipeline_reveal.py:12-13` (docstring), `:66-71`, `:95`, `:100`.
- **Evidence:**
  - Calibration scores come from environment-out-of-fold residuals of 5 fold models, each trained on about 80% of the training environments (`r_tr = ytr - oof`, line 71). The offset and test scores use the full-data model (`b_te = offsets(yte - yhat, ...)`, line 100). So calibration and test scores come from different predictors and are not exchangeable.
  - The paper's own Methods says that E-TOL-CV "trades the exact guarantee for more calibration environments".
  - No split version of CHK-E-TOL exists in the code. The Amendment 3 "proposition" is therefore conditional on a guarantee that the evaluated method does not have, and Discussion 4.3 turns it into an unconditional statement.
- **Why it matters:** After Amendment 3 this is the paper's main claim of novelty. As written, it overstates what has been proved.
- **Fix:** Implement CHK-E-TOL as a split method: one proper-set model, calibration-environment scores and test scores all from that model. Only that version carries the finite-sample statement. Report it next to CHK-E-TOL-CV, and reword Section 4.3 and the Abstract so that the CV version is described as approximate.
- **Needs new experiment:** yes.

### R04-2 MAJOR: The E15 "shift-invariance" simulation is a tautology, and it is post hoc, not pre-registered as the manuscript implies
- **Location:** Methods 2.4 (Amendment 3, "pre-registered simulation"); Results 3.6, last paragraph; Discussion 4.3 ("the development-fold simulation confirmed ..."); `src/gxecp/pipeline_reveal.py:88-100`; `results/secondary/shift_dev_summary.json`; `experiments/PREREGISTRATION.md:162-174`.
- **Evidence:**
  - The shift is added to the test yields after every model is fitted (`yte = yte0 + m*sqrt(s2env)`, line 89).
  - The offset `b_te = mean(yte - yhat)` over the revealed rows absorbs the shift exactly.
  - As a result, every CHK-* metric is identical to machine precision at m = 0, 0.5, 1 and 2. For CHK-E-TOL-CV, env_guarantee_rate = 0.909047619047619 at all four shifts, and coverage_env_mean = 0.9613064432130038 at all four.
  - The pre-registration itself lists "CHK-E-TOL-CV identical across m" as the expectation and a change as an "implementation error". So the experiment can only confirm arithmetic.
  - Amendment 3 was written after the locked 2017 results were known: its trigger text says the guarantee "breaks under a year shift (G2F 2017), while check-informed intervals did not". The manuscript nevertheless uses E15 to "explain" the test-year behaviour.
- **Why it matters:**
  - A real year shift is not an additive constant common to all plots. It includes G×year interaction, a change of residual scale between years, and a non-random choice of the revealed entries.
  - The simulation tests none of these.
  - Presenting an identity as empirical confirmation, and as pre-registered, misleads readers about the strength of the evidence.
- **Fix:**
  - Label E15 as post hoc, or as a check of the implementation.
  - Replace it with a real out-of-year test: leave-one-year-out within 2014-2016 (three forward/backward year splits), for CHK-E-TOL-CV against E-TOL-CV.
  - Alternatively, use a non-trivial simulation that adds multiplicative scale shifts and genotype-specific (G×year) shifts.
  - Drop the novelty sentence "this conversion ... has not been described" unless it is backed by a non-trivial result.
- **Needs new experiment:** yes.

### R04-3 MAJOR: The reveal is uniformly random in code but motivated as "checks" or "early-harvested entries"
- **Location:** Introduction paragraph 4 ("check varieties and early-harvested entries often provide a few yields"); Discussion 4.3 ("a handful of early-harvested checks, which most programmes already grow"); `src/gxecp/pipeline_reveal.py:33-41` (`reveal_mask`: `rng.choice(idx, kk, replace=False)` per environment); docstring line 3, "chosen at random among the trial's entries".
- **Evidence:**
  - The exchangeability argument requires the same random reveal rule in calibration and test environments.
  - Check varieties are fixed, non-random genotypes, often not among the candidates.
  - Early-harvested entries are selected by maturity, which is correlated with yield. A maturity-selected offset is therefore biased.
  - The paper never evaluates a fixed-check or maturity-based reveal.
- **Why it matters:** The practical recommendation in Section 4.3 is made for a scenario the code does not simulate, and the guarantee argument does not cover it.
- **Fix:** Add a reveal arm in which the same k hybrids, for example the most widely tested hybrids or the commercial checks present in G2F, are revealed in every environment that contains them. Optionally add an arm that reveals the earliest-maturing entries. Alternatively, restrict the claim to randomly sampled entries.
- **Needs new experiment:** yes.

### R04-4 MAJOR: The LMM-SEP baseline is a homoscedastic, single-variance model, yet the text calls it "correctly specified"
- **Location:** Methods 2.4 ("This is the standard error of prediction a breeder would obtain from a correctly specified mixed model"); `src/gxecp/lmm.py:3-9`; `src/gxecp/pipeline.py:91-105`.
- **Evidence:**
  - The model has one residual variance s2e shared by all environments, an iid environment effect, and 100 genotype PCs rather than the full G kernel. Only 5 EC PCs enter as fixed effects.
  - The REML estimates show that the environment effect dominates: 2017 forward run, s2ENV = 985 and s2e = 579, against s2G = 2.5 and s2GE = 2.7 per coefficient (`results/runs/release_g2f_forward/*/seed_0/log.txt`).
  - The paper's central per-environment finding is that the spread within environments varies between environments (Section 3.4: "The residual within-environment spread therefore also varies between environments"). That is exactly what a heterogeneous-residual-variance model, or a factor-analytic MET model (the standard choice in ASReml practice), is built to handle. Neither is included.
  - The real-reviewer patterns checklist C2 asks for "a Gaussian interval with an added G×E variance component, such as factor-analytic".
- **Why it matters:** The claim that conformal tolerance calibration "protects individual environments" while the mixed model does not may be an artefact of a weak model-based competitor.
- **Fix:** Add an LMM with environment-specific residual variances, predicted for a new environment from its EC (an EC-linked heterogeneous variance), and if feasible an FA(1-2) model. At minimum, delete "correctly specified" and describe the LMM's limitations.
- **Needs new experiment:** yes.

### R04-5 MODERATE: "CHK-E-CVplus" and "CHK-R-CVplus" are not CV+
- **Location:** Methods 2.4 (Check-informed, "CHK-E-CVplus"); Figure 5; `src/gxecp/pipeline_reveal.py:96-99`, `:105-107`.
- **Evidence:**
  - CHK-E-CVplus is `yhat + bt ± env_pooled_threshold(s, ...)`: a single pooled quantile of out-of-fold scores around the full-model prediction. It has none of the CV+ structure, in which fold-model test predictions are combined with residual quantiles.
  - CHK-R-CVplus uses `split_conformal_threshold` (line 99) on row-out-of-fold residuals.
  - By contrast, E-CVplus in `pipeline.py:113` is a real CV+.
- **Why it matters:** Readers will attribute the CV+ theory (1-2α guarantee, Barber et al. 2021) to these methods. They also cannot compare CHK-E-CVplus directly with E-CVplus.
- **Fix:** Rename them (for example CHK-E-POOL-CV and CHK-R-POOL-CV), or implement true CV+ with fold-specific offsets.
- **Needs new experiment:** no.

### R04-6 MODERATE: Calibration environments are used to tune the predictor of the "exact" split methods
- **Location:** Methods 2.4 ("If environments are exchangeable and the predictor is fixed ... The guarantee is exact in finite samples"); `src/gxecp/pipeline.py:58` (`M.tune(learner, Xtr, ytr, gtr, seed)` on all training environments) and `:147-155` (the proper/calibration split is drawn after tuning and the tuned `params` are reused); the same pattern appears in `src/gxecp/analyses.py:31`.
- **Evidence:** The ridge penalty or the LightGBM configuration is selected by CV that includes the calibration environments. The predictor is therefore not independent of the calibration scores.
- **Why it matters:** The selection effect is probably small, since there are only 8 configurations. But the abstract's 84% "exact finite-sample" headline (E-TOL) is formally invalid as implemented, and a methods paper should not ship a leak of the kind it warns against.
- **Fix:** Tune inside the proper set only (`M.tune(learner, Xtr[prop], ...)`), then rerun E-TOL and E-SCP for G2F 2017 and development. Alternatively, state the caveat explicitly.
- **Needs new experiment:** yes (cheap; G2F forward takes about 30 s per seed).

### R04-7 MODERATE: The quantile-boosting baselines are not tuned, contradicting Methods 2.3
- **Location:** Methods 2.3 ("Hyper-parameters were tuned ... with a budget of eight configurations per predictor"); `src/gxecp/models.py:1-2` ("same budget for every learner"); `src/gxecp/pipeline.py:195` (fixed `qp = dict(num_leaves=15, learning_rate=0.05, n_estimators=300, min_child_samples=20)` for QGBM, R-CQR and E-CQR).
- **Evidence:** QGBM, R-CQR and E-CQR use a single fixed configuration and the tree design. QGBM is reported as the worst-covering method (0.58 on G2F 2017).
- **Why it matters:** This is baseline fairness, real-reviewer pattern C1.
- **Fix:** Tune the quantile learners with the same environment-grouped CV and pinball loss, or state in Methods and Table S2 that they are untuned.
- **Needs new experiment:** yes (small).

### R04-8 MODERATE: The per-environment "guarantee rate" and its CI do not estimate the quantity that the theorem bounds
- **Location:** Methods 2.5 ("Per-environment values were first averaged over seeds ... exact Clopper-Pearson interval"); `scripts/aggregate.py:71-75` (coverage averaged over seeds) and `:82-87` (threshold applied after averaging; `clopper_pearson(k, n)` with n = 19).
- **Evidence:**
  - The theorem is about a single calibration draw: P(T_new ≤ threshold) ≥ 1-δ.
  - Averaging coverage over the 10 seeds before applying the 0.90 threshold changes the estimand. My recomputation from `results/raw_results.csv` (G2F 2017, rn_ridge) gives the per-(env, seed) rate against the reported seed-averaged rate:
    - E-TOL: 0.832 vs 0.842
    - E-SCP: 0.684 vs 0.632
    - E-TOL-CV: 0.742 vs 0.737
  - Clopper-Pearson assumes 19 independent Bernoulli trials. But within a seed all 19 environments share one threshold, and all belong to one year with a common shift. The paper itself (Section 3.8) says this shift drives the shortfall, so the CI is anti-conservative.
- **Why it matters:** The pre-registered H2 decision ("upper limit below 0.90 not met") depends on this CI.
- **Fix:** Report the per-draw rate pooled over env × seed. Give a CI from a two-level bootstrap (environments, then seeds), and state the dependence induced by the shared threshold.
- **Needs new experiment:** no (re-aggregation only).

### R04-9 MODERATE: The weighted variants are described as weighted conformal prediction, but the weights are not likelihood ratios, and the bandwidth rule uses δ for the marginal (SCP) variants
- **Location:** Methods 2.4 (Enviromic variants); `src/gxecp/conformal.py:15-16`, `:76-90`; `src/gxecp/pipeline.py:136`, `:173-177`.
- **Evidence:**
  - Gaussian similarity weights with the test environment's weight set to 1 carry no coverage guarantee under Tibshirani et al. (2019). The code docstring says so ("approximate here"); the manuscript does not.
  - `min_mass_bandwidth` requires a total weight of 2(1-δ)/δ even for EW-SCP and EWN-SCP, whose level is 1-α.
- **Why it matters:** These are pre-registered null results (H3). They are fine as negative findings, but the method description should not imply validity.
- **Fix:** One sentence in Methods stating that the weighted variants are heuristic, and use α in the bandwidth rule for the SCP variants (or document the choice).
- **Needs new experiment:** no.

## MINOR
- R04-10 MINOR: Calibration units for E-SCP and E-TOL are environments, not the site-year groups used for splitting. The duplicate-weather 2015 trial pairs therefore count as two exchangeable units (`pipeline.py:152-155`; `conformal.py:40-57`).
- R04-11 MINOR: "Plot" is used throughout, but the response is `Ismean.x`, a hybrid × environment record mean (`data/DATASETS.md:13`), so coverage is of entry means, not plots. The G2F unit (bu/ac) is still unverified.
- R04-12 MINOR: The centred target subtracts the test environment's own observed mean (`pipeline.py:49-52`), an oracle quantity that is unavailable before harvest. Say so wherever centred-yield intervals are recommended for ranking.
- R04-13 MINOR: Release runs are described as "frozen code", but the 23 `release_soynam_loeo` accesses span 23 commits. `src/gxecp/models.py` (ridge-path tuning, thread count) and `run_all.py` changed between the first and last access (`results/test_access_log.csv`; `git diff eb31e20 9716cae -- src`). `tests/test_ridge_path.py` checks that the changes are numerically neutral, but this should be disclosed.
- R04-14 MINOR: No unit tests cover `pipeline_reveal.py`, `pipeline_lmmbase.py`, the CV variants, or the coverage of E-TOL-CV. `tests/` covers only the conformal helpers.
- R04-15 MINOR: In `pipeline.py:138`, `thr_n` does not depend on the test environment but is recomputed inside the loop. This is cosmetic only.
- R04-16 MINOR: The infinite intervals of E-SCP and E-TOL on SoyNAM are counted as "Env. rate 1.00 [0.81, 1.00]" in Table 2 (`tables/table2_main.csv`). Show them as "n/a (∞)" rather than as coverage.

## Checks that passed (code against paper)
- Order statistics, ⌈(1-α)n_j⌉ and ⌈(1-δ)(m+1)⌉, and the finiteness condition m ≥ ⌈1/δ⌉-1 (`conformal.py:23-57`) match Methods.
- The E-SCP pooled-CDF weights match Methods (each environment has total weight 1, and the test environment has weight 1 at +∞).
- ECScaler and the EC PCA are fitted on training environments only (`pipeline.py:44`). The scale model is fitted without the fold environments (`:125-127`). Tuning uses environment-grouped inner folds of the training environments (`models.py:99-120`). No early stopping is used. No test labels enter tuning, calibration or scaling, except the oracle centring noted in R04-12.
- SoyNAM split methods: round(0.3 × 17) = 5 calibration environments, fewer than 9, so the intervals are infinite. This matches the text.

## Real-reviewer patterns
- B1/B2 (leakage): pass, except R04-6.
- C1 (baseline tuning): fail (R04-7).
- C2 (FA / G×E variance baseline): fail (R04-4).
- D (statistics, CIs for environment rates): partly (R04-8).
- A4 (scope of guarantee claims): fail (R04-1, R04-2).

## Scores (1-10)
| Novelty | Rigour | Statistics | Reproducibility | Clarity | Journal fit |
|---|---|---|---|---|---|
| 3 | 5 | 5 | 8 | 6 | 7 |

## Recommendation
**Major revision.** It borders on Reject because the main novelty claim (R04-1, R04-2) does not survive the code audit. The empirical comparison of row-level and environment-level calibration is sound and reproducible.
