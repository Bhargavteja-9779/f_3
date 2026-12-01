# Real reviewer patterns: open peer reviews of work similar to ours

Task: MASTER_PROMPT.md Part J.2b. Collected 2026-12-01.
Our manuscript: environment-level conformal prediction intervals for genomic prediction under G×E in untested environments (CV0). Data: maize G2F and soybean SoyNAM. Comparators: REML PEV intervals, Bayesian ridge, quantile GBM, row-level split conformal, CV+ and CQR. Target journal: Frontiers in Plant Science.

Rules followed:
- Every source below was downloaded and its review text was read in this session: the first-round reviewer reports and, where present, later rounds and eLife assessments.
- Criticisms are paraphrased. Direct quotes are short (under 20 words) and copied verbatim.
- "Seen in" counts the distinct sources, out of 23, in which a reviewer raised the point.

## 0. Access log (what worked and what failed)

- The session's default network allowlist blocked every review host. `elifesciences.org` and `api2.openreview.net` failed with ENOTFOUND or a proxy 403. With approval, a personal cloud environment `f_3` was created that adds the review hosts.
- **OpenReview did not work.**
  - `api2.openreview.net/notes/search` worked, so candidate forums were found (e.g., Conformal Prediction for Hierarchical Data, TMLR; Boosted Conformal Prediction Intervals, NeurIPS 2024).
  - `api2.openreview.net/notes?forum=...` returned HTTP 403 `ChallengeRequiredError`, a bot challenge.
  - WebFetch could not resolve `openreview.net`.
  - No OpenReview reviews were read, and none are used here.
- **eLife:** `elifesciences.org` serves a JavaScript "Client Challenge" page. The eLife public reviews and assessments were read from Sciety instead, at `sciety.org/articles/activity/<doi>` and `sciety.org/evaluations/hypothesis:<id>/content`. These carry the eLife text verbatim.
- **PeerJ** (`peerj.com`) and **OUP** (`academic.oup.com`) returned HTTP 403.
- **nature.com and BMC/Springer pages** redirect to `idp.nature.com` or `link.springer.com`, and both were refused. The Nature Communications "Peer Review File" PDFs were downloaded directly from `static-content.springer.com/esm/...MOESM<n>_ESM.pdf` and converted with `pdftotext`.
- **F1000Research** worked; the article pages include the full reviewer reports.
- **Zenodo** worked; PREreview reviews are preserved there with their full text.
- Crossref and OpenAlex `peer-review` records were used only to find candidates. They carry metadata only, with no review text.

## 1. Source table

Relevance key:
- **H**: G×E genomic prediction, plant genomic prediction validation, or conformal prediction intervals.
- **M**: genomic or polygenic prediction, or uncertainty quantification in applied ML.
- **L**: general predictive-model validation.

