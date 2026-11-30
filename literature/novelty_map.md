# Novelty map and prior-art defence (E.4 + E.5): conformal G×E prediction for untested environments

Date: 2026-11-29. Literature matrix: `literature/matrix.csv` (88 papers). DOI/arXiv checks: `manuscript/references/verification.csv`. All queries are in `literature/search_log.csv`; this session's rows are those dated 2026-11-29 that come after the "multi-trait" rows.

---

## WHAT EXISTS

- **Point prediction for new environments (CV0/CV00) is mature.** The model families are:
  - reaction-norm and G×EC kernels (Jarquín 2014, 10.1007/s00122-013-2243-1);
  - M×E GBLUP (Lopez-Cruz 2015, 10.1534/g3.114.016097);
  - crop-model covariates (Heslot 2014, 10.1007/s00122-013-2231-5);
  - enviromic kernels and indices (EnvRtype, 10.1093/g3journal/jkab040; Montesinos-López 2026, 10.1007/s44372-026-00730-w);
  - stacked mixed-model plus XGBoost ensembles (G3 2026, 10.1093/g3journal/jkag257);
  - structured deep learning (SINN, Genetics 2026, 10.1093/genetics/iyag204).

  The G2F competitions (10.1186/s13104-023-06421-z, 10.1093/genetics/iyae195, 10.1186/s13104-026-07629-5) score point error only.
- **Uncertainty in plant genomic prediction is model-based.** It comes in three forms:
  - PEV, reliability and CD (Henderson 1975; Rio et al. 2022, 10.1007/s00122-021-03972-2; Monte-Carlo PEV 2026, 10.1007/s00122-026-05336-0);
  - mixed-model standard errors of prediction for new locations and years (Buntaran, Forkman & Piepho 2021, 10.1007/s00122-021-03786-2; Ramakers et al. 2026, 10.1093/g3journal/jkag272);
  - Bayesian credible intervals (BGLR; AMBARTI, 10.1214/22-aoas1698; cotton BNN, 10.1007/s00122-025-05127-z), plus QRF intervals for METs (ProbStab, 10.1371/journal.pone.0352098).
- **Distribution-free inference for grouped data exists in statistics:**
  - hierarchical CP and jackknife+ (Lee, Barber & Willett, ACM JDS 2026, 10.1145/3786352 / arXiv 2306.06342);
  - two-layer hierarchical CP (Dunn, Wasserman & Ramdas, JASA 2023, 10.1080/01621459.2022.2060112);
  - multi-environment jackknife and split CP (Duchi et al., arXiv 2403.16336);
  - generalized HCP (arXiv 2608.15500);
  - weighted, group-weighted and PAC/training-conditional variants (Tibshirani 2019; Bhattacharyya & Barber 2024; Park et al. 2021; Bian & Barber 2023; Vovk 2013).
- **Calibrated or conformal intervals exist in human genetics** (CalPred 10.1038/s41588-024-01792-w; PredInterval 10.1038/s41588-025-02360-6; conformal-PGS preprints) and **in agricultural vision and agronomy** (group-conditional CP for crop/weed images, arXiv 2308.15094; CP for crop decision support, 10.1016/j.compag.2025.110559; conformal N prescriptions, 10.3389/fpls.2026.1821003).

## WHAT IT FAILS TO ADDRESS

1. **No genomic-prediction study, plant or animal, evaluates the coverage of prediction intervals for untested environments.** Model-based SEPs and credible intervals are reported (Buntaran 2021, Ramakers 2026, BNN 2026). Whether they actually reach nominal coverage when environments are left out is not shown in any abstract or full text we read.
2. **Row-level conformal and CV+ assume exchangeable plots/genotypes.** MET data are clustered by environment, so pooled calibration over-represents environments with many plots and gives no statement about a new environment.
3. **No method uses enviromic similarity (weather/soil covariates) to weight conformal calibration.** In the genomics literature, enviromic kernels are used only inside the point predictor.
4. **No study reports the distribution of within-environment coverage across environments.** That would show what fraction of new environments get coverage ≥1−α. Breeders and variety-testing agencies care about this, because yield predictions fail per environment: the rye study reports environment-wise PCC from −0.08 to 0.94.
5. **The statistical methods (HCP, multi-environment CP) have never been tested on MET/G×E data.** They have also not been tested with genomic predictors, against PEV/Bayesian intervals, or under the year-and-location shift patterns of breeding programs.

