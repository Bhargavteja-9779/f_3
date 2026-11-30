# HANDOFF (updated 2026-11-30)
## Done
- Journal: Frontiers in Plant Science (section: Technical Advances in Plant Science preferred; most GP/GxE papers
  sit in Plant Breeding — decide at submission). journal_selection/.
- Topic: environment-level conformal prediction intervals for genomic prediction in untested environments.
- Literature matrix (88), novelty map, kill test; benchmark reference set (20) scored; gate v1 (planned) PASSED.
- Pre-registration (prereg-v1 = 0130f09) + Amendment 1 (check-informed intervals, 9faa2b0) — both before release runs.
- E1 dev_g2f complete (20 units). Enviromic diagnostic: EC do not predict env error scale -> RQ3 likely null.
## Running (background, scripts/run_queue.sh; logs /tmp/claude-0/q_*.log, /tmp/claude-0/queue.log)
- release_g2f_forward (E2, ~30 min) -> release_g2f_forward_reveal (E10, ~20 min) -> dev_g2f_reveal (E9, ~45 min).
  Each finished experiment is committed+pushed by the queue. If the session died: rerun the same command; units with DONE are skipped:
  `scripts/run_queue.sh "release_g2f_forward release_g2f_forward_reveal dev_g2f_reveal"`
## Next three actions
1. Run SoyNAM external: `scripts/run_queue.sh "release_soynam_loeo release_soynam_loeo_reveal"`.
   Estimate (permuted-label timing, contention-free guess): ~200 s per LOEO split -> ~1 h per seed unit; ~12 h total.
   Run seed-by-seed across sessions (resume is automatic).
2. Pre-registered secondary analyses E4 (calibration-size curve), E5 (alpha/delta), E6 (permuted-EC control), E7 (CV00), E8 (decision) — scripts still to write.
3. aggregate.py -> make_tables.py -> make_figures.py; then write manuscript (Part H/I) and start review rounds (J).
## Known problems
- Tag pushes refused by proxy (403): tags local, recorded in STATE/tags.md.
- J.2b real-reviewer-pattern agent hit the usage limit mid-run; REVIEW/real_reviewer_patterns.md may be partial or absent — redo before R1.
- G2F yield unit unverified (range consistent with bu/acre); SoyNAM coordinates assumed.
## HUMAN BLOCKERS
- None.
