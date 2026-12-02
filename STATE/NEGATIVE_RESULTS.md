# NEGATIVE RESULTS

- 2026-11-29 Topic candidates rejected at kill test: C5 (GWAS-preselection leakage; gap largely closed by 2025 wheat preprint),
  C13 (uncertainty-guided training sets; equivalent to CDmean/PEVmean for GBLUP), C15 (shift benchmark; known), C7 (phenomic transfer; incremental).

## 2026-12-02 Amendment 2 (LMM-centred environment-level conformal) failed its pre-registered confirmatory test (E14, SoyNAM)
- LMM-E-TOL-CV covered >= 90% in 100% of 18 SoyNAM environments (CP 81-100%) vs LMM-SEP 72% (47-90%); coverage gain HL 0.07 (p_holm < 0.001).
- But LMM-SEP was valid by the RQ1 rule (mean coverage 0.885, CI 0.81-0.95), the rate CIs overlap, and LMM-SEP had the better interval score (HL +2802 kg/ha for LMM-E-TOL-CV) -> pre-registered failure condition met. Reported as such in Results 3.5 / Discussion 4.1.
- LMM-E-TOL (split) is infinite on SoyNAM: 30% of 17 training environments < ceil(1/delta)-1 = 9 calibration environments.
- G2F 2017 (post hoc) had favoured the conformal layer (95% vs 68% of environments); the confirmatory result does not replicate the interval-score side.
