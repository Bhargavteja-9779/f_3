# Registration and amendment timestamps (UTC)

This file lets readers of the code and results archive (Supplementary Data Sheet 1) check the order of registration
and locked-data access without the git history, which a `git archive` export does not contain. Commit hashes and
commit times (UTC, ISO 8601) are copied from `git log --format='%h %cI %s'` of the project repository; access times
are copied from `results/test_access_log.csv` (one row is written before any locked data are loaded). Times in
`experiments/PREREGISTRATION.md` headers were written as calendar dates in the authors' local time (IST, UTC+5:30);
the UTC times below are authoritative.

## Registration events and the first locked-data access that depends on them

| Item | Where recorded | Commit | Commit time (UTC) | First dependent locked-data access (UTC) | Order |
|---|---|---|---|---|---|
| Pre-registration (hypotheses, splits, methods, metrics, tests, failure criteria) | experiments/PREREGISTRATION.md | 0130f09 | 2026-11-30T04:44:59 | release_g2f_forward 2026-11-30T08:41:32 | before |
| Tag record prereg-v1 | project state file (tags cannot be pushed through the session proxy) | 080eeb1 | 2026-11-30T04:44:59 | – | – |
| Amendment 1 (check-informed intervals, CHK-*) | PREREGISTRATION.md | 9faa2b0 | 2026-11-30T08:41:07 | release_g2f_forward_reveal 2026-11-30T09:00:52 (release_g2f_forward started 25 s after the commit) | before |
| Deviation: fold-level checkpoints (compute only) | PREREGISTRATION.md, Deviations | fbdb79b | 2026-12-01T21:47:35 | release_soynam_loeo restarted 2026-12-01T21:47:40 | before restart |
| Deviation: Gram-matrix reuse in ridge tuning (numerically equivalent) | PREREGISTRATION.md, Deviations | eebd805 | 2026-12-01T21:52:20 | release_soynam_loeo restarted 2026-12-01T21:52:26 | before restart |
| Amendment 2 (intervals centred on the mixed model, LMM-*) | PREREGISTRATION.md | ec85c43 | 2026-12-01T21:34:21 | release_g2f_forward_lmmbase 2026-12-01T22:27:37; release_soynam_loeo_lmmbase 2026-12-01T22:39:30 | before (no SoyNAM result existed; G2F part labelled post hoc) |
| Deviation: LightGBM thread count (identical predictions) | PREREGISTRATION.md, Deviations | 426d14f | 2026-12-01T23:25:56 | SoyNAM runs restarted 2026-12-01T23:25:55 | same minute (restart launched with the change in the working tree) |
| Amendment 3 (shift invariance; development data only, E15) | PREREGISTRATION.md | 5b4e936 | 2026-12-03T15:37:12 | none (development data only) | post hoc relative to locked results |
| Deviation D4 (predictor-free reference, post hoc) | PREREGISTRATION.md, Deviations | df9a30a | 2026-12-03T19:32:37 | release_g2f_forward_null 2026-12-03T19:32:40 | before (post hoc) |
| Annotation of the mislabelled access row 2026-12-03T19:32:40 | PREREGISTRATION.md, Deviations | 519596f | 2026-12-03T19:32:53 | release_g2f_forward_null relaunched 2026-12-03T19:32:56 | – |
| Deviation D5 (leave-one-year-out, post hoc) | PREREGISTRATION.md, Deviations | d1c9001 | 2026-12-03T19:36:51 | posthoc_g2f_loyo 2026-12-03T19:36:59 | before (post hoc) |
| Amendment 4 (GBLUP, LMM-SEP-het, SoyNAM forward, width frontier, check-based reveal; post hoc) | PREREGISTRATION.md | 1fcfa7d | 2026-12-03T19:54:39 | posthoc_g2f_forward_gblup 2026-12-03T19:54:46 | before (post hoc) |
| Amendment 5 selection rule and development result (post hoc) | project decision log, together with the development comparison | 01558ca | 2026-12-03T22:19:20 | amendment5_g2f_forward 2026-12-03T22:19:40; amendment5_soynam_loeo 2026-12-03T22:20:49 | before the locked runs; the history cannot show that the rule preceded the development runs, because rule and development results were committed together |
| Amendment 5 protocol text | PREREGISTRATION.md (header date 2026-12-04 is IST) | 3517425 | 2026-12-03T22:31:55 | – | after the locked runs (12 min) |
| Amendment 6 battery X1–X7 (post hoc) | project decision log, together with the development battery results and the simulation script | b186118 | 2026-12-04T05:02:45 | amendment6_x1_tg 2026-12-04T05:04:38 | before the locked runs; same caveat as Amendment 5 |
| Amendment 6 protocol text | PREREGISTRATION.md | added in the revision of 2026-12-05 (commit made with this revision) | 2026-12-05 | – | after the fact (recorded in the protocol only after review C2-2) |
| Post hoc analysis C2-7 (parametric per-environment interval LMM-TOL, saved predictions only) | scripts/posthoc_lmm_tol.py; access log | 2b0e9ce (HEAD at run time) | analysis run 2026-12-05T15:28:36 | logged row posthoc_lmm_tol_saved_predictions | post hoc (after review C2) |

## Commits that changed `experiments/` (`git log --format='%h %cI %s' -- experiments/`, before this revision)

```
3517425 2026-12-03T22:31:55+00:00 [N2] register Amendment 5 (post hoc, dev-selected) | next: rewrite paper around check-informed genomic intervals
1fcfa7d 2026-12-03T19:54:39+00:00 [E.6.5] Amendment 4 (post hoc): GBLUP learner, LMM-SEP-het, SoyNAM forward, check-based reveal, width frontier; registered before running | next: launch post hoc queues
d1c9001 2026-12-03T19:36:51+00:00 [J.3] post hoc LOYO design (D5) registered before running | next: run LOYO
519596f 2026-12-03T19:32:53+00:00 [J.3] queue script takes REASON; annotate mislabelled access row | next: run null release
df9a30a 2026-12-03T19:32:37+00:00 [J.3] post hoc null (grand-mean) learner + release_*_null experiments; disclose Amendment 3 as post hoc (D4) | next: run null release
5b4e936 2026-12-03T15:37:12+00:00 [P4.6] benchmark gate v2 FAILED (novelty 2 < P75 3); Amendment 3 registered (shift invariance of check-informed tolerance intervals; E15 dev-only) | next: implement E15
426d14f 2026-12-01T23:25:56+00:00 [P9.3] LightGBM threads follow OMP_NUM_THREADS (fixes 100x oversubscription slowdown; identical predictions); restart SoyNAM queues | next: SoyNAM runs
eebd805 2026-12-01T21:52:20+00:00 [P9.3] faster equivalent ridge tuning (Gram reuse), equivalence test | next: restart SoyNAM
fbdb79b 2026-12-01T21:47:35+00:00 [P9.3] fold-level checkpoints for long units; J.2b real reviewer patterns (23 sources) | next: restart SoyNAM queue
ec85c43 2026-12-01T21:34:21+00:00 [P9.2] Amendment 2: env-level conformal around LMM predictor (E12-E14), registered before SoyNAM results | next: run E12
9faa2b0 2026-11-30T08:41:07+00:00 [P5.2] Amendment 1 registered (check-informed intervals) before release runs | next: release E2/E3/E10/E11, dev E9
0130f09 2026-11-30T04:44:59+00:00 [P5.1] pre-registration, run_all with release lock, LMM-SEP baseline, unit tests | next: E1 dev runs
```
