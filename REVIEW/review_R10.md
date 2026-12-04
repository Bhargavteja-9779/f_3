# Review R10: Associate Editor synthesis (group B)

Written after R01 (domain) and R02 (novelty). Target: Frontiers in Plant Science (Technical Advances in Plant Science / Plant Breeding).

## Summary of the paper's claim
For genomic predictions in untested environments, prediction intervals should be calibrated with environments rather than plots as the exchangeable unit. A tolerance-type, environment-level conformal threshold protects individual environments better than the REML standard error of prediction. A few phenotyped entries of the new trial narrow the intervals substantially. The evidence comes from a pre-registered evaluation on G2F maize, with 2017 as a locked test year of 19 environments, and SoyNAM soybean (18 environments). Enviromic weighting is reported as a null result.

## Would this survive review at Frontiers in Plant Science?
**Not in its current form.** The design is careful: environment-level unit of analysis, locked test year, pre-registration, open code. The question also matters to the community. However, three independent reviewers would converge on the problems listed below. Several of them strike at the central claim, not at its presentation:
- the external dataset uses a non-genomic predictor;
- the mixed-model comparator is misspecified and has a different target;
- the novelty is overclaimed;
- the recommended intervals have no demonstrated breeding use.

## Issues (synthesis; detailed evidence in review_R01.md and review_R02.md)

### R10-1 MAJOR: The central comparison with the mixed model is not fair (from R01-4, R01-5)
- **Evidence:**
  - LMM-SEP uses one homoscedastic residual (src/gxecp/lmm.py l.3) and no year component.
  - It targets marginal coverage but is judged on a per-environment target.
  - On the pre-registered primary metric, E-TOL-CV beats LMM-SEP on G2F by one environment of 19 (14 vs 13).
  - Environment-level CQR (0.95 rate, interval score 187.4) beats both tolerance variants but is never discussed.
- **Fix:**
  1. Add a heterogeneous-variance LMM and a model-based (α, δ) interval.
  2. Discuss E-CQR.
  3. Report E-TOL-CV in the abstract.
- **Needs new experiment:** yes.

### R10-2 MAJOR: The external validation does not test genomic prediction (from R01-2)
- **Evidence:** SoyNAM ridge penalty at the grid maximum in 90/90 folds; within-environment r = 0.08; RMSE (1,108) above the test SD (1,085).
- **Fix:** Use a proper GBLUP kernel and grid, and rerun as a documented deviation.
- **Needs new experiment:** yes.

### R10-3 MAJOR: Novelty claims contradict the prior literature and the authors' own notes (from R02-1, R02-2, R02-3, R02-4)
- **Evidence:**
  - The (α, δ) per-environment target is in Duchi et al. (2024); per-task PAC sets are in Park et al. (2022).
  - Few-shot task-exchangeable calibration is in Fisch et al. (2021).
  - The guarantee is described as "training-conditional", which it is not, and E-TOL-CV has none.
  - Relevant agricultural and cluster-held-out applications are missing (Melki 2023; potato CQR 2026; possible FPS 2026 sesame conformal-GP paper).
- **Fix:** Reframe as the first MET/GP evaluation, cite the prior work, and correct the guarantee language.
- **Needs new experiment:** no.

### R10-4 MAJOR: Breeding relevance is not demonstrated (from R01-1, R01-3)
- **Evidence:**
  - The recommended intervals are uninformatively wide by the pre-registered rule: G2F 170 vs 80; SoyNAM 4,810 vs 2,170 kg ha⁻¹.
  - The decision analysis selects zero hybrids.
  - The "plots" are actually entry means.
  - The G2F yield unit is unverified ("yield units" in the abstract).
- **Fix:**
  1. Make within-trial (centred) or contrast intervals primary.
  2. Verify units and report in t ha⁻¹.
  3. Correct the "plot" terminology and the inverted final limitation.
  4. Report h² and replication.
- **Needs new experiment:** yes.

