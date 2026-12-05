# Review C2: independent, harsh, four-role review

Manuscript: manuscript/build/manuscript.md (rendered 2026-12-05 15:16 UTC). Target: Frontiers in Plant Science, Original Research (Plant Breeding).
The 16 "[pending]" SoyNAM post hoc values were ignored, as instructed. I did not open STATE/, the decision log, HANDOFF, LOG, REVIEW/review_*.md, REVIEW/issues.csv, REVIEW/independent_s18 or git log.

## Verdict

**No FATAL issue found. Recommendation: MAJOR REVISION** (bordering on reject-and-resubmit if C2-1 to C2-4 are not fixed).

Every number I checked matches the results files, and every access to the locked data is logged. However:
- The disclosure of those accesses is inconsistent and partly inaccurate (C2-1, C2-2).
- Several headline claims are contradicted by the authors' own results (C2-4, C2-6, C2-9).
- The per-environment rate, the central metric, is computed in a way that favours randomised methods (C2-5).

## Spot-check of numbers (23 checked, all match to rounding)

| Manuscript claim | Location | Source | Value in file |
|---|---|---|---|
| E-TOL-CV G2F rate 74% (49–91%) | Abstract, 3.2 | tables/table2_main.md | 0.74 [0.49, 0.91] |
| E-TOL-CV SoyNAM 94%; LMM-SEP 68% / 72% | Abstract | tables/table2_main.md | 0.94; 0.68; 0.72 |
| Row-level "63–67%" | Abstract | tables/table2_main.md | R-CVplus 0.632, R-SCP 0.634, R-CQR 0.674 |
| Primary test, Holm p = 0.358, HL 0.02 (−0.01 to 0.07) | Abstract, 3.2 | tables/table_statistics.csv | 0.020 [−0.008, 0.067], p_Holm 0.3576 |
| E-TOL-CV − LMM-SEP interval score 29.8 (14.5–40.2), p = 0.022 | 3.2 | tables/table_statistics.csv | 29.798 [14.526, 40.229], 0.0217 |
| E-CVplus − R-CVplus 0.18 (0.12–0.26) | 3.1 | tables/table_statistics.csv | 0.183 [0.124, 0.265] |
| SoyNAM E-TOL-CV − LMM 0.04 (0.02–0.16), p = 0.003 | 3.2 | tables/table_statistics.csv | 0.041 [0.018, 0.162], 0.0030 |
| Null-centred E-TOL-CV 95%, width 188, IS 193 | Abstract, 3.8 | results/metrics.json (release_g2f_forward_null) | 0.947, 187.7, 193.1 |
| SoyNAM null 100%, width 4640 | 3.8 | results/metrics.json | 1.0, 4640.1 |
| GBLUP E-TOL-CV 89%, IS 185 | 3.8 | results/metrics.json (posthoc_g2f_forward_gblup) | 0.895, 185.3 |
| GBLUP centred 84%, width 108 | 3.8 | results/metrics.json | 0.842, 107.8 |
| LOYO null 90% (82–96%), 2016 87%, ridge 79%, LMM 62%; IS 201/204/202 | 3.8 | results/loyo_summary.json | all match |
| GBLUP+check 89% (67–99%), width 122, IS 133 | Abstract, 3.9 | tables/table3_check_informed.md; results/novelty3/x2_tg_summary.json | 0.895 [0.669, 0.987], 122.2, 132.8 |
| CHK-LMM IS 125, rate 74% | Abstract, 3.9 | results/metrics.json (release_g2f_forward_reveal_k5) | 125.0, 0.737 |
| Shift: no-reveal rate falls to 58% / 21% / 63%; check-informed 89% | Abstract, 3.10 | results/novelty3/x3_tg_summary.json | C3 none m=1 0.58, m=2 0.21, m=−2 0.63; random k=5 0.89 |
| Simulation 0.89–0.91, LMM 0.71–0.75, CHK-LMM 0.60–0.66 / 0.57–0.62 | Abstract, 3.10 | results/simulation/x7.json | 0.892–0.914; 0.71–0.75; 0.599–0.657; 0.565–0.616 |
| HL −9.9 versus ridge and versus grand mean | 3.9 | results/novelty2/dev_tg_summary.json | −9.88, −9.87 |
| SoyNAM reveal rules: 3647 / 3831 / 3405 / 3703 | 3.11 | results/novelty3/x2_ts_summary.json | 3647.4 / 3831.2 / 3405.1 / 3703.4 |
| LightGBM E-TOL-CV 100% (82–100%), min 0.92; E-CVplus IS 161.7 | 3.4 | results/metrics.json | 1.0 [0.824, 1.0], 0.922; 161.68 |
| RMSE 41.8 / 55.3 / 61.1 | 3.4–3.5 | results/point_summary.json | 41.8 / 55.3 / 61.1 |
| Centred rates 58% / 58% / 89% | 3.4 | results/metrics.json | 0.58 / 0.58 / 0.89 |
| SoyNAM CHK-E-TOL-CV 89%, width 3704; CHK-LMM 78%, IS 3405 | 3.6 | results/metrics.json | 0.889, 3703.95; 0.778, 3404.8 |
| LMM-E-TOL-CV SoyNAM width 7368 against 4119 | 3.5 | results/metrics.json | 7368.5; 4118.9 |
| Amendment 5 selection rule picks C3-S0 | 2.8, 3.9 | results/novelty2/dev_a.json, dev_b.json | Eligible: C2-S1, C3-S0, C3-S1, C4-S0, C4-S1. C3-S0 has the lowest mean IS (139.7, against 140.4 for C4-S0), so the rule was applied correctly. |

