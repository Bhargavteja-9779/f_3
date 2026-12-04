# Review R02: novelty and prior art

**Manuscript:** "Calibrating prediction intervals across environments for genomic prediction of yield in untested environments" (Frontiers in Plant Science, Original Research)
**Reviewer role:** R02, independent novelty and prior-art reviewer
**Date:** 2026-12-04
**Material read:** `manuscript/build/manuscript.md` (matches the PDF; spot-checked), `manuscript/Final_Manuscript.pdf` (citations), `src/gxecp/conformal.py` (to confirm what E-TOL computes), `REVIEW/real_reviewer_patterns.md` (sections A1 and A2), and the authors' own `literature/novelty_map.md`, `literature/matrix.csv` and `literature/search_log.csv`. I treated the authors' files as claims to check, not as evidence.

## 0. How I searched, and what was blocked

- **Hosts that worked:** `api.openalex.org` (title, abstract and relevance search, plus abstract retrieval from inverted indexes) and `api.crossref.org` (bibliographic search, limited to 2023 onwards).
- **Hosts that were blocked:** arXiv (`arxiv.org`, `export.arxiv.org`), Semantic Scholar (web and API), Europe PMC and frontiersin.org all returned proxy 403. **I could not read any full text.** Every judgement below rests on titles, abstracts and metadata, plus my own knowledge of the conformal literature. Where I describe the content of a paper beyond its abstract, I say so and flag it for the authors to check.
- **About 40 queries.** Topics:
  - conformal prediction with genomic prediction or genomic selection, plant breeding, crop yield (maize, soybean), G×E, multi-environment trials and animal breeding;
  - Genomes to Fields and uncertainty;
  - clustered and hierarchical conformal prediction, and group-level coverage with high probability;
  - training-conditional, PAC and meta-learning conformal prediction;
  - federated quantile-of-quantiles conformal prediction;
  - multi-source conformal prediction;
  - leave-one-site-out conformal prediction;
  - parametric tolerance intervals in random-effects and mixed models;
  - sparse testing and a few observations from a new group.

**Bottom line on the core question.** I found **no** prior paper that applies environment-level (group-level) conformal calibration to genomic or G×E predictors on real multi-environment trial data, or that compares such intervals with REML mixed-model standard errors of prediction. The application is new as far as I can establish. Nothing here is FATAL on novelty.

However, four of the six contributions are presented as more original than they are:
- the "tolerance" guarantee (ii);
- its label as "training-conditional";
- the check-informed intervals (iv);
- the framing of the empirical message, "average coverage is a weak check".

The most important omission is a plant-breeding conformal paper in the **target journal**, published four days ago (Kumar et al. 2026, FPS). It already reports that split-conformal genomic-selection intervals under-cover in an unseen environment and are repaired by calibrating on lines phenotyped there.

## 1. Claim-by-claim check of the novelty statements