## WHY THAT MATTERS

Selection and variety-recommendation decisions for new locations and future years are made under the largest prediction errors in breeding. CV00 accuracies are as low as 0.10–0.20 in NC wheat (10.1002/tpg2.70332). An interval that is valid only "on average over plots" can badly miss in exactly the atypical environments where risk is highest. Model-based SEPs depend on the covariance model being correct. The European rye study (10.1007/s00122-026-05280-z, full text read) states that uncertainty quantification for ML/DNN G×E models "is still less established". It names jackknife+ and conformal inference as future work, which shows the community sees this as an open, wanted capability.

## WHAT THIS WORK ADDS

1. **A plant-breeding protocol in which the environment (location-year trial) is the exchangeable unit.** This covers leave-environment-out residuals and split, CV+-type and hierarchical environment-level calibration, wrapped around any G×E predictor (GBLUP-G×E, reaction norm, XGBoost-EC, stacked).
2. **An enviromic-similarity-weighted conformal variant.** Calibration environments are weighted by weather/soil similarity to the target environment. The coverage gap is analysed with the Barber et al. 2023 non-exchangeable bound, because similarity weights are not exact likelihood ratios.
3. **Evaluation of a per-environment (PAC-type) guarantee:** "with probability ≥1−δ over new environments, within-environment coverage ≥1−α". This is estimated empirically on hundreds of G2F environments and contrasted with marginal coverage.
4. **A head-to-head empirical comparison** of environment-level CP against GBLUP/G×E PEV intervals, Bayesian credible intervals (BGLR), row-level split CP, CV+/jackknife+, QRF/quantile GBM and CQR. The comparison covers CV0 (tested genotypes, new environment) and CV00 (new genotypes, new environment), and treats leave-location-out, leave-year-out and forward-in-time splits separately.

## HOW THE ADDITION WILL BE TESTED

- **Primary data:** G2F 2014–2023 (272 environments, 5,205 hybrids per the 2024 data note), with weather/soil ECs. Splits are leave-one-environment-out (LOEO), leave-location-out, leave-year-out, and forward-in-time (train ≤ year t, test year t+1).
- **Secondary and external data:** SoyNAM (multi-environment soybean), plus CIMMYT wheat (BGLR) or Brazilian maize as small-environment-count stress tests. MaizeGEP (2,382 year-county environments) is an option if access works.
- **Metrics, all computed per environment and then summarised across environments:**
  - marginal coverage;
  - the distribution of within-environment coverage, and the fraction of environments with coverage ≥1−α compared against 1−δ;
  - mean and median interval width;
  - interval (Winkler) score;
  - coverage stratified by enviromic distance to the training environments.
- **Statistics:** paired comparisons over environments (Wilcoxon signed-rank, environment-block bootstrap CIs), repeated random calibration/test environment splits, and calibration-set-size curves (how many environments are needed).
- **Ablations:** weights on/off, kernel bandwidth, EC set (weather only vs weather+soil), base predictor, and α/δ grid. A negative control checks that weighting with permuted ECs gives no improvement.
- **Falsifiable claim:** row-level CP and PEV/Bayesian intervals undercover a substantial fraction of new environments. Environment-level CP meets the (1−δ, 1−α) target at an acceptable width cost, and enviromic weighting reduces width or improves coverage in atypical environments. The study fails if environment-level CP is no better than PEV intervals on per-environment coverage.

---

## Closest works (Work → its contribution)

