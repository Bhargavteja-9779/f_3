# Author verification checklist (must be completed by the human authors before submission)

- [ ] Read the full manuscript and agree with every claim; you are accountable for it (AI cannot be an author).
- [ ] Verify the Generative AI statement is accurate (tool, model/version, uses) and matches the Acknowledgements.
- [ ] The Generative AI statement says the authors checked the code, the analyses, the cited sources and the full text. Do these checks personally before submitting; `python scripts/build_docx.py --final` refuses to build while any item here is unticked.
- [ ] Spot-check at least 20 references against the sources in manuscript/references/verification.csv (DOI, authors, year, claim cited).
- [ ] Re-run `scripts/setup_env.sh`, `python scripts/get_data.py`, `python run_all.py --mode quick`, then
      `python scripts/aggregate.py && python scripts/make_tables.py && python scripts/make_figures.py && python scripts/render_manuscript.py && python scripts/check_numbers.py`.
- [ ] Confirm data licences: G2F (CC-BY-4.0), SoyNAM (CRAN package licence), NASA POWER (public domain).
- [ ] Confirm the G2F yield unit (values consistent with bu/acre; verify against the G2F documentation) and the SoyNAM weather coordinates (assumed station locations; see data/DATASETS.md).
- [ ] Check the pre-registration commit (0130f09) and Amendments 1-2 and the test access log (results/test_access_log.csv); confirm the Methods text reports them correctly.
- [ ] Fill author names, affiliations, ORCID, corresponding author, CRediT roles, funding, and the repository/Zenodo DOI.
- [ ] Choose the specialty section at submission (Technical Advances in Plant Science vs Plant Breeding) and write the 200-word scope statement.
- [ ] Suggest reviewers with no conflicts of interest.
- [ ] Confirm the manuscript has not been submitted elsewhere and that no sibling project (f_1, f_2, f_4, ...) overlaps it.
- [ ] References verified only via web-search summaries because doi.org/Crossref were blocked in the session (gneiting2007, ke2017, duchi2024, song2017, diers2018): resolve each DOI yourself. Decide whether to also cite Sarzaeim et al. (2022, J. Exp. Bot., 10.1093/jxb/erac146) for the G2F release; its link to the Zenodo record was not confirmed.
- [ ] Note that the ridge penalty selected on SoyNAM folds sits at the upper end of the pre-registered grid (alpha = 1e6); check that the Methods/Limitations describe this.
- [ ] Confirm the abstract word limit for the chosen article type in the submission system (draft is ~260 words).
- [ ] Confirm venue/author metadata of non-Crossref references flagged "check" in manuscript/references/manual_refs.json (Vovk et al. 2005 authors; Ke et al. 2017 pages; Romano et al. 2019 and Tibshirani et al. 2019 NeurIPS; Park et al. 2020 ICLR; Duchi et al. 2024 author list).
- [ ] Replace the generated DOCX styling with the official Frontiers Word template before upload if the editorial office requires it.
- [ ] Fill in the second author's name, initials (Author contributions) and the corresponding-author e-mail.
- [ ] Code availability is stated as "available on request". Frontiers encourages public deposition (e.g. GitHub + Zenodo DOI); confirm this choice and be ready to share the repository with reviewers.
