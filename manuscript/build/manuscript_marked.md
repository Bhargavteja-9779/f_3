# Calibrating prediction intervals across environments for genomic prediction of yield in untested environments

Running title: Prediction intervals for untested environments

[AUTHOR NAMES AND AFFILIATIONS TO BE ADDED BY THE AUTHORS]

Keywords: genomic prediction, genotype-by-environment interaction, prediction intervals, conformal prediction, multi-environment trials, uncertainty quantification, maize, soybean

# Abstract

Genomic predictions are often needed for environments in which the candidates have never been tested, yet their uncertainty is rarely quantified, and it is unknown whether standard intervals reach their nominal coverage in such environments. We evaluated prediction intervals for grain yield in untested environments with the environment as the unit of analysis, using ⟦84⟧ maize hybrid trials of the Genomes to Fields initiative (forward prediction into a locked test year) and, as an external dataset, ⟦18⟧ soybean environments of the SoyNAM panel; hypotheses, splits and tests were pre-registered. Intervals that treat plots as exchangeable, including split conformal, cross-validation-based conformal and conformalized quantile regression, covered only ⟦63⟧–⟦67⟧% of the plots of the new maize year against a nominal 90%, and reached 90% coverage in at most ⟦26⟧% of the new environments. The mixed-model standard error of prediction covered ⟦88⟧% on average but reached 90% in only ⟦68⟧% of environments. Calibrating conformal intervals across environments rather than plots, with a tolerance construction that bounds the probability that the new environment itself is under-covered, raised this share to ⟦84⟧% (95% CI ⟦60⟧–⟦97⟧%) around the primary ridge predictor, ⟦100⟧% around gradient boosting and, in a post hoc analysis, ⟦95⟧% around the mixed-model predictions, at the cost of wider intervals. Revealing the yields of five entries of the new trial narrowed the tolerance intervals from ⟦170⟧ to ⟦133⟧ yield units while keeping ⟦95⟧% of environments covered. Weighting or normalising by environmental covariates did not make intervals narrower. <!-- TODO: SoyNAM sentence --> Prediction intervals for untested environments should be calibrated across environments; their per-environment guarantee weakens when a new year shifts all environments together.


# 1 Introduction

Genomic prediction (Meuwissen et al., 2001) is now used routinely to decide which hybrids and lines advance (Crossa et al., 2017), and many of those decisions concern environments in which the candidates have not yet been grown. Predicting the yield of tested genotypes in an untested location or year, the CV0 scenario of Jarquín et al. (2017) that complements the CV1 and CV2 schemes of Burgueño et al. (2012), is harder than predicting new genotypes in known environments, because a large part of the yield variance in multi-environment trials is due to the environment and to genotype × environment (G×E) interaction. In a large public cooperative maize experiment, genetic-by-environment variances for grain yield were larger than the genetic main-effect variances (Rogers et al., 2021). Reaction-norm and marker × environment models (Jarquín et al., 2014; Lopez-Cruz et al., 2015; Acharya et al., 2026), crop-model, eco-physiological and enviromic covariates (Heslot et al., 2014; Millet et al., 2019; Costa-Neto et al., 2021) and, more recently, machine-learning models (Washburn et al., 2021; Eckhoff et al., 2026; Potze et al., 2026) and stacked ensembles of mixed models and boosting (de Godoy Filho et al., 2026) have all been developed to improve point accuracy in this setting. The Genomes to Fields (G2F) prediction competitions rank such models by point error alone (Lima et al., 2023; Washburn et al., 2025; Chen et al., 2026).

A point prediction for an untested environment is of limited use to a breeder unless its uncertainty is known. Whether a hybrid's predicted advantage is large enough to act on depends on how wide the plausible range of its yield is, and the cost of a wrong decision is highest precisely in atypical environments, where predictions are least reliable. In plant breeding, uncertainty is almost always expressed through the fitted model: prediction error variances and reliabilities from mixed-model equations (Henderson, 1975; Rio et al., 2022), standard errors of prediction for new locations and years from random-coefficient models on environmental covariates (Buntaran et al., 2021; Ramakers et al., 2026), and posterior credible intervals from Bayesian regression, Bayesian additive regression trees for G×E or Bayesian neural networks (Pérez and de los Campos, 2014; Sarti et al., 2023; Sun et al., 2026). Quantile regression forests have also been used to attach intervals to genotype performance in multi-environment trials, without a coverage guarantee (Shiri, 2026). These quantities are correct if the covariance model is correct. Their coverage for environments that were left out of model fitting is, to our knowledge, not evaluated in the plant-breeding literature, and the authors of a recent G×E study for untested rye environments named distribution-free intervals, such as the jackknife+ and conformal inference, as an open need (Eckhoff et al., 2026).

Conformal prediction offers intervals whose coverage holds in finite samples under exchangeability alone, whatever the predictor (Vovk et al., 2005; Lei et al., 2018; Angelopoulos and Bates, 2023). In agriculture it has been applied to crop decision support and to nitrogen prescriptions (Farag et al., 2025; Khan et al., 2026). In human genetics, calibrated intervals for polygenic scores have been built from context-specific variance models and cross-validated residuals (Hou et al., 2024; Xu et al., 2025). These applications, like the standard form of conformal prediction, treat individual observations as exchangeable. In a multi-environment trial this assumption fails for a new environment: all plots of that environment share one unknown environmental deviation, so the residuals of a new environment are shifted together rather than drawn independently from the pooled residual distribution. Calibration on randomly held-out plots, or the cross-validation-based CV+ (Barber et al., 2021), then measures the much smaller error for environments already seen in training. Statistical work on grouped data provides the remedy in principle: treat groups as the exchangeable units and calibrate across groups (Dunn et al., 2023; Duchi et al., 2024; Lee et al., 2026). Calibration across groups also allows a stronger statement than average coverage. Because environment-level coverage varies widely, a breeder may want to know how likely it is that the new environment itself is covered at the nominal rate, a training-conditional or tolerance-type guarantee (Vovk, 2013; Park et al., 2020; Bian and Barber, 2023) that has not been applied at the environment level. None of these group-level methods has been tested on multi-environment trial data, with genomic predictors, or against mixed-model standard errors.

Two further possibilities are specific to breeding. First, enviromic covariates describe how similar a new environment is to the training environments and could be used to weight calibration environments, as in weighted conformal prediction under covariate shift (Tibshirani et al., 2019; Barber et al., 2023). Second, a new trial is rarely completely unobserved, and sparse-testing designs deliberately grow only part of the entries in each environment (Jarquín et al., 2020): check varieties and early-harvested entries often provide a few yields before predictions for the remaining entries are needed. A few observed entries carry information about the shared environmental deviation, which dominates the error, and mixed models can use them through best linear unbiased prediction of the environment effect. How a distribution-free method should use them while keeping its guarantees, and how it then compares with the mixed model, is unknown.

Here we evaluate prediction intervals for yield in untested environments with the environment as the unit of analysis, using maize hybrids from the G2F initiative (2014–2017) and, as an external dataset, soybean recombinant inbred lines from the SoyNAM panel. All hypotheses, splits, metrics and tests were pre-registered before the locked test environments and the external dataset were analysed. The contributions are: (i) an empirical demonstration, on a locked forward-in-time test year and an external species, of how far row-level conformal intervals and mixed-model standard errors fall short of nominal coverage in untested environments (Section 3.1); (ii) environment-level conformal calibration for genomic G×E predictors, including a tolerance construction that gives a finite-sample guarantee on the coverage of the new environment itself, and an evaluation of how often each method meets this per-environment target (Sections 2.4 and 3.2); (iii) a pre-registered test of whether enviromic normalisation or similarity weighting makes these intervals narrower, with a permuted-covariate negative control (Section 3.3); (iv) check-informed intervals that use a few phenotyped entries of the new trial while keeping environment-level exchangeability, compared with the mixed-model update of the environment effect (Section 3.6); (v) a pre-registered comparison in which conformal and mixed-model intervals share the same mixed-model centre, so that only the width rule differs (Section 3.5); and (vi) an analysis of how the conclusions depend on the predictor, the target, the number of calibration environments, α and δ, and enviromic distance (Sections 3.4, 3.7 and 3.8). Code, split files and all results are openly available.


# 2 Materials and methods

## 2.1 Data

### 2.1.1 Genomes to Fields maize hybrids (2014–2017)

