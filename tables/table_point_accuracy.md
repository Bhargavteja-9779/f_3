**Point accuracy of base learners and the REML mixed model (mean over folds and seeds)**

| experiment   | learner    | target   |   rmse |   within_env_r |   lmm_rmse |   lmm_within_env_r |
|:-------------|:-----------|:---------|-------:|---------------:|-----------:|-------------------:|
| dev_g2f      | lgbm       | absolute | 40.353 |          0.464 |     43.161 |              0.351 |
| dev_g2f      | main_ridge | absolute | 37.724 |          0.34  |     43.161 |              0.351 |
| dev_g2f      | rn_ridge   | absolute | 37.341 |          0.32  |     43.161 |              0.351 |
| dev_g2f      | rn_ridge   | centred  | 26.386 |          0.371 |     27.278 |              0.352 |
