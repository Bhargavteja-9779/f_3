# Review R12 — Integrity and leakage auditor (group C)

**Role.** R12 checks the integrity of the evaluation:
- the test-access log;
- the timing of the pre-registration and its amendments relative to release runs;
- deviations from the pre-registration;
- seeds;
- citation-verification files;
- the AI-use statement;
- data licences;
- signs of selective reporting.

Under this role, any integrity finding is FATAL.

## Summary of the paper's claim
The paper pre-registered hypotheses, splits and tests for prediction intervals in untested environments (G2F maize 2017 as a locked test year; SoyNAM soybean as an external dataset). It claims that row-level intervals under-cover, that environment-level tolerance calibration protects individual environments, and that a few revealed entries narrow the intervals. It states that the locked data were evaluated "only by release runs of frozen code", that every access is logged, and that all 63 accesses are listed in Supplementary Table S1.

## Leakage check (no leakage found in the code paths inspected)
- **EC standardisation and EC PCA:** src/gxecp/features.py fits the EC scaler and the EC PCA on training environments only.
- **Splits:**
  - Splits are by environment (data/LEAKAGE_AUDIT.md).
  - Shared site-years (2015 MOH1/MOH2, NEH1/NEH4) are grouped.
  - Genotype PCs are fitted on all genotypes. This is label-free and transductive, which is acceptable; it should be stated as such.
- **Seeds:** They match the pre-registration. G2F release uses seeds 0–9 and SoyNAM seeds 0–4, all with a DONE marker (results/runs/*/seed_*/DONE).
- **Code freezing:**
  - Between release-run commits 52d2d5f and a537309, `git diff -- src/ run_all.py` is empty, so the repeated SoyNAM runs used the same method code.
  - The later change to src/gxecp/pipeline_reveal.py (after a537309) only adds the `shifts` loop for E15. With `shifts=None` it reproduces the release computation.

## Issues

### R12-1 — FATAL — The manuscript's statement about test-set access is false: 25 of 63 accesses are not disclosed
- **Location:** Methods 2.2 ("63 logged accesses in total … all are listed in Supplementary Table S1"); Supplementary Table S1 ("38 rows").
- **Evidence:**
  - results/test_access_log.csv has 63 data rows.
  - Supplementary Table S1 lists 38 rows and stops at row 38 (2026-12-02 08:35:29, 21dd5b5, release_soynam_loeo_lmmbase).
  - The 25 later accesses are absent from the Supplement. They comprise:
    - release_soynam_loeo and release_soynam_loeo_reveal rows at 2026-12-02 08:37–20:46 and 2026-12-03 05:30–12:02;
    - release_soynam_loeo_lmmbase at 2026-12-02 15:22;
    - four secondary_sens_soynam rows on 2026-12-03, the last at 14:30.
  - The committed Supplementary_Material.pdf dates from commit 4436829 (2026-12-02 08:36). The manuscript was regenerated later (02acdd8, 2026-12-03 15:50); the Supplement was not.
  - Pre-registration §9 requires E2/E3 to be "run once". The log has 23 rows for release_soynam_loeo, 20 for release_soynam_loeo_reveal and 4 for release_soynam_loeo_lmmbase.
  - Only the two eb31e20 rows (failed, no data loaded) are explained in the pre-registration's Deviations section.
  - Every row has the same reason string ("prereg-v1_release_run_frozen_code"). Nothing records whether a row was a resume, a failed start or a full re-computation, or whether any metric was displayed.
- **Why it matters:**
  - Repeated, undocumented access to the locked test set is the main way selection on the test set can happen.
  - Method code was identical across these commits (see the leakage check above), so method selection looks unlikely. But neither the reader nor the editor can verify that from the manuscript, and the manuscript's explicit claim is untrue.
- **Exact fix:**
  1. Regenerate Table S1 with all 63 rows.
  2. Add columns: outcome (failed before loading / resumed from fold checkpoint / completed); folds computed; whether summary metrics were printed or viewed; `git diff --stat` of src/ against the first release commit.
  3. Add a "Deviations from pre-registration" paragraph stating that the "run once" rule was not met, and why.
  4. Add a build check that the row count in Table S1 equals that of the CSV.
- **Needs new experiment:** no.