| # | Claim (location) | Verdict | Evidence |
|---|---|---|---|
| C1 | "it is unknown whether standard intervals reach their nominal coverage in such environments" (Abstract, sentence 1) | **Overstated.** | Kumar, Bharteey and Swami (2026), *Front. Plant Sci.*, doi 10.3389/fpls.2026.2021142, published 2026-11-30: GBLUP and conformal genomic-selection intervals; "Coverage ... fell to about 0.73 in an unseen environment, and was restored by calibrating on lines phenotyped there". The data are simulated sesame panels, but the question is the same. |
| C2 | "Their coverage for environments that were left out of model fitting is, to our knowledge, not evaluated in the plant-breeding literature" (Intro, paragraph 2) | **No longer true** (see C1). It holds only for model-based SEPs on *real* MET data. | Same as C1. Must be reworded and the paper cited. |
| C3 | "the authors of a recent G×E study for untested rye environments named ... jackknife+ and conformal inference as an open need" (Intro, paragraph 2) | **Not verifiable by me.** | Europe PMC and the publisher were blocked. The authors' search log records a full-text scan of PMC13372854. The claim is acceptable if quoted accurately. |
| C4 | "In agriculture it has been applied to crop decision support and to nitrogen prescriptions" (Intro, paragraph 3) | **Incomplete, and it hides the closest agricultural work.** | Missing works: Melki et al. 2023 (ICCVW, 10.1109/iccvw60793.2023.00068), group-conditional conformal prediction across pedo-climatic groups in agriculture, already in the authors' own novelty map; Taremwa et al. 2026 (*Discover AI*, 10.1007/s44163-026-01350-9), conformal maize-yield intervals under leave-one-year-out with zone-specific widths; Prakash and Manoharan 2026 (Research Square, 10.21203/rs.3.rs-11734497/v1), conformalized quantile regression (CQR) potato yield with 0.83–0.88 coverage at 0.90 under climatic non-stationarity, also in the authors' map; Hussain 2026 (Zenodo, 10.5281/zenodo.24138898), crop-yield conformal intervals covering 0.75 at 0.90 under temporal shift (not peer reviewed); Kumar et al. 2026 (C1). |
| C5 | "These applications, like the standard form of conformal prediction, treat individual observations as exchangeable" (Intro, paragraph 3) | **False for Melki et al. 2023.** | That paper is group-conditional. |
| C6 | Treating groups as the exchangeable units is the remedy (Dunn 2023; Duchi 2024; Lee 2026) (Intro, paragraph 3) | **Correct and fairly attributed.** | E-SCP is Dunn et al.'s CDF pooling, as the code docstring itself says. Lee et al.'s hierarchical conformal prediction (HCP) and hierarchical jackknife+ cover E-SCP and E-CVplus. See R02-6. |
| C7 | A tolerance-type, training-conditional guarantee "that has not been applied at the environment level" (Intro, paragraph 3) | **False, and the guarantee is mislabelled.** | See R02-1 and R02-2. Prior environment- or task-level guarantees of the form "with probability ≥ 1 − δ the new group is covered at ≥ 1 − α": Park, Dobriban, Lee and Bastani 2022 (*PAC Prediction Sets for Meta-Learning*, NeurIPS, 10.52202/068431-2748; the abstract says "the PAC guarantee holds with high probability over future tasks"); Duchi et al. (*Stat. Sci.* 2025, "two types of coverage" for new environments); Lee et al. ("second-moment coverage ... better control of conditional miscoverage rates" per group); Fisch et al. 2021 (ICML, conformal prediction over exchangeable tasks). E-TOL itself is ordinary split conformal applied to the group score T_j. |
| C8 | "None of these group-level methods has been tested on multi-environment trial data, with genomic predictors, or against mixed-model standard errors" (Intro, paragraph 3) | **Holds as far as I can find.** | No counter-example in OpenAlex or Crossref. Prior applications are in other domains: Duchi et al. (neurochemical sensing, species classification), Mallick et al. (American Community Survey), ProtCOVER (protein families), Allohibi 2026 (economies), Jeon et al. 2026 (solar stations). Should be stated "to our knowledge" with the search date. |
| C9 | "How a distribution-free method should use them [a few observed entries] ... is unknown" (Intro, paragraph 4) | **Overstated.** | See R02-5. Prior work: Duchi et al. 2025 (resizing "using limited information from the test environment"); Park et al. 2022 (prediction sets "adapted to new tasks with only a few training examples", with a PAC guarantee); Fisch et al. 2021 (few-shot target); Mallick et al. 2026 (GHCP, cited); Kumar et al. 2026 (calibrating on lines phenotyped in the unseen environment); Jeon et al. 2026 (local calibration at new sites). |
| C10 | Contribution (ii): "environment-level conformal calibration ... including a tolerance construction that gives a finite-sample guarantee" (Intro, last paragraph) | **Reads as a methodological contribution; it is an application.** | The two-line proof in Methods §2.4 is the standard split-conformal rank argument on group scores. |
| C11 | Contribution (iii), enviromic weighting | **Novel as an agricultural instantiation; modest as a method.** | The design is close to group-weighted conformal prediction (Bhattacharyya and Barber, cited) and to ProtCOVER (Fahmy et al. 2026, bioRxiv 10.64898/2026.11.13.766406: group-as-unit plus descriptor density-ratio weighting, pre-registered). ProtCOVER is in the authors' map but not cited. The result is null, which is honest and worth reporting. |
| C12 | "Average coverage is therefore a weak check ... an interval can be right on average and still be too narrow for many of the individual trials" (Discussion, paragraph 2) | **Correct, but already shown elsewhere and presented as if new.** | Jeon et al. 2026 (*Sci. Rep.*, 10.1038/s41598-026-81888-x): pooled-donor calibration "near-nominal on average but not per station". Allohibi 2026 (*Mathematics*, 10.3390/math14214055): pooled calibration covers 0.794, weighted by country, at 90%. ProtCOVER: family-weighted coverage 0.823–0.873 at 0.90. |
| C13 | "only the tolerance construction gives a calibrated answer" (Discussion §4.1, end) | **Unsupported.** | Parametric tolerance intervals for random-effects and mixed models answer the same question and are not compared: Sharma and Mathew 2012 (*JASA*, 10.1080/01621459.2011.640592); Francq et al. 2019 (*Stat. Med.*, 10.1002/sim.8386); Liao, Lin and Iyer; Krishnamoorthy and Mathew. Lee et al.'s second-moment HCP also answers it. On the G2F test year, E-TOL also missed its own target (84% and 74%, against 90%). See R02-4. |
| C14 | Title, abstract, keywords | **Acceptable.** | No "first" or "novel" wording, which satisfies checklist item A1. The word "tolerance" should be changed or justified (R02-2). |

