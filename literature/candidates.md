# Candidate research directions (E.1 + E.2): 2026-11-29

Scope: an Original Research article in *Frontiers in Plant Science* (Plant Bioinformatics / Technical Advances / Plant Breeding / Sustainable and Intelligent Phytoprotection).
Constraints: CPU only (4 cores, 15 GB RAM), public data that can be downloaded by script, at least 2 datasets (one used for external validation), at least 5 baselines, ablations, several seeds, and proper statistics.

The search log has 159 queries in `literature/search_log.csv`. They ran against OpenAlex, Europe PMC, Crossref, arXiv, WebSearch, Zenodo, Dryad and Recherche Data Gouv.
Every DOI cited below was seen in a search or API response in this session and resolved through the doi.org handle API, which returned HTTP 200 for all 89 DOIs in this file.

Scores run from 1 to 5. N = novelty, F = feasibility (CPU and data), D = data quality and availability (at least 2 datasets), J = journal fit, R = risk (5 = low risk). The maximum total is 25.

## Score table (ranked)

| Rank | ID | Candidate | N | F | D | J | R | Total |
|---|---|---|---|---|---|---|---|---|
| 1 | C2 | Distribution-free (conformal) prediction intervals for genomic prediction under population structure, a multi-species coverage audit | 4 | 5 | 5 | 4 | 4 | **22** |
| 2 | C1 | Conformal selection: FDR-controlled advancement of breeding candidates from genomic predictions (incl. weighted, relatedness-shift version) | 5 | 5 | 4 | 4 | 3 | **21** |
| 3 | C5 | GWAS-marker-preselection leakage in plant genomic prediction, quantified across species with a nested protocol | 3 | 5 | 5 | 4 | 4 | **21** |
| 4 | C13 | Uncertainty-guided (conformal/active-learning) choice of which lines to phenotype for the training set | 4 | 4 | 5 | 4 | 3 | **20** |
| 5 | C15 | Distribution-shift benchmark for genomic prediction: leave-subpopulation/family-out splits and robust learners | 3 | 5 | 5 | 4 | 3 | **20** |
| 6 | C3 | Conformal G×E prediction for untested environments (environment-weighted / enviromic-similarity CP) | 5 | 3 | 3 | 5 | 3 | **19** |
| 7 | C7 | Phenomic (NIRS) prediction: cross-environment/tissue transfer and calibration-transfer, with uncertainty | 3 | 5 | 3 | 4 | 4 | **19** |
| 8 | C12 | Decision-aware (selection-oriented) evaluation of GP models across species | 2 | 5 | 5 | 4 | 3 | **19** |
| 9 | C17 | Joint multi-trait conformal prediction regions for multi-trait genomic selection | 4 | 4 | 4 | 4 | 3 | **19** |
| 10 | C4 | Conformal cell-type annotation transfer across plant scRNA-seq studies (Arabidopsis root) | 4 | 3 | 4 | 4 | 3 | **18** |
| 11 | C6 | Conformal / applicability-domain uncertainty for leaf-spectra trait models under site/species shift | 4 | 4 | 2 | 4 | 3 | **17** |
| 12 | C8 | Conformal prediction sets for plant disease images under lab-to-field shift | 2 | 4 | 4 | 4 | 2 | **16** |
| 13 | C18 | Spatial/temporal leakage audit in crop yield and phenotyping ML | 2 | 4 | 3 | 4 | 3 | **16** |
| 14 | C9 | Conformal crop-yield intervals under temporal shift | 1 | 4 | 4 | 3 | 2 | **14** |
| 15 | C10 | Cross-study transcriptomic stress-state classifiers (leave-study-out, calibrated) | 3 | 2 | 3 | 4 | 2 | **14** |
| 16 | C11 | CPU sequence models for plant core-promoter activity, with cross-system transfer | 2 | 3 | 3 | 3 | 2 | **13** |
| 17 | C14 | Hybrid process-based + ML heading-date/phenology prediction for breeding trials | 2 | 3 | 2 | 4 | 2 | **13** |
| 18 | C16 | Robustness of plant single-cell foundation models under cross-experiment shift | 2 | 1 | 3 | 3 | 2 | **11** |

