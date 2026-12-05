**Table 3 (manuscript): check-informed intervals, alpha = delta = 0.10**

| Design                             | Interval                                         |   Environments |   Mean coverage | Env. rate [95% CI]   |   Mean width |   Interval score |
|:-----------------------------------|:-------------------------------------------------|---------------:|----------------:|:---------------------|-------------:|-----------------:|
| G2F 2017 (locked test year)        | E-TOL-CV: GBLUP, no revealed entries             |             19 |           0.97  | 0.89 [0.67, 0.99]    |          178 |              185 |
| G2F 2017 (locked test year)        | E-TOL-CV: Ridge + offset of 5 entries            |             19 |           0.969 | 0.95 [0.74, 1.00]    |          133 |              142 |
| G2F 2017 (locked test year)        | E-TOL-CV: Training mean + offset of 5 entries    |             19 |           0.96  | 0.89 [0.67, 0.99]    |          130 |              143 |
| G2F 2017 (locked test year)        | E-TOL-CV: GBLUP + offset of 5 entries (selected) |             19 |           0.961 | 0.89 [0.67, 0.99]    |          122 |              133 |
| G2F 2017 (locked test year)        | Mixed-model SE, no revealed entries              |             19 |           0.881 | 0.68 [0.43, 0.87]    |          140 |              176 |
| G2F 2017 (locked test year)        | Mixed model updated with 5 entries (BLUP)        |             19 |           0.906 | 0.74 [0.49, 0.91]    |           99 |              125 |
| G2F leave-one-year-out (2014-2017) | E-TOL-CV: GBLUP, no revealed entries             |             84 |           0.96  | 0.92 [0.84, 0.97]    |          181 |              195 |
| G2F leave-one-year-out (2014-2017) | E-TOL-CV: Ridge + offset of 5 entries            |             84 |           0.954 | 0.87 [0.78, 0.93]    |          125 |              142 |
| G2F leave-one-year-out (2014-2017) | E-TOL-CV: Training mean + offset of 5 entries    |             84 |           0.953 | 0.85 [0.75, 0.91]    |          128 |              144 |
| G2F leave-one-year-out (2014-2017) | E-TOL-CV: GBLUP + offset of 5 entries (selected) |             84 |           0.954 | 0.87 [0.78, 0.93]    |          120 |              135 |
| SoyNAM (leave-one-environment-out) | E-TOL-CV: GBLUP, no revealed entries             |             18 |           0.979 | 1.00 [0.81, 1.00]    |         4633 |             4749 |
| SoyNAM (leave-one-environment-out) | E-TOL-CV: Training mean + offset of 5 entries    |             18 |           0.973 | 0.94 [0.73, 1.00]    |         3519 |             3723 |
| SoyNAM (leave-one-environment-out) | E-TOL-CV: GBLUP + offset of 5 entries (selected) |             18 |           0.973 | 0.94 [0.73, 1.00]    |         3447 |             3647 |
| SoyNAM (leave-one-environment-out) | Mixed-model SE, no revealed entries              |             18 |           0.885 | 0.72 [0.47, 0.90]    |         4119 |             5099 |
| SoyNAM (leave-one-environment-out) | Mixed model updated with 5 entries (BLUP)        |             18 |           0.945 | 0.78 [0.52, 0.94]    |         2997 |             3405 |
