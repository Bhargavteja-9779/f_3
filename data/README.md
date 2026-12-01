# Data (not stored in Git)
`python scripts/get_data.py` downloads every source file, verifies its SHA-256 checksum (listed in the script) and
builds `data/processed/*.npz`. If a source is unreachable, it prints the exact file to place in `data/raw/`.

| Dataset | Source | Licence |
|---|---|---|
| G2F maize hybrids 2014-2017 (curated release) | Zenodo 10.5281/zenodo.6366736 (G2F.zip) | CC-BY-4.0 |
| SoyNAM soybean NAM panel | CRAN archive SoyNAM_1.6.1.tar.gz | GPL-3 (package DESCRIPTION) |
| NASA POWER daily weather (SoyNAM environments) | power.larc.nasa.gov; cached in `data/derived/soynam_power_daily.csv` | public domain |

Split files: `data/splits/`. Dataset details, preprocessing and processed-array checksums: `DATASETS.md`. Leakage audit: `LEAKAGE_AUDIT.md`.
