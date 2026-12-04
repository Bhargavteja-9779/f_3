# Review R06: Compute and deployment (group D)

**Role.** I assessed runtime and memory per method, whether the proposed approach is worth its cost compared with the simplest baseline, and whether breeders could use it in practice.

**Evidence used:**
- `results/runs/*/*/seed_*/metrics.json` ("seconds") and `log.txt`.
- My own cProfile and peak-RSS measurement of one outer split per dataset, run in a scratch copy with the shipped code (`run_split`, rn_ridge, seed 0).
- `tables/table2_main.csv` and the manuscript text.

**What the paper claims.**
- Environment-level conformal calibration, and in particular the tolerance intervals E-TOL and E-TOL-CV, give per-environment coverage protection in untested environments that row-level conformal methods and the mixed-model standard error do not.
- The cost is wider intervals.
- A few revealed entries per new trial narrow the intervals, and the paper recommends the method as a risk-assessment tool for breeders.

## Measured cost

All times are single-process CPU, 4 cores; another job was running on the machine during the profiling.

**G2F forward split, one seed: 22.3 s in total; peak RSS 0.9 GB.**

| Component | Time |
|---|---|
| Ridge tuning (8 penalties × 5 folds) | 1.6 s |
| 18 ridge fits (full, 5 environment folds, proper + 5 inner, row + 5 row folds) | 4.9 s |
| One REML fit + PEV (LMM-SEP) | 7.9 s |
| BayesRidge | 2.2 s |
| 6 quantile-LightGBM fits | 3.1 s |
| All conformal threshold computations | < 2 s |

The marginal cost of E-TOL-CV over the point predictor is 5 extra fits (about 1.4 s) plus one sort. This is cheaper than the REML baseline.

**SoyNAM leave-one-environment-out split, one of 18 per seed: 78 s; peak RSS 7.7 GB.**
- CV+ dominates the time: `cv_plus` took 41.6 s, including 20,457 weighted-quantile calls.
- CV+ builds dense (n_cal × n_test) arrays (`src/gxecp/conformal.py:66-67`), about 53k × 3.1k doubles, roughly 1.3 GB each.
- E-TOL-CV itself needs only a per-environment sort.

**Whole-study CPU time recorded in run logs:** about 42,000 s (11.7 h), excluding the secondary analyses. Per unit:

| Unit | Time |
|---|---|
| G2F forward, rn_ridge | 30 s/seed |
| G2F forward, LMM-base | 70 s/seed |
| SoyNAM, rn_ridge | 762 s/seed |
| SoyNAM, centred | 1407 s/seed |
| SoyNAM, LMM-base (11 REML refits per split) | 1124 s/seed |
| Development, reveal | 418 s/seed |

**Conclusion on compute.** Compute is not a barrier for the recommended methods (E-TOL-CV, CHK-E-TOL-CV). The real cost is interval width, which the issues below address.

## Issues

### R06-1 MAJOR: The proposed intervals are uninformatively wide by the paper's own pre-registered rule, and no decision use is demonstrated
- **Location:** Abstract; Section 3.8 (selection); Section 4.4 (fourth limitation); Section 4.5; `tables/table2_main.csv`.
- **Evidence:**
  - The pre-registered rule flags a method as uninformative when its mean width is at least 2 SD of yield.
  - E-TOL-CV width against 2 SD of yield: 170 vs 160 on G2F 2017, and 4810 vs 4340 kg ha⁻¹ on SoyNAM. E-TOL on G2F is 175.
  - G2F mean yield is 141 in units that are still unverified (`data/DATASETS.md:13-15`), so a width of 170 means ±85, about ±60% of the mean.
  - No hybrid had an E-TOL-CV or E-CVplus lower bound above its environment's median prediction (Section 3.8).
  - The paper falls back on "risk assessment of the trial as a whole", but no trial-level risk quantity (for example a trial-mean interval or the probability of a trial loss) is defined or evaluated.