---

## Issues

### C2-1. MAJOR (integrity): the description of test-set accesses is inaccurate and inconsistent across the submission files

**Location.** Section 2.2 says "The locked G2F test set and SoyNAM were evaluated only by release runs of frozen code; an automatic log records every such access (96 logged accesses in total … all are listed in Supplementary Table S1)". Section 2.7 says "Every repeated access … is listed in Supplementary Table S1".

**Evidence.**
- results/test_access_log.csv has 96 rows from 56 distinct code commits.
  - release_soynam_loeo was logged 23 times and release_soynam_loeo_reveal 20 times.
  - secondary_cv00_soynam was logged 8 times, secondary_sens_soynam 7 times (the last on 2026-12-04T08:14, after the post hoc amendments) and posthoc_soynam_loeo_gblup 6 times (the last on 2026-12-05T15:15).
  - The SoyNAM part of Amendment 6 ran at three commits (bc4df93, db0f7f9, e41d388). Section 2.9 says it "was rerun once".
- The pre-registration (experiments/PREREGISTRATION.md §9) says E2 and E3 "are run once with the frozen code".
- The Supplementary Table S1 shipped with the submission is stale and does not match the main text:
  - manuscript/Supplementary_Material.docx says "(65 rows)".
  - manuscript/Supplementary_Material.pdf says "(38 rows)".
  - results/data_summary.json says n_access_log_rows = 63.
  - The main text says 96.
- The Table S1 caption says that "Code commits differ between rows only by additions registered before the corresponding runs … and two numerically equivalent speed changes; no method … was changed". That was arguably true for the first 38 rows. It is false for the post hoc rows, which ran new code for Amendments 4–6.
- The mislabelled row at 2026-12-03T19:32:40 (a post hoc D4 run logged as "prereg-v1_release_run_frozen_code") is disclosed only in the protocol's Deviations list, not in the paper.

**Why it matters.** An editor who compares the main text (96) with the Supplement (65 or 38) will suspect concealment. "Frozen code" is literally untrue. Repeated reruns of pre-registered SoyNAM analyses after results were known are acceptable only if each rerun is explained.

**Exact fix.**
1. Rebuild the Supplement from the current log.
2. Add a "Reason / outcome" column to Table S1. Use values such as: failed before data load; resumed from fold checkpoint; restarted after a compute-only change (state which); post hoc run (amendment); programming error (state which). Add a footnote for the mislabelled 19:32:40 row.
3. Replace the Section 2.2 sentence with:

