**release_soynam_loeo_null: learner null, target absolute, alpha = 0.10, delta = 0.10**

| Method     | Family            | Coverage (env mean)   | 95% CI         | Env. with cov. >= 0.90   | 95% CI (CP)   | Min env. cov.   | Mean width   | Interval score   |   n env |   seeds |
|:-----------|:------------------|:----------------------|:---------------|:-------------------------|:--------------|:----------------|:-------------|:-----------------|--------:|--------:|
| LMM-SEP    | Model-based       | 0.884                 | [0.811, 0.950] | 0.72                     | [0.47, 0.90]  | 0.48            | 4110.4       | 5099.6           |      18 |       2 |
| BayesRidge | Model-based       | 0.484                 | [0.326, 0.649] | 0.17                     | [0.04, 0.41]  | 0.00            | 2980.5       | 15179.9          |      18 |       2 |
| Param2L    | Model-based       | 0.906                 | [0.853, 0.952] | 0.78                     | [0.52, 0.94]  | 0.63            | 3691.3       | 4365.4           |      18 |       2 |
| QGBM       | Row-level         | 0.526                 | [0.367, 0.679] | 0.06                     | [0.00, 0.27]  | 0.02            | 2021.7       | 9791.3           |      18 |       2 |
| R-SCP      | Row-level         | 0.889                 | [0.832, 0.941] | 0.61                     | [0.36, 0.83]  | 0.58            | 3538.1       | 4356.0           |      18 |       2 |
| R-CVplus   | Row-level         | 0.890                 | [0.832, 0.942] | 0.61                     | [0.36, 0.83]  | 0.57            | 3540.0       | 4359.5           |      18 |       2 |
| R-CQR      | Row-level         | 0.555                 | [0.401, 0.709] | 0.06                     | [0.00, 0.27]  | 0.03            | 2169.5       | 9186.8           |      18 |       2 |
| E-SCP      | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       2 |
| E-CVplus   | Environment-level | 0.947                 | [0.915, 0.976] | 0.83                     | [0.59, 0.96]  | 0.76            | 4163.8       | 4489.7           |      18 |       2 |
| E-CQR      | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       2 |
| E-TOL      | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       2 |
| E-TOL-CV   | Environment-level | 0.978                 | [0.966, 0.989] | 1.00                     | [0.81, 1.00]  | 0.91            | 4640.1       | 4755.0           |      18 |       2 |
| EN-SCP     | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       2 |
| EN-TOL     | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       2 |
| EW-SCP     | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       2 |
| EW-TOL     | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       2 |
| EWN-SCP    | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       2 |
| EWN-TOL    | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       2 |
| EN-TOL-CV  | Environment-level | 0.990                 | [0.973, 1.000] | 0.94                     | [0.73, 1.00]  | 0.85            | 6821.2       | 6889.5           |      18 |       2 |
| EW-TOL-CV  | Environment-level | 0.978                 | [0.966, 0.989] | 1.00                     | [0.81, 1.00]  | 0.91            | 4640.1       | 4755.0           |      18 |       2 |
| EWN-TOL-CV | Environment-level | 0.990                 | [0.973, 1.000] | 0.94                     | [0.73, 1.00]  | 0.85            | 6821.2       | 6889.5           |      18 |       2 |