### R12-2 — FATAL — Selective reporting: a non-significant pre-registered primary test is omitted, and the Abstract picks the most favourable variants
- **Location:** Results 3.2; Abstract; Supplement.
- **Evidence:**
  - Pre-registration §7 specifies Wilcoxon tests "E-TOL-CV vs LMM-SEP" on per-environment coverage. On the primary locked test (E2, rn_ridge, absolute) the result is HL 0.020, CI −0.008 to 0.067, Holm p = 0.358 (results/statistics.json).
  - That result is reported nowhere. The significant SoyNAM version is reported (Results 3.2).
  - The full test table (tables/table_statistics.md, 192 lines) was computed but is not in the Supplement.
  - The Abstract reports, for each predictor, whichever of the split and CV tolerance variants scored higher:
    - E-TOL 0.842 instead of the primary E-TOL-CV 0.737 for ridge;
    - E-TOL-CV 1.000 instead of E-TOL 0.947 for LightGBM;
    - LMM-E-TOL-CV 0.947 instead of LMM-E-TOL 0.895 for the mixed model.
  - See R03-3 and R03-4.
- **Why it matters:** These are concrete signs that what is reported depends on the outcome, which is precisely what pre-registration exists to prevent.
- **Exact fix:**
  1. Report every pre-registered test in a supplementary table.
  2. Report the pre-registered primary configuration (E-TOL-CV) in the Abstract and Results headline.
  3. Use the same variant across predictors.
  4. Move other variants to clearly labelled secondary sentences.
- **Needs new experiment:** no.

### R12-3 — FATAL — Amendment 3 is presented as "pre-registered" although it was conceived after all locked results were known, to meet a novelty target
- **Location:** Methods 2.4 ("We checked the proposition … in a pre-registered simulation … (E15)"); Results 3.6 last paragraph ("The invariance explains the different behaviour … on the shifted G2F test year"); Discussion 4.3 ("To our knowledge, this conversion … has not been described").
- **Evidence:**
  - experiments/PREREGISTRATION.md, Amendment 3, is dated 2026-12-03 and was committed in 5b4e936 at 2026-12-03T15:37.
  - By then every release run of G2F (2026-11-30) and SoyNAM (2026-12-01 to 2026-12-03) had been logged.
  - Its stated trigger is "benchmark gate (b) failed on novelty (independent score 2 < reference P75 = 3)".
  - Its diagnosis is taken from the locked test: "their per-environment guarantee breaks under a year shift (G2F 2017), while check-informed intervals did not".
  - The manuscript gives neither the date nor the trigger. It does not say the proposition was formulated after the test results were seen.
- **Why it matters:**
  - The simulation itself uses development data only, so it is not leakage.
  - But calling an analysis "pre-registered" when the hypothesis was built to explain already-seen test results, and to raise a novelty score, misrepresents its evidential status. The "explains" language in the Results makes this worse.
- **Exact fix:**
  1. State in Methods that Amendment 3 (date given) was added after all locked-test and SoyNAM results had been seen, motivated by the G2F test-year pattern.
  2. Label the proposition and E15 as post hoc.
  3. Remove "pre-registered" from the description of E15.
  4. Soften "explains" to "is consistent with".
- **Needs new experiment:** no.

### R12-4 — FATAL — The Generative-AI statement asserts human verification that the repository shows has not happened
- **Location:** Generative AI statement ("The authors checked the code, the analyses, the cited sources and the full text, and take full responsibility"); manuscript/AUTHOR_VERIFICATION_CHECKLIST.md.
- **Evidence:**
  - Every checklist item is unchecked ("[ ]"). The open items include:
    - re-running the pipeline;
    - spot-checking 20 references;
    - resolving 5 references "verified only via web-search summaries because doi.org/Crossref were blocked" (gneiting2007, ke2017, duchi2024, song2017, diers2018);
    - confirming the yield unit;
    - confirming the SoyNAM licence;
    - checking the pre-registration and access log against the Methods text.
  - Author names, affiliations and the repository DOI are still placeholders.
- **Why it matters:** A declaration of human verification that has not taken place is a false statement in the manuscript. Frontiers' AI policy relies on that declaration.
- **Exact fix:**
  1. The human authors complete the checklist before submission.
  2. Until then, the statement must not claim that the checks were done.
