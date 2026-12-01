**release_g2f_forward_lmmbase: learner lmm, target absolute, alpha = 0.10, delta = 0.10**

| Method       | Family            |   Coverage (env mean) | 95% CI         |   Env. with cov. >= 0.90 | 95% CI (CP)   |   Min env. cov. |   Mean width |   Interval score |   n env |   seeds |
|:-------------|:------------------|----------------------:|:---------------|-------------------------:|:--------------|----------------:|-------------:|-----------------:|--------:|--------:|
| LMM-SEP      | Model-based       |                 0.881 | [0.793, 0.948] |                     0.68 | [0.43, 0.87]  |            0.33 |        139.8 |            175.6 |      19 |      10 |
| LMM-R-CVplus | Row-level         |                 0.619 | [0.497, 0.727] |                     0.11 | [0.01, 0.33]  |            0.06 |         81.1 |            251.9 |      19 |      10 |
| LMM-E-CVplus | Environment-level |                 0.921 | [0.860, 0.970] |                     0.74 | [0.49, 0.91]  |            0.56 |        156.8 |            175.6 |      19 |      10 |
| LMM-E-TOL    | Environment-level |                 0.966 | [0.935, 0.990] |                     0.89 | [0.67, 0.99]  |            0.78 |        194   |            202.4 |      19 |      10 |
| LMM-E-TOL-CV | Environment-level |                 0.982 | [0.960, 0.996] |                     0.95 | [0.74, 1.00]  |            0.83 |        194.9 |            199.1 |      19 |      10 |