**Synthesis.** The clearest open gap is distribution-free uncertainty for plant genomic prediction and selection. That covers C2, C1, C3, C13 and C17. Every search for conformal + genomic prediction/selection/breeding/G×E returned no plant study, and a 2026 TAG paper explicitly lists jackknife+ and conformal inference for G×E models as future work. C1 and C2 can be merged into one strong paper: calibrated intervals, then FDR-controlled selection, then the weighted version for relatedness shift. That paper would use EasyGeSe (8 plant species, CC-BY-4.0, Zenodo, download tested) for discovery and the Rincent wheat/poplar data plus the BGLR wheat data for external validation.

---

## Dataset access tests (curl, 2026-11-29)

| Dataset | URL | Status | Size / licence | Notes |
|---|---|---|---|---|
| EasyGeSe (barley, bean, lentil, loblolly pine, maize, rice, soybean, wheat, plus pig and oyster) | https://zenodo.org/records/15348871 (API `zenodo.org/api/records/15348871`) | 200; file range-GET 206 OK | maizeX 1.8 GB, barleyX 0.5 GB, the others 1 to 20 MB; CC-BY-4.0 | Paper 10.1186/s12864-025-12129-0. X = genotypes, Y = phenotypes, Z = JSON metadata |
| Azodi et al. 2019 GP benchmark (maize, rice, sorghum, soy, spruce, switchgrass) | Dryad doi:10.5061/dryad.xksn02vb9 (API 200) | 200 | 657 MB; CC0 | Paper 10.1534/g3.119.400498 |
| Rincent et al. phenomic selection (wheat 2 envs with grain/leaf NIRS; poplar 2 sites with wood NIRS, plus genotypes and phenotypes) | Recherche Data Gouv doi:10.15454/MB4G3T (Dataverse API 200) | 200 | about 150 MB; Etalab-2.0 (open) | Paper 10.1534/g3.118.200760 |
| BGLR package data (CIMMYT wheat, 599 lines × 4 envs) | https://cran.r-project.org/src/contrib/BGLR_1.1.4.tar.gz | 206 OK | small; GPL | Paper 10.1534/genetics.114.164442 |
| BMTME, SoyNAM, sommer (CRAN data packages) | cran.r-project.org pages | 200 | small; GPL | Multi-environment toy and real sets |
| G2F G×E competition (official, CyVerse Data Commons) | data.cyverse.org/dav-anon/.../GenomesToFields_GenotypeByEnvironment_PredictionCompetition_2023/ | **200 but returns a Cloudflare Turnstile "Unblock Me" page, so it cannot be downloaded by script** | n/a | **PROBLEM** |
| G2F 2022 repack (third party, Zenodo) | https://zenodo.org/records/7830071 | 200 | data.tar.gz 7.9 GB; CC-BY-4.0 | Third-party bundle, so provenance needs checking |
| Arabidopsis root scRNA atlas (Shahan 2022) | GEO GSE152766 (FTP suppl dir 200) | 200 | multi-GB | Plus Zenodo 10.5281/zenodo.21974990 (62 GB, CC0, curated root studies) |
| scPlantDB | https://biobigdata.nju.edu.cn/scplantdb/ | 200 | n/a | Licence unclear |
| PlantVillage | Zenodo 10.5281/zenodo.1204914 (CC-BY-4.0, 824 MB) | 200 | 824 MB | GitHub copy is blocked (see below) |
| PlantDoc | github.com/pratikkayal/PlantDoc-Dataset | **github.com and codeload return 403 (proxy policy)**; raw.githubusercontent.com returns 206 | small | **PROBLEM**: whole-repository downloads from GitHub are blocked in this environment |
| Jores 2021 STARR-seq promoters | GitHub repo | **403 (github.com blocked)** | n/a | **PROBLEM**; a GEO mirror would be needed |
| EcoSIS spectral library | https://ecosis.org | **connection closed mid-exchange (proxy), times out** | n/a | **PROBLEM** for leaf-spectra candidates |
| Plant Public RNA-seq Database | ipf.sustech.edu.cn/pub/plantrna/ | **404** | n/a | **PROBLEM** |
| EBI Expression Atlas | www.ebi.ac.uk/gxa/experiments | **403** | n/a | **PROBLEM**; ENA portal API works (206) |
| NGDC/CNCB, plantcode.ugent.be | | **timeout (000)** | | **PROBLEM** |
| USA-NPN API | services.usanpn.org/npn_portal/... | 200 | | PEP725 needs a login (not used) |

