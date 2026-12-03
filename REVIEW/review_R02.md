# Review R02: Novelty and prior art

Reviewer group: B. Role: R2, novelty and prior art.

**Search done (2026-12-03):**
- Web searches:
  - conformal prediction in genomic prediction / plant breeding;
  - conformal for G×E / multi-environment trials / leave-one-environment-out;
  - hierarchical and group conformal;
  - per-group (α, δ) / PAC / tolerance guarantees;
  - few-shot / meta-learning conformal.
- Repository files also checked: literature/novelty_map.md and literature/matrix.csv. These are not on the forbidden list, and they show what the authors already knew.
- Several publisher hosts (frontiersin.org, arxiv.org) were not reachable from this session. Items marked UNVERIFIED below could not be opened, only located through search snippets or the authors' own literature matrix.

## Summary of the paper's claim
Conformal intervals that treat plots as exchangeable, and mixed-model SEPs, fail for untested environments. Calibrating with environments as the exchangeable unit fixes the average coverage. A "tolerance" construction gives a finite-sample per-environment guarantee. The paper lists six contributions:
1. an empirical demonstration;
2. environment-level conformal calibration for genomic G×E predictors with a tolerance construction;
3. enviromic weighting/normalisation;
4. check-informed intervals;
5. a comparison with the mixed model at the same centre;
6. sensitivity analyses.

## Claim-by-claim novelty check (Introduction)

| Claim | Verdict | Closest prior work |
|---|---|---|
| (Intro ¶2) Coverage of model-based intervals for left-out environments "not evaluated in the plant-breeding literature" | Plausible, not refuted; soften to "rarely" | No counter-example found. Buntaran et al. (2021) and Ramakers et al. (2026) give SEPs for new environments; check whether either reports empirical coverage. |
| (Intro ¶3) Row-level CP under-covers new groups | Known in theory and in other applied domains | Dunn, Wasserman & Ramdas (2023, JASA); Lee, Barber & Willett (2026, ACM JDS); Duchi et al. (2024, arXiv 2403.16336); cluster-held-out applications (see R02-4) |
| (Intro ¶3) Per-environment tolerance guarantee "has not been applied at the environment level" | **Not supported** | Duchi et al. (2024) define (α, δ)-coverage for a new environment and give multi-environment split/jackknife methods; Park, Dobriban, Lee & Bastani (2022, NeurIPS) give PAC prediction sets with per-task guarantees (R02-1) |
| (Intro ¶3) "None of these group-level methods has been tested on multi-environment trial data, with genomic predictors, or against mixed-model standard errors" | **True as far as I can find; this is the real novelty** | No plant/animal GP application of group-level CP found. A Frontiers in Plant Science 2026 article applying split conformal to genomic prediction in simulated sesame panels (doi 10.3389/fpls.2026.2021142, UNVERIFIED) appears to be row-level and simulated. It must be checked and cited. |
| (iii) Enviromic weighting | Application of known weighted / localized / group-weighted CP; null result | Tibshirani et al. (2019); Guan (2023); Bhattacharyya & Barber (2026); ProtCOVER (descriptor-weighted group CP, see R02-4) |
| (iv) Check-informed intervals; Amendment 3 invariance | Largely anticipated; invariance is elementary | Fisch, Schuster, Jaakkola & Barzilay (2021, ICML); Park et al. (2022); Mallick et al. (2026, cited); Duchi et al. (2024) use of test-environment information (R02-3) |
| (v) Same-centre LMM vs conformal | New as an application; good design | n/a |
| (vi) Sensitivity analyses | Standard | n/a |

## Issues

