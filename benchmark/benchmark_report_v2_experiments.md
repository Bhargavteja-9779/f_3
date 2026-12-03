# Benchmark report v2_experiments

Reference set: 20 Frontiers in Plant Science Original Research articles (benchmark/reference_set.csv), scored from full text (benchmark/rubric_scores.csv).
Our scorer: independent subagent (no author notes)

| item | ref median | ref P75 | ours | >= median | >= P75 |
|---|---|---|---|---|---|
| novelty | 2 | 3 | 2 | yes | no |
| gap | 3 | 3 | 4 | yes | yes |
| datasets | 3 | 3 | 4 | yes | yes |
| baselines | 2 | 3 | 4 | yes | yes |
| ablation | 2 | 3 | 4 | yes | yes |
| statistics | 2.5 | 3 | 4 | yes | yes |
| robustness | 2 | 3 | 4 | yes | yes |
| interpretability | 3 | 3 | 3 | yes | yes |
| reproducibility | 3 | 4 | 4 | yes | yes |
| significance | 3 | 3 | 3 | yes | yes |
| clarity | 3 | 3 | 3 | yes | yes |

Total: ours 39; reference median 28.5, P75 31.25, max 37.

Gate conditions: all items >= median: PASS; novelty >= P75: FAIL; >= 2 other items >= P75: PASS (['gap', 'datasets', 'baselines', 'ablation', 'statistics', 'robustness', 'interpretability', 'reproducibility', 'significance', 'clarity']).

Redundancy check: no reference paper addresses prediction-interval coverage for untested environments (closest: 10.3389/fpls.2026.1951182, selection-aware metrics for point predictions).

**VERDICT: GATE FAILED**

Notes: Novelty: applications of existing grouped/tolerance CP (Dunn 2023, Lee 2026, Vovk 2013, Park 2020); check-informed close to Mallick 2026. Significance: E-TOL-CV intervals wider than the pre-registered 2-SD informativeness threshold on both datasets; Amendment 2 confirmatory failure. Statistics/robustness/ablation strong; small test sets (19/18 env).
