# DECISIONS

## 2026-11-29 D: Target journal = Frontiers in Plant Science
Alternatives: Microbiology (4.45), Endocrinology (3.90), Forests & Global Change (3.85), Marine Science (3.80), Physiology (3.75).
Reason: highest weighted score (4.75): JIF 5.9 (Q1, Plant Sciences 33/286), measured median 57 d (n=73, IQR 42–77,
69.9% ≤70 d), and large computational sections with abundant public data. No journal met the preferred ≤50-d median.
Section to be fixed after topic choice using a 12-month section-level sample.
## 2026-11-29 E.3: Topic = C3 conformal G×E prediction intervals for untested environments
Alternatives: C2 row-level conformal GP intervals, C1 conformal selection, C17 multi-trait conformal, C4 plant scRNA
conformal annotation. C5, C13, C15, C7 failed the kill test (literature/kill_test.md).
Reason: sibling diversification rule (position 3 of 5 passing candidates) and highest novelty score; real gap
(conformal for G×E named as future work in a 2026 TAG paper; no plant study found); CPU-feasible; multi-species data.
## 2026-11-29 Data sources
- G2F: Improved G2F 2014–2017 (Zenodo 6366736; 84 env, 707 hybrids with parental genotypes, weather time series) instead of
  the 7.9 GB G2F 2022 competition bundle (download ~2.7 h at 0.8 MB/s; CyVerse original blocked by Cloudflare).
  Alternative considered: Zenodo 7830071 bundle. Reason: compact, CC-BY, contains curated environmental covariates.
- SoyNAM (CRAN, quality-assured objects) as the second species/external dataset; 18 environments with yield.
- SoyNAM EC from NASA POWER at assumed research-farm coordinates (exact coordinates unpublished) — limitation.
- Pre-specified label-free preprocessing (SNP QC thresholds, hybrid = parental mean, EC period means) fixed before modelling.

## 2026-12-01 Title selection (H.2) — provisional, recheck after SoyNAM results and after each review round
25 candidates scored 1-5 on: finding, understandable, search terms, specific, no hype, no acronyms, length. Top 5:
- (33/35) How reliable are prediction intervals for genomic prediction in untested environments? Evidence from maize and soybean trials [17 words]
- (33/35) Calibrating prediction intervals across environments for genomic prediction of yield in untested environments [13 words]
- (32/35) Reliable uncertainty for genomic prediction in untested environments of maize and soybean multi-environment trials [14 words]
- (32/35) Per-environment coverage guarantees for genomic prediction intervals in multi-environment trials [10 words]
- (32/35) Calibrating genomic prediction intervals across environments: maize and soybean evidence [10 words]
Choice (provisional): "How reliable are prediction intervals for genomic prediction in untested environments? Evidence from maize and soybean trials" — question-led, contains the search terms (prediction intervals, genomic prediction, untested environments, maize, soybean), no acronyms, no hype; the answer is given in the abstract. Running title: "Prediction intervals for untested environments".
All 25 candidates with scores: How reliable are prediction intervals for genomic prediction in untested environments? Evidence from maize and soybean trials (33); Calibrating prediction intervals across environments for genomic prediction of yield in untested environments (33); Reliable uncertainty for genomic prediction in untested environments of maize and soybean multi-environment trials (32); Per-environment coverage guarantees for genomic prediction intervals in multi-environment trials (32); Calibrating genomic prediction intervals across environments: maize and soybean evidence (32); Quantifying uncertainty of genomic predictions for untested environments with environment-level conformal calibration (31); Prediction intervals for genomic prediction in untested environments must be calibrated across environments, not plots (31); Genomic prediction intervals for new environments: calibration across environments restores coverage (31); Environment-level conformal prediction for genomic prediction across environments in maize and soybean (31); Environment-level conformal calibration gives reliable prediction intervals for genomic prediction in untested environments (31); Row-level conformal and mixed-model intervals under-cover untested environments in genomic prediction (30); Prediction intervals for untested environments: a pre-registered comparison of conformal and mixed-model methods in maize and soybean (30); Mixed-model standard errors and conformal intervals for genomic prediction in untested environments (30); Environment-level calibration of prediction intervals for genomic prediction with genotype-by-environment interaction (30); Distribution-free prediction intervals for genotype yield in untested environments (30); Calibrated prediction intervals for yield of tested genotypes in untested environments (CV0) (30); When is a genomic prediction interval trustworthy in a new environment? (29); Uncertainty quantification for genomic prediction across environments using environment-level conformal inference (29); Prediction intervals that hold in new environments: environment-level conformal calibration for genomic selection (29); Few phenotyped checks and environment-level calibration give reliable intervals for genomic prediction in new trials (29); Conformal prediction meets genotype-by-environment interaction: intervals for untested environments (29); Conformal prediction intervals for untested environments in genomic prediction: environments, not plots, are the exchangeable units (29); Beyond point accuracy: calibrated intervals for genomic predictions in untested environments (29); Tolerance-type conformal intervals guarantee coverage of individual untested environments in genomic prediction (28); Environmental covariates do not sharpen, but environment-level calibration secures, genomic prediction intervals (28)
- 2026-12-01 amendment: author guidelines (journal_selection/author_guidelines.md) prefer "a statement of the main result" and discourage question-only titles -> provisional title changed to the top-scoring statement title: "Calibrating prediction intervals across environments for genomic prediction of yield in untested environments" (33/35). Will be sharpened into a finding statement once SoyNAM results are known (e.g. "Environment-level calibration makes prediction intervals for genomic prediction in untested environments reliable").