> "The locked G2F test set and SoyNAM were evaluated only through logged release runs. The pre-registered runs were made with the code frozen at registration, apart from two compute-only changes (Supplementary Table S1). Because the long SoyNAM runs were interrupted and resumed from fold checkpoints, a single run can produce several log rows. Post hoc analyses (Sections 2.7–2.9) used later code and are logged separately. The log has 96 rows, all listed with their reason in Supplementary Table S1."

4. Rewrite the Table S1 caption so that it separates pre-registered rows from post hoc rows.

**Needs new experiment:** no.

### C2-2. MAJOR (integrity): Amendment 6 is missing from the registered protocol, and two amendment timestamps cannot be verified or do not fit the log

**Location.** Section 2.9 says "A battery of questions … was written into the decision log before it was run". Section 2.2 says "pre-registration time-stamped in the project's version-control history, commit 0130f09". The Abstract says "hypotheses, splits and tests were pre-registered".

**Evidence.**
- experiments/PREREGISTRATION.md ends at Amendment 5. There is no Amendment 6 anywhere outside the scripts and the manuscript, even though X1–X7 were run on the locked data (log rows from 2026-12-04T05:04Z).
- Amendment 5 is dated "2026-12-04". Its locked runs are logged at 2026-12-03T22:19Z and 22:20Z. This is fine only if the date is local time (for example IST), and that is not stated.
- Amendment 1 claims to be "registered before any release run". The first release run is at 2026-11-30T08:41Z and the reveal run at 09:00Z. Readers can verify the order only from a git history that is not public: the protocol itself notes that "tags cannot be pushed".
- Data availability offers the code only as a Supplementary Data Sheet, not as a public repository whose history can be inspected.

**Why it matters.** The paper's credibility rests on the distinction between pre-registered and post hoc analyses. A protocol whose amendments readers cannot independently time-stamp, and from which the last amendment is missing, is not a pre-registration in the sense a Frontiers reviewer will assume.

**Exact fix.**
1. Add Amendment 6 to PREREGISTRATION.md. Give its commit hash and UTC time, and show that both precede 2026-12-04T05:04Z.
2. State UTC for all amendment dates.
3. Deposit the full repository with git history (including commit 0130f09 and the amendment commits) on Zenodo with a DOI, and cite it in Data availability.
4. In the Abstract, replace "hypotheses, splits and tests were pre-registered" with:

> "hypotheses, splits and tests were fixed in a protocol time-stamped in version control before the locked data were analysed (archived at DOI …)".

**Needs new experiment:** no.

### C2-3. MAJOR (statistics / claims): claims that GBLUP was "the most accurate predictor" and that the best intervals come from a predictor "that does not extrapolate the environment mean from covariates" are contradicted by the LightGBM results

**Location.**
- Section 3.8: "The REML-based GBLUP … was the most accurate point predictor on the G2F test year (root mean squared error 43.9, against 55.3 …, 44.3 … and 44.2 …)".
- Section 3.8: "A better genomic predictor, rather than none, gave the best intervals."
- Discussion, first paragraph: "GBLUP gave the most accurate predictions and the best interval score among the intervals that protected individual environments".
- Conclusions: "it works best around a genomic predictor that does not extrapolate the environment mean from covariates".

**Evidence.**
- results/point_summary.json gives LightGBM RMSE 41.8 on G2F 2017. Section 3.4 and Discussion 4.1 themselves call LightGBM "the most accurate predictor in that year".
- results/metrics.json (release_g2f_forward/lgbm/absolute/E-TOL-CV): rate 1.00, interval score 183.8, width 181.9. GBLUP E-TOL-CV has rate 0.895 and interval score 185.3.
- LightGBM uses the EC, so it does predict the environment mean from covariates, and it was the best.

**Why it matters.** The paper's central interpretive message ("the centre should not extrapolate the environment mean from EC") is contradicted by its own best result. The GBLUP comparison silently leaves out the stronger predictor.

**Exact fix.**
- In Section 3.8, replace the GBLUP sentence with:

> "Among predictors that do not use EC, the REML-based GBLUP was the most accurate on the G2F test year (root mean squared error 43.9, against 44.2 for the training mean and 44.3 for the mixed model); LightGBM, which uses EC, was more accurate still (41.8; Section 3.4)."