---

## Candidate details

### C2: Conformal prediction intervals for genomic prediction under population structure (Total 22)
- **Importance:** Breeders act on point GEBVs. Model-based reliabilities (PEV) and Bayesian credible intervals depend on the model and are rarely checked for empirical coverage. Coverage is likely to break for lines from under-represented subpopulations or families.
- **Closest work:**
  - PredInterval, calibrated intervals for human polygenic scores: Nat Genet 2025, 10.1038/s41588-025-02360-6.
  - Calibrated prediction intervals for PGS across contexts: Nat Genet 2024, 10.1038/s41588-024-01792-w.
  - Bayesian neural networks with credible intervals for cotton GP: TAG 2026, 10.1007/s00122-025-05127-z.
  - Locally adaptive conformal intervals for PGS-based prediction: medRxiv 2026, 10.64898/2026.05.28.26354326.
  - Reliable ML in genomic medicine with conformal prediction: Front Bioinform 2025, 10.3389/fbinf.2025.1507448.
- **Datasets:**
  - EasyGeSe, 8 plant species (discovery).
  - Azodi Dryad, 6 species (replication).
  - Rincent wheat/poplar and BGLR wheat (external).
- **Baselines (more than 5):** GBLUP PEV intervals, BayesB/BayesCπ credible intervals (BGLR), bootstrap/bagged GBLUP (10.1371/journal.pone.0091693 seen in search), quantile RF/GBM, deep-ensemble MLP, split conformal (absolute residual), CQR (10.48550/arxiv.1905.03222), jackknife+ / CV+ (10.1214/20-aos1965).
- **Gap:** no plant GP study reports distribution-free intervals or checks coverage conditional on subpopulation, family or relatedness.
- **Novelty:** coverage audit across 14+ species-trait sets. Proposed fixes: Mondrian/cluster-conditional CP, relatedness-weighted CP (Tibshirani et al. covariate-shift CP, 10.48550/arxiv.1904.06019), and a kinship-aware nonconformity score, all evaluated under leave-cluster-out shift.
- **Compute:** low. GBLUP/RKHS take seconds to minutes per fit, and 10 seeds × 5 folds × about 20 traits fits in a few CPU-hours. The 1.8 GB maize matrix needs SNP thinning or chunked reading.
- **Leakage risk:** calibration lines must be disjoint from training lines. Marker imputation and filtering must be done inside folds, and kinship near-duplicates must not span splits.
- **Reviewer objections:** "conformal is a generic, known tool"; marginal versus conditional coverage; exchangeability is violated by families; intervals are too wide to be useful.
- **Incremental risk:** medium. Mitigate by contributing the relatedness-weighted score and the conditional-coverage diagnostics, not only an application.
- **Fit:** Plant Breeding / Plant Bioinformatics. High.

### C1: Conformal selection, FDR-controlled advancement of breeding candidates (Total 21)
- **Importance:** the real decision in genomic selection is which lines to advance. Selecting the top-k by GEBV gives no guarantee about how many selected lines truly exceed a breeding threshold.
- **Closest work:**
  - Jin & Candès, selection by prediction with conformal p-values (arXiv 10.48550/arxiv.2210.01408).
  - Weighted conformal p-values under covariate shift: Biometrika 2025, 10.1093/biomet/asaf066.
  - Training-set Bayesian optimisation to identify the best genotypes: JABES, 10.1007/s13253-024-00632-y.
  - Training sets for identifying superior genotypes across environments: G3 2026, 10.1093/g3journal/jkag031.