1. **Lee, Barber & Willett 2026, ACM JDS, 10.1145/3786352 (arXiv 2306.06342)** → hierarchical exchangeability, and hierarchical conformal/jackknife+ for predicting in a new group. "Second-moment coverage" bounds conditional miscoverage for repeated measurements. General statistics; simulations only.
2. **Dunn, Wasserman & Ramdas 2023, JASA, 10.1080/01621459.2022.2060112** → two-layer hierarchical CP (CDF pooling, single and repeated subsampling) for a new group. The method we instantiate for environments.
3. **Duchi, Gupta, Jiang & Sur 2024, arXiv 2403.16336** → multi-environment jackknife and split conformal with two coverage notions, including coverage for several test points within a new environment. Adds resizing from test-environment information. Applied to neurochemical sensing and species classification; no agriculture.
4. **Mallick, Tchetgen Tchetgen, Dobriban & Lee 2026, arXiv 2608.15500** → generalized HCP that uses a few observations from the test group. This is the analogue of a partially observed new environment (sparse testing).
5. **Fahmy, Krikun & Alkhateeb 2026, bioRxiv, 10.64898/2026.11.13.766406 (ProtCOVER)** → treats protein families as the exchangeable unit and adds density-ratio conditioning on label-free family descriptors, with family-weighted coverage and abstention. It compares against Mondrian, group-weighted and hierarchical CP. This is the same design pattern as our proposal, applied to variant-effect predictors.
6. **Tibshirani, Barber, Candès & Ramdas 2019, arXiv 1904.06019; Bhattacharyya & Barber 2024, arXiv 2401.17452** → weighted CP under covariate shift, and the improved version when the shift is defined by groups. This is the basis for enviromic weighting.
7. **Barber, Candès, Ramdas & Tibshirani 2023, Ann. Stat., 10.1214/23-AOS2276** → weighted CP with fixed, non-likelihood-ratio weights and a coverage-gap bound. This is the theory that covers similarity weights.
8. **Vovk 2013, Mach. Learn., 10.1007/s10994-013-5355-6; Park et al. 2021, arXiv 2106.09848; Bian & Barber 2023, EJS, 10.1214/23-EJS2145** → training-conditional / PAC coverage at the row level, including PAC under covariate shift. This is the guarantee type we lift to environments.
9. **Eckhoff et al. 2026, TAG, 10.1007/s00122-026-05280-z** → ML/DNN G×E prediction for untested locations and years in European rye (~23k BLUEs, no markers), using leave-E/L/Y/LY-out CV. Its full text names jackknife+ and conformal inference as future work.
10. **Buntaran, Forkman & Piepho 2021, TAG, 10.1007/s00122-021-03786-2** → random-coefficient EC models for new locations, reporting standard errors of prediction for genotypes and differences (reduced 30–38% and 12–40%). This is model-based precision; coverage is not evaluated in the abstract.
11. **Ramakers et al. 2026, G3, 10.1093/g3journal/jkag272** → reduced-rank random regression on multiple ECs that propagates reaction-norm and historical-EC uncertainty for new years (935 Australian NVT trials). SEPs fall up to 4-fold. This is model-based uncertainty for new environments, the strongest plant-side competitor.
12. **Hou et al. 2024, Nat Genet, 10.1038/s41588-024-01792-w; Xu, Ganesh & Zhou 2025, Nat Genet, 10.1038/s41588-025-02360-6** → calibrated, context-specific PGS prediction intervals and nonparametric CV-residual intervals in human biobanks. Individual-level exchangeability; no environments.
13. **Sun et al. 2026 (online 2025), TAG, 10.1007/s00122-025-05127-z** → Bayesian neural network GP with sample-specific 95% credible intervals (1385 cotton accessions). Single-environment; frequentist coverage under shift is not shown in the abstract.
14. **Shiri 2026, PLOS One, 10.1371/journal.pone.0352098 (ProbStab)** → QRF-based prediction intervals and risk probabilities for MET genotypes. No genomics, no finite-sample guarantee, no new-environment coverage.
15. **Allohibi 2026, Mathematics, 10.3390/math14214055; Shahbazi et al. 2026, Sci Rep, 10.1038/s41598-026-37450-w** → cluster-held-out conformal calibration in economics (144 economies) and in hospitals (3,793 hospitals). Pooled calibration undercovers per cluster (country-weighted 0.794 at 90%), while equal-cluster and subsampling rules restore coverage. The same empirical phenomenon we expect, in other domains.
16. **Melki et al. 2023, arXiv 2308.15094** → group-conditional CP in agriculture (crop/weed images). Shows marginal coverage fails across pedo-climatic groups, but the groups are observed at calibration time and the task is classification.
17. **de Godoy Filho et al. 2026, G3, 10.1093/g3journal/jkag257; Potze et al. 2026, Genetics, 10.1093/genetics/iyag204; Washburn et al. 2025, Genetics, 10.1093/genetics/iyae195** → the best current point predictors for new environments (stacked enviromic-genomic, SINN, G2F competition) on G2F, MaizeGEP and rice. None reports intervals; full-text keyword scans of the open-access ones found no "conformal" or "prediction interval".