- Replace "A better genomic predictor, rather than none, gave the best intervals" with:

> "A more accurate centre, not the presence of genomic or enviromic information as such, gave the best intervals."

- In the Conclusions, replace the clause with:

> "for absolute yield its behaviour is governed by how well the centre predicts the environment mean of the new trial; an EC-based ridge model did this poorly in our data, whereas GBLUP, the training mean and LightGBM did not".

- In the Discussion, change "the best interval score among the intervals that protected individual environments" so that it names LightGBM E-TOL-CV (100%, 183.8).

**Needs new experiment:** no.

### C2-4. MAJOR (statistics): the per-environment rate is computed after averaging coverage over seeds, which inflates the rate of randomised methods

**Location.** Section 2.5 says "Per-environment values were first averaged over seeds". scripts/aggregate.py functions per_env_seed_avg and summarise apply the 0.90 threshold to seed-averaged coverage. The Figure 6 legend instead says "share of environments … averaged over seeds", which describes a different quantity.

**Evidence.** Recomputed from results/raw_results.csv (absolute yield) as the rate on seed-averaged coverage, compared with the mean of the per-seed rates and the range of per-seed rates:

| Method and data | Rate on seed-averaged coverage | Mean of per-seed rates | Range of per-seed rates |
|---|---|---|---|
| E-CQR, G2F test | 0.947 | 0.874 | 0.63–1.00 |
| CHK-E-TOL-CV k=5, G2F | 0.947 | 0.926 | 0.84–1.00 |
| CHK-LMM k=5, G2F | 0.737 | 0.653 | 0.53–0.74 |
| E-TOL, G2F | 0.842 | 0.832 | 0.74–0.95 |
| LMM-SEP | unchanged (deterministic) | | |

A breeder gets one calibration split and one reveal draw, not an average over five or ten.

**Why it matters.**
- Section 3.2's statement that E-CQR "had the highest per-environment rate on this test year (95%)" is an averaging artefact: a single run gives 87% on average and can be as low as 63%.
- The same averaging moves deterministic and randomised methods differently, which biases the conformal-versus-LMM comparisons.
- The procedure is pre-registered, so it may stay as the primary summary, but it must not be the only one.

**Exact fix.**
1. Add the mean and range over seeds of the per-seed rate to Tables 2 and 3, and use it for every randomised method in the text.
2. Fix the Figure 6 legend so that it matches Section 2.5.
3. In Section 3.2, add:

> "Because coverage was averaged over seeds before thresholding, rates of randomised methods describe the average calibration split; for a single split the E-CQR rate averaged 87% (range 63–100% over seeds) and that of CHK-E-TOL-CV 93% (84–100%)."

**Needs new experiment:** no (reanalysis of raw_results.csv).

### C2-5. MAJOR (claims): the Abstract and Discussion present the year-shift invariance as an empirical finding, and the Discussion attributes the test-year failure to a year shift that the post hoc results contradict

**Location.**
- Abstract: "The coverage of the check-informed interval was unchanged by artificial year shifts that cut the rate without phenotyped entries to 21%".
- Discussion 4.3: "its value here is to explain why the check-informed interval kept its per-environment rate on the shifted test year while the other intervals did not".
- Discussion 4.3: "the development-fold simulation confirmed that the check-informed rate stayed constant".
- Section 3.10: "95% of the shifted G2F test year's environments".

**Evidence.**
- Section 2.4 itself says the invariance is algebraic and that the check "can only confirm the implementation".
- results/novelty3/x3_tg_summary.json shows that, without any revealed entry, the GBLUP-centred E-TOL-CV already had the same 89% rate on the unshifted test year as the check-informed version, and the null centre had 95% (results/metrics.json).
- tables/table3_check_informed.md shows that revealing entries lowered the rate in leave-one-year-out (0.92 to 0.87) and on SoyNAM (1.00 to 0.94).
- So the G2F test year was not a case where "other intervals" failed because of a shift. Only the EC-ridge centre failed, for the reason Section 3.8 gives.

