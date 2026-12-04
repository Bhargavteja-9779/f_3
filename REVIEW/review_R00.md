# Review R00 — Chief Editor desk check (Frontiers in Plant Science)

Role: R0, Chief Editor desk check (scope, article type, limits, mandatory statements, ethics, data availability, AI statement, overlap risk, whether the work is sound enough to send out). Group A.

## Summary of the paper's claim
The manuscript evaluates prediction intervals for grain yield of genotypes in untested environments (CV0) using G2F maize (84 environments, locked 2017 test year) and SoyNAM soybean (18 environments, leave-one-environment-out). It claims that row-level conformal intervals and mixed-model standard errors under-cover individual new environments, and that environment-level conformal calibration with a tolerance construction (E-TOL / E-TOL-CV) raises the share of environments covered at 90%, with check-informed variants narrowing the intervals and enviromic weighting not helping. It concludes that intervals for untested environments should be calibrated across environments.

## Formal checks (Frontiers Original Research, Technical Advances in Plant Science / Plant Breeding)
| Item | Requirement | Manuscript | Status |
|---|---|---|---|
| Article type | Original Research (or Methods) | Original Research implied; specialty section not chosen (AUTHOR_VERIFICATION_CHECKLIST.md l.12) | open |
| Main text | <= 12,000 words | 8,243 (PDF p.1) | OK |
| Abstract | <= 350 words | ~310 words | OK |
| Figures + tables | <= 15 | 6 + 2 | OK |
| Running title | <= 5 words | 5 words | OK |
| Authors, affiliations, corresponding author | mandatory | "[AUTHOR NAMES AND AFFILIATIONS TO BE ADDED BY THE AUTHORS]" | MISSING |
| Author contributions (CRediT) | mandatory | placeholder "[AUTHOR NAME]... [To be completed]" | MISSING |
| Funding statement | mandatory | "[To be completed by the authors.]" | MISSING |
| Conflict of interest | mandatory | present | OK |
| Ethics statement | mandatory | present, appropriate (public plant data) | OK |
| Data availability statement | mandatory | data sources given; code/results "[REPOSITORY URL AND ZENODO DOI TO BE ADDED]" | INCOMPLETE |
| Generative AI statement | mandatory disclosure | present and specific (tool, model, uses) | OK in form; see R00-4 |
| Contribution-to-the-field statement (200 words, submission form) | mandatory at submission | not drafted (checklist l.12) | MISSING |

## Issues

**R00-1 — FATAL — Front matter, Statements (PDF l.4, 678–683, 668–674).**
Evidence: authors/affiliations, author contributions, funding, and the code repository/DOI are all placeholders.
Why it matters: Frontiers cannot assign a handling editor or check conflicts of interest without authors, and the paper's reproducibility claim ("Code, split files and all results are openly available", l.114–115) cannot be checked without a repository link. This alone requires a desk return.
Fix: complete all author metadata, CRediT roles, funding, and deposit code+results with a Zenodo DOI cited in the Data Availability Statement.
New experiment: no.

**R00-2 — FATAL — Validity of the central contribution (Sections 2.3, 3.1–3.5; Table 2).**
Evidence: the point predictors have no skill for absolute yield in untested environments, so the "genomic G×E" intervals are in practice intervals of the marginal yield distribution.
- G2F test year: a constant predictor (mean of 2014–2016 yields) gives RMSE 44.2 (my computation from data/processed/g2f.npz). That is better than the primary reaction-norm ridge (55.3) and the main-effects ridge (61.1), and equal to the REML mixed model (44.3); results/point_summary.json. LightGBM (41.8) is only 5% better.
- SoyNAM: the constant leave-one-environment-out predictor gives RMSE 1140, against 1108 for both ridge models and 1215 for the mixed model, which is worse than the constant. Within-environment r = 0.08–0.10 (manuscript l.393–394).
- REML variance components on the G2F test fit: σ²_G ≈ 2.5 and σ²_GE ≈ 2.7, against σ²_ENV ≈ 985 and σ²_e ≈ 579 (results/point_accuracy.csv, columns vc_*).
- Genotype- and EC-free baselines that I computed reproduce the headline numbers:
  - (a) A 5–95% quantile interval of the training yields: on G2F it covers 0.879 on average, reaches 90% in 58% of environments and is 142 wide, essentially the same as LMM-SEP (0.881 / 68% / 139.7). On SoyNAM it covers 0.887 and reaches 90% in 56% of environments at width 3510, the same as R-CVplus (0.867 / 56% / 3462).
  - (b) The paper's own tolerance rule applied to |y − training median|, with no model at all: on G2F it reaches 90% in 95% of environments (min 0.86) at width 188, better than E-TOL (84% / 175) and E-TOL-CV (74% / 170). On SoyNAM it reaches 94% at width 4668, against E-TOL-CV's 94% at width 4810.