- **Datasets:** same as C2. External validation on the Rincent wheat/poplar data, with BGLR wheat environments as distinct targets.
- **Baselines:** top-k GBLUP, GEBV > threshold, Bayesian posterior P(BV > c) > τ (BGLR), BNN-style probability, bootstrap-rank selection, naive conformal intervals with lower bound > c, and BH on Gaussian p-values.
- **Gap:** no breeding application of conformal selection or FDR-controlled candidate selection was found (see the prior-art check).
- **Novelty:** first FDR-controlled candidate selection for plant GS. Weighted variant for new-cycle and new-family candidates, power versus FDR trade-off curves, and an expected genetic-gain analysis.
- **Compute:** low, the same as C2.
- **Leakage:** threshold c must be set without using test phenotypes, and splits must respect cycles and families.
- **Objections:** small calibration sets give low power; breeders do not think in FDR terms; "BH on conformal p-values is conservative" (cf. 10.48550/arxiv.2502.16513 seen).
- **Incremental risk:** low to medium (new decision framing).
- **Fit:** Plant Breeding. High.

### C5: Leakage from GWAS-informed marker preselection in plant GP (Total 21)
- **Importance:** many 2026 papers use GWAS-informed GS, for example 10.1186/s12870-026-09438-1 (pepper), 10.1186/s12870-026-09114-4 (pulpwood) and 10.1186/s12870-026-09446-1 (poplar), and GAPIT v4 integrates GWAS into GP (10.1093/molbev/msag107). If GWAS is run on all lines before cross-validation, accuracy is inflated.
- **Closest work:**
  - Dynamic Weighting of GWAS Signals (Preprints 2025, 10.20944/preprints202504.2303.v1) reports CV overestimation of up to 57.6% in wheat.
  - A G3 CV-pitfalls paper (PMC6829121, seen in a web result).
  - Training-set GWAS-only remedies cited there.
- **Datasets:** EasyGeSe, Azodi Dryad, BGLR wheat.
- **Baselines:** GBLUP, BayesB, GWAS-as-fixed-effect GBLUP (leaky and nested versions), top-SNP RF/XGBoost, weighted-GRM.
- **Gap:** no systematic multi-species quantification of the inflation as a function of heritability, n, p-value threshold and number of QTL.
- **Novelty:** quantify and model the inflation; a simulation and real-data meta-regression; a reporting checklist.
- **Compute:** moderate. GWAS inside each fold (fast GLM/MLM) runs in a few CPU-hours.
- **Leakage risk:** the topic itself is leakage.
- **Objections:** "well known in principle"; "a negative/caution paper".
- **Incremental risk:** medium.
- **Fit:** good (Frontiers publishes many methods-caution papers).

### C13: Uncertainty-guided choice of lines to phenotype (Total 20)
- **Importance:** phenotyping budgets are limited, and CDmean/PEVmean-type optimisation is model-based.
- **Closest work:**
  - Training set optimisation under population structure: TAG 2014, 10.1007/s00122-014-2418-4.
  - Comparison of training-population optimisation methods: TAG 2023, 10.1007/s00122-023-04265-6.
  - Modified Bayesian optimisation for training sets: 10.1007/s13253-024-00632-y.
  - G3 2026, 10.1093/g3journal/jkag031.
- **Datasets:** EasyGeSe, Azodi, Rincent.
- **Baselines:** random, CDmean, PEVmean, stratified sampling, uncertainty sampling, k-means/representative sampling.
- **Gap:** active learning with conformal or ensemble uncertainty in plant GS is scarce. The query `"active learning" "genomic prediction"` on OpenAlex returned nothing.
- **Novelty:** a sequential, conformal-width-driven acquisition policy evaluated across species.
- **Compute:** moderate, since the loops are repeated many times.
- **Leakage:** the pool and test lines must be strictly separate.
- **Objections:** offline simulation is not a real breeding cycle; gains over CDmean may be small.
- **Fit:** good.

### C15: Distribution-shift benchmark for GP (Total 20)
- **Importance:** accuracy drops when the training and target populations differ, which is well known (for example 10.1534/genetics.113.150227 and 10.1038/hdy.2013.16).
- **Closest work:**
  - Azodi 2019 benchmark, 10.1534/g3.119.400498.
  - EasyGeSe, 10.1186/s12864-025-12129-0.
  - Hyperparameter-optimisation benchmark: Front Genet 2026, 10.3389/fgene.2026.1934071.
  - 30-model powdery-mildew benchmark: Plants 2026, 10.3390/plants15223537.