We used the curated release of the Genomes to Fields (G2F) hybrid trials compiled by Sarzaeim et al. (2022; Zenodo record 10.5281/zenodo.6366736, CC-BY-4.0). It links plot-level grain yield records of maize hybrids to the genotypes of their inbred parents and to daily weather series for each trial. After removing records without yield or without genotyped parents, the data comprised ⟦7731⟧ hybrid-by-environment records of ⟦707⟧ hybrids in ⟦84⟧ environments (location-year trials; ⟦21 in 2014; 21 in 2015; 23 in 2016; 19 in 2017⟧). Environments contained between ⟦5⟧ and ⟦200⟧ hybrids. Parental genotypes (376 inbreds, 692,602 SNPs coded 0, 0.5 and 1) were filtered for a missing rate of at most 0.20 and a minor allele frequency of at least 0.05, and ⟦20000⟧ evenly spaced SNPs were retained; remaining missing calls were replaced by the SNP mean. The genotype of a hybrid was taken as the mean of its two parents. The weather series (15 variables over 79 time steps per trial) were reduced to environmental covariates (EC) by averaging each variable over four consecutive periods of the season, after dropping variables that were missing for most trials or constant, giving ⟦56⟧ EC. Two site-years hosted two trials each with identical weather (2015 MOH1/MOH2 and 2015 NEH1/NEH4); each pair was treated as one group in every split.

### 2.1.2 SoyNAM soybean recombinant inbred lines (2011–2013)

As an external dataset from a different species and breeding design, we used the quality-assured release of the soybean nested association mapping panel (SoyNAM; R package SoyNAM 1.6.1, Xavier et al., 2021; Song et al., 2017; Diers et al., 2018). Forty bi-parental families share the common parent IA3023, and the response of its grain yield to environmental factors has been mapped genome-wide (Xavier et al., 2018). Yield (kg ha⁻¹) was available for ⟦56042⟧ line-by-environment records of ⟦5143⟧ genotyped lines in ⟦18⟧ environments. Markers with a missing rate above 0.50 or a minor allele frequency below 0.05 were removed (⟦4082⟧ SNPs retained) and missing calls were imputed with the family mean. Because exact field coordinates are not published, daily NASA POWER weather was retrieved for the main agronomy research farm of each cooperating state university, from the environment's median planting date for 120 days, and summarised into ⟦32⟧ EC (eight variables × four 30-day periods). This dataset was not used for any development decision.

## 2.2 Prediction task and splits

The task is to predict the yield of tested genotypes in an environment from which no phenotypes are available (the CV0 scenario of Jarquín et al., 2017), and to attach a prediction interval to every prediction. Splits were defined at the level of environments and fixed before modelling (pre-registration in the repository, commit 0130f09). For G2F, the ⟦65⟧ environments of 2014–2016 formed the development set and all ⟦19⟧ environments of 2017 formed a locked test set (forward prediction into a new year; ⟦18⟧ of the 2017 sites had been used in earlier years). Development analyses used five-fold cross-validation over development environments (site-year groups kept together), repeated with five seeds. SoyNAM was evaluated by leave-one-environment-out. Test environments contributed no plot to training, tuning, calibration, EC standardisation or any model of residual scale. The locked G2F test set and SoyNAM were evaluated only by release runs of frozen code; the repository logs every such access (⟦5⟧ logged accesses in total, including attempts that stopped before any data were loaded; all are listed in Supplementary Table S⟦1⟧).

## 2.3 Point predictors

Interval methods are wrappers around a point predictor, so we used three predictors of increasing flexibility. Genotypes were represented by the first 100 principal components (PC) of the centred marker matrix, scaled by one common factor so that the PCs kept their eigenvalue-proportional variances; ridge regression on these PCs is then equivalent to GBLUP (VanRaden, 2008) restricted to the leading kernel eigenvectors. The reaction-norm ridge model (primary predictor) used the genotype PCs, the standardised EC and the products of the first 20 genotype PCs with every EC, an explicit-feature analogue of the genotype × EC kernel of Jarquín et al. (2014). The main-effects ridge model omitted the products. A gradient-boosting model (LightGBM; Ke et al., 2017), which improved yield prediction for a new year from genomic and environmental inputs in the same G2F trials (Westhues et al., 2021), used the first 50 genotype PCs and the EC. Hyper-parameters were tuned by five-fold environment-grouped cross-validation within the training environments, with a budget of eight configurations per predictor (Supplementary Table S⟦2⟧).

## 2.4 Interval methods

All intervals target 1 − α = 0.90 coverage. Let s_i = |y_i − ŷ_i| be the absolute residual of plot i, and e(i) its environment.

**Model-based baselines.** (i) LMM-SEP: a linear mixed model with random genotype-PC effects, random genotype-PC × EC effects and a random environment effect, with an intercept and five EC principal components as fixed effects, fitted by restricted maximum likelihood (REML). Its interval for a plot in an untested environment is the BLUP ± z₀.₉₅·(PEV + σ²_ENV + σ²_e)^½, where the prediction error variance (PEV) comes from the inverse of Henderson's mixed-model equations and σ²_ENV is added because the new environment's effect is unknown. This is the standard error of prediction a breeder would obtain from a correctly specified mixed model. (ii) A Bayesian ridge regression interval with independent residuals. (iii) Param2L: a Gaussian interval whose variance is the sum of between-environment and within-environment residual variances estimated from environment-out-of-fold residuals.

**Row-level conformal baselines.** These treat plots as exchangeable, as in standard practice: split conformal prediction with 30% of training plots held out for calibration (R-SCP; Papadopoulos et al., 2002; Lei et al., 2018), five-fold CV+ (R-CVplus; Barber et al., 2021), uncalibrated quantile boosting (QGBM), and conformalized quantile regression with row-level calibration (R-CQR; Romano et al., 2019).

**Environment-level calibration.** Plots within an environment share the environment's deviation from the model, so the exchangeable units for a new environment are environments, not plots (Dunn et al., 2023; Lee et al., 2026). E-SCP holds out 30% of training environment groups for calibration and computes a pooled quantile in which every calibration environment receives total weight 1, spread equally over its plots, and the test environment receives weight 1 at +∞. E-CVplus applies the same environment-balanced weighting to CV+ with five environment-grouped folds. E-CQR uses environment-level calibration of quantile-boosting intervals.

**Per-environment tolerance guarantee.** Marginal coverage averages over environments and allows some environments to be covered poorly; exact distribution-free coverage conditional on covariates is impossible in finite samples, and conditional guarantees can be obtained only over restricted classes of covariate shifts (Gibbs et al., 2025). For a calibration environment j with n_j plots, let T_j be the ⌈(1 − α)n_j⌉-th smallest residual, that is, the smallest threshold that covers at least a fraction 1 − α of that environment's plots. E-TOL uses the ⌈(1 − δ)(m + 1)⌉-th smallest of the m values T_j as its threshold. If environments are exchangeable and the predictor is fixed, T_new is exchangeable with T_1, …, T_m, so P(T_new ≤ threshold) ≥ 1 − δ: with probability at least 1 − δ the new environment's own empirical coverage is at least 1 − α. The guarantee is exact in finite samples and requires m ≥ ⌈1/δ⌉ − 1 calibration environments to be finite. E-TOL-CV computes T_j from environment-out-of-fold residuals of all training environments and centres the interval on the full-data prediction, trading the exact guarantee for more calibration environments. We used δ = 0.10.

**Enviromic variants.** Two uses of EC were pre-registered. Normalisation (prefix N) divides residuals by an environment's predicted residual scale, obtained by ridge regression of the logarithm of environment root mean squared error on five whitened EC principal components, fitted without the calibration or fold environments. Weighting (prefix W) replaces equal environment weights by Gaussian similarity of EC principal components to the test environment (weighted conformal prediction; Tibshirani et al., 2019; Barber et al., 2023), in the spirit of localized conformal prediction (Guan, 2023) and of group-weighted calibration when the shift is between groups (Bhattacharyya and Barber, 2026). Its bandwidth is the smallest multiple of the median inter-environment distance for which the total calibration weight reaches 2(1 − δ)/δ, so the weighted threshold stays finite. Both were combined with E-SCP, E-TOL and E-TOL-CV.

