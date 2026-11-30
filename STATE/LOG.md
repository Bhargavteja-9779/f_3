# LOG (append-only, UTC)
- 2026-11-29T21:23Z C.0: no remote branches, no state.json anywhere -> brand-new project.
- 2026-11-29T21:23Z C.1: bootstrap files created.
- 2026-11-29T21:38Z D.1-D.4: 32 candidates, 20 Q1 sampled (n=38-77 OR each), 13 pass <=70d; Plant Science top (4.75). D.6 guidelines extracted. Siblings f_1,f_2,f_4 read: no topics yet.
- 2026-11-29T21:47Z D.3 section-level: 1350 OR articles (12 mo); Technical Advances median 52.5 d (n=70). selected_journal.md written. Tag journal-selected.
- 2026-11-29T21:50Z E.1/E.2 done by subagent (159 queries, 18 candidates). E.3 kill test: 5 pass; rule -> C3 conformal GxE. Tag pushes 403 -> STATE/tags.md.
- 2026-11-29T21:59Z Data: G2F 7.9GB bundle too slow (0.8MB/s) -> switched to Improved G2F (Zenodo 6366736, 39MB). SoyNAM via CRAN tarball + NASA POWER weather. Loaders in src/gxecp/data.
- 2026-11-30T04:38Z Resumed (session 2). Lit agent (rate-limited mid-run) left matrix 88 rows + novelty_map + verification.csv; reviewed, no injection; committed. Smoke test on dev fold: row-level CP cov~0.62-0.67, env-level ~0.88-0.96.
- 2026-11-30T04:44Z LMM-SEP REML baseline added (fixed effects = 5 EC PCs; 56 EC saturated env means). run_all.py with release lock; 8 unit tests pass; quick mode 83 s. PREREGISTRATION.md written.
- 2026-11-30T05:04Z E1 partial (3 seeds rn_ridge abs): row-level cov 0.74-0.77, LMM-SEP 0.87, env-level 0.93-0.98; TOL rate >=0.91; enviromic N/W give no width reduction (W ~ identical to unweighted). make_figures.py added.