**Why it matters.** A tautology is presented as evidence, and a causal story (year shift) is kept that the paper's own post hoc analyses refuted.

**Exact fix.**
- In the Abstract, replace the sentence with:

> "By construction, its coverage does not change when all entries of a new trial share a common shift; artificial shifts of two standard deviations reduced the rate of the interval without phenotyped entries to 21% on the maize test year, and in a simulation with known truth the check-informed rate stayed between 0.89 and 0.91."

- In Section 4.3, replace "its value here … did not" with:

> "On the real test year it did not raise the per-environment rate (GBLUP-centred intervals reached 89% with and without revealed entries); its benefit was a roughly one-third narrower interval and protection against shifts of the kind that would otherwise invalidate uncalibrated or covariate-extrapolating intervals."

- Delete "confirmed".
- In Section 3.10, replace "of the shifted G2F test year's environments" with "of the G2F test year's environments".

**Needs new experiment:** no.

### C2-6. MAJOR (Chief Editor / claims): the title overclaims and headlines a post hoc result

**Location.** Title: "Reliable yield forecasts for new field trials: measure a few varieties first".

**Evidence.**
- Every well-covering interval breaches the pre-registered width rule. For example, the check-informed width is 122 against a limit of 80 on G2F (results/data_summary.json width_rule_absolute = 80.16).
- The pre-registered primary test is null.
- The "measure a few" headline rests on GBLUP + check offset, which is post hoc (Amendment 5).
- Its rate is 89% (95% CI 67–99%), which is not "reliable" in any calibrated sense.
- SoyNAM entries are RILs and G2F entries are hybrids, not "varieties".
- The title does not say what is studied: prediction intervals in genomic prediction.
- The Supplement carries a different title ("Environment-level conformal prediction intervals for genomic prediction in untested environments").

**Exact fix.** Replace the title with:

> "Prediction intervals for genomic yield prediction in untested environments: environment-level calibration and check-informed re-centring in maize and soybean trials"

Use the same title on the Supplement. Running title: "Prediction intervals for untested environments".

**Needs new experiment:** no.

### C2-7. MAJOR (statistics / fairness): the model-based comparator targets a different quantity, and "only the tolerance construction gives a calibrated answer" is not supported

**Location.**
- Discussion 4.1: "for the question a breeder asks about one specific trial … only the tolerance construction gives a calibrated answer".
- Conclusions: "the mixed-model standard error … does not protect individual environments".

**Evidence.**
- LMM-SEP is a marginal interval. It is compared on a per-environment target that it was never built for.
- A parametric per-environment (tolerance-type) interval is never evaluated. Such an interval would use the same REML variance components, for example a half-width ≈ z_{1−δ}·σ_ENV + z_{1−α/2}·σ_e, or a Monte Carlo tolerance factor.
- E19 (width-matched) already shows that at equal width the LMM interval reaches 80% against 74% for ridge E-TOL-CV on the G2F test year.
- E-TOL-CV itself reached only 74% on the test year, so it did not give a "calibrated answer" there.
- The simulation (X7) has the same asymmetry. Its parametric competitors are marginal by design, so their 0.71–0.75 rate is expected, not informative.

**Why it matters.** This is the classic "unfair baseline" criticism (REVIEW/real_reviewer_patterns.md D3, C2). Without a per-environment parametric interval, the paper cannot say whether the gain comes from conformal calibration or simply from targeting a different quantile.

**Exact fix.**
1. Add a parametric tolerance interval (LMM-TOL) computed from the REML variance components of each training fold. Evaluate it from the saved predictions on development data, the G2F test year and SoyNAM, and in X7.
2. Log the run as post hoc.
3. Until that is done, replace the Discussion sentence with:

> "For the question about one specific trial, an interval must target per-environment coverage; the conformal tolerance threshold does so without a distributional model, but it was itself below target on the maize test year (74%), and a parametric interval with the same target was not evaluated."

**Needs new experiment:** yes (cheap; saved predictions, plus a logged post hoc access).

### C2-8. MAJOR (statistics / selective reporting): the Conclusions overgeneralise the row-level failure, and the competitive Param2L and R-SCP results on SoyNAM are never discussed

