# Review R13 — Busy-reader test

Role: R13, busy-reader test. I first read only the title, abstract, Figures 1–6 with their captions, and the contribution paragraph of the Introduction (l.97–115), then compared that impression with the full paper and the results files. Group A.

## What a busy reader takes away (from title, abstract, figures and contributions only)
"For genomic predictions of yield in untested environments, standard intervals are too narrow. The authors propose environment-level conformal calibration with a tolerance construction that carries a finite-sample guarantee that each new environment is covered. On a locked new maize year and an external soybean set it covers 84–100% of new environments at 90%, unlike row-level conformal (≤26%) and the mixed-model SEP (68%). A few phenotyped checks shrink the intervals while keeping the guarantee, and enviromic weighting does not help. Breeders should adopt environment-level tolerance intervals for their genomic G×E predictions."

## Summary of the actual contribution
- The study is a careful, pre-registered benchmark showing that the environment offset dominates the error of absolute yield in new environments.
- Any calibration that treats environments as units therefore covers better than plot-level calibration.
- The pre-registered primary method (E-TOL-CV around the primary ridge) reached 74% (49–91%) of G2F test environments, not 84–100%.
- The genomic predictors carry essentially no skill for absolute yield in new environments, and all well-covering intervals are uninformatively wide by the authors' own rule.

## Issues (mismatches)

**R13-1 — MAJOR — The "genomic prediction" framing is not what the evidence supports (title; abstract; contribution (ii) l.103–106).**
Evidence (details in R00-2):
- Test-year RMSE of the primary reaction-norm ridge is 55.3, against 44.2 for a constant training mean; the mixed model is 44.3 and LightGBM 41.8 (results/point_summary.json; my computation for the constant).
- On SoyNAM, the constant gives 1140, the ridge 1108 and the mixed model 1215.
- A genotype-free tolerance interval around the training median (my computation, data/processed/*.npz) reaches 90% in 95% of G2F test environments at width 188, against E-TOL 84% at 175 and E-TOL-CV 74% at 170. On SoyNAM it reaches 94% at width 4668, against E-TOL-CV 94% at 4810.
Why it matters: the busy reader believes the intervals quantify the uncertainty of genomic G×E predictions. In fact they quantify the spread of environment means, which the genome-free baseline achieves equally well.
Fix: put the null-predictor and naive-interval baselines in the abstract and in Figs 2–4. Retitle or reframe accordingly, or show where genomics adds value (centred yield).
New experiment: yes (cheap baselines).

**R13-2 — MAJOR — The abstract headline picks the best variant for each predictor and omits the pre-registered primary result (abstract l.19–23; PREREGISTRATION.md §5 "Primary proposed configurations: E-CVplus ... and E-TOL-CV"; §8 H2).**
Evidence:
- The abstract reports E-TOL (split) at 84% for ridge, then E-TOL-CV at 100% for LightGBM (a secondary predictor), then LMM-E-TOL-CV at 95% (post hoc).
- The pre-registered primary combination, E-TOL-CV around rn_ridge, gives 74% (49–91%). Its upper limit of 0.91 only just avoids the pre-registered H2 failure criterion.
- For comparison, E-TOL for LightGBM is 95% and E-TOL-CV for the main-effects ridge is 74% (results/metrics.json).
- Figure 4, which a busy reader uses to judge the trade-off, highlights EWN-TOL-CV and E-TOL-CV but leaves the 0.95 point (E-CQR) unlabelled.
Why it matters: this is outcome switching in the most-read paragraph (patterns H3 and E1).
Fix: lead with the pre-registered primary (E-TOL-CV, rn_ridge, 74%, CI 49–91%, H2 not failed but marginal). Present LightGBM and LMM-centred results explicitly as secondary or post hoc, and name the method behind each number consistently.
New experiment: no.

**R13-3 — MAJOR — The abstract hides that the intervals have no decision value by the authors' own pre-registered rule (abstract "at the cost of wider intervals"; Section 3.8 l.495–499; 4.4 "Fourth").**
Evidence:
- Every interval with good per-environment coverage exceeds the pre-registered "uninformatively wide" threshold of 2 × SD. On G2F the threshold is 80 and the widths are E-TOL 175, E-TOL-CV 170, LMM-SEP 140. On SoyNAM the threshold is 2170 kg ha⁻¹ and the widths are 4810 and 4119.
- No hybrid had an E-TOL-CV lower bound above its environment median (l.496–497).
- The conclusion (l.666–667) says the intervals are "straightforward to add to existing genomic prediction pipelines".
Why it matters: the busy reader will adopt intervals that the paper itself shows cannot separate entries. That is a material mismatch between the claimed and actual usefulness (pattern A5).
Fix: state in the abstract that, for absolute yield, all intervals meeting the per-environment target exceed the pre-registered informativeness threshold and cannot rank entries. Limit the recommendation to trial-level risk statements.
New experiment: no.

**R13-4 — MODERATE — The figures signal success where no interval was formed (Figs 2, 3, 6; cross-reference R09-2).**
Evidence: SoyNAM E-SCP, E-CQR and E-TOL are drawn at coverage 1.0, and Fig. 6 labels LMM-E-TOL "100%", but these intervals were infinite in every environment (l.346–349, 438). A reader using only the figures concludes that the split tolerance method validated on soybean.
Fix: as in R09-2.
New experiment: no.

**R13-5 — MODERATE — The promised "finite-sample guarantee on the coverage of the new environment itself" (contribution (ii), l.104–106) is not delivered in either primary setting.**
Evidence:
- On the forward G2F year, exchangeability fails by the authors' own account (l.486–488, 628–635), and E-TOL-CV reaches 74%.
- Making δ stricter does not help: δ = 0.05 gives 79% against a nominal 95%.
- On SoyNAM the split version that carries the guarantee cannot be formed (5 calibration environments), and only E-TOL-CV, which has no exact guarantee, is usable.
- The abstract's last sentence ("weakens when a new year shifts all environments together") understates this. The guarantee was not met for new years with the primary predictor, and new years are exactly the CV0 use case motivated in the Introduction.
Fix: state plainly in the abstract and contributions that the guarantee holds only for environments exchangeable with the calibration set, was not achieved for a new year with the primary predictor, and could not be computed on SoyNAM.
New experiment: no.

## Minor (one line each)
- R13-6 MINOR: The abstract says the LMM-centred SoyNAM test "failed ... because it widened the intervals". The pre-registered failure condition was LMM-SEP valid, overlapping rate CIs and a better LMM score; quote the actual criterion.
- R13-7 MINOR: "plots" in the abstract should be "entries (hybrid/line × environment means)" (R09-3).
- R13-8 MINOR: The abstract number "170 to 133 yield units" uses an unverified unit (R00-3).
- R13-9 MINOR: Fig. 1 is never cited, and panel B ("schematic units") is the only place where the mechanism is explained. Cite it early in the Introduction.

## Scores (1–10)
Novelty 4; Rigour 5; Statistics 6; Reproducibility 7; Clarity 5; Journal fit 6.

## Recommendation
**Reject** in the current form. The busy-reader claim (genomic G×E intervals with a per-environment guarantee, ready for breeding pipelines) materially differs from the actual contribution: a benchmark showing that environment-level calibration of environment-offset uncertainty gives wide, non-selective intervals whose guarantee does not hold for a new year. A reframed resubmission could be suitable.
