**release_soynam_loeo_null: learner null, target absolute, alpha = 0.10, delta = 0.10**

| Method     | Family            | Coverage (env mean)   | 95% CI         | Env. with cov. >= 0.90   | 95% CI (CP)   | Min env. cov.   | Mean width   | Interval score   |   n env |   seeds |
|:-----------|:------------------|:----------------------|:---------------|:-------------------------|:--------------|:----------------|:-------------|:-----------------|--------:|--------:|
| LMM-SEP    | Model-based       | 0.884                 | [0.811, 0.950] | 0.72                     | [0.47, 0.90]  | 0.48            | 4110.4       | 5099.6           |      18 |       5 |
| BayesRidge | Model-based       | 0.484                 | [0.326, 0.649] | 0.17                     | [0.04, 0.41]  | 0.00            | 2980.5       | 15179.9          |      18 |       5 |
| Param2L    | Model-based       | 0.906                 | [0.853, 0.953] | 0.72                     | [0.47, 0.90]  | 0.62            | 3704.0       | 4373.3           |      18 |       5 |
| QGBM       | Row-level         | 0.528                 | [0.373, 0.680] | 0.06                     | [0.00, 0.27]  | 0.03            | 2041.3       | 9667.9           |      18 |       5 |
| R-SCP      | Row-level         | 0.890                 | [0.833, 0.942] | 0.61                     | [0.36, 0.83]  | 0.58            | 3542.3       | 4354.9           |      18 |       5 |
| R-CVplus   | Row-level         | 0.890                 | [0.832, 0.942] | 0.61                     | [0.36, 0.83]  | 0.57            | 3540.0       | 4359.5           |      18 |       5 |
| R-CQR      | Row-level         | 0.554                 | [0.399, 0.706] | 0.06                     | [0.00, 0.27]  | 0.03            | 2180.1       | 9146.5           |      18 |       5 |
| E-SCP      | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| E-CVplus   | Environment-level | 0.948                 | [0.916, 0.977] | 0.83                     | [0.59, 0.96]  | 0.76            | 4184.1       | 4505.0           |      18 |       5 |
| E-CQR      | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| E-TOL      | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| E-TOL-CV   | Environment-level | 0.978                 | [0.966, 0.989] | 1.00                     | [0.81, 1.00]  | 0.92            | 4648.4       | 4762.2           |      18 |       5 |
| EN-SCP     | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| EN-TOL     | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| EW-SCP     | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| EW-TOL     | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| EWN-SCP    | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| EWN-TOL    | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| EN-TOL-CV  | Environment-level | 0.995                 | [0.986, 1.000] | 1.00                     | [0.81, 1.00]  | 0.92            | 7116.9       | 7151.3           |      18 |       5 |
| EW-TOL-CV  | Environment-level | 0.978                 | [0.966, 0.989] | 1.00                     | [0.81, 1.00]  | 0.92            | 4648.4       | 4762.2           |      18 |       5 |
| EWN-TOL-CV | Environment-level | 0.995                 | [0.986, 1.000] | 1.00                     | [0.81, 1.00]  | 0.92            | 7116.9       | 7151.3           |      18 |       5 |