### R10-5 MAJOR: Integrity of the test-set lock and pre-registration is not transparently documented
- **Location:** Section 2.2 ("evaluated only by release runs of frozen code"; "This dataset was not used for any development decision"); results/test_access_log.csv; experiments/PREREGISTRATION.md (Deviations; Amendment 3).
- **Evidence:**
  - The access log has 63 rows. `release_soynam_loeo` was accessed about 23 times and `release_soynam_loeo_reveal` about 20 times, from 26 **different commit hashes** (counted over both experiments) between 2026-12-01T21:25 and 2026-12-03T12:02, every row labelled `prereg-v1_release_run_frozen_code`.
  - The Deviations section explains only the eb31e20 failed attempts, checkpointing, a ridge-path speed-up and LightGBM threading.
  - It does not say whether any SoyNAM metric changed between runs, nor why release code kept changing for two days after the first SoyNAM run.
  - Amendment 3 (2026-12-03) was triggered by a failed "novelty gate" after the test-year results were known. The manuscript presents it only as "pre-registered".
  - The G2F LMM-centred analysis is correctly labelled post hoc, but it is still headlined in the abstract.
- **Why it matters:**
  - Pre-registration is a selling point of the paper.
  - Repeated "frozen" release runs from changing code are exactly the forking-paths problem it is meant to prevent (patterns B1/B5).
- **Exact fix:**
  1. Add a supplementary table listing every release access: commit, code diff summary, whether the reported metrics changed, and which run is reported.
  2. State in the Methods that Amendment 3 was motivated after the test-year results.
  3. Move post hoc results out of the abstract.
- **Needs new experiment:** no.

### R10-6 MODERATE: The evidence base is too small for per-environment claims
- **Evidence:**
  - There are 19 and 18 test environments.
  - The pre-registered H2 failure rule (Clopper–Pearson upper limit < 0.90) fails only at ≤ 13/19 (68%) on G2F and ≤ 12/18 on SoyNAM, so it can barely fail. By that rule, LMM-SEP itself (13/19) would be judged as failing while E-TOL-CV (14/19) passes.
  - Only one forward year is available.
- **Fix:**
  1. Add later public G2F years (2018–2023) and leave-one-year-out analyses.
  2. Report a power/precision analysis for the per-environment rate.
- **Needs new experiment:** yes.

### R10-7 MODERATE: Check-informed scenario realism (from R01-6)
- **Evidence:** Revealed entries are random, unlike fixed checks or early-maturity entries.
- **Fix:** Add realistic reveal rules and a full LMM refit with the k records.
- **Needs new experiment:** yes.

### R10-8 MODERATE: No quantitative-genetic interpretation and no year-shift diagnosis (from R01-7, R01-8)
- **Fix:**
  1. Add a table of variance components and h².
  2. Report the mean 2017 offset relative to the development years.
  3. Add leave-one-year-out analyses.
- **Needs new experiment:** partly.

## What three real reviewers would most likely demand
1. **MET / quantitative-genetics statistician:**
   - Fit the mixed model a breeder would actually use: heterogeneous environment-specific error variances, FA or year/location structure, and residual G×E.
   - Build its (α, δ) analogue.
   - Report variance components, h² and units.
   - Stop calling entry means "plots".
   - Fix the SoyNAM GBLUP so that predictive ability matches the literature.
2. **Conformal-prediction methodologist:**
   - Acknowledge that the per-environment target and the few-shot construction exist (Duchi et al. 2024; Park et al. 2022; Fisch et al. 2021; Dunn et al. 2023).
   - Correct "training-conditional/tolerance" to marginal (α, δ)-coverage.
   - Admit that E-TOL-CV has no guarantee, or replace it with a jackknife+-type or PAC version.
   - Explain why E-CQR, which beats E-TOL on its own target, is ignored.
   - Treat the invariance "proposition" and the E15 simulation as trivial.
3. **Applied breeder / editor:**
   - Show that the intervals change a decision. Today they select nothing and are about 4 SD wide.
   - Make the within-trial or contrast target primary.
   - Test on more environments and years (G2F 2018–2023).
   - Document every access to the locked test sets.

## Scores (1–10)
- Novelty: 3
- Rigour: 4
- Statistics: 5
- Reproducibility: 7 (code and logs are strong; the repository URL is still a placeholder)
- Clarity: 6
- Journal fit: 6

## Recommendation
**Major revision**, with an explicit warning that the paper will be rejected if the revision does not:
- rerun SoyNAM with a functioning genomic predictor;
- add a properly specified and target-matched mixed-model competitor;
- withdraw the methodological novelty claims.
