**release_soynam_loeo_lmmbase: learner lmm, target absolute, alpha = 0.10, delta = 0.10**

| Method       | Family            |   Coverage (env mean) | 95% CI         |   Env. with cov. >= 0.90 | 95% CI (CP)   |   Min env. cov. |   Mean width |   Interval score |   n env |   seeds |
|:-------------|:------------------|----------------------:|:---------------|-------------------------:|:--------------|----------------:|-------------:|-----------------:|--------:|--------:|
| LMM-SEP      | Model-based       |                 0.885 | [0.812, 0.950] |                     0.72 | [0.47, 0.90]  |            0.48 |       4118.9 |           5099.1 |      18 |       5 |
| LMM-R-CVplus | Row-level         |                 0.552 | [0.433, 0.676] |                     0.06 | [0.00, 0.27]  |            0.12 |       2211.6 |           7694.5 |      18 |       5 |
| LMM-E-CVplus | Environment-level |                 0.97  | [0.941, 0.994] |                     0.89 | [0.65, 0.99]  |            0.78 |       6083.3 |           6274.3 |      18 |       5 |
| LMM-E-TOL    | Environment-level |                 1     | [1.000, 1.000] |                     1    | [0.81, 1.00]  |            1    |        inf   |            inf   |      18 |       5 |
| LMM-E-TOL-CV | Environment-level |                 0.991 | [0.981, 0.999] |                     1    | [0.81, 1.00]  |            0.93 |       7368.5 |           7421.9 |      18 |       5 |
