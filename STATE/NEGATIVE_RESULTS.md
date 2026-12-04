# NEGATIVE RESULTS

- 2026-11-29 Topic candidates rejected at kill test: C5 (GWAS-preselection leakage; gap largely closed by 2025 wheat preprint),
  C13 (uncertainty-guided training sets; equivalent to CDmean/PEVmean for GBLUP), C15 (shift benchmark; known), C7 (phenomic transfer; incremental).

## 2026-12-02 Amendment 2 (LMM-centred environment-level conformal) failed its pre-registered confirmatory test (E14, SoyNAM)
- LMM-E-TOL-CV covered >= 90% in 100% of 18 SoyNAM environments (CP 81-100%) vs LMM-SEP 72% (47-90%); coverage gain HL 0.07 (p_holm < 0.001).
- But LMM-SEP was valid by the RQ1 rule (mean coverage 0.885, CI 0.81-0.95), the rate CIs overlap, and LMM-SEP had the better interval score (HL +2802 kg/ha for LMM-E-TOL-CV) -> pre-registered failure condition met. Reported as such in Results 3.5 / Discussion 4.1.
- LMM-E-TOL (split) is infinite on SoyNAM: 30% of 17 training environments < ceil(1/delta)-1 = 9 calibration environments.
- G2F 2017 (post hoc) had favoured the conformal layer (95% vs 68% of environments); the confirmatory result does not replicate the interval-score side.

## 2026-12-04 Session 22 (novelty iteration 2, G2F development data only)
- Genomic reaction norm with check-estimated environment quality (C4, y = mu + a_g + (1+b_g) h_e): no gain over
  GBLUP + check offset (C3): k=5 interval score 136/145 (dev folds / leave-one-dev-year-out) vs 135/144. Genomic
  slopes b_g are too poorly predicted to help. results/novelty2/dev_a.json, dev_b.json.
- Environment scale from revealed residuals (S1, shrunk to pooled, nu=4): no gain at k<=10 (IS 139/142 vs 135/144 for C3).
- Environment mean does not predict within-environment spread (Spearman rho 0.17 for yield SD, -0.07 for residual SD;
  61 dev envs), so the check-estimated mean cannot set the interval scale.
- Genomic kriging of revealed residuals (family-specific GxE): even with ALL other entries of the trial observed,
  leave-one-out kernel-ridge prediction of a hybrid's within-environment residual reached r = 0.29 (MSE -10%); with
  k = 5 the gain would be negligible. Not pursued.
- Centre choice matters little once checks are revealed: k=5 IS ridge 143, null 147, GBLUP 140, reaction norm 140.
- Amendment 6 X2 placement: the dev winner (genomically diverse checks) did NOT replicate on locked data (k=5 IS:
  G2F 2017 diverse 139 vs random 133; G2F LOYO 135 vs 135; SoyNAM 3831 vs 3647, where "central" was best at 3405).
  No placement rule is consistently better than random; reported as a null result.
- SoyNAM k=1: one revealed entry WIDENS intervals (width 5071 vs 4633 at k=0): within-trial noise makes a single plot a
  poor anchor. Practical minimum ~3 entries.
- G2F leave-one-year-out (all 4 years): GBLUP + 5 checks rate 0.87 [0.78,0.93], slightly below nominal (target inside CI).
