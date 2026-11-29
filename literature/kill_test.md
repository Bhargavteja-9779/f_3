# E.3 Kill test (editor desk-reject simulation) — 2026-11-29

Questions: (Q1) only a combination of known parts? (Q2) does a simpler method get the same result? (Q3) gap real or
constructed? (Q4) data too small/leaky? (Q5) will the gain survive statistics? (Q6) generalises beyond one dataset?
(Q7) research or engineering? (Q8) depth for a full Original Research article?

| ID | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| C2 row-level conformal intervals for GP | risk: CP+GP is an application, needs relatedness-aware variant | GBLUP PEV intervals are the simpler competitor; must be beaten on coverage | real (no plant CP study found) | fine (EasyGeSe 8 species) | coverage is testable exactly | yes, multi-species | research if variant added | yes | PASS |
| C1 conformal selection (FDR) for breeding candidates | new application of a 2022–2025 statistics method | thresholding GEBVs is simpler but has no error guarantee | real | fine | yes | yes | research | yes | PASS |
| C5 GWAS-preselection leakage | quantification only | — | partly constructed: 2025 wheat preprint (10.20944/preprints202504.2303.v1) already shows the inflation | fine | yes | yes | closer to an audit/replication | borderline | FAIL (gap largely closed; incremental) |
| C13 uncertainty-guided training-set design | uncertainty sampling for linear-Gaussian GBLUP reduces to PEV/A-optimal design | **yes: CDmean/PEVmean are essentially the same criterion** | weak | fine | doubtful | yes | — | yes | FAIL (simpler established method likely equivalent) |
| C15 shift benchmark alone | benchmark of known splits (CV0/CV00) | — | accuracy loss across populations already well documented | fine | yes | yes | engineering/benchmark | thin | FAIL (fold into another study as evaluation design) |
| C3 conformal G×E prediction for untested environments | adapts hierarchical/weighted conformal to MET; environment is the exchangeable unit, enviromic weighting is new | GBLUP/Bayesian intervals and row-level CP exist but ignore environment-level dependence; these are the baselines | real: 2026 TAG rye paper lists conformal for G×E as future work; no plant study found | G2F (many environments, weather) + SoyNAM; enough environments for env-level calibration | coverage per environment is directly testable; paired over environments | two species, two programmes | research (new protocol + method + guarantee type) | yes | PASS (data access risk: use Zenodo G2F 2022 bundle, CC-BY) |
| C7 phenomic selection transfer | known area (Rincent 2018 onward), several transfer studies | — | partly closed | Rincent data only (small) | uncertain | limited | — | borderline | FAIL (incremental, one data source) |
| C17 joint multi-trait conformal regions | multivariate CP exists in statistics | Bonferroni of univariate intervals is the simple competitor | real in plants | fine | yes | yes | research | yes | PASS |
| C4 conformal cell-type annotation in plant scRNA | CP annotation exists for human data | — | real for plants | large but usable (GEO) | yes | yes (several root atlases) | research | yes | PASS (download size risk) |

Passing candidates (k = 5), ranked by candidates.md total (tie broken by novelty score):
1. C2 (22) · 2. C1 (21) · 3. C3 (19, N=5) · 4. C17 (19, N=4) · 5. C4 (18)

## Sibling diversification (E.2b)
Siblings f_1, f_2, f_4 are readable but have not chosen a topic (STATE/siblings.md). Because all projects started
simultaneously and may converge on the same high-ranked idea, the deterministic rule is applied anyway:
position ((N − 1) mod k) + 1 = ((3 − 1) mod 5) + 1 = **3 → C3 (conformal G×E prediction for untested environments)**.
C3 also has the highest novelty score of all candidates.