- **Needs new experiment:** no.

### R12-5 — MODERATE — The timing of Amendment 2 relative to the start of the SoyNAM runs is disclosed only by self-report
- **Location:** Methods 2.4 ("registered, before any SoyNAM result had been computed").
- **Evidence:**
  - SoyNAM release processes were started at 21:25:46 (eb31e20) and 21:26:57 (89b5c3a) (Table S1 rows 4–5).
  - Amendment 2 was committed at 21:34:21 (ec85c43).
  - The amendment itself says the runs "were started minutes before this amendment, none had finished", and the Deviations section says the first process "was stopped before finishing any fold and restarted".
  - The pipeline writes fold checkpoints (fold_k.json), so whether any fold result existed when Amendment 2 was written cannot be checked from the artefacts.
  - Stale fold checkpoints are still present in completed release directories (12 in results/runs/release_soynam_loeo/14dd966be9; 5 in release_soynam_loeo_reveal/079bc0f388), even though the stated design deletes them when a unit completes.
- **Why it matters:**
  - This is probably benign. But the claim "before any SoyNAM result had been computed" cannot be verified.
  - The manuscript does not mention that runs had already started.
- **Exact fix:**
  1. State the overlap explicitly in Methods.
  2. Give the timestamps of the first completed SoyNAM fold file and of the amendment commit.
  3. Remove the stale checkpoints, or explain why they remain.
- **Needs new experiment:** no.

### R12-6 — MODERATE — Data licence and citation verification are incomplete
- **Location:** Data availability statement; data/DATASETS.md; manuscript/references/verification.csv.
- **Evidence:**
  - The SoyNAM licence is "GPL-3 (package) … To be confirmed by the authors". The manuscript gives no licence for SoyNAM.
  - The data citation `soynam_pkg` (Xavier et al., 2021) is cited (citation_map.csv) but missing from verification.csv.
  - One entry is "verified (recheck DOI at doi.org before submission)".
  - The checklist says Sarzaeim et al. (2022), which the Methods name as the compilers of the G2F release, has an unconfirmed link to the Zenodo record.
- **Why it matters:** These are licence and attribution obligations of the data reuse.
- **Exact fix:**
  1. Confirm and state the SoyNAM licence and terms of use.
  2. Verify every cited key, including soynam_pkg.
  3. Confirm the link between Sarzaeim et al. (2022) and the Zenodo record, or cite the Zenodo creators directly.
- **Needs new experiment:** no.

### R12-7 — MINOR — Deviations from the pre-registration appear only in the repository, not in the paper
- **Evidence:** The pre-registration "Deviations" list (cross-learner caching, Gram-matrix reuse, LightGBM threads, restart of the SoyNAM process, failed access rows) is not reproduced in the manuscript; part of it appears in the caption of Table S1.
- **Fix:** Add a short "Deviations from pre-registration" subsection or supplementary note.
- **Needs new experiment:** no.

### R12-8 — MINOR — The access-log reason field carries no information
- **Evidence:** All 63 rows carry the same reason string.
- **Fix:** Log a run outcome and a resume flag in future, and document them retrospectively for this paper.
- **Needs new experiment:** no.

## Why fewer than 5 MAJOR/MODERATE issues
The integrity findings under this role are automatically FATAL (R12-1 to R12-4), so they are not counted as MAJOR. Beyond them, the audit found:
- no leakage in EC standardisation, PCA, splits, calibration or scale models (features.py, splits, LEAKAGE_AUDIT.md);
- seeds that match the pre-registration;
- no change to method code between repeated release runs.

That leaves two MODERATE issues (R12-5, R12-6). The underlying computation appears clean. The integrity problems lie in disclosure and reporting.

## Scores (1–10)
| Criterion | Score |
|---|---|
| Novelty | 4 |
| Rigour | 4 |
| Statistics | 4 |
| Reproducibility | 7 |
| Clarity | 6 |
| Journal fit | 7 |

## Recommendation
**Reject** in its current form. There are four integrity findings:
- false completeness of the access disclosure;
- selective reporting of pre-registered results;
- a post hoc amendment presented as pre-registered;
- a false verification statement in the AI declaration.

All four can be corrected without new experiments, but the manuscript cannot be submitted until they are.