- **Why it matters:** A Frontiers Plant Breeding reader needs to know what decision changes. As it stands, the method delivers mainly a wider interval than LMM-SEP.
- **Fix:**
  - Define and evaluate the trial-level quantity the paper recommends: an interval for the environment mean, or the probability that a hybrid falls below a threshold yield.
  - Or show a ranking or advancement decision using the centred target together with the check-informed version (the CHK-E-TOL-CV width of 133 is below the 2 SD threshold of 160 but still ±66 units).
  - Otherwise reframe the contribution as a diagnostic of under-coverage, not a tool.
- **Needs new experiment:** yes.

### R06-2 MAJOR: The simplest baselines are competitive, so the cost-benefit case for the conformal layer is not made
- **Location:** Section 3.2; Section 3.5; Table 2.
- **Evidence:**
  - **SoyNAM:**
    - Param2L, a Gaussian interval built from the same 5-fold environment out-of-fold residuals as E-TOL-CV, at identical compute cost: coverage 0.903, environment rate 0.78, minimum 0.58, width 3807, interval score 4536.
    - E-TOL-CV: interval score 4934.
    - LMM-SEP: interval score 5099.
    - Param2L therefore has the best interval score of every finite method.
  - **G2F 2017, primary predictor:**
    - LMM-SEP: interval score 175.6, environment rate 0.68 [0.43, 0.87].
    - E-TOL-CV: interval score 229.4, rate 0.74 [0.49, 0.91]. The rate CIs overlap almost entirely.
    - The split E-TOL reaches 0.84 [0.60, 0.97] at width 175.
  - **Amendment 2 on SoyNAM:** the paper states that the pre-registered failure condition was met. LMM-SEP had the better interval score (difference 2802) with no under-coverage.
- **Why it matters:**
  - The per-environment benefit is shown with wide, overlapping CIs on 19 and 18 environments, and it is bought with roughly 20-80% wider (G2F E-TOL-CV 170 vs LMM-SEP 140; SoyNAM LMM-E-TOL-CV 7368 vs 4119) intervals.
  - A practitioner already running REML gets a comparable marginal interval at no extra cost.
- **Fix:**
  - Present an explicit cost-benefit table per dataset: gain in environment rate with CI, width ratio, and interval-score difference.
  - Include Param2L and a naive "pooled environment-OOF residual quantile" in every comparison.
  - State plainly when the simpler method should be preferred.
- **Needs new experiment:** no.

### R06-3 MODERATE: No compute or memory reporting in the manuscript
- **Location:** Section 2.6. The only statements are "4 CPU cores and 16 GB RAM" and that quick mode runs "under two minutes".
- **Evidence:**
  - The run logs hold the per-unit times listed above, but nothing reaches the paper.
  - Real-reviewer pattern C4 ("computational cost not reported", seen in 6 of 23 sources) applies directly.
  - My measurement shows CV+ peaking at 7.7 GB of RAM for a single SoyNAM split, close to the 16 GB the paper declares. Memory grows as n_cal × n_test.
- **Fix:**
  - Add a supplementary table of wall-clock time and peak memory per method and dataset (the profiling above is a template).
  - Note that E-TOL and E-TOL-CV need only K refits and a sort, while CV+ needs O(n_cal·n_test) memory and should be chunked.
- **Needs new experiment:** no (profiling only).

### R06-4 MODERATE: The split methods need at least 9 calibration environments, so they are unusable for many programmes, and the "about 30 environments ... reach quickly" claim is optimistic
- **Location:** Sections 3.2, 3.7, 3.8 and 4.4.
- **Evidence:**
  - With 18 SoyNAM environments, E-SCP, E-TOL and LMM-E-TOL return infinite intervals in 100% of environments, and δ = 0.05 is infinite for E-TOL-CV too.
  - At 10 calibration groups, the E-TOL-CV environment rate is 0.85 (`tables/table_calsize.csv`).
  - Early-stage programmes, and most programmes for a single target region, have fewer than 30 location-years with comparable entries and environmental covariates.
- **Fix:**
  - Give a decision rule: the minimum m for each (δ, split or CV) combination, and what to use below it.
  - Temper "reach quickly".
  - Report how many G2F site-years and SoyNAM environments a typical breeder would actually have when the method is first applied.