**Location.** Conclusions: "Row-level conformal intervals and independent-residual Bayesian intervals are far too narrow in this setting". Param2L appears only in Table 1 and Table 2.

**Evidence.** tables/table2_main.md, SoyNAM rows:

| Method | Mean coverage | Rate | Interval score |
|---|---|---|---|
| R-SCP | 0.870 | 0.56 | 4510 (lowest of all methods) |
| Param2L (simple Gaussian between- plus within-environment interval) | 0.903 | 0.78 | 4536 |
| E-TOL-CV | | | 4934 |
| LMM-SEP | | | 5099 |

The text itself says H1 failed on SoyNAM.

**Why it matters.** The Conclusions apply a maize-only failure to "this setting". A simple parametric two-level interval was as good as or better than the proposed methods on the external dataset, and the paper does not mention it.

**Exact fix.**
- In the Conclusions, replace the sentence with:

> "Row-level conformal intervals were far too narrow for a new maize year but adequate on average for SoyNAM, and independent-residual Bayesian intervals were too narrow in both datasets."

- Add to Section 3.2:

> "On SoyNAM, a Gaussian interval with separate between- and within-environment residual variances (Param2L) covered 0.90 on average and 78% of environments, with an interval score (4536) lower than that of E-TOL-CV (4934); row-level split conformal prediction had the lowest interval score of all methods (4510)."

**Needs new experiment:** no.

### C2-9. MAJOR (Chief Editor): the rendered manuscript and the submission files are incomplete or stale

**Location.**
- Figure legends: only Figures 1–6 are present.
- Tables: only Table 1 and Table 2 are present.
- The text cites Figures 7, 8 and 9 and Table 3 (Sections 1, 3.9–3.10).

**Evidence.**
- manuscript/source/08_figures_tables.md contains the legends for Figures 7–9 and Table 3 (`[[table: tables/table3_check_informed.csv]]`), but manuscript/build/manuscript.md (built 15:16:00) does not. tables/table3_check_informed.csv was written at 15:17:10, after the build.
- Final_Manuscript.docx and .pdf date from 2026-12-03. Supplementary_Material.pdf dates from 2026-12-03 10:05 and has a different title and a 38-row Table S1.
- The Figure 7–9 files (figures/fig_n3_*) exist only as PDF and PNG, with no TIFF, and do not follow the fig<k>_ naming.

**Exact fix.**
1. Regenerate table3, then re-render manuscript.md, Final_Manuscript.docx/.pdf and Supplementary_Material.docx/.pdf in one build.
2. Check that legends exist for every cited figure and table.
3. Rename and export Figures 7–9 as fig7_*, fig8_* and fig9_* with a TIFF at 300 dpi or more.

**Needs new experiment:** no.

### C2-10. MODERATE (statistics): environments are not independent units within a year, so the CIs and p-values overstate precision

**Location.** Section 2.5 (Clopper–Pearson, environment bootstrap, Wilcoxon over environments). Section 3.8: "Pooled over the 84 environments … 90% of environments (95% CI 82–96%)". Section 3.11: "87% of 84 environments (78–93%)".

**Evidence.**
- The 19 test environments share one year effect, which the paper calls the main threat. The pooled leave-one-year-out CIs treat 84 environments as independent, although there are only 4 year clusters.
- Interval-score comparisons of tolerance methods test two constant-width intervals (width = 2T for every entry; see per_env_IS in results/novelty3/x2_tg_summary.json, where fully covered environments have IS = width = 122.2). A Wilcoxon test over environments therefore mainly detects the sign of T_A − T_B. It ignores the sampling variability of T, which depends on the calibration set.
- This applies, for example, to the "p < 0.001" results in Section 3.9.

**Exact fix.**
1. For pooled leave-one-year-out rates, report a year-cluster bootstrap CI, or report per-year rates only.
2. Add to Section 2.5:

> "Environments of one year share a year effect, so the Clopper–Pearson and bootstrap intervals, which treat environments as independent, are too narrow for statements about future years; paired tests of interval score condition on the calibration set and do not reflect the sampling variability of the threshold."