## 2. FATAL issues

None. I found no paper that already did environment-level conformal calibration for genomic or G×E prediction on real MET data.

## 3. MAJOR issues

### R02-1 (MAJOR): the environment-level "tolerance" guarantee is claimed as not previously applied at the group level, but it is the standard split-conformal argument on group-level scores, and group- or task-level high-probability guarantees exist

**Location:**
- Intro, paragraph 3 ("a training-conditional or tolerance-type guarantee ... that has not been applied at the environment level");
- contribution (ii);
- Methods §2.4, "Per-environment tolerance guarantee".

**Evidence:**
- `src/gxecp/conformal.py:11-14, 54-57`: E-TOL takes T_j, the ⌈(1 − α)n_j⌉-th smallest residual of environment j, and returns the ⌈(1 − δ)(m + 1)⌉-th smallest T_j. This is ordinary split conformal prediction at level δ with the group score T_j.
- Prior work giving "with high probability over a new group or task, within-group coverage ≥ 1 − α":
  - **Park, Dobriban, Lee and Bastani (2022), PAC Prediction Sets for Meta-Learning** (NeurIPS; 10.52202/068431-2748). The abstract says the PAC guarantee "holds with high probability over future tasks". From my knowledge of the paper, the construction computes a within-task threshold for each calibration task and then a quantile across tasks. This is E-TOL with an extra PAC layer.
  - **Duchi, Gupta, Jiang and Sur (Stat. Sci. 2025; 10.1214/24-STS973)**, "two types of coverage suitable for ... multiple environments". The second type, as I recall, concerns coverage of several test points within a new environment. The manuscript cites this paper only as a generic grouped-data reference.
  - **Lee, Barber and Willett (2026)**, "second-moment coverage ... to provide better control of conditional miscoverage rates". This guarantee bounds the probability that a group is under-covered and is the closest published competitor to E-TOL.
  - **Fisch et al. (2021, ICML; 10.48550/arxiv.2102.08898)**, conformal prediction over exchangeable auxiliary tasks.
  - **Humbert et al. (2024; 10.48550/arxiv.2405.12567)**, quantile-of-quantiles estimators with training-conditional guarantees across agents. This is the same order-statistic structure.

**Why it matters:**
- A conformal-prediction specialist reviewer will read contribution (ii) as claiming a method that is a direct instance of known constructions. This is pattern A1 in `real_reviewer_patterns.md`, seen in 5 of 23 real reviews.
- The paper's most distinctive selling point is per-environment protection, and it currently rests on a priority claim that is not true.

**Fix:**
- Delete "that has not been applied at the environment level".
- State that E-TOL is split conformal applied to per-environment (1 − α) quantile scores, an instance of the group- or task-level guarantees of Park et al. 2022, Duchi et al. 2025 and Lee et al. 2026.
- Cite all five works above, and say explicitly how E-TOL relates to second-moment HCP and to meta-PAC sets.
- Recast contribution (ii) as "the first evaluation of group-level per-environment guarantees on MET data with genomic predictors". As far as I can find, that claim is true.

**New experiment:** No.

### R02-2 (MAJOR): the guarantee is mislabelled as "training-conditional" and "tolerance"

