**posthoc_soynam_forward: learner rn_ridge, target absolute, alpha = 0.10, delta = 0.10**

| Method      | Family            | Coverage (env mean)   | 95% CI         | Env. with cov. >= 0.90   | 95% CI (CP)   | Min env. cov.   | Mean width   | Interval score   |   n env |   seeds |
|:------------|:------------------|:----------------------|:---------------|:-------------------------|:--------------|:----------------|:-------------|:-----------------|--------:|--------:|
| LMM-SEP     | Model-based       | 0.812                 | [0.634, 0.951] | 0.43                     | [0.10, 0.82]  | 0.36            | 4497.7       | 6337.2           |       7 |       5 |
| BayesRidge  | Model-based       | 0.864                 | [0.710, 0.983] | 0.71                     | [0.29, 0.96]  | 0.47            | 5399.2       | 6725.0           |       7 |       5 |
| Param2L     | Model-based       | 0.919                 | [0.848, 0.971] | 0.71                     | [0.29, 0.96]  | 0.73            | 3881.2       | 4421.0           |       7 |       5 |
| QGBM        | Row-level         | 0.584                 | [0.356, 0.819] | 0.29                     | [0.04, 0.71]  | 0.08            | 2211.2       | 9461.1           |       7 |       5 |
| R-SCP       | Row-level         | 0.860                 | [0.759, 0.941] | 0.57                     | [0.18, 0.90]  | 0.59            | 3329.6       | 4421.6           |       7 |       5 |
| R-CVplus    | Row-level         | 0.858                 | [0.754, 0.940] | 0.57                     | [0.18, 0.90]  | 0.58            | 3323.7       | 4441.1           |       7 |       5 |
| R-CQR       | Row-level         | 0.589                 | [0.368, 0.814] | 0.29                     | [0.04, 0.71]  | 0.09            | 2259.7       | 9100.9           |       7 |       5 |
| E-SCP       | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |       7 |       5 |
| E-CVplus    | Environment-level | 0.983                 | [0.966, 0.996] | 1.00                     | [0.59, 1.00]  | 0.93            | 4957.6       | 5046.4           |       7 |       5 |
| E-CQR       | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |       7 |       5 |
| E-TOL       | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |       7 |       5 |
| E-TOL-CV    | Environment-level | 0.978                 | [0.956, 0.994] | 1.00                     | [0.59, 1.00]  | 0.92            | 4758.2       | 4880.8           |       7 |       5 |
| EN-SCP      | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |       7 |       5 |
| EN-TOL      | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |       7 |       5 |
| EW-SCP      | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |       7 |       5 |
| EW-TOL      | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |       7 |       5 |
| EWN-SCP     | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |       7 |       5 |
| EWN-TOL     | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |       7 |       5 |
| EN-TOL-CV   | Environment-level | 1.000                 | [0.999, 1.000] | 1.00                     | [0.59, 1.00]  | 1.00            | 7923.8       | 7925.2           |       7 |       5 |
| EW-TOL-CV   | Environment-level | 0.978                 | [0.956, 0.994] | 1.00                     | [0.59, 1.00]  | 0.92            | 4758.2       | 4880.8           |       7 |       5 |
| EWN-TOL-CV  | Environment-level | 1.000                 | [0.999, 1.000] | 1.00                     | [0.59, 1.00]  | 1.00            | 7923.8       | 7925.2           |       7 |       5 |
| LMM-SEP-het | Model-based       | 0.807                 | [0.629, 0.949] | 0.43                     | [0.10, 0.82]  | 0.36            | 4464.7       | 6366.8           |       7 |       5 |
