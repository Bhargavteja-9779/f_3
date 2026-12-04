# Review R01: plant-breeding and quantitative-genetics referee

Manuscript: "Calibrating prediction intervals across environments for genomic prediction of yield in untested environments"
Target: Frontiers in Plant Science (Plant Breeding / Technical Advances), Original Research.
Reviewer profile: genomic prediction, G×E, multi-environment trials (METs), CV0/CV00 schemes, mixed models, enviromics.

Material read: manuscript/build/manuscript.md (all of it), tables/table2_main.md, the centred and point-accuracy tables,
experiments/PREREGISTRATION.md, src/gxecp/data/{g2f,soynam,weather}.py, src/gxecp/{features,lmm,conformal,models,pipeline}.py,
data/DATASETS.md, data/LEAKAGE_AUDIT.md, results/data_summary.json, the raw G2F files (YP1P2.csv, Wall.csv), the SoyNAM
`data.line.qa` object, and REVIEW/real_reviewer_patterns.md. I ran a few small checks (each under one minute, under 1 GB) on
data/processed/*.npz and the raw files. The code is given in the Appendix so the authors can reproduce them.

## Summary of the submission

The authors compare prediction intervals for plot-level absolute grain yield in untested environments. They use G2F maize
(2014–2016 for development, with 2017 as a locked forward test year) and SoyNAM soybean (leave-one-environment-out). Row-level
conformal methods under-cover badly in the new G2F year. Environment-level conformal calibration fixes most of this, and an
environment-level tolerance construction (E-TOL) raises the share of environments covered at ≥90%. The cost is much wider
intervals. Enviromic weighting does not help, and revealing a few entries of the new trial narrows the intervals. On SoyNAM, the
central hypothesis H1 failed, and the confirmatory test of Amendment 2 also failed.

The pre-registration, the locked test year and the honest reporting of failed hypotheses are commendable. They are rarer in
this field than they should be. The engineering of the conformal layer looks correct. **My concerns are about the plant-breeding
substance.** I come back to three problems:

- The point predictors and the mixed-model competitor are not credible models for CV0.
- The target, plot-level absolute yield, is one that breeders do not act on.
- On the primary target, a no-genotype, no-model "climatological" interval does as well as or better than every method in
  Table 2. I checked this myself; see R01-1.

As written, the paper does not show that the genomic predictors, or the proposed calibration, add anything a breeder could use.

---

## FATAL and MAJOR issues

### R01-1 (FATAL): On the primary target, intervals with no predictor match or beat every method; the genomic predictors carry no information about absolute yield in a new environment
- **Location:** Abstract; Sections 3.1–3.5; Table 2; Discussion 4.1; results/point_accuracy.csv (tables/table_point_accuracy.md).
- **Evidence (point accuracy, from the authors' own tables plus a one-line check):**
  - On G2F 2017, predicting every record with the 2014–2016 grand mean gives RMSE **44.2**.
  - The reported RMSEs are 55.3 (rn_ridge, the primary predictor), 61.1 (main_ridge), 44.3 (REML LMM) and 41.8 (LightGBM).
  - So the primary predictor, and the main-effects ridge, are **worse than a constant**. The mixed model equals the constant.
  - On SoyNAM (LOEO), the grand-mean RMSE is **1140 kg ha⁻¹**, against 1108 for both ridges and **1215 for the LMM**, which is again
    worse than a constant.
- **Evidence (intervals, my check; code in the Appendix):** I built a "climatological" interval: the environment-balanced 5th–95th
  percentiles of training yields, ignoring genotype and EC.
  - G2F 2017: mean coverage 0.884, environment rate 0.58, width 146, **interval score 184**.
  - Compare Table 2 (interval score): E-TOL 212.6, E-TOL-CV 229.4, E-CVplus 203.8, E-SCP 212.1. Only LMM-SEP (175.6) is better.
  - A constant-centre E-TOL (tolerance threshold on |y − training mean| over the 65 training environments) gives a 2017 environment
    rate of **0.95**, minimum coverage 0.81, width 181 and interval score 188.5. That is better than E-TOL around the primary
    ridge (0.84, 0.57, 175, 212.6) and E-TOL-CV (0.74, 0.22, 170, 229.4).
  - SoyNAM LOEO climatological interval: coverage 0.884, rate 0.56, width 3468, **interval score 4290**. This beats every finite
    entry of Table 2 (best 4509.9 for R-SCP; E-TOL-CV 4934; LMM-SEP 5099).
- **Why it matters:** The paper's subject is intervals for *genomic* predictions. For the primary target, the intervals describe
  uncertainty about the unknown environment mean, which no predictor here can forecast. The headline numbers (e.g., "84% of
  environments covered around ridge, 100% around LightGBM") measure how well a threshold is set around a predictor that is no
  better than a constant. For a breeder, the result reduces to this: "yield in a new year is somewhere between the 5th and 95th
  percentile of past yields". Every method comparison in Sections 3.1–3.5 is therefore uninformative about genomic prediction.
- **Fix:**
  1. Add three baselines to every main table and figure: (a) a climatological/marginal interval, (b) an intercept-only and an
     EC-only predictor with the same calibration layers, and (c) a phenotypic-mean predictor (see R01-2).
  2. Report point skill relative to the constant predictor.
  3. Reframe the paper around a target where genotype information matters (R01-5), or state plainly in the abstract that, for
     absolute yield in untested environments, neither genomic nor enviromic information reduced uncertainty relative to a
     climatological interval.
- **New experiment needed:** yes (cheap; minutes).

### R01-2 (MAJOR, close to fatal): The point predictors and the "mixed-model competitor" are mis-specified for CV0; they leave out the genotype main effect that defines CV0
- **Location:** Section 2.3; Section 2.4 (LMM-SEP); src/gxecp/lmm.py; src/gxecp/pipeline.py:91–110; src/gxecp/features.py:5–20, 41–57.
- **Evidence, model structure:**
  - The LMM has three random blocks: 100 genotype PCs, 20 PCs × EC products, and an environment indicator. It has
    homoscedastic iid residuals and fixed intercept + 5 EC PCs.
  - It has **no iid genotype (line/hybrid) effect**, no unstructured G×E (g×e) term, no year or location (or location×year)
    effects, and no environment-specific residual variances.
  - The ridge predictors use one penalty for all blocks, i.e., genotype PCs, 56 EC and 1120 PC×EC products together.
  - CV0 means *tested* genotypes in an untested environment (Jarquín et al., 2017). The defining source of information is each
    genotype's own phenotypes in other environments. Every standard CV0 model (e.g., E+L+G+G×E of Jarquín et al. 2014) includes
    the line term L for that reason.
- **Evidence, within-environment ranking (my checks):**
  - SoyNAM: the mean of a line's environment-centred yield in the other 17 environments predicts its centred yield in the held-out
    environment with mean within-environment **r = 0.39**. An untuned whole-marker ridge gives r = 0.19. The paper reports
    **r = 0.08 (rn_ridge) and 0.10 (LMM)**.
  - G2F 2017: the 2014–2016 hybrid mean gives within-environment r = **0.53**. The paper's values are 0.32 (rn_ridge), 0.39 (LMM)
    and 0.51 (LightGBM).
  - The 100 PCs explain 88% of SoyNAM marker variance, but in a 39-family NAM, truncation to 100 PCs removes much of the
    within-family (Mendelian-sampling) signal, which is where RIL selection operates.
  - The SoyNAM ridge penalty hit the top of the grid in 90/90 folds. In effect, the predictor ignores genotype.
- **Why it matters:**
  - The manuscript calls LMM-SEP "the standard error of prediction a breeder would obtain from a correctly specified mixed model"
    (Section 2.4). That is not true.
  - Any conclusion of the form "conformal beats/ties/loses to the mixed model" (Sections 3.2, 3.5, 4.1, Amendment 2) is a
    conclusion about a strawman.
  - Interval width and per-environment coverage both depend on the residual structure. Heterogeneous residual variances and
    G×E variance are exactly what the authors blame for LMM-SEP's per-environment failures (Discussion 4.1, "a single σ²_ENV and
    σ²_e describe the average environment"), yet the model omits them.
- **Fix:**
  - Fit standard MET models with established software (ASReml-R, sommer, BGLR or lme4qtl), at minimum the following:
    1. E + L + G + G×E (Jarquín et al. 2014) with full-rank G (all markers).
    2. A model with year and location random effects (new-year prediction for a known site should use the location BLUP and add
       σ²_Y + σ²_LY, not a generic σ²_ENV).
    3. A heterogeneous-residual or factor-analytic model.
  - Report variance components, REML convergence and h².
  - Use the same predictors as centres for the conformal layers. With a full-rank G, do not truncate to 100 PCs; if PCs are kept
    for speed, show that results do not change with k = 500/1000.
  - Use separate penalties per block (multi-kernel) for the ridge models.
- **New experiment needed:** yes.

### R01-3 (MAJOR): The per-environment comparison is structurally unfair to the parametric interval
- **Location:** Sections 2.4, 3.2, 3.5, 4.1; Abstract; Figures 3, 4 and 6.
- **Evidence:**
  - LMM-SEP, E-CVplus, R-CVplus and Param2L all target *marginal* coverage.
  - Plots in a new environment share one environment deviation. Under a correct Gaussian model, the within-environment coverage
    of a marginal 90% interval is therefore a random variable whose mean is 0.90. It falls below 0.90 in a large share of
    environments **by construction**.
  - Reporting that LMM-SEP "reached 90% in only 68% of environments" against E-TOL's 84% compares a marginal interval with a
    tolerance interval on the tolerance criterion.
  - The obvious parametric counterpart is missing. From the fitted model, choose the half-width h so that P(within-environment
    coverage ≥ 1−α) ≥ 1−δ, integrating over the new environment's effect (variance σ²_ENV + PEV) and the residual variance
    (preferably environment-specific). This is a standard β-content/γ-confidence tolerance interval.
  - Without it, the paper cannot say that "only the tolerance construction gives a calibrated answer" (Discussion 4.1, last sentence).
- **Fix:** Add a Gaussian mixed-model tolerance interval, and a Param2L tolerance version (from the between- and within-environment
  variance estimates already computed), at the same α and δ. Compare on rate, width and interval score.
- **New experiment needed:** yes (cheap).

### R01-4 (MAJOR): The phenotypes are misdescribed and not adjusted for the field design
- **Location:** Sections 2.1.1, 2.1.2, 2.4, 2.5, 4.4 ("all intervals were evaluated at the plot level"); src/gxecp/data/g2f.py:8, 49–51, 69–75;
  src/gxecp/data/soynam.py:36–38; data/DATASETS.md ("Unit not stated… UNVERIFIED").
- **Evidence, G2F:**
  - `YP1P2.csv` has exactly one row per hybrid × environment (8171 IDs, 0 duplicates). The trait `Ismean.x` is a record *mean*.
    The G2F units are therefore entry means over replicates (raw or adjusted, it is not stated), **not plots**.
  - The manuscript says "plot-level grain yield records" and "plots" throughout. The Limitations paragraph says that intervals for
    entry means "need a separate calibration". For G2F, entry means are what was analysed.
  - The unit is unverified. The data notes assume bu/ac, and the abstract reports "170 to 133 yield units".
  - There is no environment quality control. 2016_ARH2 has a mean of 23 bu/ac (sd 4.9), which is almost certainly a failed or
    mis-recorded trial. 2016_GAH2 has 13 entries. G2F analyses normally drop trials with low repeatability.
- **Evidence, SoyNAM:**
  - Raw plot yields are used without adjustment for `set` (block). In `data.line.qa`, **each set contains exactly one family**
    (IA_2012: 156 sets, 1 family each, 4 sets per family).
  - Set means explain **47%** of the within-environment yield variance. Family is completely confounded with field block.
  - The standard SoyNAM analyses (Xavier et al. 2016, 2018; Diers et al. 2018) adjust for set and use checks.
  - The 611 line × environment duplicates were averaged, which mixes plot records and two- or three-plot means.
- **Why it matters:**
  - Residual variance, within-environment correlation and the per-environment coverage criterion all depend on the experimental
    unit and on design effects.
  - Unadjusted block effects inflate the residual variance, which produces wider intervals and lower r.
  - They also make the residuals of plots within a set correlated, which undermines both the "plot" exchangeability argument and
    the SoyNAM CV00 analysis (holding out families = holding out field blocks).
- **Fix:**
  - G2F: state that the unit is a hybrid-in-environment mean; verify the unit from the G2F documentation and convert to t ha⁻¹;
    state the number of replicates and whether the values are adjusted.
  - SoyNAM: compute within-environment BLUEs with set (and check) effects, or include set as a random effect.
  - Report per-environment h² or repeatability, apply a documented environment QC rule, and give a sensitivity analysis without
    low-quality trials.
- **New experiment needed:** yes.

### R01-5 (MAJOR): The primary target (absolute plot yield in a new environment) is not decision-relevant, and the "informativeness" rule is miscalibrated
- **Location:** Abstract; Sections 2.5, 3.8, 4.4 (fourth limitation); PREREGISTRATION §8.
- **Evidence:**
  - By the authors' own pre-registered rule, the proposed intervals are uninformatively wide in both datasets: 170 against 80 on
    G2F, and 4810 against 2170 kg ha⁻¹ on SoyNAM. LMM-SEP is too (140 > 80).
  - No hybrid had an E-TOL-CV lower bound above its environment's median prediction (Section 3.8).
  - The rule itself barely discriminates. A calibrated 90% Gaussian interval with *zero* predictive skill has width 3.29 SD of the
    marginal distribution, so "width ≥ 2 SD" flags almost any honest interval. The useful reference is the climatological interval
    (R01-1).
  - Breeders select on *relative* performance within or across environments: deviation from the trial mean or from checks,
    pairwise differences, genotypic values. The environment main effect cancels in every selection decision.
  - The centred analysis, which is closer to this, is secondary.
  - Its centring uses the *observed* mean of the test environment (pipeline.py:47–51, applied to test rows too). That oracle
    quantity is not available before harvest, so it is not a fully untested-environment target. This should be stated.
- **Why it matters for Frontiers readers:**
  - The practical message of the abstract ("prediction intervals for untested environments should be calibrated across
    environments") concerns a quantity the reader does not use for selection.
  - The decision-relevant analyses that would be needed are absent: risk of a candidate yielding below a check, probability of
    correct ranking, and environment-level risk for the trial mean.
- **Fix:**
  - Make a relative target primary. Candidates are yield deviation from a common check or from the trial mean, with the centring
    estimated rather than oracle, and pairwise contrasts between candidates. Alternatively, target the genotypic value or BLUE
    rather than a plot phenotype.
  - Replace the 2×SD rule with a comparison against the climatological interval.
  - Add one breeding-decision analysis (e.g., the probability that the selected top 10% exceed the check, with calibrated risk).
- **New experiment needed:** yes.

### R01-6 (MAJOR): Calibration units do not match the hierarchy of environments (years ⊃ locations ⊃ trials); the per-environment guarantee is unsupported for a new year
- **Location:** Sections 2.2, 2.4, 3.1, 3.2, 3.8, 4.4; src/gxecp/models.py:77–84 (env_folds randomly permutes environment groups).
- **Evidence:**
  - Environments are location-years. 18 of 19 test sites appear in earlier years, the same sites recur across years, and some
    site-years host two trials (often a different management, e.g., irrigated or rainfed, at the same site).
  - The E-TOL-CV folds are random over environment groups, so they mix years. Calibration residuals therefore measure the error
    for an environment *of a year already in training*. The target is a new year.
  - The authors themselves attribute the 2017 shortfall to a year shift (Sections 3.1 and 3.8; δ = 0.05 gave 79%, not 95%).
  - For a new year, the exchangeable units are years. G2F development data contain only **three**.
  - The Clopper–Pearson intervals for the "share of environments covered" treat the 19 environments of 2017 as independent
    Bernoulli trials, although all share one year deviation. The CIs (e.g., 60–97%) are too narrow, and H2's pass by an upper
    limit of 0.91 rests on this.
  - The SoyNAM LOEO keeps the same location (other years) and the same year (other locations) in training. It is therefore an
    easier, partly known-year scenario, which may explain why H1 failed there. It is not comparable to the G2F forward test.
- **Fix:**
  - Report year-grouped calibration (leave-one-year-out folds for E-TOL-CV/E-CVplus).
  - Consider a two-level (year, then location) construction, and state that, with 3–4 years, no distribution-free guarantee for a
    new year is available.
  - Give SoyNAM leave-one-year-out and leave-one-location-out results separately.
  - Replace the Clopper–Pearson CI with a year-aware statement, or at least flag the dependence.
  - Define "untested environment" precisely (new location, new year, or both) in the abstract and Introduction.
- **New experiment needed:** yes.

### R01-7 (MAJOR): The enviromic conclusions rest on unidentified, non-phenology-anchored weather summaries and are over-generalised
- **Location:** Abstract ("Weighting or normalising by environmental covariates did not make intervals narrower"); Sections 2.1, 3.3, 4.2;
  Conclusions ("Enviromic weighting… does not help"); src/gxecp/data/g2f.py:56–67; data/DATASETS.md ("weather blocks were identified by
  value range only").
- **Evidence, G2F:**
  - The 15 G2F "variables" are not named. The authors themselves identified them only by value range.
  - The 79 time steps are averaged into four equal periods with no anchoring to planting date or phenology. Block 0 reaches
    −14 °C, so the series extends outside the cropping season.
  - Planting dates across G2F (TX to ON) differ by more than a month, so "period 1" means different crop stages at different sites.
  - No soil or management covariates (irrigation, N rate, planting date, previous crop) were used, although G2F provides
    metadata, and the same-site paired trials differ mainly in management.
- **Evidence, SoyNAM:** EC come from assumed university farms rather than the trial sites.
- **Why it matters:** "Enviromics does not help" is a strong, field-relevant negative claim, and this EC set cannot support it.
  The EC-predicted error scale correlated −0.03 with the observed scale. That is what one would expect from poorly aligned
  covariates, not evidence about enviromics.
- **Fix:**
  - Use the official G2F weather, soil and metadata files with named variables, and phenology-anchored windows (e.g.,
    EnvRtype-style stage windows or growing-degree-day stages).
  - Include management indicators.
  - Otherwise restrict the claim to "the seasonal weather summaries used here" and remove it from the abstract and conclusions.
- **New experiment needed:** yes if the claim is kept; no if it is restricted.

---

## MODERATE issues (brief)

- **R01-8: Check-informed scenario (Amendment 1).**
  - The "checks" are *random* entries. Real checks are the same varieties in every trial, are often replicated, and their yield is
    not available earlier than other entries; "early-harvested entries" does not apply to yield.
  - The scenario is sparse testing or CV2 at the environment level (Jarquín et al. 2020). The BLUP competitor should use the
    standard MET model with the revealed genotypes' own effects, not iid shrinkage of a mean residual.
  - Fix: use the actual common checks of G2F and SoyNAM, and reframe as sparse testing.
- **R01-9: SoyNAM CV00 analysis (Section 3.8).**
  - Held-out families are confounded with sets (R01-4).
  - The predictor makes little use of markers (penalty at the grid edge, r ≈ 0.08), so "new genotypes did not degrade the
    intervals" is uninformative.
  - G2F CV00 has only 65 records.
  - Fix: drop the claim or redo it after R01-2 and R01-4.
- **R01-10: Split methods on SoyNAM.**
  - They are infinite by design (5 calibration environments < ⌈1/δ⌉ − 1 = 9), yet Table 2 reports "coverage 1.000, rate 1.00".
  - Fix: report them as "not formable (NA)". Do not put them in the coverage columns or use them in tests. Choose a calibration
    fraction for which they are finite, or omit them.
- **R01-11: Environment sizes.**
  - Environments range from 5 to 200 entries. Within-environment empirical coverage with n_j = 5 is very noisy (a single miss
    gives 0.8), so the "≥ 0.90" rate partly measures environment size.
  - Fix: report the rate by size class or with a minimum n_j, and give 2017 environment sizes.
- **R01-12: Overclaims about prior work.**
  - The paper says coverage for left-out environments is "not evaluated in the plant-breeding literature". Buntaran et al. (2021)
    and related Piepho-group work evaluated the precision and MSEP of predictions for new locations.
  - "Only the tolerance construction gives a calibrated answer" ignores parametric tolerance intervals (R01-3), and on the G2F
    test year E-TOL-CV itself reached 74%.
  - Fix: tone down.
- **R01-13: SoyNAM ridge penalty.**
  - The penalty was at the grid maximum in 90/90 folds, so the predictor is degenerate. Freezing the grid is a pre-registration
    choice, but the SoyNAM results should then be described as "around an essentially genotype-free predictor".
  - Fix: run an extended-grid sensitivity, labelled as a deviation.
- **R01-14: Missing G2F and MET literature.**
  - The paper does not engage with the G2F G×E analyses (Rogers and Holland 2022; Lopez-Cruz et al. 2023, Nature Communications,
    with the same data and year-wise CV) or with the Piepho-group literature on prediction intervals and precision for new
    environments.
  - It does not explain how its CV0 results compare with published G2F CV0 accuracies.

## MINOR (at most 10)
1. Line 131 of the rendered manuscript contains a leftover `<!-- TODO: SoyNAM α/δ sensitivity -->`. The SoyNAM α/δ sensitivity
   promised in Methods is missing.
2. "Holm-adjusted p = 0.0000" (Section 3.1): report as p < 0.001.
3. "Yield units" in the abstract and the G2F tables: give t ha⁻¹ (R01-4).
4. Missing EC values are imputed with the mean over *all* environments including test ones (g2f.py:68). This is label-free but
   contradicts "Test environments contributed no plot to … EC standardisation"; use training-only means.
5. Eleven reciprocal hybrid pairs share identical genotypes but are treated as distinct entries. State this, or merge them.
6. "Genotypes were represented by the first 100 principal components … equivalent to GBLUP restricted to the leading kernel
   eigenvectors". Say how much genomic variance is discarded (88% retained in SoyNAM; give G2F).
7. Hybrid genotype as the parental mean on a 0/0.5/1 scale is fine for additive effects, but dominance is ignored. Mention this,
   given the hybrid crop.
8. The abstract is a dense list of numbers and is hard for breeders to parse. Lead with the scenario, the target and the main
   practical message.
9. The figure axes should use agronomic units (t ha⁻¹) and say "entry mean" for G2F.
10. Report the REML convergence rate across folds (it is stored in the results but not reported).

## Why the paper does not reach the bar for Frontiers in Plant Science readers
The conformal methodology is applied competently, and the pre-registration is exemplary. For a breeding readership, though, the
paper answers a question about absolute plot yield in a new year, a quantity that is not used for selection, with predictors that
are no better than a constant. The mixed-model comparator also lacks the genotype main effect that defines CV0. Until the
centres are credible MET models, the target is relative performance, and a climatological baseline is included, the paper cannot
show that environment-level calibration changes any breeding decision.

## Scores (1–10)
- Novelty: 4. Group/hierarchical conformal and tolerance-type guarantees are known; the contribution is the application.
- Rigour: 3. The base models are mis-specified, there is no design adjustment, the units are mislabelled, and baselines are missing.
- Statistics: 4. Tests are done correctly, but the independence assumption across same-year environments fails and the
  comparisons are structurally unfair.
- Reproducibility: 7. The pipeline is scripted with checksums and logs; the unit is unverified and the EC variables unnamed.
- Clarity: 5. The text is careful but number-dense, and the terminology ("plots") is wrong.
- Journal fit: 5. The topic fits; in its current form the relevance to breeding is not demonstrated.

**Recommendation: Reject. A resubmission is encouraged after the major issues are addressed.**

## Appendix: reviewer checks (run on data/processed/*.npz; < 1 min, < 1 GB)
```python
import numpy as np, pandas as pd
def iscore(y,lo,hi,a=0.1): return (hi-lo)+2/a*(lo-y)*(y<lo)+2/a*(y-hi)*(y>hi)
d=np.load('data/processed/g2f.npz'); df=pd.DataFrame({'y':d['y'],'g':d['g_idx'],'e':d['e_idx']})
df['yr']=d['env_year'][df.e]; tr=df[df.yr<2017]; te=df[df.yr==2017]
print(np.sqrt(((te.y-tr.y.mean())**2).mean()))            # 44.2  (constant predictor RMSE)
w=1/tr.groupby('e').y.transform('count'); o=np.argsort(tr.y.values); cw=np.cumsum(w.values[o])/w.sum()
lo,hi=tr.y.values[o][np.searchsorted(cw,.05)],tr.y.values[o][np.searchsorted(cw,.95)]
x=te.assign(c=(te.y>=lo)&(te.y<=hi),s=iscore(te.y.values,lo,hi)).groupby('e')[['c','s']].mean()
print(x.c.mean(),(x.c>=.9).mean(),hi-lo,x.s.mean())        # 0.884 0.58 146 184.2
gm=tr.y.mean(); T=np.sort(tr.assign(r=(tr.y-gm).abs()).groupby('e').r.quantile(.9).values)
t=T[int(np.ceil(.9*(len(T)+1)))-1]                          # constant-centre E-TOL: rate 0.95, width 181, IS 188.5
# within-environment r of the 2014-16 hybrid mean of centred yield vs 2017 centred yield: mean 0.53
# SoyNAM LOEO: line mean of centred yield in other envs -> r = 0.39; grand-mean RMSE 1140; climatological IS 4290
# SoyNAM data.line.qa: each `set` contains exactly one family; set means explain 47% of within-env yield variance
```