### R02-1 MAJOR: The claim that a per-environment (tolerance-type) guarantee "has not been applied at the environment level" is incorrect
- **Location:** Introduction ¶3 ("a training-conditional or tolerance-type guarantee … that has not been applied at the environment level"); contribution (ii); Section 2.4.
- **Evidence:**
  - Duchi, Gupta, Jiang & Sur (2024), "Predictive inference in multi-environment scenarios", arXiv:2403.16336 (https://arxiv.org/abs/2403.16336), is cited by the manuscript only as "treat groups as exchangeable units". It explicitly targets an (α, δ)-type coverage: with probability at least 1−δ, coverage within a new environment is at least 1−α. It proposes multi-environment split conformal and jackknife procedures for it. Search snippets and the authors' own literature/novelty_map.md l.69 ("coverage for several test points within a new environment") confirm this.
  - Park, Dobriban, Lee & Bastani (2022), "PAC prediction sets for meta-learning", NeurIPS 35 (https://arxiv.org/abs/2207.02440), gives prediction sets that hold with high probability for each new task (= environment), calibrated across tasks. It is not cited.
  - Lee, Barber & Willett (2026) add second-moment coverage, which also controls environment-conditional miscoverage.
  - The authors' own internal assessment agrees. literature/novelty_map.md l.100: "Our per-environment (1−δ, 1−α) target is therefore a known type of guarantee in general statistics … must not claim a new conformal algorithm". Pre-registration Amendment 3: "environment-level split/CV+/tolerance constructions apply known grouped-conformal results".
- **Why it matters:**
  - A conformal-prediction referee will flag this immediately (pattern A1).
  - The E-TOL construction (conformal quantile of per-environment coverage thresholds T_j) is the natural group-level split-conformal procedure for this target and may be identical to Duchi et al.'s.
- **Exact fix:**
  1. Delete "has not been applied at the environment level".
  2. State that E-TOL is (or is a variant of) the multi-environment split-conformal (α, δ) procedure of Duchi et al. (2024), with a precise statement of any difference.
  3. Cite Park et al. (2022).
  4. Recast contribution (ii) as "first application and evaluation in MET genomic prediction".
- **Needs new experiment:** no.

### R02-2 MAJOR: The guarantee is mis-described: E-TOL is not training-conditional, and E-TOL-CV has no guarantee
- **Location:** Introduction ¶3 (citing Vovk 2013; Park et al. 2020; Bian & Barber 2023 as "training-conditional"); Section 2.4 ("Per-environment tolerance guarantee"); Section 3.2.
- **Evidence:**
  - The proof given (T_new exchangeable with T_1..T_m, so P(T_new ≤ threshold) ≥ 1−δ) yields a probability taken *jointly* over calibration and test environments. It is a marginal statement about an environment-level event, not a training-conditional (PAC) one.
  - Training-conditional validity, in the sense of Vovk (2013) and Bian & Barber (2023), would need a binomial-tail order statistic and a separate confidence level.
  - "Tolerance" in the classical sense (content 1−α at confidence 1−δ over the sample) is also not what is proved.
  - E-TOL-CV takes environment-out-of-fold thresholds but centres the interval on the full-data fit. This is the "naive CV/jackknife" construction, which Barber et al. (2021), already cited, show can fail. The manuscript says it "trades the exact guarantee for more calibration environments", which implies a weaker guarantee. There is none.
  - E-CVplus with equal-environment weights pooled over plots is the CDF-pooling idea of Dunn et al. (2023), whose validity there is asymptotic. Its guarantee should be stated accordingly.
- **Why it matters:** Correctness of the central methodological statements.
- **Exact fix:**
  1. Describe the E-TOL guarantee as marginal (α, δ)-coverage over environments.
  2. Drop "training-conditional" and "tolerance" or define them precisely.
  3. State that E-TOL-CV is heuristic.
  4. Optionally add a CV+-style version (per-fold models, as in jackknife+, which gives ≥ 1−2δ) and/or a PAC version with a binomial order statistic.
- **Needs new experiment:** optional (yes if the PAC/CV+ variants are added).

### R02-3 MAJOR: Check-informed intervals and the "invariance" proposition are anticipated or elementary, and novelty is claimed for them
- **Location:**
  - Section 2.4 (Amendment 1; Amendment 3 proposition).
  - Section 4.3: "To our knowledge, this conversion of a small number of observed entries into robustness against shifts that no training environment shares has not been described".
- **Evidence:**
  - Fisch, Schuster, Jaakkola & Barzilay (2021), "Few-shot conformal prediction with auxiliary tasks", ICML, PMLR 139:3329–3339 (https://proceedings.mlr.press/v139/fisch21a.html), treats tasks as exchangeable units and uses k labelled examples of the new task. That is the same structure as revealing k entries and applying the identical procedure to every calibration task.
  - Park et al. (2022) include an explicit adaptation set from the new task in their per-task guarantee.
  - Mallick et al. (2026), already cited, address a few observations from the new group.
  - Duchi et al. (2024) use test-environment information to resize intervals (per the authors' own literature/novelty_map.md l.69).
  - The invariance proposition says that subtracting the revealed-entry mean residual makes the score invariant to an additive constant. This is a one-line algebraic fact: the same reason the centred-target analysis in Section 3.4 removes the offset.
  - The E15 "simulation" adds the same constant to observed test yields, so it cannot come out differently except through a bug. It is a unit test, not evidence.
  - Amendment 3 records that it was triggered by "benchmark gate (b) failed on novelty" *after* the G2F test-year results were seen. That motivation is not disclosed in the manuscript.
- **Why it matters:**
  - The claim overstates novelty (pattern A1).
  - The undisclosed post hoc motivation weakens the pre-registration narrative.
- **Exact fix:**
  1. Cite Fisch et al. (2021) and Park et al. (2022).
  2. Present the invariance as a remark.
  3. Delete the "to our knowledge … not described" sentence.
  4. Describe E15 as a verification of implementation.
  5. Disclose in the Methods that Amendment 3 was added after the test-year results were seen.
- **Needs new experiment:** no.

### R02-4 MAJOR: Directly relevant applied work on group- and cluster-held-out calibration is missing, including work the authors had found
- **Location:** Introduction ¶3; Discussion.
- **Evidence:** The following are listed in the authors' own literature/matrix.csv or novelty_map.md but do not appear in 10_references.md:
  - **Melki et al. (2023)**, "Group-conditional conformal prediction via quantile regression calibration for crop and weed classification", arXiv:2308.15094. CP in agriculture across pedo-climatic groups.
  - **Prakash & Manoharan (2026)**, physics-guided potato yield forecasting with CQR, Research Square doi:10.21203/rs.3.rs-11734497/v1. Leave-one-site-out and held-out-year coverage of 0.83–0.88 at a 0.90 target under climatic non-stationarity: the same year-shift failure reported here, in crop yield.
  - **Fahmy, Krikun & Alkhateeb (2026)**, ProtCOVER, bioRxiv doi:10.64898/2026.11.13.766406. Group (protein family) as the exchangeable unit plus descriptor-based density-ratio weighting: the same design pattern as environment-level calibration with enviromic weighting. UNVERIFIED: my web search did not locate it.
  - **Allohibi (2026)**, Mathematics, doi:10.3390/math14214055, and **Shahbazi et al. (2026)**, Sci Rep, doi:10.1038/s41598-026-37450-w. Cluster-held-out conformal calibration showing the same pooled-vs-cluster under-coverage. UNVERIFIED by my search.
  - **Ding et al. (2023)**, "Class-conditional conformal prediction with many classes", NeurIPS (clustered conformal). Relevant to calibrating per group with few calibration units.
  - A Frontiers in Plant Science 2026 article applying split-conformal intervals to deep and linear genomic prediction models in simulated sesame panels (https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.2021142/full; UNVERIFIED, host blocked). If it exists, it is the first conformal-GP paper in the target journal and must be cited and contrasted.
- **Why it matters:**
  - Shallow related work is the second most common real-reviewer criticism (pattern A2).
  - The manuscript's framing ("applied to crop decision support and nitrogen prescriptions") understates how much group-level CP already exists in applied, including agricultural, settings.
- **Exact fix:**
  1. Verify and cite these works.
  2. Add a paragraph positioning the paper as the first MET/genomic-prediction evaluation against mixed-model SEPs.
- **Needs new experiment:** no.

### R02-5 MODERATE: Contribution (i) is predictable from known theory; present it as quantification, not discovery
- **Location:** Contribution (i); Discussion ¶1 ("This is not a subtle effect").
- **Evidence:**
  - With the environment offset making up 46% of the out-of-environment MSE (Amendment 1; Section 3.3), the coverage of a row-level interval for a new environment follows almost analytically from the intra-class correlation of residuals.
  - Hierarchical-CP papers (Dunn et al. 2023; Lee et al. 2026) make exactly this point.
- **Exact fix:** Add a short analytic expectation (row-level coverage as a function of the ICC under Gaussian residuals) and show that the observed 0.63 matches it. This turns a "demonstration" into a check of a predictable effect.
- **Needs new experiment:** no.

### R02-6 MODERATE: The enviromic weighting contribution is a domain port with a null result and takes too much space
- **Location:** Contribution (iii); Sections 2.4, 3.3 and 4.2.
- **Evidence:**
  - Weighted CP (Tibshirani 2019), localized CP (Guan 2023) and group-weighted CP (Bhattacharyya & Barber 2026) are applied without modification.
  - Amendment 1 predicted the null result from development data before any release run.
- **Exact fix:**
  1. Keep it as a pre-registered negative result in about one paragraph.
  2. Move the details to the Supplement.
  3. Remove it from the list of headline contributions.
- **Needs new experiment:** no.

## Why fewer than 5 MAJOR+MODERATE is not the case
This role found 6 MAJOR+MODERATE issues, so no explanation is required.

## Scores (1–10)
- Novelty: 3 (methodologically incremental; the application to MET/GP is new)
- Rigour: 5
- Statistics: 5
- Reproducibility: 7
- Clarity: 6
- Journal fit: 7 (an application paper fits Frontiers in Plant Science if framed as such)

## Recommendation
**Major revision.** The paper is publishable as the first rigorous evaluation of group-level conformal intervals for MET genomic prediction, compared against mixed-model SEPs. It is not publishable with its current claims of methodological novelty (tolerance guarantee, check-informed invariance), or without citing Duchi et al. (2024), Park et al. (2022) and Fisch et al. (2021).

## Candidate prior work (full citations)
1. Duchi, J. C., Gupta, S., Jiang, K., Sur, P. (2024). Predictive inference in multi-environment scenarios. arXiv:2403.16336. https://arxiv.org/abs/2403.16336 (cited, but its (α, δ) target is not acknowledged)
2. Park, S., Dobriban, E., Lee, I., Bastani, O. (2022). PAC prediction sets for meta-learning. NeurIPS 35. https://arxiv.org/abs/2207.02440 ; https://papers.nips.cc/paper_files/paper/2022/hash/f7bc3ee2dade037a4d2f9e85f4519370-Abstract-Conference.html (not cited)
3. Fisch, A., Schuster, T., Jaakkola, T., Barzilay, R. (2021). Few-shot conformal prediction with auxiliary tasks. ICML, PMLR 139:3329–3339. https://proceedings.mlr.press/v139/fisch21a.html (not cited)
4. Dunn, R., Wasserman, L., Ramdas, A. (2023). Distribution-free prediction sets for two-layer hierarchical models. JASA 118:2491–2502. https://arxiv.org/abs/1809.07441 (cited)
5. Lee, Y., Barber, R. F., Willett, R. (2026). Distribution-free inference with hierarchical data. ACM J. Data Sci. https://arxiv.org/abs/2306.06342 (cited)
6. Melki, P., et al. (2023). Group-conditional conformal prediction via quantile regression calibration for crop and weed classification. arXiv:2308.15094 (not cited)
7. Prakash & Manoharan (2026). Physics-guided hybrid ML for potato yield forecasting with conformal UQ. Research Square, doi:10.21203/rs.3.rs-11734497/v1 (not cited; from the authors' matrix)
8. Fahmy, Krikun & Alkhateeb (2026). ProtCOVER. bioRxiv, doi:10.64898/2026.11.13.766406 (not cited; UNVERIFIED)
9. Ding, T., et al. (2023). Class-conditional conformal prediction with many classes. NeurIPS 36. https://proceedings.neurips.cc/paper_files/paper/2023/file/cb931eddd563f8d473c355518ce8601c-Paper-Conference.pdf (not cited)
10. Frontiers in Plant Science (2026). Split-conformal prediction intervals for deep and linear genomic prediction (simulated sesame). doi:10.3389/fpls.2026.2021142. https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.2021142/full (UNVERIFIED; must be checked)
11. Allohibi (2026), Mathematics, doi:10.3390/math14214055; Shahbazi et al. (2026), Sci Rep, doi:10.1038/s41598-026-37450-w (not cited; UNVERIFIED)

No paper was found that does environment-level conformal calibration for genomic prediction or MET data, or that compares it against REML SEPs. That application-level novelty stands.