## 2026-12-03T14:00Z User instruction (session 17)
- Focus mainly on major issues, not minor ones. Review rounds: resolve fatal/major findings; minor/moderate polish only if cheap. Alternative (full polish of all minor items) rejected per user.

## 2026-12-03 E.6.5 novelty iteration 2 (session 19)
Diagnosis: gate v2 failed only on novelty (2 < P75 3); E-SCP/E-CVplus/E-TOL apply known grouped-conformal results.
Proposals: (1) studentized-LMM tolerance score (rejected: SEP nearly constant within a new env, no width gain);
(2) shift-invariance proposition for check-informed tolerance + dev-only shift simulation (CHOSEN: explains G2F 2017
result, cheap, no test access); (3) adaptive k selection rule; (4) Mondrian per-region tolerance; (5) GxE-slope offset
(revealed entries estimate env slope as well as offset; needs k>=10, weak at k=5).
Choice (2) -> Amendment 3 / E15. Result: CHK-E-TOL-CV rate 0.909 at all m (invariance confirmed); E-TOL-CV 0.916->0.412,
LMM-SEP 0.650->0.274, CHK-LMM 0.673->0.623 at m=2. Manuscript: Methods 2.4 proposition, Results 3.6 para, Discussion 4.3.
- R0-R13 grouping decision (session 20): 14 roles run as 5 independent fresh subagents (presentation; domain/novelty/AE; statistics/rejector/integrity; code/compute/reproduction; data/competitor). Alternative: 14 separate agents. Reason: user asked to use tokens wisely; each agent still gets only manuscript+repo (J.1).

## 2026-12-03 (session 21) Reframing after R0-R13 and post hoc analyses
- Decision: reframe the paper as an evaluation study. Reason: the predictor-free reference (D4) and leave-one-year-out (D5) show that for absolute yield the per-environment coverage of environment-level tolerance calibration is governed by the spread of environment means, not by the genomic predictor; the novelty of the constructions themselves is limited (Duchi 2024, Dunn 2023). Alternatives considered: (a) keep the method framing (rejected: contradicted by D4 and by R02/R10/R11); (b) drop absolute yield and report only centred yield (rejected: selective reporting).
- Title (H.2, recheck): top candidates (statement titles, scored on finding/clarity/search terms/specificity/no hype/no acronyms/length):
  1. "Calibration across environments, not genomic information, governs the coverage of prediction intervals for yield in untested environments" (chosen; 18 words)
  2. "Prediction intervals for yield in untested environments must be calibrated across environments: evidence from maize and soybean"
  3. "Environment-level calibration of prediction intervals for genomic prediction in untested environments: a pre-registered evaluation"
  4. "How well do prediction intervals cover untested environments? A pre-registered evaluation in maize and soybean trials" (question title discouraged by guidelines)
  5. "Calibrating prediction intervals across environments for genomic prediction of yield in untested environments" (previous; overstates the genomic role)
- User instructions (session 21): fix FATAL/MAJOR issues only, leave MINOR; run all experiments requested for novelty (no deferral to limitations). Authors: P N Bhargav Teja (first), second author placeholder (corresponding), both VIT Vellore; no funding; no competing interests; code available on request.
- 2026-12-03 (later, session 21): title revised after GBLUP results (G2F GBLUP best point predictor and best interval score among per-environment-protecting intervals): "Prediction intervals for yield in untested environments need calibration across environments: a pre-registered evaluation in maize and soybean" (19 words). Previous choice overstated "not genomic information".

