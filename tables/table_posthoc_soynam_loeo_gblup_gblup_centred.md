**posthoc_soynam_loeo_gblup: learner gblup, target centred, alpha = 0.10, delta = 0.10**

| Method      | Family            | Coverage (env mean)   | 95% CI         | Env. with cov. >= 0.90   | 95% CI (CP)   | Min env. cov.   | Mean width   | Interval score   |   n env |   seeds |
|:------------|:------------------|:----------------------|:---------------|:-------------------------|:--------------|:----------------|:-------------|:-----------------|--------:|--------:|
| LMM-SEP     | Model-based       | 0.894                 | [0.864, 0.924] | 0.61                     | [0.36, 0.83]  | 0.75            | 2227.8       | 2988.3           |      18 |       5 |
| BayesRidge  | Model-based       | 0.893                 | [0.863, 0.923] | 0.61                     | [0.36, 0.83]  | 0.75            | 2236.0       | 3002.2           |      18 |       5 |
| Param2L     | Model-based       | 0.902                 | [0.871, 0.931] | 0.61                     | [0.36, 0.83]  | 0.75            | 2222.0       | 2929.9           |      18 |       5 |
| QGBM        | Row-level         | 0.868                 | [0.825, 0.908] | 0.44                     | [0.22, 0.69]  | 0.70            | 2035.8       | 2991.7           |      18 |       5 |
| R-SCP       | Row-level         | 0.894                 | [0.861, 0.924] | 0.56                     | [0.31, 0.78]  | 0.74            | 2170.2       | 2942.4           |      18 |       5 |
| R-CVplus    | Row-level         | 0.894                 | [0.862, 0.924] | 0.56                     | [0.31, 0.78]  | 0.74            | 2164.2       | 2935.3           |      18 |       5 |
| R-CQR       | Row-level         | 0.881                 | [0.841, 0.918] | 0.56                     | [0.31, 0.78]  | 0.72            | 2126.4       | 2980.1           |      18 |       5 |
| E-SCP       | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| E-CVplus    | Environment-level | 0.952                 | [0.932, 0.970] | 0.89                     | [0.65, 0.99]  | 0.84            | 2762.7       | 3094.4           |      18 |       5 |
| E-CQR       | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| E-TOL       | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| E-TOL-CV    | Environment-level | 0.973                 | [0.957, 0.986] | 0.94                     | [0.73, 1.00]  | 0.87            | 3161.2       | 3354.0           |      18 |       5 |
| EN-SCP      | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| EN-TOL      | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| EW-SCP      | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| EW-TOL      | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| EWN-SCP     | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| EWN-TOL     | Environment-level | n/a (∞)               |                | n/a (∞)                  |               | n/a (∞)         | ∞            | ∞                |      18 |       5 |
| EN-TOL-CV   | Environment-level | 0.992                 | [0.986, 0.997] | 1.00                     | [0.81, 1.00]  | 0.96            | 4322.4       | 4376.5           |      18 |       5 |
| EW-TOL-CV   | Environment-level | 0.973                 | [0.957, 0.986] | 0.94                     | [0.73, 1.00]  | 0.87            | 3161.2       | 3354.0           |      18 |       5 |
| EWN-TOL-CV  | Environment-level | 0.992                 | [0.986, 0.997] | 1.00                     | [0.81, 1.00]  | 0.96            | 4322.4       | 4376.5           |      18 |       5 |
| LMM-SEP-het | Model-based       | 0.897                 | [0.867, 0.926] | 0.61                     | [0.36, 0.83]  | 0.75            | 2252.7       | 2988.7           |      18 |       5 |