## Proposed → elements no listed work has (with evidence)

| Element | Present in any listed work? | Evidence (searches returning no such work; all logged in search_log.csv) |
|---|---|---|
| Environment-level (leave-environment-out) conformal calibration for **genomic prediction / G×E** | No. The general method exists (items 1–3); a plant, animal or GP application does not. | Europe PMC `("conformal prediction" OR "conformal inference" OR conformalized) AND ("genotype by environment"…"multi-environment")` → 5 hits, none applying CP (the rye paper only mentions it as future work). Europe PMC `("conformal prediction" OR "conformal inference") AND ("genomic prediction" OR "genomic selection" OR "breeding value")` → 7 hits, none in breeding. arXiv `conformal AND "genomic prediction"` → 1 irrelevant hit. arXiv `conformal AND "multi-environment"` → only Duchi et al. OpenAlex `conformal prediction genotype by environment` / `conformal multi-environment trial` → no relevant hits. WebSearch ×3 (incl. "leave-one-environment-out" jackknife+ maize; "conformal" "Genomes to Fields") → none. |
| Enviromic (weather/soil) similarity-weighted conformal for new environments | No. Weighted CP is generic (items 6–7); ProtCOVER uses descriptor-ratio weighting for protein families. | OpenAlex `weighted conformal prediction crop yield environment`; Europe PMC `("weighted conformal") AND (environment OR crop OR agriculture OR ecology)` → 6 hits, none agricultural; WebSearch `weighted conformal prediction environmental similarity crop yield covariate shift new locations` → only generic methods. |
| Per-environment (1−δ, 1−α) guarantee evaluated empirically in METs | No. The guarantee type exists in theory (items 1, 3, 8); no MET evaluation. | Europe PMC `("coverage") AND ("genomic prediction") AND ("environment") AND ("prediction interval" OR "credible interval")` → 11 hits, none evaluating coverage for new environments (human PGS dominate); OpenAlex `leave-one-environment-out prediction interval coverage` → none relevant. |
| Coverage audit of PEV/SEP, Bayesian and QRF intervals for untested environments | No. SEPs and credible intervals are reported (items 10, 11, 13, 14) but their coverage is not checked in what we read. | Europe PMC `("prediction interval"…) AND ("untested environment(s)" OR "new environments"…) AND genomic` → 7 hits, only Buntaran 2021 relevant (precision, not coverage); Europe PMC `("uncertainty quantification") AND (G×E variants)` → 64 hits, none with coverage evaluation in title/abstract of the top results; OpenAlex `prediction error variance reliability genomic prediction new environments` → reliability papers only. |
| Jackknife+/CV+ in plant breeding | No. | OpenAlex `jackknife+ plant breeding` → only classical jackknife papers; Europe PMC `("jackknife+" OR "jackknife plus" OR "CV+") AND (breeding OR genomic OR crop)` → noise (CV+ token matches); the rye paper names it as future work. |
| Patent on conformal genomic selection | None found. | WebSearch `conformal prediction genomic selection patent` → only US 7,932,040 "Systems for genome selection" (no conformal content seen) and academic papers. |

**Prior-art verdict:** no published or preprint work found in this session does environment-level conformal calibration for genomic prediction, G×E or MET data. Nor does any found work use enviromic weighting of conformal scores or evaluate per-environment coverage in plant breeding. The method components exist in general statistics (Lee–Barber–Willett, Dunn–Wasserman–Ramdas, Duchi et al.), and an analogous design exists in protein variant-effect prediction (ProtCOVER).

