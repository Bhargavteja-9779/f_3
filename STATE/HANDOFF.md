# HANDOFF (updated 2026-12-01, session 3)
## Done
- Journal: Frontiers in Plant Science (section: Technical Advances in Plant Science preferred; most GP/GxE papers
  sit in Plant Breeding — decide at submission). journal_selection/.
- Topic: environment-level conformal prediction intervals for genomic prediction in untested environments.
- Literature matrix (88), novelty map, kill test; benchmark reference set (20) scored; gate v1 (planned) PASSED.
- Pre-registration (prereg-v1 = 0130f09) + Amendment 1 (check-informed intervals, 9faa2b0) — both before release runs.
- E1 dev_g2f complete (20 units). Enviromic diagnostic: EC do not predict env error scale -> RQ3 likely null.
## Running (session 3, background; logs /tmp/claude-0/q_*.log, s_*.log, queue.log)
- Q1: dev_g2f_reveal (E9) -> release_soynam_loeo_reveal (E11). Q2: release_soynam_loeo (E3). Q3: secondary calsize (E4) -> permec_dev (E6 dev).
- scripts/autocommit.sh commits+pushes results/ every 15 min. If the session dies, rerun (DONE units / existing JSON are skipped):
  `scripts/run_queue.sh "dev_g2f_reveal release_soynam_loeo_reveal"`; `scripts/run_queue.sh release_soynam_loeo`;
  `scripts/run_secondary_queue.sh "calsize permec_dev"`; then `scripts/run_secondary_queue.sh "sens_g2f sens_soynam cv00_soynam"`.
- NOTE: get_data.py now also builds data/processed/*.npz (was missing; required by run_all.py).
- J.2b real reviewer patterns: subagent writing REVIEW/real_reviewer_patterns.md.
## Next three actions
1. Run SoyNAM external: `scripts/run_queue.sh "release_soynam_loeo release_soynam_loeo_reveal"`.
   Estimate (permuted-label timing, contention-free guess): ~200 s per LOEO split -> ~1 h per seed unit; ~12 h total.
   Run seed-by-seed across sessions (resume is automatic).
2. Secondary analyses: scripts/run_secondary.py exists (E4-E8); E4/E6-dev running; E5/E6/E7/E8 release analyses (sens_g2f, sens_soynam, cv00_soynam) to run after primary queues.
3. aggregate.py -> make_tables.py -> make_figures.py; then write manuscript (Part H/I) and start review rounds (J).
## Known problems
- REML s2ENV differs ~0.03% between session 2 and 3 (759.61 vs 759.86, E9 seed0 fold0), likely BLAS thread count; report as numerical tolerance.
- Tag pushes refused by proxy (403): tags local, recorded in STATE/tags.md.
- J.2b real-reviewer-pattern agent hit the usage limit mid-run; REVIEW/real_reviewer_patterns.md may be partial or absent — redo before R1.
- G2F yield unit unverified (range consistent with bu/acre); SoyNAM coordinates assumed.
## HUMAN BLOCKERS
- None.
