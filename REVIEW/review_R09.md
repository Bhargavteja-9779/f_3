# Review R09 — Writing and presentation

Role: R9, writing and presentation (structure, logic, ambiguity, terminology and acronyms, maths consistency, figure and table quality, citation accuracy, style lint, title). Group A.

## Summary of the paper's claim
The paper compares 15+ interval methods for yield in untested environments on G2F maize (locked 2017 year) and SoyNAM soybean (LOEO). It argues that row-level conformal intervals and the mixed-model SEP fail for individual environments, and that environment-level conformal calibration with a tolerance threshold (E-TOL/E-TOL-CV) gives a per-environment guarantee at the cost of width. Check-informed variants narrow the intervals, and enviromic weighting does not help.

## Issues

**R09-1 — MAJOR — Selective narration: E-CQR is never discussed (Table 2; Results 3.1–3.4; Discussion 4.1 l.567–571; Results l.386–388).**
Evidence: on the G2F test year, environment-level CQR has the highest per-environment rate of any ridge-family comparison, 0.95 [0.74, 1.00] (Table 2). It has mean coverage 0.959, minimum 0.75 and width 177.7. Its interval score of 187.4 is better than E-TOL (212.6), E-TOL-CV (229.4) and E-CVplus (203.8); results/metrics.json gives the same values. The text mentions E-CQR only in its one-line definition (l.199). The Discussion nevertheless says that "only the tolerance construction gives a calibrated answer" (l.570–571), and Results say "only the tolerance construction accounted for it" (l.387–388).
Why it matters: the reported data contradict the central narrative. A marginal environment-level method without the tolerance step achieved per-environment protection better than the proposed one. Leaving it out reads as cherry-picking (pattern H3).
Fix: report and discuss E-CQR in 3.1, 3.2 and 4.1. Explain why a marginal method reached 95% here: it is centred on quantile boosting, which has the GBM centre, so this is really a predictor effect. Remove or qualify the "only" claims, and add E-CQR to the centred-yield analysis.
New experiment: no.

**R09-2 — MAJOR — Infinite intervals shown as perfect coverage (Table 2 SoyNAM rows; Figs 2, 3, 4, 6).**
Evidence: on SoyNAM, E-SCP, E-CQR and E-TOL were infinite in every environment (l.346–349). Table 2 still lists them with "Coverage 1.000 [1.000, 1.000]", "Env. rate 1.00 [0.81, 1.00]" and "Min env coverage 1". Figures 2 and 3 plot them as points at 1.0, which looks like the best result. Figure 6 labels LMM-E-TOL on SoyNAM "100%", although l.438 says it was infinite in every environment. Figure 4 silently drops them.
Why it matters: a reader of the figures concludes that the split tolerance method works on soybean, when the method could not form an interval at all.
Fix: show these cells as "not formed (∞)", with a distinct grey or hollow marker or no point, and the annotation "n.f.". Put "—" in the coverage and rate columns with a footnote. Add the column `frac_infinite`, which was pre-registered (PREREGISTRATION.md §6) but is not shown.
New experiment: no.

**R09-3 — MAJOR — "Plot" is the wrong unit throughout (abstract; Methods 2.4–2.5; Limitations l.655–657).**
Evidence: the G2F response is `Ismean.x`, a record mean per hybrid × environment (data/DATASETS.md l.13). For SoyNAM, "duplicates averaged" gives line × environment means (DATASETS.md, D2). Methods correctly say "7731 hybrid-by-environment records" (l.123) and "56042 line-by-environment records" (l.139–140). Everywhere else the units are called "plots", e.g. "s_i ... of plot i" (l.176), "covered only 63–67% of the plots". The final limitation says "all intervals were evaluated at the plot level; intervals for entry means across replicates ... need a separate calibration" (l.655–657), which is the opposite of what was done.
Why it matters: this is a factual misdescription of the response variable. It also matters for interpretation, because means have smaller residual variance than single plots.
Fix: replace "plot" with "entry (hybrid/line × environment mean)" throughout, and rewrite the last limitation accordingly. State how many replicates underlie each mean, if known.
New experiment: no.

**R09-4 — MODERATE — Pre-registered width rule applied selectively (Section 3.8, 4.4 "Fourth"; data rule in results/data_summary.json).**
Evidence: the uninformative threshold is 2 × SD = 80.2 (G2F) and 2170 kg ha⁻¹ (SoyNAM). The text applies it only to the tolerance intervals. By the same rule, LMM-SEP (139.7), E-CVplus (139.3), E-SCP (153.1) and even R-SCP (94.3) and R-CVplus (93.6) are uninformatively wide on G2F. On SoyNAM every method except QGBM and R-CQR is (LMM-SEP 4119; Table 2).
Why it matters: the Discussion presents LMM-SEP as "adequate and sharper" (l.568–569) without saying that it also fails the pre-registered usefulness rule.
Fix: add a column "≥ 2 SD (uninformative)" to Table 2, draw the threshold as a vertical line in Fig. 4, and state the rule's outcome for every method.
New experiment: no.

