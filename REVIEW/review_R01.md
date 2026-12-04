# Review R01: Domain expert (plant breeding, genomic prediction, G×E)

Reviewer group: B. Role: R1, domain expert. Scope: significance, correctness of domain claims (G2F, SoyNAM, CV0/CV00, GBLUP/reaction norms, enviromics), and whether the results matter to breeders.

## Summary of the paper's claim
The paper evaluates prediction intervals for yield of tested genotypes in untested environments (CV0). It uses 84 G2F maize environments, with 2017 as a locked forward test year of 19 environments, and 18 SoyNAM soybean environments evaluated leave-one-environment-out. It argues that row-level conformal and independent-residual Bayesian intervals under-cover badly. Environment-level calibration, in particular a "tolerance" threshold E-TOL / E-TOL-CV, protects individual environments better than the REML standard error of prediction (LMM-SEP). Revealing k = 5 entries of the new trial narrows the intervals, and enviromic weighting does not help.

## Issues

### R01-1 MAJOR: The primary target is the one breeders do not decide on, and the recommended intervals are uninformative by the authors' own rule
- **Location:** Abstract; Sections 3.2, 3.8 and 4.4 (fourth limitation); Table 2.
- **Evidence:**
  - All primary analyses use absolute yield.
  - On the G2F test year, E-TOL-CV has a mean width of 170.3 and E-TOL 175.4 (Table 2). The pre-registered "uninformative" threshold is 80.2 (results/data_summary.json, `width_rule_absolute`), and mean yield is about 141 (data/DATASETS.md l.13). A width of 170 around a mean of 141 spans roughly 55–225 units.
  - On SoyNAM, E-TOL-CV is 4,810 kg ha⁻¹ wide against a rule of 2,170. That is about ±2.4 t ha⁻¹ for a crop yielding about 3 t ha⁻¹.
  - Section 3.8's own decision analysis finds that no hybrid had an E-TOL-CV or E-CVplus lower bound above its environment's median prediction. LMM-SEP selected 3.4% of entries, with 33% precision.
- **Why it matters:**
  - Selection decisions in a new environment depend on rank and contrasts among entries (within-environment or relative-to-check performance). The environment main effect drops out of them.
  - The paper's headline method is therefore wide enough to be useless for the decision that motivates the Introduction ("whether a hybrid's predicted advantage is large enough to act on").
  - The "trial-level risk assessment" use proposed in 4.4 is asserted, not demonstrated.
- **Exact fix:**
  1. Make within-environment (centred) yield, and/or intervals for contrasts (entry minus check, entry minus trial mean), the primary target.
  2. Report widths in t ha⁻¹ and as a fraction of the within-trial genetic SD.
  3. Show one concrete decision for which the intervals change an action, or drop the motivation.
  4. If absolute yield stays primary, give a worked use case (e.g., expected revenue risk of a trial) that needs an absolute interval.
- **Needs new experiment:** yes (centred/contrast analyses become primary; decision analysis rerun).

