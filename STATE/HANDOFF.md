# HANDOFF (updated 2026-11-30)
## Done
- Journal: Frontiers in Plant Science, section Technical Advances in Plant Science (journal_selection/).
- Topic (C3): environment-level conformal prediction intervals for genomic prediction in untested environments.
- Literature: 18 candidates, kill test, matrix (88 papers), novelty map with explicit novelty risks (literature/).
- Data: G2F 2014-2017 (Zenodo 6366736) and SoyNAM (CRAN); loaders, splits (data/splits), leakage audit.
- Core library src/gxecp (features, models, conformal, pipeline); smoke-tested on ONE dev fold only.
## Running
- Nothing.
## Next three actions
1. Add a REML multi-block mixed-model baseline with proper SEPs (LMM-SEP), the strongest model-based competitor.
2. Write run_all.py (quick/full, --resume, --release with test-access log) and tests.
3. Write experiments/PREREGISTRATION.md, commit, record tag prereg-v1 in STATE/tags.md, then run dev + release experiments.
## Known problems
- Tag pushes are refused by the git proxy (403); tags are local, recorded in STATE/tags.md.
- github.com repo downloads blocked by proxy; EcoSIS, Expression Atlas unreachable (not needed).
- G2F yield unit not stated in the data record (range consistent with bu/acre) - author to verify.
- SoyNAM site coordinates assumed (state research farms).
## HUMAN BLOCKERS
- None.
E1 dev_g2f started 2026-11-30T04:45Z; estimate ~45 min (quick-mode timing: rn_ridge 25 s, lgbm 42 s, main_ridge 11 s per fold)