Why it matters: the claimed contribution "environment-level conformal calibration for genomic G×E predictors" (l.103–106) cannot be distinguished from a trivial no-model interval. The paper's message reduces to "the environment offset dominates the error", which is already known (l.39–42). A reviewer would find this within an hour; the editor should not send it out until it is addressed.
Fix: add a null predictor (training mean, or EC-only) and the naive marginal-quantile and naive tolerance intervals as pre-specified reference baselines in Table 2 and Figures 2–4. Report the skill of each predictor relative to the constant. Either show that genomic information measurably improves interval width or per-environment coverage at equal validity, or reframe the paper as being about environment-offset uncertainty, not genomic prediction. Consider making centred yield, where genotypes matter, the primary target.
New experiment: yes (cheap).

**R00-3 — MAJOR — Data, units (Section 2.1.1; Table 2 caption; Fig. 4 axis; data/DATASETS.md l.13–15).**
Evidence: the G2F trait is `Ismean.x`, "Unit not stated in the record ... matches bushels per acre — UNVERIFIED". The manuscript reports widths as "yield units" (abstract), "trait units" (Fig. 4) and "units" (l.560). AUTHOR_VERIFICATION_CHECKLIST.md l.9 is unticked.
Why it matters: a plant science journal cannot publish yield intervals in an unknown unit. Readers cannot judge whether 170 units of width is useful.
Fix: confirm the unit against the G2F documentation or Sarzaeim et al. (2022), convert to Mg ha⁻¹ throughout, and state the conversion.
New experiment: no.

**R00-4 — MAJOR — Accountability and the AI-use statement (l.690–695; manuscript/AUTHOR_VERIFICATION_CHECKLIST.md).**
Evidence: the AI statement says AI wrote the code, ran the experiments, screened the literature and drafted the text, and that "the authors checked the code, the analyses, the cited sources and the full text". Every item of the author verification checklist is unticked, including l.3: "Read the full manuscript and agree with every claim". Five references were verified "only via web-search summaries" (l.15), and some reference metadata are flagged "check" (l.18).
Why it matters: under Frontiers' policy the human authors must take responsibility. As submitted, the AI statement asserts verification that has not happened.
Fix: complete the checklist, resolve every flagged reference, and make the AI statement factually accurate at the time of submission.
New experiment: no.

**R00-5 — MODERATE — Pre-registration and "frozen code" claim (Section 2.2, l.157–160; results/test_access_log.csv).**
Evidence: the confirmatory SoyNAM release (`release_soynam_loeo`) was accessed 23 times between 2026-12-01 and 2026-12-03, at 23 different commits, all labelled "prereg-v1_release_run_frozen_code". `src/gxecp/models.py` changed between these runs (`git diff eb31e20 9716cae -- src/gxecp/models.py`: new ridge tuning path, thread setting). The SoyNAM reveal experiment was accessed another 20 times. The main text says only "63 logged accesses in total, including attempts that stopped".
Why it matters: repeated access to a confirmatory set while the code changes undermines the "locked/frozen" claim, even if the changes were meant to be numerically neutral.
Fix: state in Methods how many complete SoyNAM release runs were produced, which one is reported, and what changed between commits. Demonstrate (e.g., in a supplementary table) that the reported metrics are identical across complete runs.
New experiment: no (re-run comparison only).

**R00-6 — MODERATE — Novelty versus scope (Introduction l.77–85, 101–115; Section 2.4).**
Evidence: environment-level conformal calibration applies Dunn et al. (2023) and Lee et al. (2026) directly. E-TOL is the standard PAC/training-conditional order statistic (Vovk 2013; Park et al. 2020) applied to per-group quantiles. The check-informed construction addresses the same problem as Mallick et al. (2026), which could not be verified (arXiv API unreachable). The claims "has not been applied at the environment level" (l.82–83) and "to our knowledge ... has not been described" (l.622–624) are strong.
Why it matters: Technical Advances accepts applied methods papers, but the contribution is an application and benchmark, not a new method. The framing should say so.
Fix: reframe the contributions as an application and benchmark, and temper the priority claims.
New experiment: no.

## Minor (one line each)
- R00-7 MINOR: the 200-word contribution-to-the-field statement and the choice of specialty section are outstanding.
- R00-8 MINOR: the checklist mentions sibling projects (f_1, f_2, f_4) and possible overlap; authors must declare related or concurrent submissions in the cover letter. I could not check this (no siblings accessible).
- R00-9 MINOR: Data availability should give the NASA POWER coordinates/access date and the exact G2F files used (`YP1P2.csv`, `Wall.csv`, `X.csv`).
- R00-10 MINOR: the PDF is not on the Frontiers template (checklist l.19).

## Fewer than 5 MAJOR+MODERATE?
There are 4 MAJOR+MODERATE (R00-3 to R00-6) plus 2 FATAL. The desk role covers formal compliance and gross validity; the remaining scientific issues are left to the specialist referees. Word, figure and abstract limits are all within Frontiers limits, and the ethics and COI statements are adequate.

## Scores (1–10)
Novelty 4; Rigour 4; Statistics 6; Reproducibility 5 (strong pipeline, but no public link yet); Clarity 6; Journal fit 7.

## Recommendation
**Reject (desk return)**: mandatory items are missing (R00-1), and the central validity concern (R00-2) should be resolved before external review.
