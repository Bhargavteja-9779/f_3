**Table 2 (manuscript)**

| Dataset                          | Method     | Family            | Coverage [95% CI]    | Env. rate [95% CI]   | Per-seed rate, mean [range]   | Min. env. coverage   | Mean width   | Interval score   |
|:---------------------------------|:-----------|:------------------|:---------------------|:---------------------|:------------------------------|:---------------------|:-------------|:-----------------|
| G2F maize, locked test year 2017 | LMM-SEP    | Model-based       | 0.881 [0.793, 0.948] | 0.68 [0.43, 0.87]    | 0.68 (=)                      | 0.33                 | 139.7        | 175.6            |
| G2F maize, locked test year 2017 | BayesRidge | Model-based       | 0.660 [0.533, 0.772] | 0.16 [0.03, 0.40]    | 0.16 (=)                      | 0.11                 | 120.2        | 326.1            |
| G2F maize, locked test year 2017 | Param2L    | Model-based       | 0.755 [0.604, 0.883] | 0.58 [0.33, 0.80]    | 0.56 [0.47, 0.58]             | 0.08                 | 125.9        | 262.7            |
| G2F maize, locked test year 2017 | QGBM       | Row-level         | 0.575 [0.458, 0.690] | 0.16 [0.03, 0.40]    | 0.15 [0.11, 0.21]             | 0.07                 | 82.4         | 265.0            |
| G2F maize, locked test year 2017 | R-SCP      | Row-level         | 0.634 [0.486, 0.764] | 0.21 [0.06, 0.46]    | 0.19 [0.11, 0.26]             | 0.04                 | 94.3         | 319.8            |
| G2F maize, locked test year 2017 | R-CVplus   | Row-level         | 0.632 [0.481, 0.763] | 0.16 [0.03, 0.40]    | 0.16 (=)                      | 0.04                 | 93.6         | 321.0            |
| G2F maize, locked test year 2017 | R-CQR      | Row-level         | 0.674 [0.561, 0.782] | 0.26 [0.09, 0.51]    | 0.24 [0.21, 0.26]             | 0.11                 | 97.2         | 227.4            |
| G2F maize, locked test year 2017 | E-SCP      | Environment-level | 0.871 [0.787, 0.943] | 0.63 [0.38, 0.84]    | 0.68 [0.58, 0.84]             | 0.46                 | 153.1        | 212.1            |
| G2F maize, locked test year 2017 | E-CVplus   | Environment-level | 0.835 [0.721, 0.930] | 0.63 [0.38, 0.84]    | 0.63 [0.58, 0.68]             | 0.26                 | 139.3        | 203.8            |
| G2F maize, locked test year 2017 | E-CQR      | Environment-level | 0.959 [0.930, 0.981] | 0.95 [0.74, 1.00]    | 0.87 [0.63, 1.00]             | 0.75                 | 177.7        | 187.4            |
| G2F maize, locked test year 2017 | E-TOL      | Environment-level | 0.920 [0.857, 0.975] | 0.84 [0.60, 0.97]    | 0.83 [0.74, 0.95]             | 0.57                 | 175.4        | 212.6            |
| G2F maize, locked test year 2017 | E-TOL-CV   | Environment-level | 0.883 [0.775, 0.971] | 0.74 [0.49, 0.91]    | 0.74 [0.74, 0.79]             | 0.22                 | 170.3        | 229.4            |
| SoyNAM soybean, external         | LMM-SEP    | Model-based       | 0.885 [0.812, 0.950] | 0.72 [0.47, 0.90]    | 0.72 (=)                      | 0.48                 | 4118.9       | 5099.1           |
| SoyNAM soybean, external         | BayesRidge | Model-based       | 0.644 [0.477, 0.797] | 0.33 [0.13, 0.59]    | 0.33 (=)                      | 0.02                 | 4804.1       | 11429.4          |
| SoyNAM soybean, external         | Param2L    | Model-based       | 0.903 [0.844, 0.955] | 0.78 [0.52, 0.94]    | 0.76 [0.72, 0.78]             | 0.58                 | 3807.2       | 4536.4           |
| SoyNAM soybean, external         | QGBM       | Row-level         | 0.528 [0.373, 0.680] | 0.06 [0.00, 0.27]    | 0.09 [0.06, 0.17]             | 0.03                 | 2041.3       | 9667.9           |
| SoyNAM soybean, external         | R-SCP      | Row-level         | 0.870 [0.802, 0.931] | 0.56 [0.31, 0.78]    | 0.58 [0.56, 0.61]             | 0.51                 | 3473.2       | 4509.9           |
| SoyNAM soybean, external         | R-CVplus   | Row-level         | 0.867 [0.797, 0.930] | 0.56 [0.31, 0.78]    | 0.56 (=)                      | 0.49                 | 3462.4       | 4532.8           |
| SoyNAM soybean, external         | R-CQR      | Row-level         | 0.554 [0.399, 0.706] | 0.06 [0.00, 0.27]    | 0.11 [0.06, 0.17]             | 0.03                 | 2180.1       | 9146.5           |
| SoyNAM soybean, external         | E-SCP      | Environment-level | n/a (∞)              | n/a (∞)              | n/a (∞)                       | n/a (∞)              | ∞            | ∞                |
| SoyNAM soybean, external         | E-CVplus   | Environment-level | 0.947 [0.911, 0.978] | 0.83 [0.59, 0.96]    | 0.81 [0.78, 0.83]             | 0.74                 | 4292.2       | 4630.9           |
| SoyNAM soybean, external         | E-CQR      | Environment-level | n/a (∞)              | n/a (∞)              | n/a (∞)                       | n/a (∞)              | ∞            | ∞                |
| SoyNAM soybean, external         | E-TOL      | Environment-level | n/a (∞)              | n/a (∞)              | n/a (∞)                       | n/a (∞)              | ∞            | ∞                |
| SoyNAM soybean, external         | E-TOL-CV   | Environment-level | 0.977 [0.962, 0.990] | 0.94 [0.73, 1.00]    | 0.97 [0.94, 1.00]             | 0.89                 | 4809.6       | 4934.3           |