**Check-informed intervals (Amendment 1).** Registered before any release run, this scenario assumes that k entries of the new trial are already phenotyped (k = 1, 3, 5, 10; primary k = 5). The mean residual of the revealed entries estimates the environment offset, and intervals are centred on the offset-corrected prediction for the remaining plots. For environment-level calibration (CHK-E-CVplus, CHK-E-TOL-CV), the same random reveal is applied in every training environment and scores are computed on the unrevealed plots after subtracting that environment's revealed-mean offset, so environments remain exchangeable. The mixed-model competitor (CHK-LMM) predicts the new environment effect by BLUP from the revealed residuals, with shrinkage σ²_ENV/(σ²_ENV + σ²_e/k), and uses the predictive variance PEV + σ²_ENV(1 − shrinkage) + σ²_e.

**Environment-level calibration around the mixed model (Amendment 2).** On the G2F test year the REML mixed model was a more accurate point predictor than the ridge models, so differences in interval score between LMM-SEP and the conformal methods could reflect the centre of the interval rather than its width. We therefore registered, before any SoyNAM result had been computed, a comparison in which every interval is centred on the same mixed-model prediction and only the width rule differs: the model-based LMM-SEP, environment-level CV+ (LMM-E-CVplus), the out-of-fold tolerance threshold (LMM-E-TOL-CV), its split version with the exact guarantee (LMM-E-TOL), and row-level CV+ (LMM-R-CVplus). The mixed model was refitted by REML within every fold. Because the G2F test year motivated this amendment, its G2F results are labelled post hoc, and SoyNAM is the confirmatory test.

## 2.5 Evaluation and statistics

The environment was the unit of analysis. For each test environment we recorded coverage (fraction of plots inside their interval), mean width and the mean interval score (Gneiting and Raftery, 2007), which rewards narrow intervals and penalises misses by 2/α times the distance outside the interval. Per-environment values were first averaged over seeds. Summaries were the mean coverage over environments with a 95% environment-block bootstrap interval (5,000 resamples), the share of environments whose coverage reached 0.90 with an exact Clopper–Pearson interval, the minimum coverage, and the mean width and interval score. Paired comparisons over environments used two-sided Wilcoxon signed-rank tests with Holm correction within each pre-registered family, and effects are reported as Hodges–Lehmann estimates with bootstrap 95% intervals. Primary analyses used the reaction-norm ridge predictor, absolute yield, α = δ = 0.10, the locked G2F test and the external SoyNAM data; other predictors, environment-centred yield (yield minus the environment mean, the quantity relevant for ranking within a trial) and development cross-validation are secondary. Secondary analyses examined calibration-set size (training environment groups sub-sampled to 10, 20, 30, 40 or all, development data), α and δ (0.05, 0.10, 0.20 each), EC permutation across environments as a negative control for weighting, genotypes never tested before (CV00), a descriptive selection rule, and the relation between an environment's coverage and its enviromic distance from the training environments (mean distance to the five nearest training environments in the whitened space of five EC principal components; Spearman correlation).

## 2.6 Software and reproducibility

All code is in Python (NumPy, SciPy, scikit-learn, LightGBM). A single command rebuilds the environment, downloads the data with checksum verification, and regenerates every result, table and figure; a quick mode exercises every code path in under two minutes on a laptop CPU. Experiments ran on ⟦4⟧ CPU cores and ⟦16⟧ GB RAM without a GPU.


# 3 Results

## 3.1 Do standard intervals reach nominal coverage in untested environments?

Intervals that treat plots as exchangeable fell well short of 90% coverage when the environment had not been seen. On the locked G2F test year, with the reaction-norm ridge predictor, mean coverage across the ⟦19⟧ test environments was ⟦0.63⟧ for row-level split conformal prediction (95% CI ⟦0.49⟧–⟦0.76⟧), ⟦0.63⟧ for row-level CV+, ⟦0.67⟧ for row-level conformalized quantile regression and ⟦0.58⟧ for uncalibrated quantile boosting (Table 2, Figure 2). The Bayesian ridge interval, which assumes independent residuals, covered ⟦0.66⟧. All of these methods are under-covering by the pre-registered rule (upper 95% confidence limit below 0.90). The mixed-model standard error of prediction, which adds the environment variance to the prediction error variance, came close to the target on average (⟦0.88⟧, 95% CI ⟦0.79⟧–⟦0.95⟧), so by the pre-registered rule it was not under-covering.

Environment-level calibration removed most of the shortfall of the row-level methods. Environment-level split conformal prediction covered ⟦0.87⟧ (95% CI ⟦0.79⟧–⟦0.94⟧) and environment-level CV+ ⟦0.84⟧ (⟦0.72⟧–⟦0.93⟧). Around the same predictor, environment-level CV+ covered more of each test environment than row-level CV+ (Hodges–Lehmann difference ⟦0.18⟧, 95% CI ⟦0.12⟧–⟦0.26⟧; Holm-adjusted p = ⟦0.0000⟧) and than row-level split conformal prediction (⟦0.19⟧, ⟦0.12⟧–⟦0.26⟧). Its coverage did not differ from that of the mixed model (difference ⟦-0.02⟧, ⟦-0.09⟧–⟦0.01⟧; adjusted p = ⟦0.36⟧). Coverage of the marginal environment-level methods stayed somewhat below 0.90 in the new year, whereas in development cross-validation, where test environments were drawn at random from the same years, environment-level CV+ covered ⟦0.93⟧ (Supplementary Figure S⟦1⟧). A shift between years, which exchangeability of environments does not cover, is the likely cause; we return to this in the Discussion.

## 3.2 How often is an individual new environment covered?

Mean coverage hides large differences between environments (Figure 3). With row-level CV+, only ⟦16⟧% of the G2F test environments reached 90% coverage (Clopper–Pearson 95% CI ⟦3⟧–⟦40⟧%), and the worst environment was covered at ⟦0.04⟧. The mixed-model interval reached 90% in ⟦68⟧% of environments (⟦43⟧–⟦87⟧%; minimum ⟦0.33⟧), similar to environment-level CV+ (⟦63⟧%). The tolerance construction targets this per-environment quantity. Its split version, which carries the exact finite-sample guarantee under exchangeable environments, covered at least 90% of the plots in ⟦84⟧% of test environments (⟦60⟧–⟦97⟧%) and the cross-validated version E-TOL-CV in ⟦74⟧% (⟦49⟧–⟦91⟧%). Both point estimates are below the 90% target; the confidence intervals include it, so the pre-registered failure criterion for H2 (upper limit below 0.90) was not met on this test set, but with ⟦19⟧ environments the evidence for the guarantee is weak. The price of the per-environment target is width: mean interval width was ⟦175⟧ for E-TOL and ⟦170⟧ for E-TOL-CV, against ⟦140⟧ for the mixed model, and the interval score of E-TOL-CV was worse than that of the mixed model (difference ⟦29.8⟧, 95% CI ⟦14.5⟧–⟦40.2⟧; adjusted p = ⟦0.022⟧). Part of this gap is due to the centre of the interval rather than its width, because the mixed model was a more accurate point predictor than the ridge models in this test year (Section 3.5).

<!-- TODO: SoyNAM paragraphs for the two subsections above, from release_soynam_loeo -->

## 3.3 Do environmental covariates make the intervals narrower?

They did not. The pre-registered expectation was that normalising scores by an EC-predicted residual scale, or weighting calibration environments by enviromic similarity, would shorten the tolerance intervals without losing validity. In development cross-validation all three variants had a worse interval score than plain E-TOL-CV: the Hodges–Lehmann difference E-TOL-CV minus variant was ⟦-8.3⟧, 95% CI ⟦-11.4⟧ to ⟦-5.6⟧, adjusted p ⟦< 0.001⟧ for normalisation, ⟦-4.7⟧, 95% CI ⟦-5.8⟧ to ⟦-3.8⟧, adjusted p ⟦< 0.001⟧ for weighting and ⟦-14.3⟧, 95% CI ⟦-18.1⟧ to ⟦-11.2⟧, adjusted p ⟦< 0.001⟧ for both (negative values favour the unweighted method). On the G2F test year the differences were small and not significant with the primary predictor; for the combined variant the difference was ⟦-5.0⟧, 95% CI ⟦-12.1⟧ to ⟦4.1⟧, adjusted p ⟦= 0.630⟧), and with LightGBM the enviromic variants were again worse (difference ⟦-29.4⟧, 95% CI ⟦-37.1⟧ to ⟦-23.2⟧, adjusted p ⟦< 0.001⟧). The development diagnostic explains the null result. Across the ⟦65⟧ development environments, the root mean squared error predicted from EC was unrelated to the observed one (Spearman correlation ⟦-0.03⟧), although environment errors varied considerably (coefficient of variation ⟦0.36⟧) and the environment offset made up ⟦46⟧% of the mean squared error. A scale model fitted on EC therefore adds noise to the scores. The similarity weights, in turn, lowered the effective number of calibration environments (median ⟦52⟧ of ⟦64⟧) without concentrating weight on environments with similar errors. The enviromic variants are therefore not recommended, and the remaining analyses use the unweighted methods.