- **Gap:** existing benchmarks use random CV. No standard shift-aware splits (leave-cluster-out, kinship-distance-stratified) exist across species.
- **Baselines:** GBLUP, RKHS, BayesB, RF, XGBoost, MLP, plus importance weighting and group-DRO.
- **Compute:** low to moderate.
- **Objections:** it is "just a benchmark"; robust learners may not help.
- **Incremental risk:** medium to high.
- **Fit:** good. Could be folded into C2 as its shift protocol.

### C3: Conformal G×E prediction for untested environments (Total 19)
- **Importance:** predicting performance in new locations and years is the hardest scenario.
- **Closest work:**
  - European rye G×E ML with environmental covariates, which names jackknife+ and conformal inference as future work: TAG 2026, 10.1007/s00122-026-05280-z.
  - G2F competition reports: 10.1186/s13104-023-06421-z, 10.1093/genetics/iyae195, 10.1186/s13104-026-07629-5.
  - Stacked enviromic-genomic models: G3 2026, 10.1093/g3journal/jkag257.
  - Enviromic indexing for new locations: 10.1007/s44372-026-00730-w.
  - Structured multimodal DL for future environments: 10.1093/genetics/iyag204.
- **Datasets:** G2F (official CyVerse source is blocked by Cloudflare; Zenodo third-party 7.9 GB repack), EasyGeSe maize (G2F 2017 subset), BGLR wheat 4 envs, Rincent wheat 2 envs, MaizeGEP (10.1093/gpbjnl/qzaf140; access not yet tested).
- **Baselines:** reaction-norm GBLUP, FA models, XGBoost with environmental covariates, enviromic stacking, split CP, environment-Mondrian CP.
- **Gap:** no conformal or coverage study for leave-environment-out G×E prediction.
- **Novelty:** CP weighted by environment similarity (enviromic kernels) with guarantees per environment.
- **Compute:** moderate to high (G2F is large but tabular). Weather covariates are bundled.
- **Leakage:** environment-level splits, and weather features must not encode yield trends.
- **Objections:** few environments limit calibration (CP at the environment level needs many environments); data provenance.
- **Fit:** excellent. Risk is driven by data access.

### C7: Phenomic (NIRS) prediction transfer across environments and tissues (Total 19)
- **Closest work:**
  - Rincent et al. 2018 proof of concept: G3, 10.1534/g3.118.200760.
  - NIRS phenomic prediction comparable to GP in maize: TPG 2024, 10.1002/tpg2.20454.
  - Single-kernel NIRS combined with GS: TAG 2025, 10.1007/s00122-025-04843-w.
- **Datasets:** Rincent wheat (2 water regimes, grain and leaf) and poplar (2 sites), both open and tested. A third NIRS set is needed for robustness.
- **Gap:** chemometric calibration transfer (for example PDS or linear model correction, 10.1016/j.saa.2016.06.041 seen) between environments and tissues for phenomic selection is unexplored, and so is uncertainty for it.
- **Baselines:** PLSR, ridge, GBLUP on spectra kinship, RF, PDS/LMC transfer, GBLUP on genotypes.
- **Risk:** only 2 primary datasets in a single family.
- **Fit:** good.

### C12: Decision-aware evaluation of GP models (Total 19)
- **Closest work:** a decision-based criterion and resolution threshold for ranking GP models (bioRxiv 2026, 10.64898/2026.10.03.756375), which is very close. Also the G2F competition reports.
- **Gap:** small after that preprint, so novelty is weak.

### C17: Joint multi-trait conformal regions for multi-trait GS (Total 19)
- **Closest work:**
  - Mul-PheG2P multi-phenotype GP: New Phytol 2026, 10.1111/nph.71461. It matched "conformal" in a Europe PMC full-text index, but the word is absent from its PMC full-text XML.
  - Sparse multi-trait GP (seen 10.1002/tpg2.20305).
  - Multivariate conformal selection (arXiv 2505.00917, seen).
- **Datasets:** EasyGeSe multi-trait Y files, Rincent.
- **Gap:** no joint coverage regions for correlated traits in breeding.
- **Risk:** harder to communicate to breeders.

