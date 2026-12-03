# Review R11 — Final rejector (group C; written last)

**Role.** R11 makes a fully independent attempt to reject the paper: it looks for one fatal reason, if one exists, and then lists every real major or moderate weakness.

## Summary of the paper's claim
For grain yield in untested environments, the paper argues that prediction intervals must be calibrated with environments rather than plots as the exchangeable units. On a locked G2F 2017 test year and on 18 SoyNAM environments, row-level conformal and Bayesian intervals under-cover. The REML standard error is roughly right on average but fails in about 30% of environments. An environment-level tolerance construction raises the share of covered environments, at a cost in width. A few revealed entries of the new trial narrow these intervals and make them invariant to a common additive shift. The paper offers this as a practical, distribution-free uncertainty layer for genomic G×E prediction.

## The fatal reason

### R11-1 — FATAL — A predictor-free reference interval does as well as or better than the proposed genomic intervals, so the paper shows no value of genomic (or enviromic) prediction for interval quality
- **Location:** Table 2; Results 3.2, 3.4; Abstract; Conclusions. Pattern C2 (trivial-comparison baseline missing).
- **Evidence (reviewer computation):**
  - Script: /tmp/claude-0/-home-user-f-3/d051694e-a493-5ed4-873e-702e2e1e3f6e/scratchpad/null_baseline.py. It reads only data/processed/*.npz and the same α = δ = 0.10.
  - Construction:
    - Predictor: the grand mean of the training yields. It uses no genotype, no EC and no model.
    - Threshold: the environment-level tolerance threshold computed exactly as for E-TOL-CV, from per-environment ⌈0.9 n_j⌉-th absolute residuals of the training environments (leave-one-environment-out mean), taking the ⌈0.9(m + 1)⌉-th order statistic.

| Dataset | Interval | Mean width | Mean coverage | Envs ≥ 90% | Interval score |
|---|---|---|---|---|---|
| G2F 2017 (19 env) | **Null grand-mean tolerance** | 184.5 | 0.976 | **94.7%** | **190.7** |
| G2F 2017 | E-TOL-CV around rn_ridge (primary) | 170.3 | 0.883 | 73.7% | 229.4 |
| G2F 2017 | E-TOL around rn_ridge | 175.4 | 0.920 | 84.2% | 212.6 |
| G2F 2017 | LMM-SEP | 139.7 | 0.881 | 68.4% | 175.6 |
| SoyNAM LOEO (18 env) | **Null grand-mean tolerance** | **4676** | 0.980 | **100%** | **4782** |
| SoyNAM LOEO | E-TOL-CV around rn_ridge (primary) | 4810 | 0.977 | 94.4% | 4934 |
| SoyNAM LOEO | LMM-SEP | 4119 | 0.885 | 72.2% | 5099 |

  - The rows for the paper's methods come from results/metrics.json.
  - The null rows: G2F 184.5 / 0.976 / 0.947 / 190.7; SoyNAM 4675.9 / 0.980 / 1.000 / 4782.0.
- **Why it is fatal:**
  - The paper's object is intervals for genomic prediction in untested environments. On both datasets, the proposed primary interval (E-TOL-CV around the reaction-norm genomic predictor) has a lower per-environment coverage rate and a worse interval score than the same calibration applied to a constant.
  - On SoyNAM it is also wider than the constant-predictor interval.
  - So the per-environment "guarantee" the paper celebrates is obtained by intervals wide enough to span the spread of environment means, about ±2.3 SD of yield. It is not obtained by anything the genomic or reaction-norm model contributes.
  - The comparison that looks favourable to the paper (tolerance vs LMM-SEP per-environment rate) is a comparison between a nearly uninformative interval and a sharper, model-based one. The pre-registered width rule already classifies all of these intervals as uninformative (170 vs 80 on G2F; 4810 vs 2170 kg ha⁻¹ on SoyNAM; Limitations 4.4), and the intervals separate no entries (Results 3.8).
  - Without the null reference, readers cannot see this. With it, the central practical recommendation ("prediction intervals for untested environments should be calibrated across environments", for genomic prediction pipelines) has no demonstrated benefit over not predicting at all.
  - Only the mixed model (IS 175.6 on G2F) and the check-informed intervals (which use observed yields from the new trial) beat the null on G2F.
- **Exact fix:**
  1. Add to every main table (G2F forward, SoyNAM, development) predictor-free references under the same environment-level calibration:
     - the training grand mean;
     - training grand mean + fixed EC effects;
     - genotype training mean, no markers.
  2. Report the interval-score gain of each genomic predictor over the null, with paired tests over environments.
  3. If the genomic intervals do not beat the null, reframe the paper honestly. It would then be about the irreducible environment-level uncertainty of absolute yield in untested environments. The useful intervals would be the check-informed ones and those for centred yield.
  4. Run the same baseline for the centred target. That is where genomic ranking information should matter.
- **Needs new experiment:** yes (cheap; minutes of compute).

## Other real weaknesses

### R11-2 — MAJOR — The pre-registered confirmatory evidence largely fails, but the Abstract and Conclusions read as positive
- **Location:** Abstract; Conclusions 4.5.
- **Evidence:**
  - H1 failed on SoyNAM (Results 3.2).
  - H2 on the locked test, for the primary E-TOL-CV, gave 74%. It "passed" only because the test cannot fail above 68% at n = 19 (see R03-2).
  - The pre-registered primary test of E-TOL-CV vs LMM-SEP on G2F was non-significant (Holm p = 0.36) and is unreported (R03-4).
  - The confirmatory test of Amendment 2 failed.
  - H3 (enviromics) was null.
  - The width rule declares the intervals uninformative on both datasets.
  - The positive headline numbers are post hoc (LMM-centred), secondary (LightGBM) or best-variant picks (split E-TOL).
- **Why it matters:** The conclusion that "prediction intervals for untested environments should be calibrated across environments" is not what the confirmatory tests show. What they show is "the mixed model is adequate on average; nothing tested is both valid per environment and informative".
- **Exact fix:**
  1. Rewrite the Abstract around the pre-registered outcomes: which hypotheses held and which failed.
  2. State the width-rule outcome in the Abstract.
- **Needs new experiment:** no.

### R11-3 — MAJOR — Novelty is overstated
- **Location:** Introduction contributions (ii) and (iv); Discussion 4.3 ("To our knowledge, this conversion … has not been described"); Methods, Amendment 3. Pattern A1.
- **Evidence:**
  - Environment-level split conformal and CV+ are grouped or hierarchical conformal methods (Dunn et al. 2023; Lee et al. 2026, both cited).
  - E-TOL is the standard order-statistic tolerance or PAC bound applied to per-group quantiles (Vovk 2013; Park et al. 2020).
  - "Check-informed" scores subtract an estimated additive environment offset. That is the classical check-based adjustment of augmented designs, and it is what BLUP of the environment effect does (CHK-LMM).
  - Invariance to a common shift after differencing is immediate. Mallick et al. (2026, cited) already handle revealed observations from the new group.
  - experiments/PREREGISTRATION.md records that Amendment 3 was added because a "benchmark gate (b) failed on novelty".
- **Why it matters:** A conformal-prediction specialist reviewer will regard the methodological contribution as an application of known results. The "has not been described" claim invites rejection.
- **Exact fix:**
  1. Present the work as an empirical evaluation of known grouped-conformal constructions in multi-environment trials.
  2. Drop the "to our knowledge … not described" sentence.
  3. Present the invariance as an elementary remark.
- **Needs new experiment:** no.

### R11-4 — MAJOR — The "check-informed" scenario does not correspond to checks
- **Location:** Methods 2.4 (Amendment 1); Results 3.6; Discussion 4.3.
- **Evidence:**
  - Entries are revealed at random (`reveal_mask(etr, k, rng)` in src/gxecp/pipeline_reveal.py).
  - Real checks are a fixed small set of commercial or standard entries repeated across trials. Early-harvested entries are selected by maturity, which is not random and is correlated with yield.
  - The exchangeability argument requires the same reveal rule in calibration and test environments. With actual checks, that holds only if the checks are the same genotypes in all environments, and their residuals then carry genotype-specific G×E.
  - Some G2F environments have only 5 entries (data_summary.json min_per_env = 5), so with k = 5 or 10 nothing remains to evaluate. How such environments are handled is not stated.
- **Why it matters:** The practical claim ("a handful of early-harvested checks, which most programmes already grow, buys a large reduction in uncertainty") is not what was tested.
- **Exact fix:**
  1. Re-run with a fixed set of check genotypes: the hybrids most frequently tested across G2F years, revealed in every environment where they occur.
  2. Report the number of environments excluded for k ≥ n_env.
  3. Rename the method, or qualify "check".
- **Needs new experiment:** yes.

### R11-5 — MODERATE — Environment-level CQR beats the recommended tolerance interval on the locked test, and this goes undiscussed
- **Location:** Table 2; Results 3.2.
- **Evidence:** On G2F 2017 (results/metrics.json):

| Method | Envs ≥ 90% | Mean width | Interval score |
|---|---|---|---|
| E-CQR | 94.7% | 177.7 | 187.4 |
| E-TOL | 84.2% | 175.4 | 212.6 |
| E-TOL-CV | 73.7% | 170.3 | 229.4 |

  - E-CQR appears in Table 2 but is never discussed.
- **Why it matters:**
  - The recommendation of the tolerance construction rests on per-environment protection. A method from the same family achieved that protection better on the primary test.
  - Leaving it undiscussed is selective emphasis.
- **Exact fix:**
  1. Discuss E-CQR.
  2. Include it in the paired tests.
  3. Explain why it is not recommended. On SoyNAM it is infinite.
- **Needs new experiment:** no.

### R11-6 — MODERATE — The model-based competitor is a single homoscedastic specification
- **Location:** Methods 2.4 (LMM-SEP); Discussion 4.1. Patterns D3 and A3.
- **Evidence:**
  - The LMM has one σ²_ENV and one σ²_e, and no year effect, so it cannot represent a year shift.
  - It has no heterogeneous residual variance by environment and no factor-analytic G×E structure.
  - The Discussion attributes the LMM's per-environment failure to exactly these omissions ("environments with larger residual variance … are under-covered").
- **Why it matters:** The comparison shows that one simple mixed model fails per environment. It does not show that model-based intervals as a class fail. A plant-breeding reviewer will ask for at least a heterogeneous-variance or year-effect model.
- **Exact fix:** Add one LMM with:
  - a random year effect (its variance added to the predictive variance for a new year);
  - environment-specific residual variances, predicted from EC or using a heavy-tailed predictive distribution.
- **Needs new experiment:** yes.

### R11-7 — MODERATE — Reporting items commonly requested by reviewers are missing
- **Location:** Throughout. Patterns A5, B6, C4, E2.
- **Evidence:**
  - The G2F yield unit is not stated ("yield units"; unverified bu/acre in data/DATASETS.md).
  - The responses are entry means, not plots (`Ismean.x`), contrary to the text (R03-8). No replicate numbers or environment-level h² are given.
  - Computation time and hardware per method are not reported.
  - Calibration is examined only at three α levels, with no coverage-vs-nominal curve.
- **Exact fix:**
  1. State the unit and the replication structure.
  2. Add runtime per method.
  3. Add calibration curves.
- **Needs new experiment:** no (runtime is logged in `seconds` in the run metrics).

### R11-8 — MODERATE — The forward test is one year, and SoyNAM never tests a new year (see R03-1 and R03-7)
- **Location:** Results; Discussion 4.4.
- **Evidence:** The 2017 mean yield is 156.6, against 128.8–145.7 in the training years. SoyNAM leave-one-environment-out keeps same-year environments in training.
- **Why it matters:** The main limitation the authors identify (year shift) is evaluated on a sample of one year.
- **Exact fix:** Run G2F and SoyNAM leave-one-year-out.
- **Needs new experiment:** yes.

## Minor
- **R11-9:** "Forty bi-parental families" (Methods 2.1.2) against 39 families in the data (data_summary.json).
- **R11-10:** Infinite intervals appear as coverage 1.00 in Table 2 (see R03-9).
- **R11-11:** The Abstract quotes CHK widths "from 170 to 133 yield units" with no unit.
- **R11-12:** Stale fold checkpoints remain in the release run directories (see R12-5).

## Integrity (cross-reference, not re-counted)
R12-1 to R12-4 are FATAL integrity findings:
- the access log is incompletely disclosed;
- selective reporting;
- Amendment 3 is mislabelled as pre-registered;
- the AI statement claims verification that was not done.

## Scores (1–10)
| Criterion | Score |
|---|---|
| Novelty | 3 |
| Rigour | 3 |
| Statistics | 3 |
| Reproducibility | 7 |
| Clarity | 6 |
| Journal fit | 6 |

## Recommendation
**Reject.** The proposed genomic intervals are not shown to beat a predictor-free interval under the same calibration; on the reviewer's computation they are worse on both datasets. The confirmatory pre-registered tests largely failed, and the reporting is selective.
