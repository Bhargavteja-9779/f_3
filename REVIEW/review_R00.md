# Review R00: Chief Editor desk check (Frontiers in Plant Science)

Manuscript: "Calibrating prediction intervals across environments for genomic prediction of yield in untested environments"
Article type: Original Research. Proposed section: Plant Breeding (alternative: Technical Advances in Plant Science).
Materials checked: manuscript/build/manuscript.md, manuscript/Final_Manuscript.pdf (24 pp.), manuscript/Supplementary_Material.pdf, figures/, tables/, experiments/PREREGISTRATION.md, results/ (data_summary.json, test_access_log.csv, point_accuracy.csv), src/gxecp/features.py, manuscript/references/verification.csv, REVIEW/real_reviewer_patterns.md.

## Desk decision

**Not desk-rejected. Return to the authors for a technical check, then send out for review.**
No requirement is missing in a way that cannot be fixed. Scope fits, the article type and length are within limits, and the design is sound enough for external review: environment-level splits, a locked forward test year, an external species, a pre-registration with two dated amendments, logged test accesses, and failed hypotheses reported. Before the paper goes to reviewers, the authors must fix the items marked MAJOR below. Most are formal: the Supplementary Material section, figure and table citations, the repository link, and the pending SoyNAM sentence. Two are about how the results are presented: the abstract leads with a non-primary estimate, and the pre-registered width rule is applied selectively. Reviewers will find these at once.

## 1. Scope and section fit

- Topic: uncertainty quantification for genomic prediction under G×E in untested environments, with G2F maize and SoyNAM soybean. This fits the Plant Breeding section. The methods content would also suit Technical Advances in Plant Science. **OK.**
- The paper is statistics-heavy, but the motivation and the outputs are explained for breeders: risk assessment for a trial, check-informed intervals, and the number of calibration environments needed. **OK.**

## 2. Article type and length

| Item | Limit (Frontiers OR) | Found | Status |
|---|---|---|---|
| Main text (Introduction to end of Discussion) | ≤ 12,000 words | about 7,900 words by my count from build/manuscript.md (the PDF header states 7,674) | OK |
| Abstract | ≤ 350 words | 327 words, unstructured | OK |
| Figures + tables | ≤ 15 | 6 figures + 2 tables | OK |
| Running title | ≤ 5 words | "Prediction intervals for untested environments" (5) | OK |
| Keywords | 5–8 | 8 | OK |
| Line numbering in PDF | required for review | present | OK |

## 3. Mandatory sections and statements

| Section | Status |
|---|---|
| Data Availability Statement | Present. The repository URL and Zenodo DOI are a placeholder "[... TO BE ADDED BY THE AUTHORS]" (line 207). Frontiers requires a working link or DOI at submission. **MAJOR (pre-send-out)** |
| Ethics statement | Present and adequate (public plant data only) |
| Author contributions | Placeholder (author-level; allowed for this check, must be filled before submission) |
| Funding | Placeholder (author-level; same) |
| Conflict of interest | Present, standard Frontiers wording |
| Generative AI statement | Present. Names the tool and model and the extent of use, and the authors take responsibility. Complies with the Frontiers policy |
| Acknowledgments | Present |
| **Supplementary Material section** | **Missing.** There is no "Supplementary Material" heading or statement, although Supplementary_Material.pdf exists and S1–S5 are cited. **MAJOR (pre-send-out)** |
| Author names/affiliations | Placeholder (allowed for this check) |

## 4. Placeholder / TODO scan of manuscript/build/manuscript.md

- Line 5: `[AUTHOR NAMES AND AFFILIATIONS TO BE ADDED BY THE AUTHORS]`. Allowed.
- Line 131: `<!-- TODO: SoyNAM α/δ sensitivity (sens_soynam) -->` in Results 3.8. **Known and pending (a running job), so not counted as FATAL.** It must be resolved before submission. The PDF also carries a banner on page 1 (line 3): "DRAFT: 1 result slots still pending (SoyNAM runs)". Remove it when the slot is filled.
- Line 202: `[[table: tables/table2_main.csv]]`, a build directive. It renders correctly as Table 2 in Final_Manuscript.pdf, so this is not a defect of the submitted PDF. The submitted .docx should be checked to confirm it also contains the table.
- Line 207: repository URL/DOI placeholder (see above).
- Lines 215 and 219: Author contributions and Funding placeholders (author-level).
- No stray `{{` remains in the build. The source files under manuscript/source/ use `{{...}}` macros by design.

## 5. Figures and tables

- Figures 1–6 are supplied as TIFF at 300 dpi, plus PDF and PNG. The TIFFs are RGBA. Frontiers asks for RGB without an alpha channel, so flatten them (minor).
- **Figure 1, Figure 4 and Table 1 are never cited in the main text** (0 citations each). Figures 2, 3, 5 and 6 and Table 2 are cited. Frontiers requires every figure and table to be cited in numerical order, and Figure 5 is now cited before Figure 4 could be. **MAJOR (pre-send-out)**
- Supplementary Figures S2, S3 and S5 exist in the Supplementary Material but are not cited in the main text (minor).
- Table 2 is complete and consistent with tables/table2_main.csv. The yield units for G2F are given only as "yield units ... as distributed in the curated release". Reviewers will ask for the physical unit (moderate).

