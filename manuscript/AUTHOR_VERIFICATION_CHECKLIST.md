# Author verification checklist (must be completed by the human authors before submission)

- [ ] Read the full manuscript and agree with every claim; you are accountable for it (AI cannot be an author).
- [ ] Verify the Generative AI statement is accurate (tool, model/version, uses) and matches the Acknowledgements.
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