**R09-5 — MODERATE — Acronym, notation and terminology load (passim; Table 1).**
Evidence:
- There are about 25 method labels (LMM-SEP, BayesRidge, Param2L, QGBM, R-SCP, R-CVplus, R-CQR, E-SCP, E-CVplus, E-CQR, E-TOL, E-TOL-CV, EN-/EW-/EWN-, CHK-E-CVplus, CHK-E-TOL-CV, CHK-LMM, LMM-E-CVplus, LMM-E-TOL, LMM-E-TOL-CV, LMM-R-CVplus), plus CV0/CV00, EC, PEV, SEP, BLUP, REML and HL.
- Table 1 omits all CHK- and LMM- variants.
- "CVplus" is used in text while the cited method is "CV+".
- The notation is inconsistent: σ²_ENV and σ²_e (l.181, 235) against s²_ENV and s²_e (l.257); "b̂ _t" has a broken accent.
- Units are given four ways: "yield units" (abstract), "trait units" (Fig. 4), "units" (l.560) and "yield units of each dataset" (Table 2).
- style_lint gives mean sentence lengths of 29–35 words (Introduction 34.7, sd 31.5).
- The abstract is a 310-word string of numbers with five method variants.
Why it matters: a breeder audience cannot follow 25 labels. The busy reader cannot tell which method is recommended.
Fix:
- Cut to about 6 core labels in the main text and move the rest to the Supplement.
- Extend Table 1 to every label used and add a symbol table.
- Unify the notation and units.
- Split sentences over 40 words.
New experiment: no.

**R09-6 — MODERATE — Figure and table quality (figures/*.png).**
Evidence:
- Fig. 1, Fig. 4 and Table 1 are never cited in the text (grep of the source .md files finds only Figs 2, 3, 5, 6 and Table 2).
- Fig. 4: most points are unlabelled, including the G2F point at (178, 0.95), which is E-CQR and the best ridge-family point. Labels overlap ("LMM-SEP"/"E-CVplus"). The x-axis says "trait units".
- Fig. 6: the panel titles collide ("(external, confirmatory)G2F maize, development CV").
- Fig. 3 uses median bars while Fig. 6 uses mean bars.
- Fig. 5: the y-axis "Env. with coverage ≥ 0.90" lacks the target-δ reference for k-specific panels, and the SoyNAM rate panel is drawn from only 18 environments without CIs.
- Table 2 (PDF): "Environmen t-level" is hyphen-broken in every row.
Why it matters: these are basic presentation defects that reviewers flag immediately (pattern H2).
Fix: cite every display item; label every point in Fig. 4 or use a legend keyed by marker; fix the overlapping titles; use one summary statistic consistently; widen the Family column or abbreviate it.
New experiment: no.

**R09-7 — MODERATE — Methods ambiguities that block replication (Section 2.3–2.4).**
Evidence:
- "Scaled by one common factor" for the PCs is not defined.
- The QGBM and E-CQR quantile learners and their tuning are not described. E-CQR is learner-independent (identical values for all three predictors in results/metrics.json), which the text does not state.
- The bandwidth rule's "2(1 − δ)/δ" mass is not motivated.
- The check-informed reveal is applied "in every training environment", but four development environments have only 5 records (data/processed/g2f.npz). With k = 5 or 10 they have no unrevealed plots, and their handling is not stated.
- The E-TOL-CV "trading the exact guarantee" is not quantified.
Why it matters: replication (pattern G2).
Fix: specify each of these in Methods or the Supplement.
New experiment: no.

## Citation spot-check (11 DOIs via Crossref API, 2026-12-03)
All matched title, first authors and year:
- Lee et al. 2026 (10.1145/3786352)
- Eckhoff et al. 2026 (10.1007/s00122-026-05280-z)
- Shiri 2026 (10.1371/journal.pone.0352098)
- Khan et al. 2026 (10.3389/fpls.2026.1821003)
- Ramakers et al. 2026 (10.1093/g3journal/jkag272)
- Potze et al. 2026 (10.1093/genetics/iyag204)
- de Godoy Filho et al. 2026 (10.1093/g3journal/jkag257)
- Bhattacharyya & Barber 2026 (10.1214/26-ejs2506)
- Gibbs et al. 2025 (10.1093/jrsssb/qkaf008)
- Xu et al. 2025 (10.1038/s41588-025-02360-6)
- Buntaran et al. 2021 (10.1007/s00122-021-03786-2)

Not verifiable here (arXiv API unreachable): Mallick et al. 2026 (arXiv 2608.15500) and Duchi et al. 2024 (arXiv 2403.16336). Mallick is load-bearing for the novelty claim of the check-informed construction. All in-text author-year citations have a matching reference-list entry.

## Minor (one line each)
- R09-8 MINOR: Title (15 words) says "genomic prediction" although the genomic signal is negligible for absolute yield (see R00-2). Suggested title: "Environment-level calibration of prediction intervals for crop yield in untested environments".
- R09-9 MINOR: l.392–393: "1108 and 1108", "0.977 and 0.977" reads like a copy error. Say "identical to four digits".
- R09-10 MINOR: l.447: the HL estimate −37.6 sits at the edge of its 95% CI (−117.3 to −30.5); check the bootstrap or explain the asymmetry.
- R09-11 MINOR: the HL difference sign conventions change between sections (variant minus base, base minus variant). State one convention once.
- R09-12 MINOR: Section 3.6 last paragraph reports the Amendment 3 simulation inside the check-informed results. Give it its own subsection.
- R09-13 MINOR: "CV0", "CV00" and "CV+" invite confusion with CV1/CV2 from breeding. Rename CV+ "jackknife+-CV".
- R09-14 MINOR: style_lint flags 5 sentences opening "Row-level CV+" and 5 opening "On the" in Results.

## Scores (1–10)
Novelty 4; Rigour 5; Statistics 6; Reproducibility 6; Clarity 4; Journal fit 6.

## Recommendation
**Major revision**, from the presentation standpoint: R09-1 and R09-2 change what a reader concludes, and R09-3 is a factual error.