## 6. Reference style (Frontiers Harvard)

The format is broadly compliant: author–year in text, "et al." after six authors, and "Journal Volume, pages. doi:" in the list. All 60 listed references are cited, and all in-text citations resolve. manuscript/references/verification.csv shows Crossref, OpenAlex or arXiv verification for every key, with one marked "recheck DOI" (Gneiting and Raftery, 2007) and one preprint (Duchi et al., 2024). Problems to fix (minor):
- Henderson (1975): page range incomplete ("Biometrics 31, 423"; should be 423–447).
- Lee et al. (2026), ACM JDS: no volume or issue. Ramakers et al. (2026) and Zhang et al. (2026): no volume (early view; acceptable if flagged as such).
- Journal names are inconsistent ("G3 Genes|Genomes|Genetics" vs "G3: Genes, Genomes, Genetics"). The form "Jarquin" in the reference list does not match "Jarquín" in the text (2020). Preprints are formatted inconsistently ("[Preprint]. arXiv:" vs "arXiv:"). Title case is mixed.
- Several 2026 references are very recent (some preprints from August 2026, e.g. Mallick et al., arXiv 2608.15500). They are verified in the log, but the authors should confirm each is still the current version at submission.

## 7. Plagiarism / self-overlap risk

No prior publication or preprint of this work is indicated, and I found no text taken from cited abstracts. Risk of self-overlap: low. Risk of text-similarity flags: low to moderate, because the methods descriptions of standard procedures (split conformal, CV+, CQR) follow common phrasing. A routine iThenticate check suffices. The Generative AI statement is present, and the reference verification log lowers the risk of fabricated citations.

## 8. Data and code availability

The data are public (Zenodo CC-BY-4.0; the CRAN SoyNAM package; NASA POWER). The repository contains run_all.py, src/, tests/, requirements.txt and environment.yml, plus a LICENSE and CITATION.cff, a split definition and a test-access log. These are good. The only defect is the missing public URL or DOI (see Section 3).

## 9. Is the study valid enough to send out?

Yes. The design addresses the patterns that reviewers most often criticise (REVIEW/real_reviewer_patterns.md):
- B1/B2: leakage is controlled. EC scaling and EC PCA use training environments only (src/gxecp/features.py). Genotype PCs are label-free and use all genotypes, which is standard for GBLUP-type models but should be stated explicitly.
- B3: the CV0 scenario is defined.
- C3: sensitivity analyses are included.
- E4/F2: coverage heterogeneity and enviromic distance are analysed.

Null and failed hypotheses (H1 on SoyNAM, H3, Amendment 2) are reported honestly. Four issues will, however, dominate external review, and the editor would like them fixed or addressed before send-out.

### R00-1 (MAJOR): The abstract leads with the non-primary tolerance estimate
- Location: Abstract, sentence "raised this share to 84% (95% CI 60–97%) around the primary ridge predictor"; Results 3.2.
- Evidence: The pre-registration (experiments/PREREGISTRATION.md §8, H2) makes **E-TOL-CV** the primary per-environment method. On the G2F test year E-TOL-CV reached 74% (CI 49–91%; tables/table2_main.csv). The abstract instead reports 84% for the split E-TOL. Its later figures, 100% (LightGBM) and 95% (LMM centre, post hoc), are E-TOL-CV results with a different predictor or centre. The primary 74% does not appear in the abstract.
- Why it matters: This reads as choosing the best-looking variant. Reviewers in this area flag mismatches between pre-registered primary outcomes and headline claims (pattern E1).
- Fix: Report the pre-registered primary E-TOL-CV result (74%, CI 49–91%) first, then E-TOL (84%) as the split version with the exact guarantee, and mark the LightGBM and LMM-centred results as secondary or post hoc. No new experiment is needed.

### R00-2 (MAJOR): The pre-registered width rule is applied selectively, and by it every interval for absolute yield is uninformative
- Location: Methods 2.5 ("a method whose mean width reached twice the standard deviation ... reported as uninformatively wide"); Limitations 4.4 (rule reported for E-TOL-CV only); Abstract.
- Evidence: results/data_summary.json gives a G2F test yield SD of 40.1 (rule threshold 80.2) and a SoyNAM SD of 1085 (threshold 2170). In Table 2 every G2F method has a mean width of 82–178, and every finite SoyNAM method 2041–4810. All exceed the threshold, including LMM-SEP (140; 4119) and the row-level methods. The rule is not implemented in any script (no "uninformative" or width-rule flag in scripts/ or src/). In addition, every point predictor has a test-year RMSE (41.8–61.1) above the SD of yield across test plots (40.1; results/point_accuracy.csv). Pooled over the year, the predictors are therefore worse than the unknown test-year mean.
- Why it matters: Readers can then question whether any interval for absolute yield in a new year is useful for decisions. The manuscript discloses this only for E-TOL-CV and only in the Limitations section.
- Fix: Apply the rule to all methods in Table 2 (add a flag column), state in the abstract that intervals for absolute yield were uninformatively wide by the pre-registered rule in both datasets, and report the centred-yield results, where the rule thresholds are 55 and 1366, with the same flag. Report the RMSE-versus-SD comparison. No new experiment is needed.