**Location:** Abstract ("tolerance construction"), Intro paragraph 3 (cites Vovk 2013, Park et al. 2020 and Bian and Barber 2023 as the guarantee type), Methods §2.4, and the method names E-TOL and E-TOL-CV.

**Evidence:** The proved statement is P(T_new ≤ threshold) ≥ 1 − δ, with the probability taken *jointly* over the calibration environments and the new environment. That is a **marginal** guarantee on the group-level coverage event:
- It is not training-conditional, which would require "with probability ≥ 1 − δ' over the calibration set, P(new environment covered | calibration) ≥ 1 − δ" (Vovk 2013; Bian and Barber 2023; Park et al. 2020).
- It is not a Wilks or β-content tolerance interval, which is also conditional on the sample.

The probability that a given calibrated threshold protects a fraction 1 − δ of future environments is Beta-distributed around 1 − δ. With m = 19 or fewer calibration environments it is well below 1 − δ with substantial probability.

**Why it matters:**
- Breeders will read "tolerance" in its standard statistical sense, as a statement about *this* calibrated interval, and over-trust it.
- The cited references describe a stronger property than the one proved.
- It also blurs the comparison with parametric tolerance intervals (R02-4).

**Fix:** Either:
- rename the property to something like "group-level coverage probability" or "(α, δ) environment-level coverage", drop "training-conditional", and add one sentence that the guarantee is marginal over calibration draws; or
- additionally implement a genuine training-conditional version, using a binomial order statistic as in Vovk 2013 and Park et al. 2020/2022 (a few lines of code), and report it.

**New experiment:** Optional. The binomial-order-statistic variant is cheap and reuses the existing T_j.

### R02-3 (MAJOR): conformal genomic-selection prior art in the target journal is missing, and Intro sentences it falsifies must change

**Location:** Abstract sentence 1, Intro paragraphs 2 and 3, Discussion.

**Evidence:** Kumar, Bharteey and Swami (2026), "Calibrated genomic selection: split-conformal prediction intervals for deep and linear genomic prediction in simulated sesame panels", *Frontiers in Plant Science*, 10.3389/fpls.2026.2021142, published 2026-11-30. From the abstract:
- GBLUP intervals were calibrated (0.901 coverage at 0.90).
- Split conformal restored coverage for deep models.
- Coverage "fell to about 0.73 in an unseen environment, and was restored by calibrating on lines phenotyped there".
- Conformal p-values were used for selection.

This anticipates, in simulation and with row-level calibration:
- the qualitative finding (i), under-coverage in a new environment;
- the idea behind (iv), using phenotyped lines from the new environment;
- the selection-rule analysis in §3.8.

The authors' literature search ended on 2026-11-29 (`literature/search_log.csv`), one day before this paper appeared.

**Why it matters:**
- The handling editor and FPS reviewers will know a paper in their own journal from the same month.
- C1 and C2 as written are no longer true.

**Fix:**
- Cite it in the Introduction and position the present work against it: real MET data, environment as the unit, comparison with REML SEP, the per-environment rate, and a forward-year test.
- Reword the first Abstract sentence and C2 accordingly. One option for C2: "…not evaluated on real multi-environment trials".
- In §4.3, state that Kumar et al. repaired coverage by local calibration, and compare.

**New experiment:** No.

### R02-4 (MAJOR): the per-environment advantage of E-TOL is established only against competitors that target marginal coverage; the existing tolerance-type competitors are missing

**Location:** §3.2, §3.5, §4.1 ("only the tolerance construction gives a calibrated answer"), §4.5, Table 1.