## 3.4 Do the conclusions hold across predictors and targets?

The ranking of row-level and environment-level calibration was the same for all three predictors on the G2F test year. Row-level CV+ covered ⟦0.63⟧ around the main-effects ridge model and ⟦0.59⟧ around LightGBM, whereas environment-level CV+ covered ⟦0.81⟧ and ⟦0.96⟧ (Supplementary Table S⟦3⟧). The predictor mattered for how close the environment-level methods came to the target in the new year. Around LightGBM, which had the lowest test-year error of all point predictors (root mean squared error ⟦41.8⟧ against ⟦55.3⟧ for the reaction-norm ridge model and ⟦44.3⟧ for the mixed model), E-TOL-CV covered at least 90% of the plots in ⟦100⟧% of test environments (Clopper–Pearson 95% CI ⟦82⟧–⟦100⟧%; minimum coverage ⟦0.92⟧), and environment-level CV+ reached a mean interval score of ⟦161.7⟧, statistically indistinguishable from the mixed model (⟦175.6⟧; difference ⟦-2.8⟧, 95% CI ⟦-25.3⟧ to ⟦11.3⟧, adjusted p ⟦= 0.829⟧).

For yield centred on the environment mean, the quantity that matters for ranking entries within a trial, the environment offset is removed by construction and the gap between row-level and environment-level calibration narrowed. Row-level CV+ covered ⟦0.89⟧ and environment-level CV+ ⟦0.92⟧, but the per-environment rate still separated the methods: ⟦58⟧% of environments for row-level CV+ and ⟦58⟧% for the mixed model, against ⟦89⟧% for E-TOL (⟦67⟧–⟦99⟧%). The residual within-environment spread therefore also varies between environments, and only the tolerance construction accounted for it.

<!-- TODO: SoyNAM generality paragraph from release_soynam_loeo -->

## 3.5 Is the gap to the mixed model a matter of centre or of width?

On the G2F test year the REML mixed model was a more accurate point predictor than both ridge models (root mean squared error ⟦44.3⟧ against ⟦55.3⟧ and ⟦61.1⟧), although not more accurate than LightGBM; in development cross-validation the order was reversed (⟦43.2⟧ for the mixed model against ⟦37.3⟧ for the reaction-norm ridge model). Interval-score comparisons between LMM-SEP and conformal intervals around ridge predictions therefore mix the quality of the centre with that of the width. Amendment 2 removed this confound by centring every interval on the same mixed-model prediction. In development cross-validation over ⟦65⟧ environments, the model-based interval covered ⟦0.87⟧ on average and reached 90% in ⟦63⟧% of environments. Environment-level tolerance calibration of the same predictions raised the rate to ⟦88⟧% (split version with the exact guarantee, ⟦91⟧%; per-environment coverage difference ⟦0.07⟧, 95% CI ⟦0.04⟧ to ⟦0.11⟧, Holm-adjusted p ⟦< 0.001⟧), while row-level CV+ around the same centre reached only ⟦17⟧%. The price was a wider interval (⟦194⟧ against ⟦137⟧) and a worse interval score (difference ⟦33.8⟧, 95% CI ⟦20.6⟧ to ⟦43.9⟧, adjusted p ⟦< 0.001⟧). Environment-level CV+ around the mixed model, which targets marginal coverage only, had an interval score only slightly worse than that of the model-based interval (difference ⟦8.2⟧, 95% CI ⟦1.4⟧ to ⟦14.4⟧, adjusted p ⟦= 0.016⟧). With the centre held fixed, the model-based standard error is thus a reasonable marginal interval but does not protect individual environments; the conformal tolerance threshold does, at a cost in width.

On the G2F test year, which motivated the amendment and is therefore a post hoc analysis, the result was the same. Around the mixed-model prediction, the model-based interval covered at least 90% of the plots in ⟦68⟧% of the ⟦19⟧ environments (Clopper–Pearson 95% CI ⟦43⟧–⟦87⟧%). LMM-E-TOL-CV covered at least 90% in ⟦95⟧% (⟦74⟧–⟦100⟧%), and the split version LMM-E-TOL in ⟦89⟧%, so the tolerance methods met the per-environment target in the new year once they were centred on the more accurate predictor (Figure 6). The coverage gain over LMM-SEP was ⟦0.07⟧, 95% CI ⟦0.03⟧ to ⟦0.13⟧, adjusted p ⟦= 0.001⟧. The interval-score difference was ⟦38.4⟧, 95% CI ⟦12.1⟧ to ⟦50.7⟧, adjusted p ⟦= 0.058⟧, which points to wider intervals but is not significant after correction. Row-level CV+ around the same centre covered at least 90% in only ⟦11⟧% of environments.

SoyNAM was the confirmatory test of Amendment 2, and on the pre-registered criterion the conformal width rule did not prove its worth there. Around the mixed-model prediction, LMM-E-TOL-CV covered at least 90% of the plots in ⟦100⟧% of the ⟦18⟧ environments (Clopper–Pearson 95% CI ⟦81⟧–⟦100⟧%), against ⟦72⟧% for LMM-SEP (⟦47⟧–⟦90⟧%), and its per-environment coverage was higher (difference ⟦0.07⟧, 95% CI ⟦0.03⟧ to ⟦0.17⟧, adjusted p ⟦< 0.001⟧). However, the model-based interval was not under-covering by the pre-registered rule (mean coverage ⟦0.89⟧, 95% CI ⟦0.81⟧–⟦0.95⟧), the confidence intervals of the two per-environment rates overlapped, and LMM-SEP had the better interval score (difference LMM-E-TOL-CV minus LMM-SEP ⟦2802⟧, 95% CI ⟦1464⟧ to ⟦3248⟧, adjusted p ⟦< 0.001⟧; for LMM-E-CVplus ⟦1505⟧, 95% CI ⟦602⟧ to ⟦1870⟧, adjusted p ⟦= 0.010⟧). The pre-registered failure condition for Amendment 2 was therefore met: on SoyNAM, the mixed-model standard error was adequate on average, and the conformal layer bought per-environment protection only with much wider intervals (mean width ⟦7368⟧ against ⟦4119⟧ kg ha⁻¹). The split tolerance interval LMM-E-TOL was infinite in every SoyNAM environment (⟦100⟧%): with ⟦18⟧ environments, a 30% calibration split leaves fewer calibration environments than the ⌈1/δ⌉ − 1 that the finite-sample construction needs for δ = 0.10. Row-level CV+ around the same centre covered at least 90% in ⟦6⟧% of environments.


## 3.6 How much do a few phenotyped checks in the new trial help?

Revealing the yields of a few entries in the new trial (Amendment 1) removed most of the environment offset and shortened every interval (Figure 5). With k = 5 revealed entries per G2F test environment, the check-informed tolerance interval CHK-E-TOL-CV covered at least 90% of the remaining plots in ⟦95⟧% of environments (⟦74⟧–⟦100⟧%), against ⟦74⟧% without revealed entries, and its mean width fell from ⟦170⟧ to ⟦133⟧ (interval-score difference ⟦-37.6⟧, 95% CI ⟦-117.3⟧ to ⟦-30.5⟧, adjusted p ⟦< 0.001⟧). Most of the gain was reached with three entries; with one entry the offset estimate was too noisy to shorten the tolerance interval (width ⟦167⟧). The mixed-model alternative, which predicts the environment effect by BLUP from the same revealed residuals, gave sharper intervals (interval-score difference CHK-E-TOL-CV minus CHK-LMM ⟦21.3⟧, 95% CI ⟦11.8⟧ to ⟦25.6⟧, adjusted p ⟦= 0.002⟧) but covered at least 90% in only ⟦74⟧% of environments. The two approaches therefore offer a choice between sharpness and a per-environment guarantee rather than one dominating the other.