| # | Paper title (short) | Venue | Year (reviews) | Review URL | Relevance |
|---|---|---|---|---|---|
| 1 | Leveraging data from the Genomes-to-Fields Initiative to investigate G×E in maize in North America | Nature Communications (Peer Review File) | 2023 | https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-023-42687-4/MediaObjects/41467_2023_42687_MOESM2_ESM.pdf | H: same G2F data, G×E, environmental covariates, year-wise CV |
| 2 | Estimating diagnostic uncertainty in AI-assisted pathology using conformal prediction | Nature Communications (PRF) | 2022 | https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-022-34945-8/MediaObjects/41467_2022_34945_MOESM2_ESM.pdf | H: applied conformal prediction under domain shift |
| 3 | Robustly enhancing crop genomic prediction accuracy through ensemble learning and iterative optimization (GEG2P) | Nature Communications (PRF) | 2026 | https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-75788-x/MediaObjects/41467_2026_75788_MOESM2_ESM.pdf | H: crop GP benchmark, leakage, tuning fairness |
| 4 | Nonlinear genomic selection index accelerates multi-trait crop improvement | Nature Communications (PRF) | 2026 | https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-69890-3/MediaObjects/41467_2026_69890_MOESM2_ESM.pdf | M: crop GS methodology (maize/wheat) |
| 5 | Improving genomic prediction accuracy of complex traits by integrating functional annotation (IFAM) | Nature Communications (PRF) | 2026 | https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-72470-0/MediaObjects/41467_2026_72470_MOESM7_ESM.pdf | M: GP method vs GBLUP, CV description, baselines |
| 6 | Robotized indoor phenotyping allows genomic prediction of adaptive traits in the field | Nature Communications (PRF) | 2023 | https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-023-42298-z/MediaObjects/41467_2023_42298_MOESM2_ESM.pdf | H: maize GP, CV1 vs CV2, G×E, BLUEs |
| 7 | Reducing herbivory in mixed planting by genomic prediction of neighbor effects in the field | Nature Communications (PRF) | 2024 | https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-52374-7/MediaObjects/41467_2024_52374_MOESM2_ESM.pdf | M/L: plant GP, population structure, cherry-picking |
| 8 | Data-driven organic solubility prediction at the limit of aleatoric uncertainty | Nature Communications (PRF) | 2025 | https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-62717-7/MediaObjects/41467_2025_62717_MOESM3_ESM.pdf | M: noise floor, heteroskedasticity, extrapolation |
| 9 | A multi-fidelity tabular prior-data fitted network for accurate prediction and uncertainty quantification (MFTabPFN) | Nature Communications (PRF) | 2026 | https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-026-75163-w/MediaObjects/41467_2026_75163_MOESM2_ESM.pdf | M/H: UQ benchmark, calibration metrics, baseline fairness |
| 10 | Uncertainty quantification with graph neural networks for efficient molecular design | Nature Communications (PRF) | 2025 | https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-58503-0/MediaObjects/41467_2025_58503_MOESM3_ESM.pdf | M: UQ novelty claims, Gaussian assumption |
| 11 | Multi-omic integration using interpretable ML reveals genetic mechanisms of trait variation and plasticity in switchgrass | eLife reviewed preprint (via Sciety) | 2026 | https://sciety.org/articles/activity/10.7554/elife.111208.1 | H: multi-environment plant prediction, plasticity |
| 12 | High-dimensional characterization of genome–environment fitness landscapes in Klebsiella pneumoniae | eLife reviewed preprint (via Sciety) | 2026 | https://sciety.org/articles/activity/10.7554/elife.112157.1 | H: genotype×environment prediction, leakage that inflates coverage and intervals |
| 13 | Risk factors affecting polygenic score performance across diverse cohorts | eLife reviewed preprint (via Sciety) | 2023–2025 | https://sciety.org/articles/activity/10.7554/elife.88149.1 | M: prediction accuracy heterogeneous across strata |
| 14 | Novel discoveries and enhanced genomic prediction from modelling genetic risk of cancer age-at-onset | eLife reviewed preprint (via Sciety) | 2023 | https://sciety.org/articles/activity/10.7554/elife.89882.1 | M: genomic prediction, external validation, comparisons |
| 15 | Haplotype function score improves biological interpretation and cross-ancestry polygenic prediction | eLife reviewed preprint (via Sciety) | 2023–2024 | https://sciety.org/articles/activity/10.7554/elife.92574.1 | M/L: cross-population prediction, robustness checks |
| 16 | Timely vaccine strain selection and genomic surveillance improve evolutionary forecast accuracy of influenza A/H3N2 | eLife reviewed preprint (via Sciety) | 2024–2025 | https://sciety.org/articles/activity/10.7554/elife.104282.1 | M: forecasting the future from genomic data, horizon, subsampling |
| 17 | Prediction of diabetic kidney disease risk using ML models: a cohort of Asian adults | eLife (via Sciety) | 2022–2023 | https://sciety.org/articles/activity/10.7554/elife.81878 | L: ML prediction, no external validation |
| 18 | Calibration and validation strategy for electromechanical cardiac digital twins | eLife reviewed preprint (via Sciety) | 2025–2026 | https://sciety.org/articles/activity/10.7554/elife.106555.1 | L: what counts as "calibration" vs "validation" |
| 19 | The use of cross-validation has overestimated the value of genomic selection in plant breeding | bioRxiv; public evaluations by Arcadia Science (Sciety/Hypothesis) | 2026 | https://sciety.org/articles/activity/10.64898/2026.01.05.697784 | H: CV design vs real breeding value; CV0/CV2 |
| 20 | ConvCGP: a CNN to predict genotypic values of rice traits from compressed genome-wide polymorphisms | bioRxiv; public annotation listed on Sciety | 2024 | https://sciety.org/articles/activity/10.1101/2024.11.20.624609 | L: single short comment (tuning cost) |
| 21 | Genomic prediction in plants: opportunities for ensemble machine learning based approaches | F1000Research (open reports, v1–v2) | 2022–2023 | https://f1000research.com/articles/11-802/v2 | H: ML vs linear GP benchmark in plants |
| 22 | Improving genomic prediction of rhizomania resistance in sugar beet by epistatic effects and feature selection | F1000Research (open reports, v1–v2) | 2023–2024 | https://f1000research.com/articles/12-280/v2 | M: plant GP, phenotype quality, CV repetitions |
| 23 | PREreview of "Out-of-sample hydrocarbon production forecasting … and inductive conformal prediction" | PREreview (Zenodo) | 2026 | https://doi.org/10.5281/zenodo.23988497 | H: conformal coverage claims, calibration/test reuse, dependence |

