**Paired Wilcoxon signed-rank tests over test environments**

| Experiment   | Learner   | Target   | Family                | A        | B          | Metric         |   n env |   Median diff (A-B) |   HL estimate | HL 95% CI          |      p |   p (Holm) |
|:-------------|:----------|:---------|:----------------------|:---------|:-----------|:---------------|--------:|--------------------:|--------------:|:-------------------|-------:|-----------:|
| dev_g2f      | rn_ridge  | absolute | coverage_vs_env_level | E-CVplus | R-SCP      | coverage       |      65 |               0.131 |         0.143 | [0.116, 0.178]     | 0      |     0      |
| dev_g2f      | rn_ridge  | absolute | coverage_vs_env_level | E-CVplus | R-CVplus   | coverage       |      65 |               0.131 |         0.147 | [0.120, 0.180]     | 0      |     0      |
| dev_g2f      | rn_ridge  | absolute | coverage_vs_env_level | E-CVplus | R-CQR      | coverage       |      65 |               0.141 |         0.182 | [0.122, 0.231]     | 0      |     0      |
| dev_g2f      | rn_ridge  | absolute | coverage_vs_env_level | E-CVplus | QGBM       | coverage       |      65 |               0.228 |         0.263 | [0.208, 0.307]     | 0      |     0      |
| dev_g2f      | rn_ridge  | absolute | coverage_vs_env_level | E-CVplus | LMM-SEP    | coverage       |      65 |               0.006 |         0.017 | [0.005, 0.054]     | 0.0025 |     0.0025 |
| dev_g2f      | rn_ridge  | absolute | coverage_vs_env_level | E-CVplus | BayesRidge | coverage       |      65 |               0.163 |         0.168 | [0.138, 0.206]     | 0      |     0      |
| dev_g2f      | rn_ridge  | absolute | coverage_vs_env_level | E-CVplus | Param2L    | coverage       |      65 |               0.012 |         0.021 | [0.013, 0.031]     | 0      |     0      |
| dev_g2f      | rn_ridge  | absolute | coverage_vs_env_level | E-TOL-CV | LMM-SEP    | coverage       |      65 |               0.036 |         0.06  | [0.029, 0.100]     | 0      |     0      |
| dev_g2f      | rn_ridge  | absolute | enviromic_efficiency  | E-TOL-CV | EN-TOL-CV  | interval_score |      65 |              -7.091 |        -7.549 | [-10.565, -4.768]  | 0      |     0      |
| dev_g2f      | rn_ridge  | absolute | enviromic_efficiency  | E-TOL-CV | EW-TOL-CV  | interval_score |      65 |              -4.699 |        -4.838 | [-5.990, -3.845]   | 0      |     0      |
| dev_g2f      | rn_ridge  | absolute | enviromic_efficiency  | E-TOL-CV | EWN-TOL-CV | interval_score |      65 |             -12.023 |       -14.241 | [-17.939, -10.686] | 0      |     0      |
| dev_g2f      | rn_ridge  | absolute | vs_lmm_interval_score | E-TOL-CV | LMM-SEP    | interval_score |      65 |              26.062 |        14.933 | [3.066, 27.537]    | 0.0252 |     0.0504 |
| dev_g2f      | rn_ridge  | absolute | vs_lmm_interval_score | E-CVplus | LMM-SEP    | interval_score |      65 |               0.326 |        -2.519 | [-14.243, 2.005]   | 0.3938 |     0.3938 |