<!-- TODO: SoyNAM check-informed (release_soynam_loeo_reveal) -->

## 3.7 How many calibration environments are needed?

The tolerance construction needs enough calibration environments for its order statistic to be informative. When the training environment groups of each development fold were sub-sampled, E-TOL-CV reached 90% coverage in ⟦85⟧% of held-out environments with 10 groups, ⟦91⟧% with 30 and ⟦91⟧% with all of them (Supplementary Figure S⟦4⟧), while its mean width changed little (⟦183⟧, ⟦184⟧ and ⟦174⟧). The mixed-model interval did not approach the per-environment target at any calibration size (⟦53⟧% to ⟦64⟧%). Environment-level CV+ was conservative and wide with 10 groups and became sharper as groups were added (interval score ⟦218⟧ with 10 and ⟦165⟧ with all groups). In practice, about 30 previously tested environments appear sufficient for the tolerance interval in this programme, a number that multi-year, multi-location breeding trials reach quickly.

## 3.8 Sensitivity analyses and negative controls

The per-environment shortfall of E-TOL-CV on the G2F test year did not disappear when the guarantee was made more demanding. With δ = 0.05 instead of 0.10 the share of covered environments rose only from ⟦74⟧% to ⟦79⟧%, below the nominal 95%, and with δ = 0.20 it fell to ⟦66⟧% (Supplementary Table S⟦4⟧). At the stricter level α = 0.05, the mixed-model interval covered at least 95% of the plots in ⟦79⟧% of environments, similar to E-TOL-CV with δ = 0.05 (⟦80⟧%), and was narrower. These results are consistent with a shift between the training years and the test year that inflates the errors of all environments of 2017 together, a situation in which exchangeability of environments, and therefore the guarantee, does not hold.

The pre-registered negative control behaved as expected: weighting with EC permuted across environments gave the same interval score as unweighted E-TOL-CV on the test year (Hodges–Lehmann difference ⟦1.6⟧, 95% CI ⟦-2.7⟧ to ⟦2.8⟧, p = ⟦0.17⟧) and a worse one in development cross-validation (⟦7.0⟧, 95% CI ⟦5.7⟧ to ⟦8.1⟧), which confirms that weighting by itself does not create sharper intervals. Only ⟦65⟧ test-year plots belonged to hybrids never tested in 2014–2016, too few for a separate per-environment analysis; their coverage under E-TOL-CV (⟦0.88⟧) was similar to that of all plots. Finally, the intervals were too wide to separate individual entries within a trial: no hybrid had an E-TOL-CV or E-CVplus lower bound above its environment's median prediction, and the narrower mixed-model interval selected ⟦3.4⟧% of entries, of which ⟦33⟧% truly exceeded the environment median. Intervals for absolute yield in an untested environment are therefore a tool for risk assessment of the trial as a whole, not for selection among entries.

Coverage was lower in environments that were enviromically far from the training set, although the association was weak. On the G2F test year, the third of environments farthest from the training environments had a mean E-TOL-CV coverage of ⟦0.78⟧, against ⟦0.94⟧ for the remaining two thirds; the mixed-model interval showed the same pattern (⟦0.80⟧ and ⟦0.93⟧). With ⟦19⟧ environments the rank correlation between distance and coverage was not significant (Spearman ρ = ⟦-0.29⟧, p = ⟦0.22⟧), and in development cross-validation, where test environments come from the same years as the training environments, it was close to zero for E-TOL-CV (ρ = ⟦-0.12⟧) but negative for the mixed model (ρ = ⟦-0.26⟧, p = ⟦0.04⟧). Enviromic distance is thus a useful warning flag for environments in which any interval is likely to be too narrow, even though it did not help to set the width (Section 3.3).

<!-- TODO: SoyNAM sensitivity/CV00 (sens_soynam, cv00_soynam) and distance analysis -->




# 4 Discussion

Prediction intervals for untested environments fail when they are calibrated on the wrong unit. Every method that treated plots as exchangeable, whether conformal, quantile-based or Bayesian, covered between ⟦58⟧% and ⟦67⟧% of the plots of a new G2F year, against a nominal 90%, and covered at least 90% of the plots in no more than ⟦26⟧% of the new environments. Moving calibration to the environment level closed most of this gap with the same predictors and no extra model assumptions. The finite-sample guarantee of conformal prediction is only as good as the exchangeability assumption it rests on, and in multi-environment trials the plots of one environment are not exchangeable with those of another. This is not a subtle effect: in development cross-validation the environment offset accounted for ⟦46⟧% of the squared prediction error of the primary predictor.

<!-- TODO: SoyNAM confirmation sentence (release_soynam_loeo) -->

## 4.1 Comparison with model-based intervals

The mixed-model standard error of prediction, which adds the variance of a new environment effect to the prediction error variance, is the interval most breeders already have. It came closer to nominal marginal coverage than any row-level method on the G2F test year (⟦0.88⟧) and gave the best interval score among the methods around the primary predictor. Its weakness is the individual environment. It covered at least 90% of the plots in ⟦68⟧% of test-year environments and in ⟦63⟧% of development environments, and adding calibration environments did not change this (⟦64⟧% with all of them). A single σ²_ENV and σ²_e describe the average environment; environments with larger residual variance, or a G×E pattern that the covariance model does not capture, are under-covered. The environment-level tolerance threshold makes no such assumption: it takes the upper order statistic of the per-environment coverage thresholds, so environments with a larger spread are accounted for. When both intervals were centred on the same mixed-model prediction (Section 3.5), this raised the share of covered development environments from ⟦63⟧% to ⟦88⟧%, at the cost of intervals that were ⟦194⟧ rather than ⟦137⟧ units wide. The confirmatory SoyNAM analysis tempers this conclusion. There the mixed-model interval covered ⟦0.89⟧ on average, was not under-covering by the pre-registered rule and had the better interval score; the tolerance interval raised the share of covered environments from ⟦72⟧% to ⟦100⟧%, but the two confidence intervals overlapped, so the pre-registered failure condition of Amendment 2 was met (Section 3.5). On these data the mixed model is a good marginal interval in a new environment of a known year, and the case for the conformal layer rests on per-environment protection rather than on overall interval quality. Which interval is preferable depends on the decision. For an average statement over many future environments the mixed-model interval is adequate and sharper; for the question a breeder asks about one specific trial, how likely it is that this trial's yields will fall inside the stated range, only the tolerance construction gives a calibrated answer.

The comparison also shows that interval quality is limited by the point predictor. On the test year the reaction-norm ridge model was less accurate than the mixed model, and the conformal intervals built around it were correspondingly worse by interval score. Around LightGBM, the most accurate predictor in that year, environment-level CV+ matched the mixed model's interval score and the tolerance interval covered at least 90% of the plots in every test environment (Section 3.4). Conformal calibration does not repair a poor predictor; it reports its error honestly, and the width of the resulting interval is a direct measure of how much a better predictor for untested environments would be worth.

## 4.2 Why enviromic information did not help

The pre-registered hypothesis that environmental covariates would sharpen the intervals was not supported, and in development cross-validation both normalisation and similarity weighting made the intervals worse. This does not contradict the gains in point accuracy that enviromic kernels and indices bring for new locations (Costa-Neto et al., 2021; Montesinos-López et al., 2026): improving the centre of an interval and predicting the size of its error are different tasks. The explanation lies in what the covariates can predict. Weighted conformal prediction helps when calibration environments similar to the new one have errors that resemble the new environment's errors (Tibshirani et al., 2019; Barber et al., 2023). Here the error scale of an environment was unrelated to its predicted scale from the EC (Spearman ρ = ⟦-0.03⟧), so weights based on enviromic similarity mainly reduced the effective number of calibration environments. Management, soil conditions and pest or disease pressure, which plausibly determine how far a trial departs from prediction, are not captured by seasonal weather summaries. Enviromic distance did carry a warning signal, since environments far from the training set were covered less often on the test year (Section 3.8), but a signal of that strength is better used to flag a prediction than to set its width. Richer descriptors of trial conditions, or covariates selected specifically to predict the error scale rather than yield, may change this conclusion; with the covariates that are routinely available for public trials, the unweighted environment-level methods are the better choice.

## 4.3 Using a few observed entries of the new trial