- **Needs new experiment:** no.

### R06-5 MODERATE: The check-informed scenario is not operationally realistic as implemented
- **Location:** Sections 3.6 and 4.3; `src/gxecp/pipeline_reveal.py:33-41`.
- **Evidence:**
  - The code reveals k entries chosen uniformly at random in every environment.
  - In practice, yields of a trial arrive at harvest almost together. Entries available earlier are early-maturity entries, which are not random and are correlated with yield. Check varieties are the same fixed genotypes everywhere.
  - The 37-unit width reduction (170 to 133) therefore holds only under random reveal.
- **Fix:** Evaluate a fixed-check arm and a maturity-ordered arm, or state the random-reveal assumption as a deployment requirement: the breeder must phenotype a random subset first.
- **Needs new experiment:** yes.

### R06-6 MODERATE: No deployable interface for breeders
- **Location:** `src/gxecp/pipeline.py:35-226`; README.
- **Evidence:**
  - Every entry point (`run_split`, `run_split_reveal`, `run_split_lmmbase`) requires the test environments' observed yields: it computes metrics on `yte`, and the centred target centres on the test mean.
  - There is no `predict_intervals(train_data, new_env_EC, new_genotypes)` function, no input format for user data, and no R interface, although R/ASReml is where most breeding analysts work.
  - The method is a few lines of code. Without a usable function, the "practical recommendation" stays theoretical.
- **Fix:** Expose a prediction-only API, for example `fit_calibrator(train) -> threshold` and `interval(new_env)`, with a worked example on a held-out environment. Optionally add a short R snippet that applies E-TOL-CV to out-of-fold residuals from any mixed-model software.
- **Needs new experiment:** no.

### R06-7 MODERATE: The quick-mode runtime claim is wrong
- **Location:** Section 2.6 ("a quick mode exercises every code path in under two minutes on a laptop CPU"); README ("a few minutes on CPU").
- **Evidence:**
  - In my reproduction, `python run_all.py --mode quick` took 821 s (13.7 min) on 4 shared cores, and the LMM-base unit alone took 698 s.
  - Even uncontended, the original fold-0 logs of the same five units sum to about 180 s plus data loading: rn_ridge 25.6 s, LightGBM 35.4 s, main_ridge 9-23 s, reveal 37.7 s, LMM-base 70.0 s (`results/runs/dev_g2f*/**/seed_0/log.txt`).
  - "Every code path" is also false. Quick mode does not exercise the release designs (LOEO), the secondary analyses (`scripts/run_secondary.py`) or E15.
- **Fix:** State a measured time (for example "about 3-15 min depending on load") and the list of paths covered. Add the LOEO design and one secondary analysis to quick mode.
- **Needs new experiment:** no.

## MINOR
- R06-8 MINOR: The LightGBM thread count depends on `OMP_NUM_THREADS` or `GXECP_LGB_THREADS` (`src/gxecp/models.py:15`). Its determinism across thread counts is asserted in a comment but not tested.
- R06-9 MINOR: The Henderson MME inverse is dense, (p+q)² with q ≈ 1,285 for G2F (`src/gxecp/lmm.py:59-60`). This is fine here, but say that scaling to a full G kernel or thousands of environments was not assessed.
- R06-10 MINOR: SoyNAM LMM-base costs about 19 min per seed because REML is refitted 11 times per split. Note that the cheaper LMM-E-TOL-CV needs only the 5 fold fits.

## Why there are not more MAJOR issues
The conformal methods the paper recommends are computationally trivial: a few refits and a sort. The only heavy method is CV+, whose cost is in memory, not time. Compute therefore does not argue against the paper. The deployment problems (R06-1, R06-2) concern usefulness, not cost.

## Scores (1-10)
| Novelty | Rigour | Statistics | Reproducibility | Clarity | Journal fit |
|---|---|---|---|---|---|
| 3 | 6 | 5 | 8 | 6 | 6 |

## Recommendation
**Major revision.** The method is cheap, but the paper has not shown that a breeder gains a usable decision tool over a REML or Param2L interval.
