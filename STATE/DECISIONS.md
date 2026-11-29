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
