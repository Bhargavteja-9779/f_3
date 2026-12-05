**posthoc_soynam_forward: learner gblup, target absolute, alpha = 0.10, delta = 0.10**

| Method      | Family            | Coverage (env mean)   | 95% CI         | Env. with cov. >= 0.90   | 95% CI (CP)   | Min env. cov.   | Mean width   | Interval score   |   n env |   seeds |
|:------------|:------------------|:----------------------|:---------------|:-------------------------|:--------------|:----------------|:-------------|:-----------------|--------:|--------:|
| LMM-SEP     | Model-based       | 0.812                 | [0.634, 0.951] | 0.43                     | [0.10, 0.82]  | 0.36            | 4497.7       | 6337.2           |       7 |       5 |
| BayesRidge  | Model-based       | 0.864                 | [0.710, 0.983] | 0.71                     | [0.29, 0.96]  | 0.47            | 5399.2       | 6725.0           |       7 |       5 |
| Param2L     | Model-based       | 0.919                 | [0.844, 0.972] | 0.86                     | [0.42, 1.00]  | 0.71            | 3801.9       | 4344.0           |       7 |       5 |
| QGBM        | Row-level         | 0.584                 | [0.356, 0.819] | 0.29                     | [0.04, 0.71]  | 0.08            | 2211.2       | 9461.1           |       7 |       5 |
| R-SCP       | Row-level         | 0.881                 | [0.780, 0.954] | 0.57                     | [0.18, 0.90]  | 0.60            | 3460.0       | 4345.6           |       7 |       5 |
| R-CVplus    | Row-level         | 0.881                 | [0.779, 0.954] | 0.57                     | [0.18, 0.90]  | 0.60            | 3450.8       | 4340.9           |       7 |       5 |
| R-CQR       | Row-level         | 0.589                 | [0.368, 0.814] | 0.29                     | [0.04, 0.71]  | 0.09            | 2259.7       | 9100.9           |       7 |       5 |
| E-SCP       | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |       7 |       5 |
| E-CVplus    | Environment-level | 0.983                 | [0.962, 0.996] | 1.00                     | [0.59, 1.00]  | 0.92            | 4927.4       | 5021.2           |       7 |       5 |
| E-CQR       | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |       7 |       5 |
| E-TOL       | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |       7 |       5 |
| E-TOL-CV    | Environment-level | 0.980                 | [0.958, 0.995] | 1.00                     | [0.59, 1.00]  | 0.92            | 4774.0       | 4883.0           |       7 |       5 |
| EN-SCP      | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |       7 |       5 |
| EN-TOL      | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |       7 |       5 |
| EW-SCP      | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |       7 |       5 |
| EW-TOL      | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |       7 |       5 |
| EWN-SCP     | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |       7 |       5 |
| EWN-TOL     | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |       7 |       5 |
| EN-TOL-CV   | Environment-level | 1.000                 | [1.000, 1.000] | 1.00                     | [0.59, 1.00]  | 1.00            | 8145.2       | 8145.5           |       7 |       5 |
| EW-TOL-CV   | Environment-level | 0.980                 | [0.958, 0.995] | 1.00                     | [0.59, 1.00]  | 0.92            | 4774.0       | 4883.0           |       7 |       5 |
| EWN-TOL-CV  | Environment-level | 1.000                 | [1.000, 1.000] | 1.00                     | [0.59, 1.00]  | 1.00            | 8145.2       | 8145.5           |       7 |       5 |
| LMM-SEP-het | Model-based       | 0.807                 | [0.629, 0.949] | 0.43                     | [0.10, 0.82]  | 0.36            | 4464.7       | 6366.8           |       7 |       5 |
