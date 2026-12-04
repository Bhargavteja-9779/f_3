# Review R08: Reproduction reviewer (group D)

**Role.** I followed only `README.md`, in a scratch copy (`/tmp/claude-0/repro_D`, the repository without `.git`, with `data/raw` present). I re-ran the data step, quick mode, the unit tests and every table, figure and manuscript regeneration script the README names. I then compared the outputs byte for byte with the committed files. Logs are in `/tmp/claude-0/repro_D_log/` (`summary.txt` and one `.out` file per step).

**What the paper claims.** The paper evaluates prediction intervals for yield in untested environments: G2F maize (forward into the locked year 2017) and SoyNAM soybean (leave-one-environment-out). Row-level conformal intervals under-cover. Environment-level conformal calibration, especially a tolerance construction, raises the share of individually covered environments at the cost of width. A few revealed entries per new trial narrow the intervals.

## What I ran and what happened

| Step (README order) | Result | Time |
|---|---|---|
| `python scripts/get_data.py` (processed arrays deleted first) | OK: both SHA-256 checksums verified, `g2f.npz` and `soynam.npz` rebuilt | 46 s |
| `python run_all.py --mode quick` | OK (rc 0), 5 units | **821 s (13.7 min)** |
| `python -m pytest -q tests` | 9 passed | 3 s |
| `scripts/aggregate.py` | OK (one scipy RuntimeWarning in wilcoxon) | 56 s |
| `scripts/aggregate_secondary.py` | OK | 3 s |
| `scripts/analysis_distance.py` | OK | 160 s |
| `make_tables.py`, `make_figures.py`, `make_fig1.py` | OK | 12 s |
| `data_summary.py`, `render_manuscript.py`, `check_numbers.py` | OK ("check_numbers OK") | < 2 s |
| `style_lint.py` (Makefile) | reports 5 style problems | < 1 s |

**Quick-mode timing.** The quick mode ran on a 4-core machine shared with another job (load average about 8). The LMM-base unit took 698 s, against 70.0 s in the original log for the identical unit.

**Determinism.**
- All five quick-mode units (rn_ridge, LightGBM, main_ridge-centred, reveal, LMM-base on development fold 0, seed 0) reproduced the corresponding committed `dev_g2f*` fold-0 results exactly. Every method's coverage differed by 0.0. For example, E-TOL-CV width was 174.19278822371624 in both runs, and LMM-E-TOL-CV coverage was 0.933281 in both.
- Regenerated from the committed `results/runs`, the following are byte-identical to the repository: `results/raw_results.csv`, `per_env_seed_avg.csv`, `metrics.json`, `statistics.json`, `distance_analysis.json`, `tables/table2_main.csv`, `tables/table_statistics.csv`, and all figure PNGs.

**Overall.** Reproducibility of the reported numbers from the shipped per-run outputs is good. The failures and gaps below concern the README, stale artefacts and scripts that are missing.

## Issues

### R08-1 MAJOR: Three manuscript inputs are not produced by any README step, and one is produced by no script at all
- **Location:** README "Reproduce"; `scripts/render_manuscript.py:19` reads `results/secondary/shift_dev_summary.json`, `results/grid_edge.json` and `results/diagnostics/enviromic_diag.json`.
- **Evidence:**
  - A repository-wide `grep` finds no script that writes `shift_dev_summary.json`. `scripts/run_secondary.py:123-134` (`shift_dev`) writes only the 25 per-split JSONs.
  - `grid_edge.json` comes from `scripts/grid_edge.py`, and `enviromic_diag.json` from `scripts/diag_enviromic.py`. Neither appears in the README or the Makefile.
  - The README lists only `run_secondary.py calsize`. It omits `permec_dev`, `sens_g2f`, `sens_soynam`, `cv00_soynam` and `shift_dev`, all of which feed Sections 3.6-3.8.
  - I could reproduce the E15 headline numbers by a plain mean over the 25 split files. For example, CHK-E-TOL-CV gives 0.909047619047619 and E-TOL-CV (k = 0) at m = 2 gives 0.41227106227106225. But that aggregation exists nowhere in code, and it uses a different estimand (a mean of per-split rates) from the main analyses (rates computed on seed-averaged environments).
  - A reproducer who deletes `results/` and follows the README cannot rebuild Sections 2.4 (Amendment 3), 3.3 (diagnostic), 3.4 (grid edge) and 3.6-3.8.
- **Why it matters:** The paper's reproducibility claim (Section 2.6, "A single command ... regenerates every result, table and figure") is false.
- **Fix:**
  - Add the E15 aggregation to `scripts/aggregate_secondary.py`, using the same estimand as the main analysis.
  - Add `grid_edge.py`, `diag_enviromic.py` and every `run_secondary.py` sub-command to the README and to `make all`.
  - Test this by deleting the derived files and running `make all`.
- **Needs new experiment:** no.

### R08-2 MODERATE: The committed manuscript and data summary are stale relative to the test-access log
- **Location:** Section 2.2 ("63 logged accesses in total"); Supplementary Table S1; `results/data_summary.json`; `results/test_access_log.csv`.
- **Evidence:**
  - The access log now has 65 data rows. Regeneration in my copy changes the manuscript to "65 logged accesses" and changes `data_summary.json` (`n_access_log_rows` 63 → 65; `secondary_sens_soynam` 4 → 6).
  - The two extra rows are `secondary_sens_soynam` accesses to the external SoyNAM data at 2026-12-03 13:46 and 14:30 UTC, after the committed manuscript was built.
  - `check_numbers.py` passes on both versions, so it does not catch this.
