# Review R05 — Data and generalisation (group E)

**Role.** Dataset validity (G2F 2014–2017, SoyNAM), label quality, leakage re-audit, subgroup performance, domain shift and external validity; attempt to invalidate the central claim with a concrete new experiment.

## Summary of the paper's claim
Prediction intervals for yield of tested genotypes in untested environments are evaluated with the environment as unit, on G2F maize (train 2014–2016, locked test 2017) and SoyNAM soybean (leave-one-environment-out). Row-level intervals under-cover; the REML SEP is right on average but under-covers many individual environments; an environment-level conformal tolerance threshold (E-TOL/E-TOL-CV) is claimed to give a per-environment guarantee (≥90% of plots covered in ≥90% of environments) when environments are exchangeable. The conclusion offered is that "prediction intervals for untested environments should be calibrated across environments", with the caveat that a new year shifting all environments weakens the guarantee.

## Leakage re-audit (result: no label leakage found; two small issues)
- Splits (`data/splits/g2f_splits.json`): 65 dev / 19 test environments, no overlap; 2015 MOH1/MOH2 and NEH1/NEH4 grouped. Confirmed in `run_all.py::splits_for` and `pipeline.run_split` that training, tuning (`models.tune`, inner env-grouped folds), OOF calibration residuals, EC scaler (`ECScaler().fit(..., train_envs)`) and LMM fits use training environments only. Test plots never enter calibration. 129/137 test hybrids also occur in training — correctly described as CV0 (not leakage); 18/19 2017 sites were seen in earlier years.
- **Weather imputation uses all 84 environments**: `src/gxecp/data/g2f.py` fills missing EC with `np.nanmean(EC, 0)` over all environments including 2017 (label-free, but contradicts "no … EC standardisation" statements of the audit; MINOR).
- Genotype PCs use all genotypes' markers (label-free; disclosed).
- `results/test_access_log.csv`: release_soynam_loeo accessed 23 times and release_soynam_loeo_reveal 20 times across ~20 different commits. I diffed `src/` between the first (480d986) and a late (a424af3) access: only a LightGBM thread-count change, so results are unaffected; but the manuscript's "run once with frozen code" (pre-registration §9) is not literally true and needs a sentence (MINOR).