Totals:
- 23 sources were opened and read. Source 20 is very thin, a single comment.
- By platform: Nature Communications Peer Review Files (10), eLife via Sciety (8), other Sciety-listed preprint evaluations (2), F1000Research (2), PREreview (1).
- By relevance: H = 10, M or M/H = 9, L or M/L = 4.
- Caveats:
  - The reviewer of source 23 declares they used generative AI for ideas.
  - Sources 19 and 20 are annotation-style public evaluations, not formal journal reviews.

## 2. Recurring criticism patterns

How to read each entry:
- **Seen in** gives the number of distinct sources and their numbers.
- **Checklist** is the question an internal reviewer of OUR manuscript should ask.

### A. Novelty and positioning

**A1. Novelty overstated: a known technique relabelled or recombined.**
- Seen in: 5 (3, 4, 9, 10, 15)
- What reviewers said:
  - The core method is an existing idea under a new name. In #10, the proposed criterion is "probability of improvement", and reviewers said "this claim to novelty is overstated".
  - Ensembling is "not novel" in GP (#3).
  - "Foundation model" was judged an overstatement (#9).
  - Novelty is only incremental over prior indices (#4).
  - Reviewers asked that the abstract state the true contribution, meaning the combination and the application, not a new principle.
- Checklist: Do we present environment-level ("group-level") conformal as an application of known ideas? These include group/Mondrian conformal, leave-one-group-out CV+/jackknife+, and hierarchical/cluster conformal. Have we removed any "first" or "novel method" wording that a CP specialist would dispute?

**A2. Missing or shallow related work; key prior papers not cited.**
- Seen in: 8 (1, 2, 4, 8, 10, 13, 15, 21)
- What reviewers said:
  - Reviewers named specific omitted papers. In #1 these were earlier G2F G×E analyses, Rogers and Holland, and Millet et al. In #2 it was the authors' own earlier CP pathology paper. #21 cited Azodi et al.'s benchmark.
  - They criticised long reference lists "lumped" together without engagement (#10).
  - They asked authors to relate results to existing conceptual models (#13, #15).
- Checklist: Do we cite and engage with the following?
  - Previous G2F/SoyNAM G×E and enviromics GP papers, including the G2F prediction competition.
  - Prior uncertainty work in GP: PEV/reliability, Bayesian credible intervals, quantile GP.
  - The conformal literature on grouped, clustered and covariate-shift settings.
  - Does each citation say how our work differs?

**A3. No link to domain theory (quantitative genetics).**
- Seen in: 4 (3, 4, 6, 13)
- What reviewers said:
  - The ML method is treated as a black box with no variance decomposition (#3).
  - Classic selection theory, meaning accuracy of indirect selection and relative efficiency, was ignored (#6).
  - An index was not derived by optimisation (#4).
  - There was no conceptual model explaining the results (#13).
  - In #3, a reviewer wrote: "A Nature paper in genomic prediction must quantify uncertainty, cross-trait variance, and bias–variance tradeoffs."
- Checklist: Do we explain in quantitative-genetic terms why REML PEV intervals under-cover in new environments? Candidate explanations are missing G×E variance, a misspecified environment effect, and heteroskedastic residuals. Do we relate interval width to h², G×E variance and reliability?

**A4. Over-interpretation and claims beyond the evidence.**
- Seen in: 6 (3, 11, 12, 13, 21, 23)
- What reviewers said:
  - SHAP or association results were read as causal or mechanistic (#3, #11, #12).
  - Confounders and colliders behind stratified accuracy differences were not considered (#13).
  - General claims came from narrow scenarios. In #21: "As many studies have shown, the best method is trait and scenario dependent." #23 drew general claims from three wells.
- Checklist: Are statements that conformal "guarantees" coverage, or that one method is "best", limited to the traits, crops and CV0 scenarios we tested? Do we avoid implying the intervals explain G×E biology?

**A5. Practical meaning for the end user is unclear.**
- Seen in: 5 (2, 6, 16, 19, 3)
- What reviewers said:
  - Reviewers asked what an output means operationally. In #2, it was unclear whether flagging 22% of predictions is good or bad, and a reviewer said the authors "failed to convince me that this method really improves on the SOTA".
  - They asked whether a recommendation is feasible in practice (#16).
  - They asked whether CV gains translate to realised genetic gain (#19).
  - They asked whether added complexity is cost-effective for breeding (#3).
- Checklist: Do we show how environment-level intervals change a breeding or testing decision? Examples are environment-level risk, choosing where to test, and ranking under uncertainty. Do we put interval widths in agronomic units such as t/ha or days?

### B. Validation design and leakage

**B1. Selection, tuning or optimisation done outside the CV loop (leakage).**
- Seen in: 4 (3, 12, 21, 23)
- What reviewers said:
  - GA weights and hyperparameters were tuned globally before evaluation, and the validation and test sets may overlap (#3, two reviewers).
  - Features were selected using all samples. In #12: "GWAS-derived features appear to have been selected using all isolates rather than within each training fold." The reviewer added that this biased "correlation, coverage and interval estimates upward".
  - In #21, PCs were computed on all data; "you need to calculate principal components with only training dataset".
- Checklist: Are all of the following computed inside each outer fold, on training environments only?
  - Hyperparameter tuning for GBM, ridge and quantile models.
  - Standardisation of environmental covariates.
  - PCA of markers or ECs.
  - Kinship scaling.
  - Any feature screening.
  - Is there a nested loop for tuning?

**B2. Calibration data reused as test data (conformal-specific).**
- Seen in: 2 (23, 3)
- What reviewers said:
  - In #23: "The same data is used to calibrate and to test." The guarantee requires disjoint calibration and test sets, so the reviewer asked for separate train, calibration and blind-test parts.
  - #3 raised the analogous concern for ensemble weights.
- Checklist: For each held-out (CV0) environment, are the calibration residuals taken only from other environments, never from the target environment? For CV+ and jackknife+, is the target environment wholly excluded from every fitted model whose residuals are used?

**B3. The CV scheme must match the claimed prediction problem.**
- Seen in: 5 (1, 5, 6, 19, 23)
- What reviewers said:
  - In #6 the reviewer asked for both leave-genotype-out (CV1) and random-plot (CV2) schemes: "These CV schemes represent very different prediction problems and would yield very different results."
  - #19 argued that common CV schemes overestimate the value of GS. A commenter argued that CV0/CV2 come closer to phenotype prediction than breeding-value prediction.
  - #1 asked why G×year was omitted, given that the folds were years.
  - #5 noted "repeated random splitting is not equivalent to standard k-fold cross-validation".
  - #23 praised a time-ordered blind test.
- Checklist:
  - Is "untested environment" defined precisely? It could mean leave-one-environment-out, leave-one-location-out, leave-one-year-out, or forward-in-time.
  - Do we report the harder schemes (new year, new location) separately from leave-one-environment-out?
  - Do our split names match the standard CV0/CV00 definitions?

**B4. Population structure, relatedness or lineage confounding.**
- Seen in: 6 (3, 6, 7, 12, 13, 21)
- What reviewers said:
  - Folds should be stratified by population or environment (#3).
  - PCs should be included or structure assessed (#6).
  - "Genome rotation" was suggested instead of random genotype sampling (#7).
  - Lineage confounding can inflate prediction (#12).
  - Stratification can differ across covariate strata (#13).
- Checklist: In SoyNAM, do families or RIL populations leak across folds? In G2F, do testers, hybrids or years overlap? Do we report coverage when the test environment also contains new genotypes or families (CV00-like)?

**B5. No independent external validation.**
- Seen in: 6 (2, 9, 11, 13, 14, 17)
- What reviewers said:
  - Reviewers asked for a held-out cohort or dataset distinct from the training source (#13). #14 was praised for providing one (Estonian Biobank).
  - The lack of any validation dataset was noted (#17).
  - Stability across years and sites was untested (#11).
  - A single fixed 90/10 split may inflate results (#9).
  - Results should be extended to other cohorts (#2).
- Checklist: Beyond within-dataset CV0, do we validate on a later G2F year that was not used in any development step, or on a second crop (SoyNAM) without re-tuning? Is any hyperparameter or design choice made after looking at the test environments?

**B6. Phenotype construction and trial design not described.**
- Seen in: 5 (1, 6, 11, 12, 22)
- What reviewers said:
  - The trial design was not described, and it was unclear how BLUEs were formed and whether design effects were removed (#1).
  - Correlations of BLUEs are not genetic correlations, and estimates carry error (#6).
  - There were questions about randomisation, replication and spatial correction (#11, #12).
  - Replicates per genotype and heritability should be reported (#22).
- Checklist: Do we state exactly how the plot-level, environment-level or BLUE targets were built? Do intervals target the observed phenotype or the genetic value? Do we report environment-level h² and the number of replicates, given that low-h² environments widen the irreducible error?

### C. Baselines and tuning fairness

**C1. Baselines under-tuned or given less data or budget.**
- Seen in: 4 (3, 5, 9, 4)
- What reviewers said:
  - Reviewers asked whether baselines got the same Optuna or tuning budget (#3).
  - In #9: "The multi-fidelity baselines are nerfed and have restricted data access." Another #9 reviewer asked whether baselines were individually optimised or used defaults.
  - Baselines were unbalanced across datasets (#5).
  - #4: In the first round, reviewers objected that the index weights were fixed by breeders instead of being optimised. They also asked for a comparison of 8 GS cycles against 6 phenotypic-selection cycles over the same time.
- Checklist:
  - Do REML PEV intervals, Bayesian ridge and quantile GBM use the same environmental covariates and kernel information as our method?
  - Are they tuned with the same budget and the same nested CV?
  - Does any baseline lack access to information our method uses, such as ECs?

**C2. Missing, outdated or trivial-comparison baselines.**
- Seen in: 9 (2, 5, 9, 10, 14, 15, 21, 23, 1)
- What reviewers said:
  - Reviewers asked for comparison with other UQ methods (#2, #10).
  - Modern methods replace the old ones (#9, #5).
  - Simple baselines were requested, such as "repeat the last value" or decline curves (#23).
  - Linear alternatives were requested for a neural network (#15).
  - Prior analyses of the same dataset should be compared (#1).
- Checklist: Do we include the following?
  - The naive interval: ± a quantile of residuals pooled over all training environments.
  - A Gaussian interval with an added G×E variance component, such as a factor-analytic or reaction-norm model.
  - Group-conditional or Mondrian CP.
  - Weighted CP for covariate shift using EC similarity.
  - Is the row-level split CP baseline implemented in the way its proponents intend?

**C3. Missing ablation and sensitivity analysis.**
- Seen in: 7 (3, 4, 5, 9, 10, 15, 18)
- What reviewers said:
  - In #9: "There is absolutely no ablation of key components."
  - Reviewers asked for convergence curves and an iteration ablation (#3).
  - They asked for simulations varying sample size and h² (#4).
  - They asked about the effect of the number of annotations (#5).
  - They asked for robustness to window shifts (#15).
  - They asked about sensitivity to computational parameters (#18).
- Checklist: Do we vary each of the following?
  - The number of calibration environments.
  - The nonconformity score (absolute vs normalised).
  - The base predictor.
  - The EC set.
  - α (at several levels, not only 90%).
  - Do we show which component drives the coverage gain?

**C4. Computational cost not reported.**
- Seen in: 6 (3, 4, 5, 9, 20, 21)
- What reviewers said: Reviewers asked for training and inference time, hardware, and cost against gain. In #20 a reviewer asked how intensive hyperparameter search was.
- Checklist: Do we report wall-clock time and hardware for leave-one-environment-out CV+ (n_env refits) compared with REML and split CP?

### D. Statistics

**D1. No uncertainty on performance estimates, and no formal paired tests.**
- Seen in: 5 (3, 6, 9, 14, 22)
- What reviewers said:
  - Reviewers asked for SD or SE across folds and for paired or Wilcoxon tests (#3, #9).
  - CIs on reported correlations were requested (#6).
  - More CV repetitions were requested, 50–100 instead of 10 (#22).
  - A seed-robustness check was requested for stochastic optimisation (#3 R2, #9).
  - In #14, a "winner's curse" concern was raised for a power comparison.
- Checklist: Do coverage and width differences between methods come with environment-level CIs, for example from a bootstrap over environments? Are there paired tests across environments, multiple seeds, and multiplicity control across traits and datasets?

**D2. Wrong or insufficient metrics, or averaging incomparable metrics.**
- Seen in: 4 (2, 3, 5, 8)
- What reviewers said:
  - Pearson correlation alone is insufficient; RMSE, MAE and R² relative to h² were requested (#3).
  - Averaging AUC and r improvements is invalid (#5).
  - Threshold-based metrics such as PPV and NPV were requested (#2).
  - Alternative explanations for an RMSE plateau were raised (#8).
- Checklist: Do we report the following, without averaging coverage across traits in a way that hides failures?
  - Marginal coverage.
  - Environment-conditional coverage, meaning the distribution of per-environment coverage.
  - Mean and median width.
  - Interval score or Winkler score, or CRPS.

**D3. Distributional assumptions not justified (Gaussian, homoscedastic, normal phenotypes).**
- Seen in: 4 (7, 8, 10, 3)
- What reviewers said:
  - A Gaussian predictive assumption was questioned (#10).
  - Heteroskedastic noise was raised (#8).
  - Non-normal phenotypes were analysed with normal models (#7).
  - Parametric p-values were unreliable in a complex pipeline (#3).
- Checklist: Do we diagnose why parametric PEV intervals fail? Is it non-normality, between-environment heteroskedasticity, or unmodelled G×E? Is the comparison with conformal fair to a properly specified mixed model?

### E. Coverage and calibration claims

**E1. Claimed guarantee does not match reported coverage, or coverage is reported inconsistently.**
- Seen in: 3 (23, 2, 12)
- What reviewers said:
  - In #23: "The 95% claim does not match the results." The reviewer asked for coverage reported the same way for every unit and model.
  - Leakage biases coverage and interval estimates upward (#12).
  - Reviewers asked what a flag rate means (#2).
- Checklist:
  - Does every claim of "guaranteed" coverage state the exchangeability unit (environments) and the finite-sample form, e.g. ≥ 1−α under exchangeable environments?
  - Is the guarantee marginal over environments, not per environment?
  - Is empirical coverage reported for every dataset, trait, method and α, including the failures?

**E2. Calibration diagnostics too thin.**
- Seen in: 3 (8, 9, 10)
- What reviewers said:
  - Coverage, NLL, CRPS, ECE and calibration curves were requested instead of a single divergence metric (#9, two reviewers).
  - Reviewers asked for the noise floor to be quantified from replicate measurements (#8).
  - UQ metrics should be defined on first use (#10).
- Checklist: Do we show calibration curves of coverage against nominal level across α in {0.5, …, 0.95}? Do we show the per-environment coverage distribution, and the width–error relationship (adaptivity)?

**E3. Exchangeability or independence assumption violated.**
- Seen in: 3 (23, 2, 16)
- What reviewers said:
  - Temporal autocorrelation breaks the CP assumption, and reviewers suggested time-series CP (#23).
  - Systematic domain shift was raised (#2).
  - Results depend on the forecast horizon (#16).
- Checklist: Are G2F environments plausibly exchangeable when years or locations differ systematically, for example through trends over years or regional clusters? Do we test leave-one-year-out or forward-in-time splits, and discuss weighted or adaptive CP when exchangeability fails?

**E4. Performance varies across subgroups or strata.**
- Seen in: 5 (2, 8, 13, 16, 11)
- What reviewers said:
  - Accuracy varies markedly by covariate stratum (#13).
  - Errors are biased for certain solute classes (#8).
  - Test sets were small (#2).
  - Regional sampling bias was raised (#16).
  - Effects were trait-dependent (#11).
- Checklist: Do we report coverage by environment type, such as stress vs non-stress, region, year and trait? Do we report whether any group of environments is systematically under-covered?

**E5. Aleatoric and epistemic uncertainty not distinguished.**
- Seen in: 3 (8, 9, 10)
- What reviewers said: Reviewers asked whether an error plateau is irreducible noise or model limitation (#8). They noted that a single UQ score does not separate the two sources (#9).
- Checklist: Do we separate within-environment residual noise (plot error, low h²) from between-environment model error (G×E misspecification)? Do we show how each contributes to interval width?

### F. Generalisation

**F1. Broad applicability claimed beyond the data tested.**
- Seen in: 7 (2, 3, 5, 10, 11, 21, 23)
- What reviewers said:
  - A method was claimed for plant breeding but tested without plant data (#5).
  - "Cross-species" stability was asserted without evidence (#3).
  - Benchmarks were synthetic only (#10).
  - Generalising from two environments (#11) or three wells (#23) was criticised.
- Checklist: Are conclusions limited to maize hybrids (G2F) and soybean RILs (SoyNAM)? Do we discuss what changes for clonal, polyploid or animal settings, or say that it is not tested?

**F2. Extrapolation or domain shift between training and target environments.**
- Seen in: 5 (1, 2, 6, 8, 16)
- What reviewers said:
  - Whether training years adequately sample the stress space of test years (#1).
  - A model trained on one scanner was tested on another, and the reverse was requested (#2).
  - Transferability from indoor platforms to the field (#6).
  - Extrapolation failure on new chemical classes (#8).
  - Effects of horizon and subsampling (#16).
- Checklist: Do we quantify how far each test environment lies from the training environments in EC space? Do we show coverage as a function of that distance, so that coverage loss for novel environments is visible?

**F3. Dataset or benchmark representativeness and quality.**
- Seen in: 5 (1, 4, 9, 16, 21)
- What reviewers said:
  - Whether the data set can really serve as a benchmark (#1).
  - Non-standard benchmarks and normalised metrics were used (#9).
  - Simulated allele frequencies were unrealistic (#21).
  - Too few traits were studied (#4).
  - Heavy subsampling was used (#16).
- Checklist: Do we justify the environment, trait and year subsets used? Do we report how many environments were dropped and why? Do we use the standard G2F and SoyNAM releases with version and checksum?

### G. Reproducibility

**G1. Code or data unavailable, broken links, no pinned environment.**
- Seen in: 8 (1, 2, 3, 8, 9, 10, 22, 16)
- What reviewers said:
  - The code link did not work (#1).
  - Code was not available (#2).
  - A container or Conda file was requested (#3).
  - Pinned versions, seeds and scripted downloads were requested (#9).
  - The web tool errored (#8).
  - A GitHub link was wrong, and the data were available only on request (#22).
  - #16 was praised for documented code.
- Checklist: Is the following in place?
  - One command that reproduces every table and figure from raw downloads, with checksums.
  - A lock file or container.
  - Fixed seeds.
  - A working DOI for code (e.g., Zenodo).

**G2. Method details insufficient to replicate.**
- Seen in: 8 (1, 2, 3, 5, 9, 10, 22, 23)
- What reviewers said: Missing details included the following.
  - GA and hyperparameters, data encoding and preprocessing (#3).
  - Crop-model version and calibrated parameters (#1).
  - Description of the base AI model (#2).
  - The variance-component merging step (#5).
  - How perturbations are generated (#9).
  - Mathematical assumptions (#10).
  - The germplasm used (#22).
  - A table of settings and the amount of imputation (#23).
- Checklist: Do Methods or the Supplement give the following?
  - The exact nonconformity score.
  - The quantile formula, including the finite-sample correction.
  - How environments are grouped.
  - The REML model formula and the PEV-to-interval conversion.
  - The quantile-GBM tuning grid.
  - EC derivation and imputation rates.

### H. Writing and presentation

**H1. Clarity, length, structure and terminology.**
- Seen in: 10 (1, 3, 5, 6, 10, 11, 13, 21, 22, 23)
- What reviewers said:
  - The introduction lacked focus, and objectives contained results (#1).
  - Text was repetitive and figures overcrowded (#3, #22).
  - The paper was too long (#21).
  - Jargon limited accessibility (#13).
  - It was unclear which data type was analysed (#11).
  - Terms were misused, such as k-fold vs repeated splits (#5).
  - Acronyms and units were undefined (#10).
  - Matrix notation needed fixing (#6).
  - Metric directions were explained backwards (#23).
- Checklist:
  - Do we define CV0, coverage, width, exchangeability, PEV and "environment" once, early, for plant breeders?
  - Is the abstract readable without CP background?
  - Are figure axes in agronomic units?

**H2. Text, tables and figures inconsistent.**
- Seen in: 5 (2, 5, 7, 11, 23)
- What reviewers said:
  - Table values were copied between wells, and bias equalled MAE (#23).
  - Text claims did not match the figure (#11).
  - A method mentioned in the Discussion had no results (#5).
  - An r value differed between text and figure (#7).
  - Proportions and percentages were mixed (#2).
- Checklist: Is every number in the abstract and text generated by script from the same results file as the tables? Has a final automated consistency check been run?

**H3. Selective reporting or cherry-picking.**
- Seen in: 4 (7, 13, 5, 23)
- What reviewers said:
  - Validation pairs were hand-picked; untested pairs should be shown "to avoid cherry-picking" (#7).
  - The selection of covariates and traits was not justified (#13, #5).
  - Results were given for one unit only (#23).
- Checklist: Do we report all traits and datasets that were run, including those where our method does not beat the baselines? Were the analysis choices fixed in advance and logged in STATE/LOG?

## 3. Ten most frequent patterns, ranked for our manuscript

Ranked by how often reviewers raised them, weighted by relevance to CV0 conformal intervals:

1. **B1/B2. Leakage and calibration-test reuse.** Tuning, feature selection or PCs computed on all data, or conformal calibration that touches the target environment. Sources 3, 12, 21, 23.
2. **C2. Missing or weak baselines.** This includes naive, group-conditional and G×E-aware parametric intervals. Seen in 9 sources.
3. **B3. CV scheme must match the claim.** Precise CV0 definition, plus new-year and new-location variants. Sources 1, 5, 6, 19, 23.
4. **E1. Coverage claims must match the evidence.** State the exchangeability unit, report coverage everywhere, and say that the guarantee is marginal. Sources 23, 12, 2.
5. **C1. Baseline tuning fairness.** Equal information, equal budget and the same nested CV. Sources 3, 5, 9.
6. **D1. Uncertainty and paired tests on the performance metrics themselves.** Seen in 5 sources.
7. **E4/F2. Coverage heterogeneity across environments and under shift.** Conditional coverage, and coverage against EC distance. Seen in 9 sources.
8. **A2/A1. Positioning against prior work.** Cover prior G2F/SoyNAM G×E prediction work and grouped/covariate-shift conformal, and do not overstate novelty. Seen in 8 and 5 sources.
9. **G1/G2. Reproducibility and method detail.** Code, environment and exact formulas. Seen in 8 sources each.
10. **C3. Ablation and sensitivity.** Number of calibration environments, score function, α and base learner. Seen in 7 sources.