## Explicit risks to novelty

1. **The core method is not new.** Hierarchical/multi-environment CP for a new group is published (Dunn et al. JASA 2023; Lee et al. ACM JDS 2026) or preprinted (Duchi et al. 2024; GHCP 2026). Duchi et al. already define a coverage notion for multiple test points inside a new environment, and Lee et al. give second-moment coverage. Our per-environment (1−δ, 1−α) target is therefore a known type of guarantee in general statistics. **Novelty must rest on four things:** the plant-breeding protocol (CV0/CV00, location- vs year- vs forward-time splits, genomic and G×E predictors), the enviromic weighting, the empirical per-environment guarantee evaluation, and the head-to-head findings against PEV and Bayesian intervals. The paper must cite items 1–4 prominently and must not claim a new conformal algorithm.
2. **ProtCOVER (bioRxiv, Nov 2026) is a close design analogue.** It uses the group as the exchangeable unit, density-ratio conditioning on label-free group descriptors, and group-weighted coverage, and it compares against group-weighted and hierarchical CP. Reviewers may read enviromic weighting as a domain port. Mitigation: present weighting as a domain-specific choice (EC kernels already used in GP), give honest non-exchangeable gap bounds (Barber 2023), and show where it helps or fails (atypical environments, year shift).
3. **The empirical phenomenon may be unsurprising.** Pooled CP undercovers per cluster, and cluster-level calibration restores coverage at a width cost. This is already shown in other domains (Allohibi 2026: country-weighted 0.794 vs 0.875–0.937 at 90%; Shahbazi 2026 hospitals; Melki 2023 agriculture images). The breeding-specific value has to come from magnitudes, from the comparison with PEV/SEP intervals, and from decision consequences (e.g., how often a top-ranked hybrid's lower bound falls below a check).
4. **Model-based competitors are strong and established in the plant community.** Buntaran 2021 and Ramakers 2026 give SEPs for new locations and years. If those turn out well calibrated on G2F, the gain of CP narrows to robustness under misspecification. Their coverage must be reported fairly, using the best-specified mixed model rather than a strawman.
5. **Guarantee validity hinges on environment exchangeability.** Forward-in-time (new year) prediction violates it, because of trends and climate drift. Only weighted/robust variants with approximate bounds apply there. The claims must separate leave-location-out (closer to exchangeable) from future-year prediction. The potato CQR preprint (10.21203/rs.3.rs-11734497/v1) already documents undercoverage (0.83–0.88 at 0.90) under climatic non-stationarity.
6. **Number of environments.** G2F (272 environments) is fine. SoyNAM and CIMMYT wheat have few environments, so environment-level quantiles become coarse and the (1−δ) statement weak. This must be reported as a limitation, with calibration-size curves.
7. **Scoop risk.** The rye group publicly listed jackknife+/conformal for G×E as future work (TAG 2026). The Montesinos-López/Crossa group publishes rapidly on new-environment GP and emphasises uncertainty quantification in a 2026 FPS review (10.3389/fpls.2026.1870471). A short time to submission matters.
8. **Search coverage limits.** Google Scholar was queried only indirectly (WebSearch). Semantic Scholar was not used because of rate limits. Patent search was a single web query, and non-English (e.g., Chinese) literature was not searched. Some 2026 preprints on Zenodo/SSRN may be missed. Re-run the exact-combination queries immediately before submission.

## Notes on evidence quality

- Full texts were read or keyword-scanned for the rye TAG 2026 paper (PMC13372854), the stacked enviromic G3 2026 paper (PMC13732439), and the G2F 2022 and 2024 data notes (PMC10353085, PMC12983533). All other matrix rows are based on abstracts, and are marked "abstract only" in the `limitations` column.
- A non-genomic conformal maize-yield study from Uganda (repository nru.uncst.go.ug) appeared only in web-search snippets. It was not verified, so it is not in the matrix.
