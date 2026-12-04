**release_soynam_loeo: learner main_ridge, target absolute, alpha = 0.10, delta = 0.10**

| Method     | Family            | Coverage (env mean)   | 95% CI         | Env. with cov. >= 0.90   | 95% CI (CP)   | Min env. cov.   | Mean width   | Interval score   |   n env |   seeds |
|:-----------|:------------------|:----------------------|:---------------|:-------------------------|:--------------|:----------------|:-------------|:-----------------|--------:|--------:|
| LMM-SEP    | Model-based       | 0.885                 | [0.812, 0.950] | 0.72                     | [0.47, 0.90]  | 0.48            | 4118.9       | 5099.1           |      18 |       5 |
| BayesRidge | Model-based       | 0.484                 | [0.326, 0.649] | 0.17                     | [0.04, 0.41]  | 0.00            | 2980.5       | 15179.9          |      18 |       5 |
| Param2L    | Model-based       | 0.903                 | [0.844, 0.955] | 0.78                     | [0.52, 0.94]  | 0.58            | 3807.3       | 4536.6           |      18 |       5 |
| QGBM       | Row-level         | 0.528                 | [0.373, 0.680] | 0.06                     | [0.00, 0.27]  | 0.03            | 2041.3       | 9667.9           |      18 |       5 |
| R-SCP      | Row-level         | 0.870                 | [0.802, 0.931] | 0.56                     | [0.31, 0.78]  | 0.51            | 3473.6       | 4509.8           |      18 |       5 |
| R-CVplus   | Row-level         | 0.867                 | [0.796, 0.930] | 0.56                     | [0.31, 0.78]  | 0.49            | 3462.6       | 4533.1           |      18 |       5 |
| R-CQR      | Row-level         | 0.554                 | [0.399, 0.706] | 0.06                     | [0.00, 0.27]  | 0.03            | 2180.1       | 9146.5           |      18 |       5 |
| E-SCP      | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| E-CVplus   | Environment-level | 0.948                 | [0.911, 0.978] | 0.83                     | [0.59, 0.96]  | 0.74            | 4292.2       | 4631.0           |      18 |       5 |
| E-CQR      | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| E-TOL      | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| E-TOL-CV   | Environment-level | 0.977                 | [0.962, 0.990] | 0.94                     | [0.73, 1.00]  | 0.89            | 4810.2       | 4934.8           |      18 |       5 |
| EN-SCP     | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| EN-TOL     | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| EW-SCP     | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| EW-TOL     | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| EWN-SCP    | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| EWN-TOL    | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| EN-TOL-CV  | Environment-level | 0.991                 | [0.974, 1.000] | 0.94                     | [0.73, 1.00]  | 0.85            | 7442.8       | 7511.4           |      18 |       5 |
| EW-TOL-CV  | Environment-level | 0.977                 | [0.962, 0.990] | 0.94                     | [0.73, 1.00]  | 0.89            | 4810.2       | 4934.8           |      18 |       5 |
| EWN-TOL-CV | Environment-level | 0.991                 | [0.974, 1.000] | 0.94                     | [0.73, 1.00]  | 0.85            | 7442.8       | 7511.4           |      18 |       5 |