### C4: Conformal cell-type annotation transfer across plant scRNA-seq studies (Total 18)
- **Importance:** plant atlases are proliferating, and annotation transfer between studies without calibrated uncertainty mislabels novel or stress states.
- **Closest work:**
  - Conformal inference for scRNA-seq annotation (human): Bioinformatics 2025, 10.1093/bioinformatics/btaf521.
  - Graph-structured conformal cell typing: JRSS-C 2026, 10.1093/jrsssc/qlag037.
  - Estimating uncertainty in reference-based annotation: Nat Genet 2024, 10.1038/s41588-024-01995-1.
  - Hierarchical reject option: Bioinformatics 2024, 10.1093/bioinformatics/btae128.
  - Plant side: scPlantAnnotate 10.1016/j.jare.2026.01.035, scPlantLLM 10.1093/gpbjnl/qzaf024, unified vascular-plant atlas 10.1016/j.cell.2025.07.036, Shahan root atlas 10.1016/j.devcel.2022.01.008, scPlantDB 10.1093/nar/gkad706, PlantscRNAdb 4.0 10.1016/j.molp.2025.12.026.
- **Datasets:** GSE152766 (Shahan atlas); Zenodo curated root studies 10.5281/zenodo.21974990 (62 GB, CC0); Zenodo root-tip atlas parts 1 and 2 (CC-BY).
- **Baselines:** logistic regression (CellTypist-like), kNN/scmap-like, SingleR-like correlation, SVM, RF, MLP, and conformal (class-conditional, ontology-aware).
- **Gap:** no plant-specific conformal annotation study was found.
- **Compute:** moderate. 100k+ cells with HVG selection fit in 15 GB with sparse matrices. Downloads are large.
- **Leakage:** split by study and sample, never by cell.
- **Objections:** "a port of human methods"; label harmonisation across plant studies is ill-defined (plant cell ontology 10.1016/j.molp.2025.12.025).
- **Fit:** Plant Bioinformatics. Good.

### C6: Uncertainty for leaf-spectra trait models under shift (Total 17)
- **Closest work:**
  - Transferable multi-trait models from heterogeneous data: RSE 2023, 10.1016/j.rse.2023.113580.
  - PLSR transferability: New Phytol 2024, 10.1111/nph.19807, and Plant Phenomics 2025, 10.1016/j.plaphe.2025.100054.
  - Transfer learning for leaf traits: RSE 2025, 10.1016/j.rse.2025.114818.
  - Distance-based uncertainty for DL trait retrieval (Cherif et al., Biogeosciences 2026; supplement 10.5194/egusphere-2025-1284-supplement).
- **Datasets:** EcoSIS is unreachable from this environment and the GitHub-hosted curated sets are blocked. Zenodo and Dryad have small sets (for example 10.5281/zenodo.24183783, Shanghang leaf optical database, CC-BY, 5 MB; Dryad 10.5061/dryad.hdr7sqvrk).
- **Gap:** conformal intervals for spectra-to-trait models, which Cherif et al. did not use.
- **Data risk:** high.

### C8: Conformal sets for plant disease images, lab to field (Total 16)
- **Closest work:**
  - MRC-Net with conformal prediction: Front Plant Sci 2026, 10.3389/fpls.2026.1895287.
  - Conformal prediction for crop decision support: Comput Electron Agric 2025, 10.1016/j.compag.2025.110559.
  - Unsupervised domain adaptation lab to field: Ecol Inform 2025, 10.1016/j.ecoinf.2025.103579.
  - Field generalisation: IEEE Access 2023, 10.1109/access.2023.3240100.
  - Bayesian UQ for disease detection: 10.1016/j.asoc.2020.106597.
  - PlantVillage 10.3389/fpls.2016.01419; PlantDoc 10.1145/3371158.3371196.
  - Several 2026 Zenodo "conformal disease" reports.
- **Assessment:** crowded, and FPS already published conformal disease classification.

### C18: Spatial/temporal leakage in crop-yield and phenotyping ML (Total 16)
- **Closest work:** Precision Agric 2024, 10.1007/s11119-024-10212-2; Nat Commun 2020 spatial validation, 10.1038/s41467-020-18321-y; FPS 2026 deployment-oriented rice evaluation, 10.3389/fpls.2026.1915306; FPS 2022 county-scale yield, 10.3389/fpls.2022.1000224.
- **Assessment:** largely covered already.