In practice, a new trial is rarely completely unobserved by the time decisions are taken. With five revealed entries the check-informed tolerance interval met the per-environment target in ⟦95⟧% of G2F test environments while its mean width fell from ⟦170⟧ to ⟦133⟧. The construction keeps environments exchangeable because the same reveal-and-correct step is applied to every calibration environment, so the guarantee carries over unchanged. The mixed-model alternative, which shrinks the mean of the revealed residuals towards zero, was sharper but covered fewer individual environments, the same trade-off as without revealed entries. The practical implication is that a handful of early-harvested checks, which most programmes already grow, buys a large reduction in uncertainty, and that the first few entries are worth the most: one revealed entry improved the interval score but hardly narrowed the tolerance interval, and three gave most of the gain.

<!-- TODO: SoyNAM check-informed sentence -->

## 4.4 Limitations

Several limitations qualify these conclusions. First, the per-environment guarantee requires environments to be exchangeable, and a new year is not exchangeable with the training years when the year itself shifts yields or errors. On the G2F test year the tolerance methods reached the 90% target in fewer environments than nominal for the ridge predictors, and making δ stricter did not fix this (Section 3.8). Exchangeability is more plausible for new locations within the years already sampled, which is what development cross-validation tested; for new years, the guarantee should be read as approximate, and calibration sets that span many years are preferable. Second, the test year contained ⟦19⟧ environments, so the share of covered environments has wide confidence intervals (for E-TOL, ⟦60⟧–⟦97⟧%); later G2F seasons (Lima et al., 2023; Chen et al., 2026) and larger public maize datasets with envirotype records (Zhang et al., 2026) would allow a test on many more environments. Third, the tolerance construction needs enough calibration environments; with ten training environment groups it fell short of the per-environment target in development cross-validation (Section 3.7), which limits it to programmes with multi-year trial histories. Fourth, intervals for absolute yield were too wide to separate entries within a trial (Section 3.8); they quantify the risk attached to the trial as a whole, and decisions among entries should rest on within-trial (centred) predictions, for which the gap between the methods was smaller. Fifth, the SoyNAM weather covariates were taken at the research farm of each cooperating university rather than at the exact field, which may have weakened the enviromic variants on that dataset. Sixth, on SoyNAM the tuned ridge penalty of the reaction-norm predictor reached the largest value of the pre-registered grid in ⟦54⟧ of ⟦54⟧ folds (G2F test year: ⟦0⟧ of ⟦10⟧), so the best penalty for that dataset may lie beyond the grid; the grid was frozen before the release runs and was not extended. Because conformal coverage holds for any fitted predictor, this affects width and point accuracy, not the validity of the intervals. Finally, all intervals were evaluated at the plot level; intervals for entry means across replicates, or for genetic values rather than phenotypes, need a separate calibration.

## 4.5 Conclusions

For genomic predictions in untested environments, prediction intervals should be calibrated with environments, not plots, as the exchangeable units. Row-level conformal intervals and independent-residual Bayesian intervals are far too narrow in this setting. The mixed-model standard error is a reasonable marginal interval but does not protect individual environments, whereas the environment-level tolerance interval does so within the limits set by year-to-year shift and the number of calibration environments. A few phenotyped entries of the new trial reduce the width substantially without losing this property. Enviromic weighting, in its current form, does not help. The code and split files released with this study make these intervals straightforward to add to existing genomic prediction pipelines.


# Figure legends

**Figure 1.** Study design and interval constructions. (A) Evaluation splits. G2F maize: development cross-validation over the ⟦65⟧ environments of 2014–2016 (five environment-grouped folds, five seeds) and a locked forward test on the ⟦19⟧ environments of 2017; SoyNAM soybean: leave-one-environment-out over ⟦18⟧ environments, used only for pre-registered release runs. (B) Row-level calibration pools residuals of all calibration plots, so the residuals of a new environment, which share one environmental deviation, are compared with the much smaller spread of plots from known environments. (C) Environment-level calibration treats environments as the exchangeable units; the tolerance construction (E-TOL) takes, for each calibration environment, the smallest threshold covering 90% of its plots and uses an upper order statistic of these thresholds. Panels B and C use simulated residuals for illustration only.

**Figure 2.** Mean coverage across untested environments for all interval methods around the reaction-norm ridge predictor (absolute yield, target 0.90, dashed line). Points are means over test environments of the within-environment coverage (averaged over seeds); horizontal bars are 95% environment-block bootstrap confidence intervals (5,000 resamples). Colour and marker shape encode the method family (model-based, row-level conformal, environment-level conformal).

**Figure 3.** Coverage of each test environment (one point per environment, averaged over seeds) for the methods of Figure 2. Black bars are medians; the dashed line is the 0.90 target. The share of points at or above the line is the per-environment rate reported in Table 2.

**Figure 4.** Trade-off between mean interval width and the share of test environments whose coverage reached 0.90, reaction-norm ridge predictor. Methods towards the upper left are both sharp and reliable for individual environments.

**Figure 5.** Check-informed intervals as a function of the number k of revealed entries in the new trial (Amendment 1). Left: mean coverage with 95% bootstrap intervals (shaded); centre: share of environments with coverage of at least 0.90; right: mean interval score (lower is better). Dotted horizontal lines show E-TOL-CV and LMM-SEP without revealed entries (k = 0).

**Figure 6.** Per-environment coverage when every interval is centred on the same REML mixed-model prediction, so that methods differ only in how the width is set (Amendment 2). Points are test environments (coverage averaged over seeds), black bars are means, and the numbers above each column are the share of environments with coverage of at least 0.90 averaged over seeds, as in the tables. The G2F test-year panel is post hoc, because the test year motivated the amendment.

# Tables

**Table 1.** Interval methods compared. Prefixes N, W and WN denote enviromic normalisation, similarity weighting and both (Section 2.4); check-informed (CHK-) and mixed-model-centred (LMM-) variants are also defined in Section 2.4.

| Family | Method | Construction | Calibration unit |
|:--|:--|:--|:--|
| Model-based | LMM-SEP | REML mixed model, BLUP ± z·(PEV + σ²_ENV + σ²_e)^½ | none (model variance) |
| Model-based | BayesRidge | Bayesian ridge, independent residuals | none (model variance) |
| Model-based | Param2L | Gaussian, between- plus within-environment residual variance | environments |
| Row-level conformal | R-SCP | split conformal, 30% of plots held out | plots |
| Row-level conformal | R-CVplus | CV+, five folds of plots | plots |
| Row-level conformal | QGBM | quantile boosting, uncalibrated | none |
| Row-level conformal | R-CQR | conformalized quantile regression | plots |
| Environment-level conformal | E-SCP | split conformal, 30% of environment groups, environment-balanced weights | environments |
| Environment-level conformal | E-CVplus | CV+, five environment-grouped folds | environments |
| Environment-level conformal | E-CQR | conformalized quantile regression | environments |
| Environment-level conformal | E-TOL | split tolerance threshold, finite-sample per-environment guarantee | environments |
| Environment-level conformal | E-TOL-CV | out-of-fold tolerance threshold | environments |

**Table 2.** Coverage, per-environment rate, width and interval score of the core methods (enviromic variants in Supplementary Table S⟦5⟧) on the locked G2F test year and on SoyNAM (reaction-norm ridge predictor, absolute yield, α = δ = 0.10). Coverage: mean over test environments with 95% environment-block bootstrap interval; rate: share of environments with coverage ≥ 0.90 with Clopper–Pearson 95% interval; minimum: lowest environment coverage; width and interval score in the yield units of each dataset (G2F as distributed in the curated release; SoyNAM kg ha⁻¹). Generated by scripts/make_tables.py.

[[table: tables/table2_main.csv]]


# Data availability statement

The G2F data analysed in this study are openly available from Zenodo (record 10.5281/zenodo.6366736, CC-BY-4.0). The SoyNAM data are available from the Comprehensive R Archive Network (package SoyNAM, version 1.6.1). Weather data for SoyNAM environments were obtained from the NASA POWER project (public domain). All code, split definitions, configuration files, run logs and machine-generated results are available at [REPOSITORY URL AND ZENODO DOI TO BE ADDED BY THE AUTHORS].

# Ethics statement

This study used only previously published, publicly available plant phenotypic, genotypic and weather data. No human or animal subjects were involved, and no ethics approval was required.

# Author contributions