## Evidence I generated (scripts in my scratchpad; repository untouched; no 2017 or SoyNAM data used for any fitting I did except reading the published prediction files)
1. **Leave-one-year-out (LOYO) inside the development years only** (train on two of 2014–2016, test on the third; authors' own `run_split`, rn_ridge, absolute, seed 0, α = δ = 0.10; the locked 2017 data were not touched):

| Test year (n env) | ridge year bias | E-TOL-CV rate / width | E-TOL rate | LMM-SEP rate | E-CVplus rate | R-CVplus rate |
|---|---|---|---|---|---|---|
| 2014 (21) | +1.2 | 0.905 / 170 | 0.952 | 0.524 | 0.857 | 0.286 |
| 2015 (21) | −10.6 | **0.714** / 169 | 0.857 | 0.476 | 0.476 | 0.143 |
| 2016 (23) | −14.4 | **0.696** / 158 | 0.913 | 0.391 | 0.565 | 0.043 |
| 2017 (19, published) | +24.5 | 0.737 / 170 | 0.842 | 0.684 | 0.632 | 0.158 |
| **Pooled, 84 env** | | **64/84 = 0.762 (CP 95% CI 0.657–0.848)** | 75/84 = 0.893 (0.806–0.950) | | | |

Per-year Clopper–Pearson upper limits for E-TOL-CV: 2015 0.887, 2016 0.868, 2017 0.91. The pre-registered H2 failure rule (E-TOL-CV upper limit < 0.90) is met in 2015, 2016 and pooled over all four held-out years.

2. **Dev CV subgroup by year** (`results/per_env_seed_avg.csv`, dev_g2f rn_ridge absolute): E-TOL-CV per-environment rate 0.95 (2014), 0.95 (2015), **0.78 (2016)** even when the test environments' own year is in training.
3. **2017 per-environment tails** (release rn_ridge, 10 seeds): all four E-TOL-CV failures are environments the model under-predicted by 68–113 units (WIH1 offset +112.5 → coverage 0.22; IAH3 +88.9 → 0.45; ARH2 +83.3 → 0.54; IAH1 +68.5 → 0.83); within-environment residual SD in those environments (21–34) is ordinary. Spearman(|offset|, coverage) = −0.72. Per-environment coverage is therefore almost entirely a statement about the error of a single number per environment (the environment mean).
4. **SoyNAM structure**: one record per line × environment (mean 1.00), i.e. entry means, not plots; 804–5,138 entries per environment; 2 environments in 2011, 9 in 2012, 7 in 2013; 2013 mean is only 0.2 σ_ENV above 2011–12.
5. **Year effects in G2F raw means** (`data/processed/g2f.npz`): year mean minus other years = +9.3 (2014), −5.9 (2015), −18.3 (2016), +17.2 (2017), with SD of environment means ≈ 33.

## Issues

### R05-1 — FATAL — The per-environment guarantee (pre-registered H2 statistic E-TOL-CV) fails for new years: leave-one-year-out with the authors' own pipeline meets the H2 failure criterion in 2015, 2016 and pooled
- **Location:** Abstract, 3.2, 3.8, Discussion 4.4 ("Exchangeability is more plausible for new locations within the years already sampled").
- **Evidence:** Evidence table 1: in LOYO within 2014–2016, E-TOL-CV reaches the 90% per-environment target for 2014 (0.905) but not for 2015 (0.714, CP upper 0.887) or 2016 (0.696, CP upper 0.868); pooled with the published 2017 result, 64/84 = 0.762 (95% CI 0.657–0.848), so the pre-registered H2 failure rule is met. Only the split E-TOL (exact guarantee, wider: 194–211) stays near target (0.893 pooled). The ridge year biases in 2015 and 2016 are only −10.6 and −14.4 (≈0.35–0.5 σ_ENV, σ²_ENV ≈ 745–989), much smaller than the ≥1 σ_ENV shifts in the E15 simulation that the paper uses to explain the 2017 failure — so the shift-only explanation does not hold. The Clopper–Pearson intervals on 19 environments of one year treat environment outcomes as independent although they share one year draw (Results 3.8 itself attributes the failure to a common year effect); the effective sample size for "new year" is 1.
- **Why it matters:** The breeding use case (Introduction, Discussion) is forward prediction into the next season. The paper's only test of that case is one year; in a second available year the guarantee fails too. The conclusion "should be calibrated across environments" is defensible for marginal coverage, but the per-environment *guarantee* — the paper's main selling point — does not generalise across years, and in 2015 E-CVplus (0.476) is no better than LMM-SEP (0.476).
- **Exact fix:** Add pre-specified experiment `loyo_g2f` (train on all other years, test each of 2014, 2015, 2016 using development data; 2017 as already reported; rn_ridge, LightGBM, LMM-centred; seeds 0–4; all core methods). Report per-year env_guarantee_rate with CIs and a *year-level* summary (number of years meeting the target, and a two-stage bootstrap resampling years then environments). Rewrite the Abstract conclusion to "the cross-validated per-environment guarantee held in 1 of 4 held-out years (pooled 76%), the split version in 3 of 4" and report H2 as failed for forward/held-out years. Also add a cross-year calibration variant (thresholds computed from leave-one-year-out OOF residuals rather than random environment folds) — the natural fix if the authors want the guarantee to target new years.
- **Needs new experiment:** yes (I ran a one-seed version; the authors must run the full one).

### R05-2 — MAJOR — External validation (SoyNAM) is neither external in the relevant sense nor a test of genomic prediction
- **Location:** 2.1.2, 2.2 (LOEO), 3.2, 3.4, 3.8, Discussion opening.
- **Evidence:** (a) LOEO leaves the same year's other environments and the same location's other years in training — an easier scenario than the forward G2F test; the repository already defines a forward split (`data/splits/soynam_splits.json`: `forward_train_envs` 2011–2012, `forward_test_envs` 7 environments of 2013) that is never reported. (b) `results/grid_edge.json`: ridge penalty at the top of the grid in 90/90 SoyNAM folds; within-environment correlation 0.08 (ridge), 0.10 (LMM) (`point_summary.json`); centred-yield RMSE 675 vs SD of centred yield 683 (`data_summary.json`), i.e. R² ≈ 0.02; the training grand mean (RMSE 1140) beats the LMM (1215). (c) With m = 17 calibration environments E-TOL-CV is the maximum of 17 thresholds (⌈0.9·18⌉ = 17). (d) EC from NASA POWER at *assumed* coordinates (the university's main farm), identical across years for a location.
- **Why it matters:** The "confirmation" on SoyNAM concerns tolerance intervals for an environment mean around a predictor with no genomic skill, using a max rule, in a non-forward design, with weather covariates of unknown accuracy (which also undermines the null H3 result on SoyNAM). It does not support external validity of the genomic-prediction claim.
- **Exact fix:** (i) Report the pre-defined SoyNAM forward split (`release_soynam_forward`: train 2011–2012, test 2013; E-TOL-CV then has m = 11 and needs ≥ 9 environments, so report the δ at which it is finite); (ii) diagnose the SoyNAM predictor (marker matrix, 100-PC truncation vs full G GBLUP; compare within-environment accuracy with Xavier et al. 2016) and rerun with a working GBLUP centre; (iii) state the max-order-statistic reduction; (iv) quantify EC coordinate error or drop SoyNAM from the H3 conclusion.
- **Needs new experiment:** yes.

### R05-3 — MAJOR — Records are entry means, not plots; label construction, replication and heritability are not described
- **Location:** 2.1.1 ("plot-level grain yield records"), Abstract and Results ("covered … of the plots").
- **Evidence:** `src/gxecp/data/g2f.py` uses `Ismean.x` ("record mean grain yield", `data/DATASETS.md`); LEAKAGE_AUDIT: "duplicated (hybrid, environment) records: 0"; SoyNAM: exactly 1.00 record per line × environment. Thus each record is a hybrid/line mean within an environment (number of replicates, spatial adjustment and whether BLUEs are unknown). G2F yield units are unverified ("matches bushels per acre — UNVERIFIED", `data/DATASETS.md`), and the manuscript writes "yield units".
- **Why it matters:** Interval width and coverage depend on whether the target is a single plot, a replicate mean, or a BLUE; the residual variance and the "within-environment" component differ with replication, which varies across G2F trials. Repeatability/heritability per environment (pattern B6) is needed to interpret per-environment coverage tails, especially for small trials (17–23 entries in 2017 GAH2, NCH1, GAH1) where ≥90% coverage is a coarse indicator.
- **Exact fix:** Replace "plots" by "entry means" throughout; describe how `Ismean` and the SoyNAM QA yields were computed (replicates, adjustments); report per-environment number of entries, replicates and repeatability in a supplementary table; verify and state units (bu/ac or Mg ha⁻¹).
- **Needs new experiment:** no.

### R05-4 — MAJOR — Per-environment coverage is driven by the error of one number per environment; the genotype dimension is irrelevant to the reported guarantee
- **Location:** 3.2, 3.8 (CV00), Discussion 4.1.
- **Evidence:** Evidence item 3 (Spearman −0.72 between |offset| and coverage; failures are pure offset errors). CV00 on SoyNAM performs *better* (96%) than CV0 — the paper explains this by the environment offset dominating. On G2F, only 65 test-year plots belong to new hybrids. An intercept-only predictor with the same tolerance calibration reaches 95% of 2017 environments (see R07-1).
- **Why it matters:** The study's generalisation claims about genotypes (CV00, "genomic prediction") are not tested by the outcome metric; the outcome is essentially a tolerance interval for environment means plus a near-constant within-environment band. External validity to the decision breeders face (ranking within a trial) is not established — the paper itself finds the intervals cannot separate any entry (3.8).
- **Exact fix:** Decompose each environment's miss into offset and within-environment parts (report coverage of the centred target alongside, which the paper has); add the intercept-only reference; restrict claims to "environment-level risk", and remove CV00 statements that suggest robustness to new genotypes.
- **Needs new experiment:** no (except the trivial baseline, shared with R07-1).

### R05-5 — MODERATE — Subgroup heterogeneity by year exists already inside development CV and is not reported
- **Location:** 3.2, Supplementary Figure S1, 3.7.
- **Evidence:** Evidence item 2: dev CV E-TOL-CV rate 0.95/0.95/0.78 by year; LMM-SEP 0.57/0.62/0.70. The aggregate "0.89–0.92 in development" hides a year (2016) that fails even under random environment folds.
- **Why it matters:** Pattern E4; shows that non-exchangeability is not only a forward-year phenomenon and that the "~30 environments suffice" recommendation (3.7) is year-composition dependent.
- **Exact fix:** Add a supplementary table of env_guarantee_rate by year, by region (e.g. Corn Belt vs south: TX/GA/AR/NC/DE) and by trial size class for dev and test, all core methods.
- **Needs new experiment:** no.

### R05-6 — MODERATE — "About 30 environments suffice" is extrapolated from development folds that share years with the test environments
- **Location:** 3.7, Discussion.
- **Evidence:** `results/secondary/calsize` sub-samples training groups within random dev folds (same years); LOYO shows that the number of environments is not the binding constraint (2015 and 2016 fail with 42–44 calibration environments).
- **Why it matters:** Practical recommendation to breeders not supported for the forward use case.
- **Exact fix:** Re-run calsize under LOYO, or qualify the statement as "for new locations within sampled years".
- **Needs new experiment:** yes (or reword).

### R05-7 — MODERATE — Enviromic-distance analysis and H3 null are underpowered and confounded with EC quality
- **Location:** 3.3, 3.8.
- **Evidence:** 19 environments, ρ = −0.29 (p = 0.22); SoyNAM EC at assumed coordinates; G2F EC gap-filled and imputed by column mean over all environments; scale model ρ = −0.03.
- **Why it matters:** The strong recommendation "enviromic variants are not recommended" generalises a null from noisy covariates.
- **Exact fix:** Phrase as "not supported with seasonal weather summaries"; report power or minimum detectable correlation; describe EC missingness per environment.
- **Needs new experiment:** no.

### MINOR
- R05-8 MINOR: EC missing values imputed with the mean over all 84 environments including 2017 (`src/gxecp/data/g2f.py`); compute on training environments only.
- R05-9 MINOR: Test access log shows ~23 SoyNAM release accesses across many commits; add a sentence that code under `src/` was unchanged except LightGBM thread count.
- R05-10 MINOR: Small environments (n = 5 in dev; 17–23 in 2017) make the ≥ 0.90 indicator coarse; report a sensitivity excluding n < 30.
- R05-11 MINOR: SoyNAM NE_2013 excluded (no yield); state the 2011 imbalance (2 environments).
- R05-12 MINOR: 11 G2F reciprocal-cross pairs with identical genotypes are kept as separate hybrids; state how they are treated.

## Scores (1–10)
Novelty 4 · Rigour 4 · Statistics 5 · Reproducibility 8 · Clarity 6 · Journal fit 6

## Recommendation
**Reject** (major rework could make it publishable). The leakage design is sound, but the per-environment guarantee — the paper's distinctive claim — rests on one test year, fails in 2015 and 2016 as well as 2017 (pooled 76%, CI upper 0.85 < 0.90, i.e. the pre-registered H2 failure rule is met) when I applied the authors' own pipeline in a leave-one-year-out design, and the external dataset does not test genomic prediction or forward prediction.