3. Report per-seed variability of T.

**Needs new experiment:** no.

### C2-11. MODERATE (integrity / disclosure): the provenance of the "independent pre-submission review" that motivated the post hoc analyses is not stated

**Location.** Section 2.7: "Independent pre-submission review raised objections that the pre-registered design could not answer". Section 2.8: "Once reviews had shown …". The protocol refers to "reviews R0–R13".

**Evidence.**
- The Generative AI statement covers code, experiments, literature and drafting. It does not say who performed the pre-submission reviews that triggered Amendments 3–6.
- Amendment 3 was triggered by "a failed internal novelty check" (the paper discloses this).
- If these reviews were produced by AI agents, as the repository structure suggests, "independent pre-submission review" will read to an editor as human expert review.

**Exact fix.** In Section 2.7, replace the first sentence with:

> "Internal pre-submission reviews [performed by AI review agents / by colleagues — state which] raised objections that the pre-registered design could not answer."

Extend the Generative AI statement with:

> "AI agents also produced internal critiques of draft versions that motivated the post hoc analyses of Sections 2.7–2.9."

**Needs new experiment:** no.

### C2-12. MODERATE (Chief Editor): length, missing section and code archiving

**Evidence.**
- Introduction through Conclusions is about 12,900 words (`sed -n 20,241p … | wc -w`). The Frontiers Original Research limit is 12,000 words.
- The Abstract has 342 words, which is within the limit.
- There is no "Supplementary Material" section, which the Frontiers template requires.
- Code is offered only as a supplementary archive (see C2-2).

**Exact fix.**
1. Cut about 1,000 words. Candidates: merge Sections 3.10 and 3.11 and move X4/X5 to the Supplement; shorten Section 2.4's E-TOL guarantee paragraph; remove the duplicated SoyNAM δ-sensitivity paragraph at the end of Section 3.7.
2. Add a "Supplementary Material" section listing Data Sheet 1, Tables S1–S7 and Figures S1–S5.
3. Deposit the code on Zenodo with a DOI.

**Needs new experiment:** no.

### C2-13. MODERATE (clarity): systematic off-by-one cross-references and internal contradictions

**Evidence (all section numbers per the current headings).**
- Section 3.2: "leave-one-year-out … (Section 3.9)". This should be 3.8.
- Discussion, first paragraph: "transferred poorly to new years (Section 3.9)". Should be 3.8.
- Section 4.1: "(Section 3.9)" for LMM-SEP-het. Should be 3.8.
- Section 4.2: "(Section 3.8)" for enviromic distance. Should be 3.7.
- Section 4.3: "widened the check-informed interval (Section 3.9)". Should be 3.11.
- Section 4.4, first point: "(Section 3.9)". Should be 3.8.
- Section 4.4, fourth point: "(Section 3.8)" for separating entries. Should be 3.7.
- Section 4.4, sixth point: "(Section 3.9)". Should be 3.8.
- Section 2.8 says "we report unadjusted p-values". Section 3.9 says "all five comparisons stayed below 0.001 after Holm adjustment". Pick one.

**Exact fix.** Correct the eight references. In Section 2.8, change the last sentence to "… not part of a pre-registered family; we report unadjusted p-values and note where they survive Holm adjustment."

**Needs new experiment:** no.

### C2-14. MODERATE (plant-science content): the G2F yield unit is unknown

**Location.** Section 4.4, fifth point: "The G2F yield unit could not be confirmed from the curated release and is reported in the release's own units". Table 2 legend.

**Why it matters.** Widths of "170", the width limit of 80 and the RMSE of 44 cannot be interpreted by a plant-breeding readership. A Frontiers reviewer will treat an unknown unit for the primary trait as a data-curation failure.

**Exact fix.** Resolve the unit from the G2F metadata or the Sarzaeim et al. (2022) data descriptor (G2F hybrid yields are normally distributed in bu/acre, with Mg/ha in some processed releases). State it in Section 2.1.1 and in every table and figure label. If the unit truly cannot be determined, express widths in units of the test-year yield SD throughout.

**Needs new experiment:** no.