[AUTHOR NAME]: Conceptualization, Methodology, Software, Formal analysis, Writing – original draft. [AUTHOR NAME]: Validation, Writing – review and editing. [To be completed by the authors using CRediT roles.]

# Funding

[To be completed by the authors.]

# Acknowledgments

We thank the Genomes to Fields initiative and the SoyNAM project for making their data openly available, and the authors of the curated G2F release.

# Conflict of interest

The authors declare that the research was conducted in the absence of any commercial or financial relationships that could be construed as a potential conflict of interest.

# Generative AI statement

The authors used generative AI (Claude, Anthropic; model Claude Opus 5.5, accessed through Claude Code in 2026) to help write analysis code, run the computational experiments, search and screen the literature, and draft and edit the manuscript text. All numerical results in the manuscript are generated by scripts from the archived results files. The authors checked the code, the analyses, the cited sources and the full text, and take full responsibility for the content.


# References

Acharya, S. R., Garcia‐Abadillo, J., Lyerly, J., Brown‐Guedira, G., Jarquin, D., and Bandillo, N. (2026). Reaction norm modeling of high‐dimensional genomic and environmental data improves prediction accuracy in winter wheat. The Plant Genome 19, e70332. doi: 10.1002/tpg2.70332

Angelopoulos, A. N., and Bates, S. (2023). Conformal Prediction: A Gentle Introduction. Foundations and Trends in Machine Learning 16, 494–591. doi: 10.1561/2200000101

Barber, R. F., Candès, E. J., Ramdas, A., and Tibshirani, R. J. (2021). Predictive inference with the jackknife+. The Annals of Statistics 49, 486–507. doi: 10.1214/20-aos1965

Barber, R. F., Candès, E. J., Ramdas, A., and Tibshirani, R. J. (2023). Conformal prediction beyond exchangeability. The Annals of Statistics 51, 816–845. doi: 10.1214/23-aos2276

Bhattacharyya, A., and Barber, R. F. (2026). Group-weighted conformal prediction. Electronic Journal of Statistics 20, 1171–1199. doi: 10.1214/26-ejs2506

Bian, M., and Barber, R. F. (2023). Training-conditional coverage for distribution-free predictive inference. Electronic Journal of Statistics 17, 2044–2066. doi: 10.1214/23-ejs2145

Buntaran, H., Forkman, J., and Piepho, H. P. (2021). Projecting results of zoned multi-environment trials to new locations using environmental covariates with random coefficient models: accuracy and precision. Theoretical and Applied Genetics 134, 1513–1530. doi: 10.1007/s00122-021-03786-2

Burgueño, J., de los Campos, G., Weigel, K., and Crossa, J. (2012). Genomic Prediction of Breeding Values when Modeling Genotype × Environment Interaction using Pedigree and Dense Molecular Markers. Crop Science 52, 707–719. doi: 10.2135/cropsci2011.06.0299

Chen, Q., Washburn, J. D., Lima, D. C., Romay, M. C., Gage, J. L., Holland, J. B., et al. (2026). Genomes to fields 2024 maize genotype by environment prediction competition. BMC Research Notes 19, 113. doi: 10.1186/s13104-026-07629-5

Costa-Neto, G., Fritsche-Neto, R., and Crossa, J. (2021). Nonlinear kernels, dominance, and envirotyping data increase the accuracy of genome-based prediction in multi-environment trials. Heredity 126, 92–106. doi: 10.1038/s41437-020-00353-1

Crossa, J., Pérez-Rodríguez, P., Cuevas, J., Montesinos-López, O., Jarquín, D., de los Campos, G., et al. (2017). Genomic Selection in Plant Breeding: Methods, Models, and Perspectives. Trends in Plant Science 22, 961–975. doi: 10.1016/j.tplants.2017.08.011

de Godoy Filho, M. A., Araújo, M. D. S., Chagas, J. T. B., and Pinheiro, J. B. (2026). Stacked enviromic–genomic models improve prediction of genotype performance in new environments. G3: Genes, Genomes, Genetics 16, jkag257. doi: 10.1093/g3journal/jkag257

Diers, B. W., Specht, J., Rainey, K. M., Cregan, P., Song, Q., Ramasubramanian, V., et al. (2018). Genetic Architecture of Soybean Yield and Agronomic Traits. G3 Genes|Genomes|Genetics 8, 3367–3375. doi: 10.1534/g3.118.200332

Duchi, J. C., Gupta, S., Jiang, K., and Sur, P. (2024). Predictive inference in multi-environment scenarios [Preprint]. arXiv: 2403.16336

Dunn, R., Wasserman, L., and Ramdas, A. (2023). Distribution-Free Prediction Sets for Two-Layer Hierarchical Models. Journal of the American Statistical Association 118, 2491–2502. doi: 10.1080/01621459.2022.2060112

Eckhoff, W., Parat, F., Bracho-Mujica, G., Flamm, C., Bustos-Korts, D., and Piepho, H. P. (2026). Tailoring AI and ML models for genotype-by-environment prediction leveraging environmental covariates: A European rye example. Theoretical and Applied Genetics 139, 206. doi: 10.1007/s00122-026-05280-z

Farag, M., Emam, A., Leonhardt, J., and Roscher, R. (2025). Enhancing decision support in crop production: Analyzing conformal prediction for uncertainty quantification. Computers and Electronics in Agriculture 237, 110559. doi: 10.1016/j.compag.2025.110559

Gibbs, I., Cherian, J. J., and Candès, E. J. (2025). Conformal prediction with conditional guarantees. Journal of the Royal Statistical Society Series B: Statistical Methodology 87, 1100–1126. doi: 10.1093/jrsssb/qkaf008

Gneiting, T., and Raftery, A. E. (2007). Strictly Proper Scoring Rules, Prediction, and Estimation. Journal of the American Statistical Association 102, 359–378. doi: 10.1198/016214506000001437

Guan, L. (2023). Localized conformal prediction: a generalized inference framework for conformal prediction. Biometrika 110, 33–50. doi: 10.1093/biomet/asac040

Henderson, C. R. (1975). Best Linear Unbiased Estimation and Prediction under a Selection Model. Biometrics 31, 423. doi: 10.2307/2529430

Heslot, N., Akdemir, D., Sorrells, M. E., and Jannink, J. L. (2014). Integrating environmental covariates and crop modeling into the genomic selection framework to predict genotype by environment interactions. Theoretical and Applied Genetics 127, 463–480. doi: 10.1007/s00122-013-2231-5

Hou, K., Xu, Z., Ding, Y., Mandla, R., Shi, Z., Boulier, K., et al. (2024). Calibrated prediction intervals for polygenic scores across diverse contexts. Nature Genetics 56, 1386–1396. doi: 10.1038/s41588-024-01792-w

Jarquín, D., Crossa, J., Lacaze, X., Du Cheyron, P., Daucourt, J., Lorgeou, J., et al. (2014). A reaction norm model for genomic selection using high-dimensional genomic and environmental data. Theoretical and Applied Genetics 127, 595–607. doi: 10.1007/s00122-013-2243-1

Jarquin, D., Howard, R., Crossa, J., Beyene, Y., Gowda, M., Martini, J. W. R., et al. (2020). Genomic Prediction Enhanced Sparse Testing for Multi-environment Trials. G3 Genes|Genomes|Genetics 10, 2725–2739. doi: 10.1534/g3.120.401349

Jarquín, D., Lemes da Silva, C., Gaynor, R. C., Poland, J., Fritz, A., Howard, R., et al. (2017). Increasing Genomic‐Enabled Prediction Accuracy by Modeling Genotype × Environment Interactions in Kansas Wheat. The Plant Genome 10, plantgenome2016.12.0130. doi: 10.3835/plantgenome2016.12.0130

Ke, G., Meng, Q., Finley, T., Wang, T., Chen, W., Ma, W., et al. (2017). "LightGBM: a highly efficient gradient boosting decision tree," in Advances in Neural Information Processing Systems 30 (NeurIPS 2017), 3146–3154.

Khan, A., Junaid, A., Iqbal, A., Iqbal, S., Almuqren, L., Husnain, G., et al. (2026). Smart sensing-enabled risk-aware nitrogen prescriptions via conformal profit bounds for precision agriculture. Frontiers in Plant Science 17, 1821003. doi: 10.3389/fpls.2026.1821003

Lee, Y., Barber, R., and Willett, R. (2026). Distribution-free inference with hierarchical data. ACM Journal of Data Science, 3786352. doi: 10.1145/3786352

