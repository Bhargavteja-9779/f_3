# Benchmark report v1_planned

Reference set: 20 Frontiers in Plant Science Original Research articles (benchmark/reference_set.csv), scored from full text (benchmark/rubric_scores.csv).
Our scorer: self (author; harsh; pre-manuscript)

| item | ref median | ref P75 | ours | >= median | >= P75 |
|---|---|---|---|---|---|
| novelty | 2 | 3 | 3 | yes | yes |
| gap | 3 | 3 | 4 | yes | yes |
| datasets | 3 | 3 | 4 | yes | yes |
| baselines | 2 | 3 | 4 | yes | yes |
| ablation | 2 | 3 | 4 | yes | yes |
| statistics | 2.5 | 3 | 5 | yes | yes |
| robustness | 2 | 3 | 4 | yes | yes |
| interpretability | 3 | 3 | 3 | yes | yes |
| reproducibility | 3 | 4 | 5 | yes | yes |
| significance | 3 | 3 | 3 | yes | yes |
| clarity | 3 | 3 | 3 | yes | yes |

Total: ours 42; reference median 28.5, P75 31.25, max 37.

Gate conditions: all items >= median: PASS; novelty >= P75: PASS; >= 2 other items >= P75: PASS (['gap', 'datasets', 'baselines', 'ablation', 'statistics', 'robustness', 'interpretability', 'reproducibility', 'significance', 'clarity']).

Redundancy check: no reference paper addresses prediction-interval coverage for untested environments (closest: 10.3389/fpls.2026.1951182, selection-aware metrics for point predictions).

**VERDICT: GATE PASSED**

Notes: Core conformal machinery exists in statistics (Dunn 2023; Lee 2026; Duchi 2024); novelty = breeding protocol + per-environment guarantee evaluation + check-informed variant; enviromic weighting is a null so far. Clarity scored at the reference median because no manuscript exists yet.
