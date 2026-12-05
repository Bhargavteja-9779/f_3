# Response to review C2

All section numbers refer to the revised manuscript (manuscript/source/*.md, rendered to manuscript/build/manuscript.md). Every number in the text is still generated from results files by scripts/render_manuscript.py. 16 placeholders render as [pending] because three SoyNAM post hoc runs are still computing; they are unchanged by this revision.

New or changed files: scripts/per_seed_rates.py (new; results/per_seed_rates.json), scripts/posthoc_lmm_tol.py (new; results/posthoc_lmm_tol.json), scripts/simulation_x7.py (LMM-TOL added; results/simulation/x7_lmmtol.json), scripts/render_manuscript.py (namespaces seedr, lmmtol, sim2), scripts/make_tables.py (per-seed columns in Tables 2 and 3; LMM-TOL rows in Table S7), scripts/build_supplementary.py (Table S1 rebuilt; new title), scripts/word_count.py (new), scripts/design_power.py (new; results/design_power.json: two analytical quantities that were previously typed by hand, the H2 failure threshold of 68% (13/19 environments; formerly "about 70%") and m ≥ 22), manuscript/number_whitelist.json (justified design constants that were failing check_numbers.py before this revision: simulation design levels, seed ranges, amendment numbers, SoyNAM PC count, postal code), experiments/PREREGISTRATION.md (Amendment 6, post hoc C2-7 entry, UTC clarification), experiments/REGISTRATION_TIMESTAMPS.md (new), manuscript/source/*.md, manuscript/cover/cover_letter.md, README.md (title), results/test_access_log.csv (one appended row for C2-7).

## MAJOR issues

### C2-1. Description of test-set accesses inaccurate and inconsistent
> "The locked G2F test set and SoyNAM were evaluated only by release runs of frozen code … Table S1 … stale (38/65 rows) … caption false for post hoc rows … mislabelled 19:32:40 row disclosed only in the protocol."

**Response.** Agreed; fixed.
- Section 2.2: replaced with the reviewer's wording, made accurate: the pre-registered runs used the code frozen at registration apart from compute-only changes (fold checkpoints, an equivalent ridge-tuning speed-up, the LightGBM thread count) and additions registered before the runs (Amendment 2, secondary-analysis code). The reviewer's text said "two compute-only changes"; the history shows three, and we state three. It also explains that interrupted SoyNAM runs were resumed from fold checkpoints, so one run can produce several rows, that post hoc analyses used later code and are logged separately, and that all rows (now 97, including the new C2-7 analysis row) are listed with their category and reason.
- Table S1 (scripts/build_supplementary.py, table_access) is rebuilt from the current log every time the supplement is built. Each row now has a **Category** column (pre-registered; registered amendment, registered before the run; post hoc analysis with its deviation or amendment) and a **Reason / outcome** column (first launch; resumed after the compute session or worker stopped, completed units skipped; restarted after a named compute-only change; failed start before any data were read; mislabelled reason; stopped by a programming error; rerun after it; duplicate launch log; analysis of saved predictions). Footnotes (a)–(e) explain the anomalous rows, including the mislabelled 2026-12-03T19:32:40 row, in the supplement itself. The caption now separates pre-registered rows from post hoc rows and no longer claims that no code changed.
- Section 2.9 no longer says the SoyNAM part "was rerun once". It now says it stopped with a programming error before any SoyNAM result was written and was rerun with a one-line fix that changed no computed quantity. Table S1 shows the rows at bc4df93 (failed), db0f7f9 and e41d388.
- The stale DOCX/PDF supplement must be regenerated with `python scripts/build_supplementary.py --pdf` together with build_docx.py (see C2-9).

### C2-2. Amendment 6 missing; timestamps not verifiable
**Response.** Fixed as far as possible without a public repository.
- Amendment 6 has been added to experiments/PREREGISTRATION.md. It says plainly that it was written into the protocol on 2026-12-05 UTC, after the runs it describes, in response to this review. The battery had been committed to the decision log in b186118 (2026-12-04T05:02:45Z), before the first locked run (05:04:38Z, bc4df93), and its SoyNAM rerun history is given. Version control shows that the battery preceded the locked runs, but it cannot show that it preceded the development runs, because they were committed together. The same caveat is stated for the Amendment 5 selection rule (01558ca, 22:19:20Z, 20 s before the first locked run).
- All amendment dates are now stated in UTC. A time-zone clarification appended to the protocol explains that header dates are IST and that Amendment 5 (header 2026-12-04) was committed at 2026-12-03T22:31:55Z, 12 min after its locked runs.
- A Zenodo DOI with full git history is **not** possible: the authors have no public repository. Instead, the archive submitted as Supplementary Data Sheet 1 (git HEAD, including experiments/) now contains experiments/REGISTRATION_TIMESTAMPS.md. This lists the commit hash and UTC commit time of the pre-registration, every amendment and every deviation, together with the first locked-data access that depends on each, and adds the output of `git log --format='%h %cI %s' -- experiments/`. The file is cited in Sections 2.2, 2.6 and 2.7, Data availability and Table S1. **Limitation:** readers cannot independently verify the commit times without the history. We say so in Section 4.4 and do not claim otherwise.
- Abstract: "hypotheses, splits and tests were fixed in a protocol committed to version control before the locked data were analysed". No DOI is claimed.

### C2-3. "GBLUP the most accurate predictor"; "centre that does not extrapolate the environment mean"
**Response.** Fixed with the reviewer's text.
- Section 3.8: "Among predictors that do not use EC, the REML-based GBLUP was the most accurate … LightGBM, which uses EC, was more accurate still (41.8; Section 3.4)."
- "A more accurate centre, not the presence of genomic or enviromic information as such, gave the best intervals." The GBLUP interval score is now compared with LightGBM's (183.8).
- Discussion, first paragraph: among intervals that target per-environment coverage without data from the new trial, LightGBM E-TOL-CV (100%, 183.8) had the best interval score, followed by LMM-TOL and GBLUP.
- Conclusions: the reviewer's clause ("an EC-based ridge model did this poorly in our data, whereas GBLUP, the training mean and LightGBM did not"). Section 4.2 notes that LightGBM, which uses EC, was the most accurate predictor.

### C2-4. Per-environment rate computed after seed averaging
**Response.** Fixed by reanalysis, without changing the primary definition. The pre-registration (§7) defines the rate on seed-averaged coverage ("Per-environment metrics are averaged over seeds first … giving one value per test environment"), so the pre-registered definition stays primary, and we say so.
- The new scripts/per_seed_rates.py reads results/runs (read-only) and results/novelty3/x1_*_raw.json and writes results/per_seed_rates.json: for every experiment, learner, target and method, the per-seed rate and its mean, minimum and maximum over seeds, the per-seed mean width, and a reproduction of the seed-averaged rate as a check. The reproduction matches metrics.json; for example E-CQR gives 0.947 seed-averaged and 0.874 [0.63, 1.00] per seed, as the reviewer found.
- Tables 2 and 3 have a new column, "Per-seed rate, mean [range]" ("(=)" means identical in every seed), and their notes define it.
- Section 2.5 states both definitions. Section 3.2 adds the reviewer's sentence with E-TOL-CV, E-TOL and E-CQR per-seed values and says that the E-CQR rate is largely an averaging effect. Per-seed values are also given in Sections 3.4, 3.5 and 3.6 (CHK-E-TOL-CV 93% [84–100%], CHK-LMM 65% [53–74%]), Section 3.9 (GBLUP + check offset 89% [79–100%]) and Section 4.3.
- The Figure 6 legend now matches Section 2.5 (the numbers are the rate on seed-averaged coverage) and adds the per-seed mean and range of LMM-E-TOL-CV for all three panels.
- Averaging does not always raise the rate: for SoyNAM E-TOL-CV the per-seed mean (97%) is higher than the seed-averaged rate (94%).

### C2-5. Year-shift invariance presented as empirical; causal story contradicted
**Response.** Fixed.
- Abstract: "By construction, re-centred intervals are unaffected by a shift common to all entries of a new trial, whereas a two-standard-deviation shift cut the rate without phenotyped entries to 21%; in a simulation with known truth the re-centred rate stayed at 0.89–0.91."
- Section 4.3: now uses the reviewer's replacement ("On the real test year it did not raise the per-environment rate (GBLUP-centred intervals reached 89% with and without revealed entries); its benefit was a roughly one-third narrower interval and protection against shifts …"). "Confirmed" has been removed, and the shift analyses are described as measuring only how fast the other intervals fail.
- Section 3.10 now opens with "By construction …". The confusing sentence about "the shifted G2F test year's environments" has been deleted. The year-shift story in Section 3.1 is softened to "consistent with".

### C2-6. Title
**Response.** Changed as decided by the corresponding author, not to the reviewer's wording. The new title is a plain-language one that does not headline the post hoc result and no longer uses "varieties": "How far can we trust yield predictions for new field trials? Evidence from maize and soybean breeding". Running title: "Trusting yield predictions for new trials". It is applied in 00_front.md, the supplement builder, the cover letter and the README. The scope (prediction intervals, untested environments) is stated in the first sentences of the Abstract and in the keywords.

### C2-7. Model-based comparator targets a different quantity
**Response.** Fixed with a new post hoc analysis (no refitting) that changes a conclusion.
- The new scripts/posthoc_lmm_tol.py implements LMM-TOL. It reads the mixed-model centre and predictive variance from the saved LMM-SEP intervals and the REML σ²_ENV and σ²_e of each training fold from metrics.json, and recovers PEV from them. It then solves Φ((h−b)/σ_w) − Φ((−h−b)/σ_w) = 1−α at b = z₁₋δ/₂·σ_ENV with σ²_w = σ²_e + mean PEV of the environment. It was evaluated in development CV, on the G2F test year, on SoyNAM and in leave-one-year-out. As a check, LMM-SEP and E-TOL-CV recomputed from the same saved predictions reproduce metrics.json exactly.
- The analysis is logged in results/test_access_log.csv (2026-12-05T15:28:36Z, reason posthoc_C2-7_analysis_of_saved_predictions), labelled post hoc in Section 2.7 and in the protocol, and reported in Section 3.8, Table S7, Discussion 4.1, the Abstract and the Conclusions.
- The same interval from moment estimates was added to the X7 simulation. This is a post hoc rerun with 100 replicates per cell, and the other methods' results are not affected (Section 3.10).
- **Results.** LMM-TOL covered at least 90% in 95% of G2F test environments and 89% of SoyNAM environments, against 95% and 100% for LMM-E-TOL-CV and 74% and 94% for ridge-centred E-TOL-CV. It reached 85% in development and 81% pooled leave-one-year-out (E-TOL-CV: 89% and 79%). Its interval score did not differ from ridge-centred E-TOL-CV on G2F or leave-one-year-out and was worse on SoyNAM. In the simulation (results/simulation/x7_lmmtol.json, 100 replicates per cell), LMM-TOL reached a per-environment rate of 0.88–0.90 across the unshifted cells, close to the target and to E-TOL-CV (0.89–0.92), but fell to 0.38–0.44 under a common shift of two environment standard deviations, whereas GBLUP plus check offset stayed at 0.90–0.91 (Results 3.10).
- **Conclusion changed.** Most of the gain over LMM-SEP comes from targeting per-environment coverage, not from conformal calibration. Discussion 4.1 now uses the reviewer's sentence, adapted to report the parametric result, and the Abstract and Conclusions say this explicitly. "Only the tolerance construction gives a calibrated answer" has been deleted.

### C2-8. Conclusions overgeneralise; Param2L and R-SCP on SoyNAM
**Response.** Fixed. The Conclusions use the reviewer's sentence. Section 3.2 adds the Param2L sentence (0.90, 78%, interval score 4536 < 4934) and the R-SCP result (4510, the lowest of all methods). The second Discussion paragraph mentions that Param2L scored better than E-TOL-CV on SoyNAM.

### C2-9. Incomplete or stale build
**Response.** Verified. The legends for Figures 7–9 and Table 3 are in 08_figures_tables.md, Table 3 is generated by make_tables.py (now with the per-seed column), and both render in manuscript/build/manuscript.md. figures/fig7_n3_kcurve.tiff, fig8_n3_shift.tiff and fig9_n3_simulation.tiff exist. The DOCX/PDF of the manuscript and supplement must be rebuilt in one build after the [pending] runs finish (build_docx.py, build_supplementary.py --pdf). This was not done here because those runs are still computing.

## MODERATE issues

### C2-10. Within-year dependence
**Response.** Fixed. Section 2.5 now includes the reviewer's sentence (adapted). Section 3.8 states that the pooled leave-one-year-out Clopper–Pearson intervals treat environments of one year as independent and are too narrow, and it reports the yearly rates as the better guide. A year-cluster bootstrap with 4 clusters was not used, because it would be uninformative. Section 4.4 repeats the caveat. The per-seed variability of T is reported: the E-TOL-CV mean width (2T) ranges from 165 to 179 over seeds on the G2F test year (Section 3.2), and per_seed_rates.json holds width ranges for every method.

### C2-11. Provenance of the internal review
**Response.** Fixed. Section 2.7: "Internal pre-submission reviews, performed by generative AI agents acting as reviewers rather than by human experts, raised objections …". The Generative AI statement now adds that AI agents acting as reviewers produced the internal critiques that motivated the post hoc analyses of Sections 2.7–2.9, and that these were not independent human expert reviews. The same point appears in Section 4.4 and the cover letter.

### C2-12. Length, Supplementary Material section, code archiving
**Response.**
- Main text (Introduction to Conclusions, without legends, tables or statements) is now about 11,270 (dry render) words (scripts/word_count.py), down from 13,006 by the same count; the Abstract has 350 words. To get there we condensed every section, merged old Sections 3.10 and 3.11, removed the duplicated SoyNAM δ paragraph, shortened the E-TOL guarantee and Amendment 3 paragraphs, and moved detail to the supplementary tables.
- A "Supplementary material" section lists Tables S1–S7, Figures S1–S5 and Data Sheet 1.
- No DOI is possible (no public repository); see C2-2 for the substitute, REGISTRATION_TIMESTAMPS.md.

### C2-13. Cross-references and p-value contradiction
**Response.** Fixed. All cross-references were rechecked against the new numbering: leave-one-year-out, null centre, GBLUP and LMM-SEP-het are in 3.8; enviromic distance and entry separation in 3.7; check-based reveal in 3.10. Section 2.8 now says "we report unadjusted p-values and note where they survive Holm adjustment". Section 3.9 reports unadjusted p and states that all five comparisons remain significant after Holm adjustment.

### C2-14. G2F yield unit
Not addressed in this revision (not in scope). The limitation is still stated in Section 4.4 and the table notes.

### C2-15. Abstract reports the post hoc variant instead of the pre-registered one
**Response.** Fixed. The Abstract now reports the pre-registered extension: CHK-E-TOL-CV covered 90% in 95% of maize and 89% of soybean environments and narrowed the interval by about a fifth. "Kept the rate" in the reviewer's wording was inaccurate (74%→95% on G2F, 94%→89% on SoyNAM), so the wording was adapted. The post hoc sentence adds that the phenotyped entries narrowed the interval by about a third but did not raise the rate, which was 89% without them. Sections 3.9 and 4.3 report the decreases in leave-one-year-out and on SoyNAM.