### C9: Conformal crop-yield intervals (Total 14)
- **Assessment:** saturated. Several 2026 Zenodo reports exist on conformal crop-yield intervals under temporal shift, plus FPS 2026 conformal nitrogen-prescription work (10.3389/fpls.2026.1821003).

### C10: Cross-study stress transcriptome classifiers (Total 14)
- **Closest work:** Sci Rep 2026, 10.1038/s41598-026-58347-8; BMC Plant Biol 2026, 10.1186/s12870-026-08451-8; PPRD 10.1111/pbi.13798, whose server returns 404.
- **Assessment:** realigning raw data is heavy for 4 CPUs, and the processed-matrix portals (PPRD, Expression Atlas) are blocked from here.

### C11: CPU models for plant promoter activity (Total 13)
- **Closest work:** Jores 2021, 10.1038/s41477-021-00932-y; Washburn 2019, 10.1073/pnas.1814551116; TargetGAN 2026, 10.1016/j.xplc.2026.101851; k-mer gLMs 2025, 10.1007/s11103-025-01604-7.
- **Assessment:** the GitHub data host is blocked, and the field is moving to genomic language models.

### C14: Hybrid phenology models for breeding trials (Total 13)
- **Closest work:** AFM 2026, 10.1016/j.agrformet.2026.111154 (DL + process model, wheat breeding populations); STOTEN 2024, 10.1016/j.scitotenv.2024.175585.
- **Assessment:** the needed data (PEP725) requires a login.

### C16: Robustness of plant scRNA foundation models (Total 11)
- **Closest work:** bioRxiv 2026, 10.64898/2026.08.21.746324.
- **Assessment:** needs a GPU or large models, and is already done.

---

## Explicit prior-art check for the top 6