### C2-15. MODERATE (statistician): the Abstract reports the post hoc check-informed variant instead of the pre-registered one, and implies a coverage benefit the data do not show

**Location.** Abstract: "In analyses designed after the locked results were known, a genomic best linear unbiased prediction shifted by the mean residual of five phenotyped entries … covered 90% in 89% of maize test environments".

**Evidence.**
- The check-informed construction (Amendment 1, CHK-E-TOL-CV with the ridge centre) was registered before any release run. It covered 95% of G2F and 89% of SoyNAM environments (results/metrics.json, release_*_reveal_k5). The Abstract does not mention it.
- Table 3 shows that revealing entries did not raise the rate:
  - G2F: GBLUP 0.89 without and 0.89 with revealed entries.
  - Leave-one-year-out: 0.92 to 0.87.
  - SoyNAM: 1.00 to 0.94.
- The benefit is width (178 to 122).

**Exact fix.** In the Abstract, before the post hoc sentence, insert:

> "In a pre-registered extension, re-centring the tolerance interval on the mean residual of five phenotyped entries of the new trial kept the per-environment rate (95% of maize and 89% of soybean environments) while narrowing the interval by about a fifth."

Then add to the post hoc sentence:

> "…; revealed entries narrowed the interval by about a third but did not raise the per-environment rate, which was 89% for the same predictor without them."

**Needs new experiment:** no.

---

## Role summaries

**(1) Chief Editor desk check.**
- Present: all mandatory statements (Data availability, Ethics, Author contributions, Funding, COI, Generative AI). The Abstract is within limit (342 words).
- Not ready to send out:
  - The rendered manuscript is incomplete: legends for Figures 7–9 and Table 3 are missing.
  - The submission DOCX/PDF and Supplement are stale (C2-9).
  - The main text is over the 12,000-word limit, and the Supplementary Material section is missing (C2-12).
  - The title is colloquial and overclaims (C2-6).
  - There are placeholders ([pending], accepted for now).
- Desk decision: return to authors for technical revision.

**(2) Statistician.**
- Done well: the environment is the unit of analysis; CIs are given; Holm correction is applied within families; post hoc labelling is generally careful.
- Problems:
  - The rate metric is computed on seed-averaged coverage (C2-4).
  - Within-year dependence is ignored in the CIs (C2-10).
  - The parametric comparator targets a different quantity (C2-7).
  - Three Abstract or Conclusions claims are stronger than, or contrary to, the evidence (C2-3, C2-5, C2-8).

**(3) Integrity auditor.**
- No evidence of fabrication or result selection. All 23 spot-checked numbers match. The Amendment 5 selection rule reproduces from dev_a/dev_b.
- Problems:
  - Disclosure of the 96 accesses is inaccurate ("frozen code", "run once", stale 38- and 65-row Table S1, outdated caption) (C2-1).
  - Amendment 6 is not in the protocol, and the pre-registration time stamps cannot be verified by readers (C2-2).
  - The provenance of the "independent" reviews is unstated (C2-11).
- These are disclosure defects, not misconduct, but they must be fixed before submission. Left unfixed, C2-1 would become FATAL at an integrity check.

**(4) Final rejector.** There is no single fatal reason. The strongest case for rejection: the paper's message (title, Abstract, Conclusions) rests on post hoc analyses designed after repeated access to the locked data, its pre-registered primary test is null, and every interval fails its own pre-registered width rule. Its central interpretive claim (avoid predicting the environment mean from covariates) is contradicted by its own best predictor, LightGBM (C2-3). If C2-1 to C2-9 are fixed and the paper is reframed as a pre-registered evaluation with clearly separated post hoc extensions, it is publishable in Frontiers.

## Scores (1–10)

| Criterion | Score |
|---|---|
| Novelty | 4 (application of known grouped and tolerance conformal ideas, honestly stated; the check-informed extension is simple) |
| Rigour | 6 |
| Statistics | 5 |
| Reproducibility | 7 (single-command pipeline and logs; public versioned archive missing) |
| Clarity | 5 |
| Journal fit | 7 |

**Recommendation: MAJOR REVISION.**