**Evidence:**
- Every comparator targets *marginal* coverage: LMM-SEP, Param2L, BayesRidge, the R-* methods and E-CVplus.
- It is therefore expected by construction that a method targeting P(env coverage ≥ 0.9) ≥ 0.9 has a higher "share of environments ≥ 0.90" and wider intervals.
- The paper's main positive conclusion, a higher per-environment rate at a width cost, is close to a tautology unless E-TOL is compared with other methods that target the same quantity:
  - (a) **Model-based tolerance intervals from the same REML fit.** For a new environment, an interval covering a fraction 1 − α of plots with probability 1 − δ follows from the fitted σ²_ENV, PEV and σ²_e. Simple approximate forms exist, and so do the classical one-way and mixed-model tolerance intervals (Sharma and Mathew 2012, JASA; Francq et al. 2019, Stat. Med.; Liao, Lin and Iyer 2005; Krishnamoorthy and Mathew's monograph).
  - (b) **Lee et al.'s second-moment HCP**, from the paper already cited.
  - (c) Optionally, **Dunn et al.'s repeated-subsampling method.**
- Without (a), the statement "the model-based standard error ... does not protect individual environments" compares a prediction interval with a tolerance-type interval, which is an unfair contrast. The real-reviewer pattern list asks for this kind of matched baseline (pattern list item "Gaussian interval with an added G×E variance component").

**Why it matters:**
- This is the central comparison for a plant-breeding readership. If a two-line mixed-model tolerance interval matches E-TOL's per-environment rate at a similar width, the practical case for the conformal layer reduces to robustness to misspecification.
- That would be a different and more modest paper.

**Fix:**
- Add LMM-TOL (a mixed-model tolerance interval at the same α and δ, on the same centre) and second-moment HCP to the Amendment 2 comparison. Report them on development CV, the G2F test year and SoyNAM.
- Soften §4.1 and §4.5 to "among the methods compared".

**New experiment:** Yes, but cheap. Both baselines reuse the existing fitted models and out-of-fold residuals. Label it as a post hoc amendment.

### R02-5 (MAJOR): the check-informed intervals (contribution iv) are positioned against GHCP only; the closest prior constructions are omitted and "unknown" is overstated

**Location:** Intro paragraph 4 ("How a distribution-free method should use them ... is unknown"), Methods "Check-informed intervals (Amendment 1)", §4.3.

**Evidence:** Several prior works use a few labelled points from the new group within a distribution-free framework:
- **Duchi et al. 2025:** "a novel resizing method ... reduces prediction set sizes using limited information from the test environment".
- **Park et al. 2022:** PAC prediction sets "adapted to new tasks with only a few training examples". As I recall, they apply the same adaptation-set sampling to the calibration tasks, which is the same device as the manuscript's "identical reveal in every calibration environment"; the authors should check this.
- **Fisch et al. 2021**, few-shot conformal prediction.
- **Mallick et al. 2026**, cited.
- **Kumar et al. 2026**, local calibration with phenotyped lines.
- **Jeon et al. 2026** (Sci. Rep.), local calibration after k days at new stations.

In plant breeding, the "same reveal applied to all calibration environments" idea is also the natural conformal counterpart of sparse-testing BLUP (Jarquín et al. 2020, cited).

**Why it matters:** As written, the contribution claims to answer an open question that the conformal literature has already answered in general form.

**Fix:**
- Replace "is unknown" with a sentence that cites Duchi et al., Park et al. 2022, Fisch et al. and Kumar et al.
- State that CHK-E-TOL is the instance of these ideas suited to trials with check entries.
- Ideally, add Duchi et al.'s resizing or GHCP as a comparator in §3.6. GHCP is the paper's own named competitor, yet it is not run.

**New experiment:** Recommended (GHCP or resizing at k = 5). Not strictly required if the claim is reworded.

## 4. MODERATE issues

- **R02-6 (MODERATE): environment-level methods are not attributed one by one.**
  - E-SCP is Dunn et al.'s CDF pooling (the code docstring says so; the Methods text does not).
  - E-CVplus is in substance Lee et al.'s hierarchical jackknife+/CV+.
  - The Methods text says E-CVplus "applies the same environment-balanced weighting to CV+" with no source.
  - Fix: add a "source" column to Table 1 and attribute each method in §2.4. No experiment.
- **R02-7 (MODERATE): earlier evidence of the same phenomenon in other domains is not cited.**
  - The phenomenon: pooled conformal prediction is near-nominal on average but under-covers per group, and group-level calibration restores coverage at a width cost.
  - Uncited cross-domain and agricultural evidence: Allohibi 2026, Jeon et al. 2026, ProtCOVER 2026, Shahbazi et al. 2026 (Sci. Rep., 10.1038/s41598-026-37450-w), Melki et al. 2023, Prakash and Manoharan 2026, Hussain 2026, Taremwa et al. 2026.
  - Several of these are listed in the authors' own `novelty_map.md` (risk item 3) but were left out of the manuscript.
  - Fix: one paragraph in the Introduction or Discussion that presents the plant-breeding result as a confirmation in a new domain, with the magnitudes, the comparison with REML SEP and the year shift as the domain-specific additions. No experiment.
- **R02-8 (MODERATE): the empirical evidence is thin for the scale of the claims.**
  - The per-environment claims rest on 19 G2F test environments and 18 SoyNAM environments, with Clopper–Pearson intervals of about 40 points. Several pre-registered per-environment tests are inconclusive (§3.2).
  - Since the methods are not new (R02-1, R02-5, R02-6), the paper's value is its empirical evidence. The authors' own novelty plan named G2F 2014–2023 (about 272 environments) and separate leave-location-out and leave-year-out splits as the test bed, and the delivered study uses 2014–2017 only.
  - Fix: add later G2F seasons (public; Lima et al. 2023 and Chen et al. 2026, both cited), at least as a secondary forward test, or argue explicitly why not. **New experiment:** yes.
- **R02-9 (MODERATE): the enviromic-weighting contribution (iii) needs positioning.**
  - It should be positioned against ProtCOVER's descriptor density-ratio weighting and against group-weighted conformal prediction (cited).
  - The null result is informative, but the text should say this is a domain test of an existing weighting idea, not a new weighting method. No experiment.

## 5. MINOR issues (at most 10)

1. Duchi et al. is cited as a 2024 arXiv preprint. It is published: *Statistical Science* (2025), doi 10.1214/24-STS973. Update the reference and its in-text year.
2. The Lee et al. reference gives "Barber, R."; it should be "Barber, R. F.". The DOI-only page field "3786352" should be checked against the journal's volume and article number.
3. Park et al. 2020 (PAC confidence sets) is cited, but Park et al. 2022 (meta-learning PAC sets) is the relevant one; cite both.
4. The search date and databases behind each "to our knowledge" statement should be given, for example in a Supplementary note. The authors' search ended on 2026-11-29 and missed papers from 26–30 November 2026.
5. Intro paragraph 3 groups Vovk 2013, Park 2020 and Bian and Barber 2023 with group-level methods. Separate row-level training-conditional results from group-level ones.
6. The ProbStab (Shiri 2026) sentence says "without a coverage guarantee". Add whether its coverage in new environments was evaluated, since this matters for C2.
7. I could not verify the Eckhoff et al. (2026) "open need" statement because the full text was blocked. Please quote it verbatim with a page or section reference.
8. `manuscript/build/manuscript.md` line 131 still contains `<!-- TODO: SoyNAM α/δ sensitivity (sens_soynam) -->`. It does not appear in the PDF, but the analysis it refers to is missing.

## 6. Why there are fewer MAJOR and MODERATE issues than in a full review

This review covers novelty and prior art only, as instructed. I did not re-audit the statistics, code or data beyond confirming what E-TOL computes. The nine MAJOR and MODERATE issues above are all positioning or attribution problems, plus two comparator gaps that follow directly from the prior art (R02-4, R02-5).

## 7. Scores (1–10) and recommendation

| Criterion | Score | Comment |
|---|---|---|
| Novelty | 4 | The application to real MET data with genomic predictors and REML SEP is new. The methods (E-SCP, E-CVplus, E-TOL, CHK) are instances of published constructions, and the main empirical message has been shown in other domains and, in simulation, in plant breeding (Kumar et al. 2026). |
| Rigour | 5 | Pre-registration is a strength. The headline per-environment comparison lacks matched tolerance-type competitors (R02-4). |
| Statistics | 6 | Environment-level inference and Clopper–Pearson intervals are appropriate. The guarantee is mislabelled (R02-2). |
| Reproducibility | 7 | Not audited in depth. The code matches the stated E-TOL definition. |
| Clarity | 6 | Clear writing. The novelty statements are stronger than the evidence supports. |
| Journal fit | 7 | A good fit for FPS Technical Advances, provided it is positioned against Kumar et al. 2026 in the same journal. |

**Recommendation: Major revision.**

There is no prior work that makes the paper redundant, so it is not a reject on novelty. But contributions (ii) and (iv) must be recast as applications of known group- and task-level conformal guarantees. Kumar et al. 2026 and the group- and meta-level PAC literature must be cited and discussed. A mixed-model tolerance interval and Lee et al.'s second-moment HCP must be added as comparators before the "only the tolerance construction" conclusion can stand.