Lei, J., G’Sell, M., Rinaldo, A., Tibshirani, R. J., and Wasserman, L. (2018). Distribution-Free Predictive Inference for Regression. Journal of the American Statistical Association 113, 1094–1111. doi: 10.1080/01621459.2017.1307116

Lima, D. C., Washburn, J. D., Varela, J. I., Chen, Q., Gage, J. L., Romay, M. C., et al. (2023). Genomes to Fields 2022 Maize genotype by Environment Prediction Competition. BMC Research Notes 16, 148. doi: 10.1186/s13104-023-06421-z

Lopez-Cruz, M., Crossa, J., Bonnett, D., Dreisigacker, S., Poland, J., Jannink, J. L., et al. (2015). Increased Prediction Accuracy in Wheat Breeding Trials Using a Marker × Environment Interaction Genomic Selection Model. G3 Genes|Genomes|Genetics 5, 569–582. doi: 10.1534/g3.114.016097

Meuwissen, T. H. E., Hayes, B. J., and Goddard, M. E. (2001). Prediction of Total Genetic Value Using Genome-Wide Dense Marker Maps. Genetics 157, 1819–1829. doi: 10.1093/genetics/157.4.1819

Millet, E. J., Kruijer, W., Coupel-Ledru, A., Alvarez Prado, S., Cabrera-Bosquet, L., Lacube, S., et al. (2019). Genomic prediction of maize yield across European environmental conditions. Nature Genetics 51, 952–956. doi: 10.1038/s41588-019-0414-y

Montesinos-López, O. A., Montesinos-López, A., Crossa, J., Ramos-Pulido, S., Martini, J. W. R., de la Rosa Santa Maria, R., et al. (2026). An efficient strategy for genomic prediction in new locations via enviromic indexing. Discover Plants 3, 272. doi: 10.1007/s44372-026-00730-w

Papadopoulos, H., Proedrou, K., Vovk, V., and Gammerman, A. (2002). Inductive Confidence Machines for Regression. In Machine Learning: ECML 2002, Lecture Notes in Computer Science (Berlin, Heidelberg: Springer), 345–356. doi: 10.1007/3-540-36755-1_29

Park, S., Bastani, O., Matni, N., and Lee, I. (2020). "PAC confidence sets for deep neural networks via calibrated prediction," in International Conference on Learning Representations (ICLR 2020). arXiv: 2001.00106

Pérez, P., and de los Campos, G. (2014). Genome-Wide Regression and Prediction with the BGLR Statistical Package. Genetics 198, 483–495. doi: 10.1534/genetics.114.164442

Potze, A., van Eeuwijk, F., and Athanasiadis, I. N. (2026). Structured multimodal deep learning improves genomic prediction in future environments. Genetics 234, iyag204. doi: 10.1093/genetics/iyag204

Ramakers, J. J. C., Boer, M. P., Hemerik, J., Bustos-Korts, D., Gezan, S. A., Arief, V., et al. (2026). Reduced-rank random regression for improved yield prediction across the Australian wheatbelt. G3: Genes, Genomes, Genetics, jkag272. doi: 10.1093/g3journal/jkag272

Rio, S., Akdemir, D., Carvalho, T., and Isidro y Sánchez, J. (2022). Assessment of genomic prediction reliability and optimization of experimental designs in multi-environment trials. Theoretical and Applied Genetics 135, 405–419. doi: 10.1007/s00122-021-03972-2

Rogers, A. R., Dunne, J. C., Romay, C., Bohn, M., Buckler, E. S., Ciampitti, I. A., et al. (2021). The importance of dominance and genotype-by-environment interactions on grain yield variation in a large-scale public cooperative maize experiment. G3 Genes|Genomes|Genetics 11, jkaa050. doi: 10.1093/g3journal/jkaa050

Romano, Y., Patterson, E., and Candès, E. (2019). "Conformalized quantile regression," in Advances in Neural Information Processing Systems 32 (NeurIPS 2019). arXiv: 1905.03222

Sarti, D. A., Prado, E. B., Inglis, A. N., dos Santos, A. A. L., Hurley, C. B., Moral, R. A., et al. (2023). Bayesian additive regression trees for genotype by environment interaction models. The Annals of Applied Statistics 17, 1936–1957. doi: 10.1214/22-aoas1698

Sarzaeim, P., Munoz-Arriola, F., and Jarquin, D. (2022). Large-scale and multi-dimensional climate, genetics, and phenotypes database for maize yield predictability in the U.S. and Canada [Dataset]. Zenodo. doi: 10.5281/zenodo.6366736

Shiri, M. (2026). ProbStab: A probabilistic ML-assisted pipeline for genotype performance, stability, and risk evaluation in multi-environment trials. PLOS One 21, e0352098. doi: 10.1371/journal.pone.0352098

Song, Q., Yan, L., Quigley, C., Jordan, B. D., Fickus, E., Schroeder, S., et al. (2017). Genetic Characterization of the Soybean Nested Association Mapping Population. The Plant Genome 10, plantgenome2016.10.0109. doi: 10.3835/plantgenome2016.10.0109

Sun, J., Zhang, X., You, X., Montesinos-López, O. A., Montesinos-López, A., Crossa, J., et al. (2026). Bayesian neural networks for genomic prediction: uncertainty quantification and SNP interpretation with SHAP and GWAS. Theoretical and Applied Genetics 139, 29. doi: 10.1007/s00122-025-05127-z

Tibshirani, R. J., Barber, R. F., Candès, E., and Ramdas, A. (2019). "Conformal prediction under covariate shift," in Advances in Neural Information Processing Systems 32 (NeurIPS 2019). arXiv: 1904.06019

VanRaden, P. (2008). Efficient Methods to Compute Genomic Predictions. Journal of Dairy Science 91, 4414–4423. doi: 10.3168/jds.2007-0980

Vovk, V. (2013). Conditional validity of inductive conformal predictors. Machine Learning 92, 349–376. doi: 10.1007/s10994-013-5355-6

Vovk, V., Gammerman, A., and Shafer, G. (2005). Algorithmic Learning in a Random World. New York, NY: Springer. doi: 10.1007/b106715

Washburn, J. D., Cimen, E., Ramstein, G., Reeves, T., O’Briant, P., McLean, G., et al. (2021). Predicting phenotypes from genetic, environment, management, and historical data using CNNs. Theoretical and Applied Genetics 134, 3997–4011. doi: 10.1007/s00122-021-03943-7

Washburn, J. D., Varela, J. I., Xavier, A., Chen, Q., Ertl, D., Gage, J. L., et al. (2025). Global genotype by environment prediction competition reveals that diverse modeling strategies can deliver satisfactory maize yield estimates. Genetics 229, iyae195. doi: 10.1093/genetics/iyae195

Westhues, C. C., Mahone, G. S., da Silva, S., Thorwarth, P., Schmidt, M., Richter, J. C., et al. (2021). Prediction of Maize Phenotypic Traits With Genomic and Environmental Predictors Using Gradient Boosting Frameworks. Frontiers in Plant Science 12, 699589. doi: 10.3389/fpls.2021.699589

Xavier, A., Beavis, W., Specht, J., Diers, B., Mian, R., Howard, R., et al. (2021). SoyNAM: Soybean Nested Association Mapping Dataset. R package version 1.6.1 [Software]. Available at: https://cran.r-project.org/package=SoyNAM

Xavier, A., Jarquin, D., Howard, R., Ramasubramanian, V., Specht, J. E., Graef, G. L., et al. (2018). Genome-Wide Analysis of Grain Yield Stability and Environmental Interactions in a Multiparental Soybean Population. G3 Genes|Genomes|Genetics 8, 519–529. doi: 10.1534/g3.117.300300

Xu, C., Ganesh, S. K., and Zhou, X. (2025). Statistical construction of calibrated prediction intervals for polygenic score-based phenotype prediction. Nature Genetics 57, 2891–2900. doi: 10.1038/s41588-025-02360-6

Zhang, D., Han, Y., Pan, S., Liu, Z., Zhao, X., Zhang, Q., et al. (2026). MaizeGEP: A Maize Hybrids Dataset with Genotype, Phenotype, and Envirotype to Develop Genomic Selection Models. Genomics, Proteomics & Bioinformatics, qzaf140. doi: 10.1093/gpbjnl/qzaf140
