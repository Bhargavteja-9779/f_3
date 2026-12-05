**Point accuracy of base learners and the REML mixed model (mean over folds and seeds)**

| experiment                  | learner    | target   |     rmse |   within_env_r |   lmm_rmse |   lmm_within_env_r |
|:----------------------------|:-----------|:---------|---------:|---------------:|-----------:|-------------------:|
| dev_g2f                     | lgbm       | absolute |   40.353 |          0.464 |     43.161 |              0.351 |
| dev_g2f                     | main_ridge | absolute |   37.724 |          0.34  |     43.161 |              0.351 |
| dev_g2f                     | rn_ridge   | absolute |   37.341 |          0.32  |     43.161 |              0.351 |
| dev_g2f                     | rn_ridge   | centred  |   26.386 |          0.371 |     27.278 |              0.352 |
| dev_g2f_lmmbase             | lmm        | absolute |   43.161 |          0.351 |    nan     |            nan     |
| posthoc_g2f_forward_gblup   | gblup      | absolute |   43.93  |          0.421 |     44.292 |              0.393 |
| posthoc_g2f_forward_gblup   | gblup      | centred  |   24.612 |          0.421 |     26.955 |              0.399 |
| posthoc_g2f_loyo            | rn_ridge   | absolute |   47.877 |          0.258 |     46.467 |              0.299 |
| posthoc_soynam_forward      | gblup      | absolute | 1120.7   |          0.196 |   1584.11  |              0.082 |
| posthoc_soynam_forward      | rn_ridge   | absolute | 1146.84  |          0.075 |   1584.11  |              0.082 |
| posthoc_soynam_loeo_gblup   | gblup      | absolute | 1048.27  |          0.25  |   1214.94  |              0.098 |
| posthoc_soynam_loeo_gblup   | gblup      | centred  |  658.443 |          0.25  |    676.824 |              0.098 |
| release_g2f_forward         | lgbm       | absolute |   41.771 |          0.509 |     44.292 |              0.393 |
| release_g2f_forward         | main_ridge | absolute |   61.127 |          0.267 |     44.292 |              0.393 |
| release_g2f_forward         | rn_ridge   | absolute |   55.337 |          0.32  |     44.292 |              0.393 |
| release_g2f_forward         | rn_ridge   | centred  |   25.914 |          0.411 |     26.955 |              0.399 |
| release_g2f_forward_lmmbase | lmm        | absolute |   44.292 |          0.393 |    nan     |            nan     |
| release_soynam_loeo         | main_ridge | absolute | 1108.3   |          0.074 |   1214.94  |              0.098 |
| release_soynam_loeo         | rn_ridge   | absolute | 1108.21  |          0.084 |   1214.94  |              0.098 |
| release_soynam_loeo         | rn_ridge   | centred  |  675.411 |          0.103 |    676.823 |              0.098 |
| release_soynam_loeo_lmmbase | lmm        | absolute | 1214.94  |          0.098 |    nan     |            nan     |