- **Why it matters:**
  - The Final_Manuscript.pdf and the Supplementary file shipped in the repository do not match the repository's own audit trail.
  - Repeated access to the external confirmatory dataset (6 sensitivity accesses, 23 accesses for `release_soynam_loeo` and 20 for the reveal runs, across 23 distinct commits) needs explaining in S1.
- **Fix:**
  - Re-render and rebuild the PDF, DOCX and Supplementary files.
  - Make `check_numbers.py` compare the access count with the log.
  - Annotate in S1 why each repeated access happened.
- **Needs new experiment:** no.

### R08-3 MODERATE: `pip install -e .` in `setup_env.sh` makes a second checkout silently read and write the first one
- **Location:** `scripts/setup_env.sh:6`; `src/gxecp/utils.py:6` (`ROOT = Path(__file__).resolve().parents[2]`).
- **Evidence:**
  - In this environment `gxecp` was installed in editable mode from `/home/user/f_3`.
  - In the copy, `python -c "import gxecp"` resolved to `/home/user/f_3/src/gxecp`.
  - Because ROOT is derived from the package path, running `run_all.py` from the copy would have written `results/runs/quick_*` into the original repository and read its data.
  - I had to set `PYTHONPATH=<copy>/src` to keep the run inside the copy. The README does not warn about this.
- **Why it matters:** A reproducer can contaminate or overwrite the original results tree without noticing.
- **Fix:** Derive ROOT from the current working directory or an environment variable (for example `GXECP_ROOT`), or have `run_all.py` refuse to run when `gxecp.__file__` is outside the current repository. Document the behaviour in the README.
- **Needs new experiment:** no.

### R08-4 MODERATE: The quick-mode claims are wrong
- **Location:** Section 2.6 ("a quick mode exercises every code path in under two minutes on a laptop CPU"); README ("a few minutes on CPU").
- **Evidence:**
  - 821 s measured on a loaded 4-core machine.
  - On an unloaded machine the original logs of the same five fold-0 units sum to about 180 s plus data loading and genotype PCA. That is at least 3 minutes, not under 2.
  - Quick mode does not exercise the leave-one-environment-out design, `release_*`, `run_secondary.py` (calibration size, sensitivity, CV00, E15), `analysis_distance.py` or `diag_enviromic.py`. So "every code path" is false.
- **Fix:** Report a measured range, and list the paths quick mode covers. Add a one-environment leave-one-environment-out quick unit and one secondary quick unit.
- **Needs new experiment:** no.

### R08-5 MODERATE: The README says nothing about how long the full reproduction takes, and does not explain how to build the submitted PDF, DOCX and Supplementary
- **Location:** README.
- **Evidence:**
  - Summing `seconds` over `results/runs/*/*/seed_*/metrics.json` gives about 42,000 s (11.7 h) of single-process time, excluding the secondary analyses.
  - The README does not state this, and does not say that `results/runs` is committed, which is the only reason the regeneration steps work without the full runs.
  - `Final_Manuscript.pdf`, `Final_Manuscript.docx` and `Supplementary_Material.pdf` come from `scripts/build_docx.py` and `scripts/build_supplementary.py`, which need LibreOffice for the PDF (`build_docx.py` docstring). Neither script appears in the README or the Makefile.
- **Fix:** Add expected runtimes per stage, a note on committed run outputs, and the document build commands with their system dependencies.
- **Needs new experiment:** no.

### R08-6 MODERATE: The stated Python requirement is inconsistent with the pinned packages
- **Location:** README ("Python >= 3.10"); `pyproject.toml:9` (`requires-python = ">=3.10"`); `requirements.txt` (pandas==3.0.5, numpy==2.5.3).
- **Evidence:** pandas 3.x and recent NumPy 2.x releases do not support Python 3.10, so `setup_env.sh` would fail on 3.10. Only 3.13 was tested (`environment.yml`).
- **Fix:** Set `requires-python >= 3.11`, or the minimum version that has actually been tested, and state it in the README.
- **Needs new experiment:** no.

## MINOR
- R08-7 MINOR: `tables/table_calsize.csv` regenerates with a different row order (the LMM-SEP rows move), so it is not byte-reproducible. Sort the rows explicitly.
- R08-8 MINOR: `scripts/aggregate.py` emits a scipy `RuntimeWarning` (invalid value in the wilcoxon z) for an all-zero difference vector. The p-value is then `nan` in `secondary_summary.json` (`sens_soynam/permec/p`). Report it as "identical" rather than NaN.
- R08-9 MINOR: `style_lint.py`, which `make manuscript` runs, reports 5 problems on the current manuscript, including a paragraph with no number or citation.
- R08-10 MINOR: The README uses `pytest -q tests`. That works only if `gxecp` is importable, which depends on the editable install (see R08-3); `python -m pytest` behaves the same way.
- R08-11 MINOR: `get_data.py` was only exercised in checksum-only mode because the raw files were present. The download path (Zenodo, CRAN Archive) and the NASA POWER weather retrieval for SoyNAM (Section 2.1.2) could not be verified offline. The README does not say how the SoyNAM EC are obtained, or whether they are cached in `data/derived`.

## Real-reviewer patterns (reproducibility)
- Code and data availability: pass.
- Fixed seeds and splits: pass. Bit-identical reproduction.
- "Single command regenerates everything": fail (R08-1, R08-5).
- Compute reported: fail (see R06-3).

## Scores (1-10)
| Novelty | Rigour | Statistics | Reproducibility | Clarity | Journal fit |
|---|---|---|---|---|---|
| 3 | 6 | 5 | 7 | 6 | 7 |

## Recommendation
**Major revision.** On reproducibility alone this would be a minor revision: the numbers reproduce exactly, but the pipeline is incomplete and the artefacts are stale. The scientific issues raised in R04 and R06 make it major.
