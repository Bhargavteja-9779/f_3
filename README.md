# Environment-level conformal prediction intervals for genomic prediction in untested environments

Code, pre-registration, split files and machine-generated results for a study of prediction intervals for yield of
tested genotypes in untested environments (CV0), using G2F maize hybrids (2014-2017) and SoyNAM soybean lines.

## Reproduce

```bash
bash scripts/setup_env.sh          # pinned Python environment (Python >= 3.10; tested with 3.13)
python scripts/get_data.py         # downloads G2F (Zenodo 6366736) and SoyNAM (CRAN 1.6.1), verifies SHA-256, builds arrays
python run_all.py --mode quick     # a few minutes on CPU; exercises every code path on development data
python run_all.py --mode full      # development experiments (E1, E9, E12)
# locked test / external data (logged in results/test_access_log.csv):
python run_all.py --mode full --experiment release_g2f_forward --release --reason "<reason>"
python scripts/run_secondary.py calsize      # secondary analyses (see docstring for the release ones)
python scripts/aggregate.py && python scripts/aggregate_secondary.py && python scripts/analysis_distance.py
python scripts/make_tables.py && python scripts/make_figures.py && (cd scripts && python make_fig1.py)
python scripts/data_summary.py && python scripts/render_manuscript.py && python scripts/check_numbers.py
```

Or `make all`. Unit tests: `pytest -q tests`.

## Layout
- `experiments/PREREGISTRATION.md` — hypotheses, splits, metrics, tests, amendments and deviations (Git history is the timestamp).
- `src/gxecp/` — data loaders, features, base learners, REML mixed model, conformal methods, pipelines.
- `run_all.py` — experiment definitions and resumable runner (`results/runs/<exp>/<config_hash>/seed_<k>/`, DONE markers).
- `data/splits/` — fixed split files; `data/DATASETS.md`, `data/LEAKAGE_AUDIT.md`.
- `results/` — raw per-environment results, metrics, statistics, test-set access log.
- `figures/`, `tables/` — generated only by scripts from `results/`.
- `manuscript/source/` — manuscript text with `{{placeholders}}` filled from `results/` by `scripts/render_manuscript.py`.
- `journal_selection/`, `literature/`, `benchmark/`, `REVIEW/`, `STATE/` — project records.

## Licence
Code: MIT (see LICENSE). Data are not redistributed; see `data/README.md` for sources and licences.