## 2026-12-04 Session 22 — novelty iteration 2 (user: stop reviews, improve novelty, run experiments first)
Context: R0-R13 showed the per-environment coverage of E-TOL-CV comes mainly from width (grand-mean null + E-TOL-CV matches it).
The strongest existing result is check-informed calibration (CHK-E-TOL-CV: G2F 2017 k=5 env rate 0.95, width 133, IS 142
vs LMM-SEP 0.68/140/176). Direction: make check-informed intervals sharper while keeping the per-environment guarantee.
Candidate centres (all fitted on training environments only; same reveal rule applied to every calibration environment):
  C1 rn_ridge + check offset (existing CHK-E-TOL-CV), C2 null + check offset, C3 GBLUP + check offset,
  C4 CHK-RN: genomic reaction norm y = mu + g_g + (1 + b_g) h_e, g_g and b_g genomic (REML ridge on marker PCs),
     h_e of the new environment estimated from its k revealed entries.
Candidate scales: S0 none; S1 environment scale from the revealed residuals (shrunk towards the pooled scale).
DEVELOPMENT PROTOCOL (fixed before any run): G2F development environments only (2014-2016). Two designs:
  (a) dev_g2f environment folds, seeds 0-4 (25 folds); (b) leave-one-development-year-out (3 folds, year shift).
  alpha = delta = 0.10, k in {1,3,5,10}, primary k = 5, random reveal (as Amendment 1).
SELECTION RULE: among centre x scale variants whose env_guarantee_rate (tolerance version) is >= 0.90 in design (a) and
>= 0.85 in design (b), choose the lowest mean interval score averaged over (a) and (b) at k = 5. The chosen variant is
then registered as Amendment 5 and run ONCE on the G2F 2017 locked test and on SoyNAM (LOEO), reported as post hoc
relative to prereg-v1 with all variants' dev results in the Supplement. The test year is NOT used for selection.
- 2026-12-04 Selection (rule above, dev only): passing variants at k=5: C2-S1, C3-S0, C3-S1, C4-S0, C4-S1. Lowest mean IS:
  C3-S0 (GBLUP + check offset, no scaling; 139.5) -> registered as Amendment 5 (CHK-GBLUP-E-TOL-CV). Run once on G2F
  2017 (seeds 0-9) and SoyNAM LOEO (seeds 0-4), with C1/C2 (ridge/null + check offset) as disclosed comparators.

## 2026-12-04 Session 22 — Amendment 6 experiment battery (user: more and more varied experiments)
All exploration on G2F development environments (designs a = env folds seeds 0-4, b = leave-one-dev-year-out);
then ONE consolidated locked run (G2F 2017 + SoyNAM LOEO + all-year LOYO), logged. Pre-specified questions:
 X1 How many checks? k in {0,1,2,3,5,10,20}; width/IS curves; "checks needed to match a model-based interval".
 X2 Which entries to phenotype? placement rules: random | most-tested genotypes | genomically diverse (farthest-point on
    marker PCs) | genomically central (closest to the trial centroid). Chosen on dev by lowest IS at k=5 among rules
    with rate >= 0.85 in both designs; others reported.
 X3 Year-shift stress: common shift m*SD(env means), m in {-2,-1,0,1,2}, added to test yields after fitting.
    Expectation (proposition, Methods 2.4): check-offset methods invariant; no-check methods collapse.
 X4 Calibration size: training environments subsampled to {10, 20, 30, all} (dev folds), C3 at k in {0,5}.
 X5 Conditional coverage: per-environment coverage separately for genotypes tested in >= 1 training environment
    vs never tested (CV1-like vs CV00-like rows); target >= 0.90 for both groups.
 X6 Leave-one-year-out over all four G2F years (2014-2017) for C1/C2/C3 at k in {0,5} (locked run; 2017 fold reuses
    the test year, disclosed).
Primary method throughout: C3-S0 (GBLUP + check offset, Amendment 5).
 X7 Simulation with known truth (no observed phenotypes used; G2F marker PCs give realistic relatedness). Factors:
    env-scale heterogeneity tau in {0, 0.35} (sd_j = sigma*exp(N(0,tau^2))), common shift of new environments
    m in {0, 2} x sigma_E, GxE share {low, high}, training environments {20, 60}. 200 replicates per cell, 20 new
    environments each. Methods: null/GBLUP + E-TOL-CV (k=0), null/GBLUP + check offset (k=5), parametric mixed-model
    interval (homoscedastic, REML-free moment estimates) without and with check BLUP. Metric: share of new environments
    with coverage >= 0.90 (target 0.90), mean width.
- 2026-12-04 X2 selection (dev rule): k=5 mean IS over designs a/b: random 139.5, diverse 134.5, central 149.5,
  tested 150.0; all pass rate >= 0.85 -> "diverse" (farthest-point on marker PCs) is the preferred placement. The locked
  run reports all four rules; the primary method stays C3 + random placement (Amendment 5), diverse is a secondary result.