### R00-3 (MAJOR): Deviations between pre-registration and execution are not reported in the manuscript
- Location: Methods 2.2 ("release runs of frozen code"); experiments/PREREGISTRATION.md §9 ("E2 and E3 are run once with the frozen code") and its "Deviations" section; results/test_access_log.csv.
- Evidence: The release runs were started at more than 30 different commits (65 log rows). src/gxecp/models.py changed after the first G2F release run, through ridge-tuning Gram reuse and LightGBM threading (git diff 9faa2b0..HEAD -- src/). The pre-registration lists four dated deviations. The manuscript contains none of them and describes the code as "frozen".
- Why it matters: Transparency about the pre-registration. The changes appear to be computation-only and to have an equivalence test (tests/test_ridge_path.py), but reviewers cannot see this.
- Fix: Add a short "Deviations from the pre-registration" paragraph in Methods or the Supplement. List each deviation, state that the computation-only changes give identical predictions (cite the equivalence test), and clarify that only the final complete run of each experiment is reported. No new experiment is needed.

### R00-4 (MAJOR): Environment-level CQR, the strongest environment-level method on the G2F test year, is not discussed
- Location: Table 2 versus Results 3.1–3.2 and the Discussion. E-CQR is mentioned only in Methods and Table 1.
- Evidence: On the G2F test year, E-CQR has a mean coverage of 0.959, reaches 90% coverage in 95% of environments (CI 74–100%) with a minimum of 0.75, and has an interval score of 187.4. Its interval score is better than those of E-TOL (212.6) and E-TOL-CV (229.4), and close to LMM-SEP (175.6). On SoyNAM, E-CQR is infinite, like the split methods, but the text names only E-SCP and E-TOL as unbounded. Param2L on SoyNAM (coverage 0.903, best interval score 4536) is likewise not discussed.
- Why it matters: Omitting the best performer in the main table invites a charge of selective reporting, and it bears directly on the recommendation of E-TOL-CV.
- Fix: Discuss E-CQR and Param2L in Results 3.1–3.2. Explain why E-TOL-CV remains the recommended method, or temper the recommendation. Add E-CQR to the list of methods that were unbounded on SoyNAM. No new experiment is needed.

### Formal items that block send-out (MAJOR, quick fixes)
- R00-5: Supplementary Material section missing.
- R00-6: Figure 1, Figure 4 and Table 1 not cited in the text; citation order.
- R00-7: Data Availability repository URL/DOI placeholder.

### MODERATE
- R00-8: Units of G2F yield are not stated ("yield units"). Give the physical unit (e.g., bu/ac or t/ha), or convert.
- R00-9: The pending SoyNAM α/δ sensitivity sentence (Results 3.8, line 131) and the "DRAFT" banner on PDF page 1 must be resolved before submission. Known, not FATAL.
- R00-10: Genotype PCs are computed on all genotypes, including those that appear only in test environments (src/gxecp/features.py, GenotypePCs). This is label-free and standard, but say so explicitly in 2.3. It matters for the CV00 claim.
- R00-11: Number of SoyNAM families. The text says "Forty bi-parental families", but the data contain 39 (results/data_summary.json, n_families). Reconcile.

## 10. MINOR (at most 10)
1. "Holm-adjusted p = 0.0000" (Results 3.1). Report as p < 0.001.
2. Unbalanced parenthesis "adjusted p = 0.630)" (Results 3.3).
3. Henderson (1975) page range incomplete. Inconsistent G3 journal name. "Jarquin" vs "Jarquín" (2020).
4. Inconsistent preprint formatting and title case in references. Recheck the Gneiting and Raftery (2007) DOI as flagged in the verification log.
5. Lee et al. (2026), Ramakers et al. (2026) and Zhang et al. (2026) lack a volume. Mark them as early view or add the volume.
6. Supplementary Figures S2, S3 and S5 are not cited in the main text.
7. TIFF figures are RGBA. Supply RGB.
8. The main-text word count stated in the PDF header (7674) differs from the count from the build (about 7900). Recompute.
9. Results 3.8 reports p = 0.17 for the permuted-EC control without saying whether it is Holm-adjusted.
10. A Contribution to the Field statement (about 200 words) will be required in the submission system. It is not part of the manuscript, but prepare it.

## Count of MAJOR+MODERATE issues
11 (7 MAJOR, 4 MODERATE). None is FATAL. The study design is sound, and the problems are about presentation, reporting completeness and formal compliance.

## Scores (1–10)
- Novelty: 7
- Rigour: 7
- Statistics: 7
- Reproducibility: 8
- Clarity: 7
- Journal fit: 8

## Recommendation
**Major revision (pre-review technical return).** Not a desk reject. Fix R00-1 to R00-7, and complete the pending SoyNAM sensitivity slot, before the manuscript is sent to external reviewers.