| ID | Exact-combination queries run (all in search_log.csv) | What was found | Verdict |
|---|---|---|---|
| C2 | OpenAlex `"conformal" "genomic prediction"`, `"conformal" "genomic selection"`, `"prediction intervals" "genomic selection"`, `"distribution-free" "genomic prediction"`, `"jackknife+" genomic`; Europe PMC `"conformal prediction" AND ("genomic prediction" OR "genomic selection")`, `"conformal" AND "genomic prediction" AND (plant OR crop OR wheat OR maize)`, `("prediction interval"...) AND coverage`; arXiv `conformal genomic prediction`; WebSearch ×2 (standard and extended) | No plant or animal GP paper applies conformal intervals. Closest hits: human PGS calibrated intervals (10.1038/s41588-024-01792-w, 10.1038/s41588-025-02360-6), a medRxiv conformal PGS paper (10.64898/2026.05.28.26354326), cotton BNN credible intervals (10.1007/s00122-025-05127-z), and regulatory-genomics DNN uncertainty (10.1038/s44387-025-00053-3). The rye G×E paper (10.1007/s00122-026-05280-z) names conformal and jackknife+ as future work in its full text. Mul-PheG2P (10.1111/nph.71461) hit the Europe PMC full-text index, but "conformal" is absent from its PMC XML and abstract. | **Not done in plants. Open.** The human PGS precedent must be cited, and the paper must add plant-specific value (family/relatedness-conditional coverage, multi-species). |
| C1 | OpenAlex `"conformal selection"`, `"conformal p-values" selection false discovery rate`; Europe PMC `("conformal selection" OR "conformal p-values") AND (genomic OR breeding OR plant OR crop)`; arXiv `conformal breeding`; WebSearch on conformal selection and breeding FDR | Only methodological statistics papers (Jin & Candès 10.48550/arxiv.2210.01408; Biometrika 10.1093/biomet/asaf066; JASA ACS 10.1080/01621459.2026.2757634; diversified and multivariate variants) with drug-discovery and hiring applications. One 2026 paper mentions gene selection in passing. No breeding application. | **Not done. Open, and the most novel.** |
| C5 | Europe PMC `("marker preselection" OR "GWAS-assisted" OR "GWAS-informed") AND (GP/GS) AND (inflated OR overestimat OR bias OR leakage)` and a GWAS + leakage + CV variant; OpenAlex `GWAS-assisted genomic prediction fixed effects cross-validation bias`; WebSearch | A 2025 wheat preprint (10.20944/preprints202504.2303.v1) already reports up to 57.6% CV inflation from leaky GWAS-informed designs, and older literature notes the double use of data. No multi-species systematic quantification was found. | **Partially done.** The phenomenon is documented, so novelty depends on systematic multi-species quantification and a predictive model of the inflation. |
| C13 | Europe PMC `("active learning" OR "Bayesian optimization" OR "sequential design") AND (GS/GP) AND (training set OR phenotyping)`; OpenAlex `"active learning" "genomic prediction"` (0 hits), `uncertainty sampling training population genomic selection` | Bayesian-optimisation training-set design exists (10.1007/s13253-024-00632-y), as do G3 2026 multi-environment training-set optimisation (10.1093/g3journal/jkag031) and CDmean-family methods (10.1007/s00122-014-2418-4, 10.1007/s00122-023-04265-6). No conformal or uncertainty-sampling active-learning loop was found. | **Adjacent work exists.** The conformal-uncertainty acquisition is new, but it must beat CDmean and Bayesian optimisation. |
| C15 | Europe PMC `(GP/GS) AND ("leave-one-family-out" OR "leave-one-population-out" OR "across populations" OR subpopulation) AND (benchmark OR "machine learning")`; OpenAlex `genomic prediction group distributionally robust population structure`, `cross-population genomic prediction maize wheat` | Many single-species across-population studies exist (for example 10.1534/genetics.113.150227, 10.1038/hdy.2013.16), and EasyGeSe and Azodi are random-CV benchmarks. No multi-species shift-split benchmark with robust learners (group-DRO or importance weighting) was found. | **Partially done** (the phenomenon is well known). Best used as the evaluation protocol inside C2/C1 rather than as a standalone paper. |
| C3 | Europe PMC `"conformal" AND ("genotype by environment" OR "G×E" OR "multi-environment trial")`; WebSearch `conformal prediction genotype-by-environment untested environments maize yield uncertainty coverage` | No conformal G×E study was found. The rye paper (10.1007/s00122-026-05280-z) explicitly lists it as future work. The G2F competition papers report only point accuracy. | **Not done. Open**, but data access for G2F (CyVerse Cloudflare block) is the bottleneck, and few environments limit environment-level calibration. |
| (C4, extra) | OpenAlex `"conformal" "cell type annotation"`; WebSearch ×2 (plant scRNA conformal) | Human-only conformal annotation (10.1093/bioinformatics/btaf521, 10.1093/jrsssc/qlag037, scConform). No plant study. | **Not done in plants. Open.** |

## Recommendation for E.3 (kill test input)
Bring three candidates to the kill test:
- **C1 + C2 merged:** "Distribution-free uncertainty and FDR-controlled selection for plant genomic prediction under population structure".
- **C5:** fallback.
- **C3:** if a scriptable G2F source is confirmed, for example the Zenodo repack or MaizeGEP.

Sibling diversification (E.2b) still applies. Siblings f_1, f_2 and f_4 had no topic at check time.

## Dataset download problems (summary)
1. **G2F official CyVerse Data Commons:** an anonymous WebDAV URL returns a Cloudflare Turnstile page, so it cannot be downloaded by script.
2. **github.com / codeload.github.com:** 403 from the egress proxy, which blocks repo zip downloads for PlantDoc, PlantVillage-GitHub, the Jores promoters and the Cherif spectra. raw.githubusercontent.com works for individual files.
3. **EcoSIS (ecosis.org):** the tunnel closes mid-exchange, so the host is unreachable.
4. **PPRD (ipf.sustech.edu.cn) 404; EBI Expression Atlas 403; NGDC/CNCB and plantcode.ugent.be time out.**
5. **PEP725:** needs a login (not pursued).
6. **EasyGeSe maizeX.csv:** 1.8 GB and barleyX 0.5 GB. They download, but need chunked reading or SNP thinning to stay within 15 GB RAM.
