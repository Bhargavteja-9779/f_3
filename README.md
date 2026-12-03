# Prediction intervals for yield in untested environments need calibration across environments: a pre-registered evaluation in maize and soybean

Code, pre-registration, split files and machine-generated results for a study of prediction intervals for yield of
tested genotypes in untested environments (CV0), using G2F maize hybrids (2014-2017) and SoyNAM soybean lines.

## Reproduce

```bash
bash scripts/setup_env.sh          # pinned Python environment (tested with Python 3.13)
python scripts/get_data.py         # downloads G2F (Zenodo 6366736) and SoyNAM (CRAN 1.6.1), verifies SHA-256, builds arrays
python run_all.py --mode quick     # a few minutes on CPU; exercises every code path on development data
python run_all.py --mode full      # development experiments (E1, E9, E12)
# locked test / external data (every access is logged in results/test_access_log.csv); R = a reason string
for e in release_g2f_forward release_g2f_forward_reveal release_g2f_forward_lmmbase release_soynam_loeo \
         release_soynam_loeo_reveal release_soynam_loeo_lmmbase; do
  python run_all.py --mode full --experiment $e --release --reason "$R"; done
# post hoc (D4, D5, Amendment 4; see experiments/PREREGISTRATION.md)
for e in release_g2f_forward_null release_soynam_loeo_null posthoc_g2f_loyo posthoc_g2f_forward_gblup \
         posthoc_soynam_loeo_gblup posthoc_soynam_forward posthoc_g2f_forward_reveal_checks posthoc_soynam_loeo_reveal_checks; do
  python run_all.py --mode full --experiment $e --release --reason "$R"; done
# secondary analyses (sens_*/cv00_* read locked data and need --release --reason)
python scripts/run_secondary.py calsize; python scripts/run_secondary.py permec_dev; python scripts/run_secondary.py shift_dev
for a in sens_g2f sens_soynam cv00_soynam; do python scripts/run_secondary.py $a --release --reason "$R"; done
# aggregation, diagnostics, tables, figures, manuscript
python scripts/aggregate.py && python scripts/aggregate_secondary.py && python scripts/analysis_distance.py
python scripts/diag_enviromic.py && python scripts/grid_edge.py && python scripts/analysis_loyo.py && python scripts/analysis_width_frontier.py
python scripts/make_tables.py && python scripts/make_figures.py && (cd scripts && python make_fig1.py)
python scripts/data_summary.py && python scripts/render_manuscript.py && python scripts/check_numbers.py
python scripts/build_docx.py --pdf && python scripts/build_supplementary.py
```

Full reproduction is long: the SoyNAM release units take several hours each on 4 CPU cores (fold checkpoints let
interrupted runs resume). `make results manuscript` re-runs only the aggregation and document steps from existing runs.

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