### R01-2 MAJOR: On SoyNAM the "genomic" predictor carries almost no genomic signal, so the external dataset does not test intervals for genomic prediction
- **Location:** Sections 2.3, 3.4 and 4.4 (sixth limitation); results/grid_edge.json; results/point_accuracy.csv.
- **Evidence:**
  - The ridge penalty hit the grid maximum (1e6) in **90 of 90** folds for both rn_ridge and main_ridge on absolute yield (grid_edge.json).
  - Mean within-environment correlation is 0.084 (rn_ridge) and 0.098 (LMM).
  - RMSE is 1,108 (ridge) and 1,215 (LMM), against a test-yield SD of 1,085 (data_summary.json). Both predictors are no better than predicting the overall mean.
  - Published SoyNAM genomic prediction (e.g., Xavier et al. 2016, already in the authors' citation network via the SoyNAM package) reports clearly non-trivial predictive ability. Please check and quote the exact values.
  - A likely cause is design: genotypes are reduced to the first 100 PCs (Section 2.3). In a 39-family NAM panel of 5,143 RILs, the leading PCs mostly encode family membership and discard within-family Mendelian sampling, which is where most selection happens. The frozen grid also stops at 1e6.
- **Why it matters:**
  - SoyNAM is presented as the confirmatory, external dataset (Amendment 2), yet it evaluates intervals around an essentially constant predictor.
  - "New genotypes did not degrade the intervals" (CV00, 3.8) is then uninformative, as the text half-admits.
  - The SoyNAM conclusions say nothing about genomic prediction.
- **Exact fix:**
  1. Use a full genomic relationship kernel (GBLUP) or many more PCs, and extend the penalty grid.
  2. Demonstrate within-environment predictive ability comparable to the literature, then rerun E3/E11/E14 as a reported deviation.
  3. Otherwise, re-label SoyNAM as an "environment-mean predictor" stress test and remove it from any genomic-prediction claim.
- **Needs new experiment:** yes.

### R01-3 MAJOR: The data are entry means, not plots; the units are unverified; trial design and heritability are not reported
- **Location:** Throughout ("plots"); Section 2.1; Section 4.4 final limitation; Abstract ("yield units").
- **Evidence:**
  - G2F trait: `Ismean.x`, "record mean grain yield" (data/DATASETS.md l.13).
  - SoyNAM: duplicated (strain, environment) records are averaged (src/gxecp/data/soynam.py l.36).
  - Every coverage figure is therefore a coverage of entry means. Yet the manuscript speaks of plots throughout, and its last limitation states that "all intervals were evaluated at the plot level; intervals for entry means across replicates … need a separate calibration". That statement is factually inverted.
  - The G2F unit is marked "matches bushels per acre — UNVERIFIED" in DATASETS.md l.14, and the abstract reports "170 to 133 yield units".
  - Replication, experimental design and environment-level heritability are not reported, although low-h² environments drive the per-environment under-coverage the paper studies (pattern B6).
  - The G2F subset (7,731 records, 707 hybrids, 5–200 hybrids per environment) is a small fraction of the G2F 2014–2017 trials, and the selection is not justified (pattern F3).
- **Why it matters:**
  - Frontiers reviewers will reject a yield paper whose unit is unknown.
  - Means and plots have different noise, so the interpretation of σ²_e, coverage and width depends on this.
- **Exact fix:**
  1. Replace "plot" with "entry mean (hybrid-by-environment record)".
  2. Verify the unit against Sarzaeim et al. (2022) and convert to t ha⁻¹.
  3. Report reps per environment, per-environment error variance and h², and how the 84 environments and 707 hybrids were selected from G2F.
  4. Delete or correct the final limitation.
- **Needs new experiment:** no (descriptive additions only).

### R01-4 MAJOR: The mixed-model comparator is not what a MET analyst would fit, and the per-environment comparison is between methods with different targets
- **Location:** Sections 2.4 (LMM-SEP: "the standard error of prediction a breeder would obtain from a correctly specified mixed model"), 3.2 and 4.1; src/gxecp/lmm.py l.3–9.
- **Evidence:**
  - The LMM has a single homoscedastic residual, `e ~ N(0, s2_e I)` (lmm.py l.3).
  - It has no residual genotype×environment term beyond PC×EC, no year component for forward-year prediction, and an identity covariance on 100 PCs.
  - Standard MET practice uses heterogeneous environment-specific error variances and factor-analytic G×E (Smith, Cullis and co-workers). Buntaran et al. (2021), whom the authors cite, include year and location variance components for new-environment SEPs.
  - With a single σ²_e, LMM-SEP *must* under-cover high-variance environments. Its per-environment rate of 68% follows from the misspecification, not from a limitation of model-based intervals.
  - LMM-SEP targets marginal 90% coverage, while E-TOL targets P(environment coverage ≥ 0.9) ≥ 0.9. Comparing them on the latter metric is apples to oranges.
  - A parametric tolerance analogue is easy to build: under an LMM with random environment-specific residual variances, choose the half-width so that the predictive probability of environment coverage ≥ 1−α is ≥ 1−δ. It is missing.
- **Why it matters:**
  - The paper's practical message, "the mixed model does not protect individual environments; only the tolerance construction gives a calibrated answer" (4.1, 4.5), is not supported until a properly specified model-based competitor with the same target is beaten.
- **Exact fix:**
  1. Add an LMM with heterogeneous (random) environment-specific residual variances and a year variance component.
  2. Add a model-based tolerance interval with the same (α, δ) target.
  3. Compare per-environment rate and interval score.
  4. Remove "correctly specified".
- **Needs new experiment:** yes.

### R01-5 MAJOR: The headline per-environment result depends on variant choice and one environment, and the best environment-level method is ignored
- **Location:** Abstract; Sections 3.2 and 4.1; Table 2; pre-registration §5 ("Primary proposed configurations: E-CVplus … and E-TOL-CV").
- **Evidence:**
  - The pre-registered primary, E-TOL-CV, reached 74% (14/19) on G2F, against 68% (13/19) for LMM-SEP. The difference is one environment.
  - The abstract instead leads with split E-TOL (84%) for the ridge predictor. It then switches to E-TOL-CV for LightGBM (100%) and the post hoc LMM centre (95%).
  - Environment-level CQR (E-CQR) reached a G2F per-environment rate of **0.95 [0.74, 1.00]**, minimum coverage 0.75 and interval score 187.4. This is better on every per-environment metric than E-TOL (0.84, 0.57, 212.6) and E-TOL-CV (0.74, 0.22, 229.4). Yet E-CQR is not mentioned anywhere in Results or Discussion; a grep of 03_results.md and 04_discussion.md for "E-CQR" returns nothing.
- **Why it matters:**
  - A marginal environment-level method beats the tolerance construction on the per-environment target in the primary test.
  - This contradicts "only the tolerance construction gives a calibrated answer" (4.1) and suggests that adaptivity (quantile regression) matters more than the order-statistic rule.
- **Exact fix:**
  1. Report the pre-registered primary (E-TOL-CV) in the abstract.
  2. Discuss E-CQR explicitly and explain why it was not favoured. Note that it is infinite on SoyNAM.
  3. Temper the "only" claims.
- **Needs new experiment:** no.

### R01-6 MODERATE: The check-informed scenario assumes the revealed entries are a random sample of the trial
- **Location:** Sections 2.4 (Amendment 1), 3.6 and 4.3.
- **Evidence:**
  - The reveal is a random draw of k entries, applied identically in every environment.
  - The Discussion motivates it by "check varieties and early-harvested entries".
  - Commercial checks are a fixed, non-random set of genotypes, usually also present in training. Early-harvested entries are systematically early-maturing and therefore lower-yielding in most environments.
  - Both break the exchangeability of revealed and unrevealed entries and bias the offset estimate.
  - In sparse testing, the shared entries are modelled as genotype effects by the LMM itself (full model refit with the k records), which is a stronger competitor than CHK-LMM's residual shrinkage.
- **Why it matters:** The claimed practical gain (170 → 133) may not transfer to how the scenario is motivated.
- **Exact fix:**
  1. Add a reveal rule that uses a fixed check set (e.g., the most frequently tested hybrids) and one that reveals the earliest-maturity entries.
  2. Add a full LMM refit that includes the k records.
- **Needs new experiment:** yes.

### R01-7 MODERATE: The year-shift explanation rests on one test year and is not tested
- **Location:** Sections 3.1, 3.8 and 4.4.
- **Evidence:**
  - The 2017 shortfall is attributed to "a shift between years … the likely cause", but no estimate of the 2017 mean residual relative to development-year residuals is given.
  - Only one forward year exists.
  - SoyNAM leave-one-environment-out keeps same-year environments in training, so it does not test new years at all. This is a different prediction problem from G2F, which blurs the "external replication" claim.
- **Why it matters:** "New year" conclusions are based on a single year.
- **Exact fix:**
  1. Report the mean environment offset per test year.
  2. Add leave-one-year-out over G2F 2014–2017 and over SoyNAM 2011–2013 as secondary analyses.
  3. Ideally add later public G2F years (2018–2023).
- **Needs new experiment:** yes.

### R01-8 MODERATE: No quantitative-genetic interpretation (pattern A3/E5)
- **Location:** Sections 3 and 4.
- **Evidence:**
  - results/point_accuracy.csv contains REML components for the G2F test fit: σ²_ENV ≈ 985, σ²_e ≈ 579 and per-PC σ²_G ≈ 2.5, σ²_GE ≈ 2.7. On SoyNAM, σ²_ENV ≈ 8.2e5 and σ²_e ≈ 4.5e5.
  - None of these is reported, translated into genomic heritability or a G×E share, or related to width.
  - The Introduction cites Rogers et al. (2021) for large G×E, but the reader cannot see whether these data agree.
- **Why it matters:** A breeding audience needs to know why the intervals are wide: environment main effect, residual G×E, or error.
- **Exact fix:**
  1. Add a variance-component table with implied h² and G×E share per dataset.
  2. Decompose interval width into environment, G×E and error components.
- **Needs new experiment:** no.

## MINOR
- results/secondary_summary.json `cv00_soynam`: `coverage_env_min` equals `coverage_env_mean` for every method. This looks like an aggregation bug; check before quoting.
- Table 2 reports infinite-width SoyNAM methods (E-SCP, E-CQR, E-TOL) as rate 1.00 [0.81, 1.00]. Show "not formed" rather than a coverage.
- SoyNAM weather taken at the university research farm, not the trial site. Acknowledged, but it biases the enviromic null result.
- Computation time and hardware per method are not reported (pattern C4).
- The repository URL and DOI are placeholders (09_statements.md).
- "CV0 … complements CV1 and CV2 of Burgueño et al. (2012)". Also cite the CV0/CV00 definitions precisely (Jarquín et al. 2017, Plant Genome).
- Hybrid genotype = parental mean ignores dominance, which Rogers et al. (2021), cited here, found important for yield.

## Scores (1–10)
- Novelty: 4
- Rigour: 4
- Statistics: 5
- Reproducibility: 7
- Clarity: 6
- Journal fit: 6

## Recommendation
**Major revision**, bordering on reject. The SoyNAM predictor problem (R01-2) and the misspecified, target-mismatched mixed-model comparator (R01-4) must be fixed before the central claim can be judged. The breeding relevance (R01-1) needs to be shown rather than asserted.
