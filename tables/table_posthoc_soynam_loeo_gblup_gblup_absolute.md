**posthoc_soynam_loeo_gblup: learner gblup, target absolute, alpha = 0.10, delta = 0.10**

| Method      | Family            | Coverage (env mean)   | 95% CI         | Env. with cov. >= 0.90   | 95% CI (CP)   | Min env. cov.   | Mean width   | Interval score   |   n env |   seeds |
|:------------|:------------------|:----------------------|:---------------|:-------------------------|:--------------|:----------------|:-------------|:-----------------|--------:|--------:|
| LMM-SEP     | Model-based       | 0.885                 | [0.811, 0.950] | 0.72                     | [0.47, 0.90]  | 0.48            | 4112.1       | 5099.1           |      18 |       5 |
| BayesRidge  | Model-based       | 0.644                 | [0.477, 0.797] | 0.33                     | [0.13, 0.59]  | 0.02            | 4804.1       | 11429.4          |      18 |       5 |
| Param2L     | Model-based       | 0.904                 | [0.845, 0.955] | 0.67                     | [0.41, 0.87]  | 0.61            | 3654.9       | 4345.2           |      18 |       5 |
| QGBM        | Row-level         | 0.528                 | [0.373, 0.680] | 0.06                     | [0.00, 0.27]  | 0.03            | 2041.3       | 9667.9           |      18 |       5 |
| R-SCP       | Row-level         | 0.892                 | [0.829, 0.947] | 0.67                     | [0.41, 0.87]  | 0.56            | 3532.2       | 4334.2           |      18 |       5 |
| R-CVplus    | Row-level         | 0.892                 | [0.828, 0.947] | 0.67                     | [0.41, 0.87]  | 0.56            | 3527.5       | 4332.9           |      18 |       5 |
| R-CQR       | Row-level         | 0.554                 | [0.399, 0.706] | 0.06                     | [0.00, 0.27]  | 0.03            | 2180.1       | 9146.5           |      18 |       5 |
| E-SCP       | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| E-CVplus    | Environment-level | 0.947                 | [0.911, 0.978] | 0.83                     | [0.59, 0.96]  | 0.76            | 4146.4       | 4479.0           |      18 |       5 |
| E-CQR       | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| E-TOL       | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| E-TOL-CV    | Environment-level | 0.979                 | [0.966, 0.991] | 1.00                     | [0.81, 1.00]  | 0.92            | 4633.4       | 4748.6           |      18 |       5 |
| EN-SCP      | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| EN-TOL      | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| EW-SCP      | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| EW-TOL      | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| EWN-SCP     | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| EWN-TOL     | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| EN-TOL-CV   | Environment-level | 0.996                 | [0.989, 1.000] | 1.00                     | [0.81, 1.00]  | 0.94            | 7230.6       | 7256.8           |      18 |       5 |
| EW-TOL-CV   | Environment-level | 0.979                 | [0.966, 0.991] | 1.00                     | [0.81, 1.00]  | 0.92            | 4633.4       | 4748.6           |      18 |       5 |
| EWN-TOL-CV  | Environment-level | 0.996                 | [0.989, 1.000] | 1.00                     | [0.81, 1.00]  | 0.94            | 7230.6       | 7256.8           |      18 |       5 |
| LMM-SEP-het | Model-based       | 0.886                 | [0.813, 0.951] | 0.72                     | [0.47, 0.90]  | 0.48            | 4126.9       | 5094.2           |      18 |       5 |
