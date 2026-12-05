# HANDOFF (updated 2026-12-03, session 18)
## Session 24 (branch claude/modest-lamport-wg44hw): merged fervent-ramanujan (session 23). USER: final submission zip, no placeholders; authors P N Bhargav Teja (bhargavteja.pn2023@vitstudent.ac.in) + Ragavan K (2nd, corresponding, ragavan.k@vit.ac.in), SCOPE VIT Vellore; plain-language title "How far can we trust yield predictions for new field trials? Evidence from maize and soybean breeding". Code shipped as Supplementary Data Sheet 1 (git archive). Done: Table 3 + legends Figs 7-9 + TIFFs; cover letter (manuscript/cover/cover_letter.md); scripts/build_package.py (placeholder gate). Cycle-2 review C2: Major revision, no fatal; writer agent applying fixes. Queue: REASON=posthoc_amendment4_after_R0-R13 NT=2 scripts/run_queue.sh "posthoc_soynam_loeo_gblup posthoc_soynam_forward posthoc_soynam_loeo_reveal_checks". Final steps: make results; make manuscript; python scripts/build_package.py.
## Session 23 (branch claude/fervent-ramanujan-vc7wtc): merged nifty-hypatia (session 22) after this branch's session 18 had worked offline (GitHub link broken). Session-18 work kept: independent reviews of the OLD manuscript in REVIEW/independent_s18/ (see README there: cite Kumar et al. 2026 Front. Plant Sci. 10.3389/fpls.2026.2021142 - NOT yet cited; split-method tuning includes calibration envs; PAC needs >=22 cal envs). Session-18 code edits discarded (duplicated Amendment 3).
## Session 22 (branch claude/nifty-hypatia-5azqn9): merged wonderful-fermi (session 21). USER: stop reviews, improve novelty, run experiments, then write.
- Novelty iteration 2 (dev only, scripts/novelty2_dev.py, rule in DECISIONS 2026-12-04): centres ridge/null/GBLUP/genomic reaction norm x scale; selected C3-S0 = GBLUP + check offset. Negatives in NEGATIVE_RESULTS.
- Amendment 5 G2F 2017 (once, logged): C3-S0 k=5 rate 0.89 [0.67,0.99], width 122, IS 133 (best of all methods on 2017; LMM-SEP 176); beats ridge+checks and null+checks (HL -9.9, p<=0.0002). SoyNAM LOEO run: results/novelty2/dev_ts*.json
- Background: SoyNAM post hoc queue (relaunch: REASON=posthoc_amendment4_after_R0-R13 NT=1 scripts/run_queue.sh "posthoc_soynam_loeo_gblup posthoc_soynam_loeo_reveal_checks posthoc_soynam_forward").
## STOPPED by user at end of session 21 (usage limit; continuing in a new account). Nothing running. All results and checkpoints committed.
- Post hoc runs status: DONE release_g2f_forward_null, release_soynam_loeo_null, posthoc_g2f_loyo, posthoc_g2f_forward_gblup, posthoc_g2f_forward_reveal_checks. REMAINING: posthoc_soynam_loeo_gblup (2/10 units + fold checkpoints; ~20 min/unit), posthoc_soynam_loeo_reveal_checks (0/2), posthoc_soynam_forward (0/15; was OOM-killed when a duplicate start ran beside it).
- Relaunch (new account: switch to/create env "f_3" allowing zenodo.org, cran.r-project.org, api.crossref.org; get_data.py; pip install -e .):
    REASON=posthoc_amendment4_after_R0-R13 NT=2 nohup setsid scripts/run_queue.sh "posthoc_soynam_loeo_gblup posthoc_soynam_loeo_reveal_checks posthoc_soynam_forward" >/dev/null 2>&1 &
    nohup setsid scripts/autocommit.sh >/dev/null 2>&1 &
  Never start two SoyNAM jobs at once (~7 GB each, limit 14.3 GB). Keep a Monitor armed (idle sessions lose background jobs).
- Manuscript: all text changes done with placeholders; only the SoyNAM post hoc numbers are pending (render lists them). Then build DOCX/PDF + Supplement, check_numbers, then one fresh review cycle (FATAL/MAJOR only), update issues.csv statuses via a separate verifier.
## Session 21 (branch claude/wonderful-fermi-j8cw70): merged modest-lamport (session 20). Author mode on R0-R13 (user: fix FATAL/MAJOR only, but RUN ALL requested experiments).
- Done: REVIEW/issues.csv (144); null learner + release_*_null (D4); LOYO posthoc_g2f_loyo (D5) + scripts/analysis_loyo.py; Amendment 4 (GBLUP learner, LMM-SEP-het in run_split, SoyNAM forward, check-based reveal, width frontier scripts/analysis_width_frontier.py); Table S1 notes; --final build gate on author checklist; infinite intervals as n/a; Methods 2.7, Results 3.9, Abstract/Intro/Discussion reframed (evaluation study), new title; authors (P N Bhargav Teja; 2nd author placeholder, corresponding; VIT Vellore), no funding, code on request; README/Makefile complete; shift_dev aggregation.
- RUNNING (relaunch if dead; REASON=posthoc_amendment4_after_R0-R13 NT=1 scripts/run_queue.sh "<exps>"): SoyNAM serial chain release_soynam_loeo_null -> posthoc_soynam_forward -> posthoc_soynam_loeo_gblup -> posthoc_soynam_loeo_reveal_checks (one SoyNAM job at a time, ~7 GB each); G2F posthoc_g2f_forward_reveal_checks.
- AFTER RUNS: aggregate, aggregate_secondary, analysis_loyo, analysis_width_frontier, grid_edge, make_tables, make_figures, data_summary, render, check_numbers, build_docx --pdf, build_supplementary. Then VERIFY claims in Results 3.9/Discussion against numbers: G2F GBLUP is the BEST predictor (RMSE 43.9, r 0.42; E-TOL-CV rate 0.895, IS 185 < null 193 < ridge 229) -> soften "genomic information contributes little"/title (failure of ridge came from EC env-mean terms); LMM-SEP-het == LMM-SEP on G2F; check-based reveal worse (dev smoke). Then one fresh review cycle (J.5) focused on FATAL/MAJOR.
## STOPPED by user at end of session 20 (usage limit; continuing in a new account). Nothing running. All review reports committed.
- R0-R13 DONE as 5 fresh subagents (grouped roles; decision in DECISIONS.md). Reports: REVIEW/review_R00..R13.md. Issues: REVIEW/raw/issues_A/B/C/E.csv (group D = R04/R06/R08 was stopped before writing its CSV: extract issues from those md files). Reviewer null-baseline script: REVIEW/raw/null_baseline_R11.py. Not yet merged into REVIEW/issues.csv; no fixes made yet.
- Verdicts: Reject from R00, R05, R07, R11, R12, R13; Major revision (borderline reject) from R01, R02, R03, R09, R10. Same container; data present.
### R0-R13 remediation plan (author mode; user instruction: fix FATAL/MAJOR only)
1. NULL BASELINE (R00-2, R07-1, R11-1 FATAL): add grand-mean (and genotype-mean) learner as a reported, disclosed POST HOC comparator on G2F 2017 and SoyNAM (release_*_null). Grand mean + E-TOL calibration: G2F 94.7% env rate, width 184.5 vs primary E-TOL-CV 73.7% / 170.3; SoyNAM 100% / 4676 vs 94.4% / 4810. Rewrite the claims accordingly.
2. INTEGRITY (R12-1..4 FATAL): Table S1 must list ALL 63 test accesses with why they were repeated (resumes after usage-limit stops; only src change was LightGBM thread count, per R07); disclose Amendment 3 as post hoc (registered after locked results, triggered by a novelty check); report the non-significant pre-registered G2F primary test (Holm p=0.36) and the full test table in the Supplement; AI statement must not claim verification while AUTHOR_VERIFICATION_CHECKLIST is unticked (state it is pending author verification) -> HUMAN item.
3. ABSTRACT OUTCOME SWITCHING (R13-2, R03-3, R07-3): lead with pre-registered primary E-TOL-CV ridge 74% (CI 49-91%); state that all well-covering intervals exceed the pre-registered width rule (2x SD); report the failed confirmatory tests (R11-2).
4. LOYO (R05-1 FATAL, R03-1): leave-one-year-out on development years (R05 found E-TOL-CV 0.905/0.714/0.696, pooled 0.762; E-TOL pooled 0.893). Run it as a disclosed post hoc analysis and report it.
5. WIDTH-MATCHED analysis (R07-2): rate-versus-width frontier, no refitting.
6. Infinite intervals shown as 100% coverage (R09-2): mark them as infinite/NA in Table 2 and Figs 2, 3, 6. E-CQR results must be discussed (R09-1, R01-5).
7. "Plot" -> "entry mean" throughout; fix the last limitation (R03-8, R05-3, R01-3).
8. NOVELTY (R02-1..3, R11-3, R10-3): cite Duchi et al. 2024, Park et al. 2022 (PAC prediction sets), Fisch et al. 2021; drop the "first per-environment guarantee" claim; describe E-TOL guarantee correctly (marginal over envs; E-TOL-CV has none). Reframe as the first MET/genomic-prediction EVALUATION, with the honest negative finding that the coverage comes from width spanning environment-mean spread. J.5 says a MAJOR novelty concern -> E.6.5 novelty loop before more reviews.
9. SoyNAM genomic signal (R01-2, R05-2, R07-5): ridge penalty at grid edge in 90/90 folds, r=0.08. Options: full-marker GBLUP baseline (release_*_gblup), or state as a limitation; also report the SoyNAM forward split already defined in data/splits.
10. Mixed-model comparator misspecified (R01-4, R10-1): heterogeneous-variance LMM, or a limitation.
11. HUMAN items: authors/affiliations, CRediT, funding, code DOI (R00-1); verify G2F yield unit (R00-3); tick AUTHOR_VERIFICATION_CHECKLIST (R00-4/R12-4).
## Session 19 (branch claude/charming-curie-xsxuy0): E.6.5 novelty iteration 1 DONE -> BENCHMARK GATE PASSED (v3_novelty1, novelty 3 = P75).
- Amendment 3 / E15 shift_dev (dev only): CHK-E-TOL-CV rate 0.909 at every common shift m (invariance proposition, Methods 2.4); E-TOL-CV 0.92->0.41, LMM-SEP 0.65->0.27 at m=2. Results 3.6 + Discussion 4.3 paragraphs; shift namespace in render.
- Fixed: p-values rendered as "0.0000" (now peq); sens_soynam rate/min now aggregated like the main analysis (seed-averaged env coverage; 94% not 97%).
- Rescoring subagent's MAJOR weaknesses (input for review R0+): thin novelty/trivial proposition; E-TOL intervals uninformatively wide; single test year (CP CIs wide); SoyNAM ridge penalty at grid edge (no GBLUP/BGLR baseline); repository URL placeholder; many acronyms.
- NEXT: review rounds R0-R13 (fresh subagents; fix fatal/major only per user instruction).

## Session 18 (branch claude/charming-curie-xsxuy0): merged fervent-ramanujan (session 17). sens_soynam finished (90/90). ALL EXPERIMENTS COMPLETE. Last TODO filled (Results 3.8 SoyNAM alpha/delta). Built Final_Manuscript.docx/.pdf (7758 main-text words) and Supplementary_Material.docx/.pdf (pending: none); check_numbers --docx OK.
- Next: benchmark gate (b), tag experiments-v1, reviews R0-R13 (fresh subagents; focus on MAJOR issues per user).
## STOPPED by user at end of session 17 (usage limit; continuing in a new account). Nothing running. All checkpoints committed.
- Status: all SoyNAM release runs COMPLETE; sens_soynam 62/90 fold files (resumes automatically). Relaunch: get_data.py; pip install -e .; NT=1 nohup setsid scripts/run_secondary_queue.sh sens_soynam >/dev/null 2>&1 & ; nohup setsid scripts/autocommit.sh >/dev/null 2>&1 &
- Manuscript: Results 3.8 SoyNAM CV00 + enviromic-distance paragraph written (session 17). Only TODO left: SoyNAM alpha/delta sensitivity sentence (needs sens_soynam; run aggregate_secondary).
- USER INSTRUCTION: focus mainly on MAJOR issues, not minor ones (applies to remaining work and review rounds: fix fatal/major, do not spend effort polishing minor items).
## Session 17 (branch claude/fervent-ramanujan-vc7wtc): ff-merged nifty-hypatia (session 16; contains all branches). Same container as session 12 (data present); verify_state OK; 9 tests pass. Relaunched sens_soynam (2026-12-03T13:46Z, 58/90 files) + autocommit.
## STOPPED by user at end of session 16 (usage limit; continuing in a new account). Nothing running. All checkpoints committed.
- Status: ALL SoyNAM release runs COMPLETE (release_soynam_loeo 15/15, reveal 5/5, lmmbase, cv00_soynam). Only sens_soynam left: 58/90 fold files (resumes automatically).
- Relaunch: switch to env "f_3" (zenodo/CRAN/crossref); get_data.py; pip install -e .; then
    NT=1 nohup setsid scripts/run_secondary_queue.sh sens_soynam >/dev/null 2>&1 &
    nohup setsid scripts/autocommit.sh >/dev/null 2>&1 &
- Manuscript: SoyNAM text written (Results 3.1/3.2, 3.4, 3.6, Discussion, Abstract, width rule). Only TODO left: Results 3.8 SoyNAM sensitivity (needs sens_soynam). Run aggregate under 'ulimit -v 5000000' if a heavy job is running.
## Session 16 (branch claude/nifty-hypatia-5azqn9): merged wonderful-fermi (session 15; contains all branches). release_soynam_loeo COMPLETE (15/15); reveal 4/5; lmmbase + cv00_soynam COMPLETE. Relaunched (2026-12-03T12:02Z): reveal seed 4 || sens_soynam; autocommit. Relaunch if dead: NT=1 scripts/run_queue.sh release_soynam_loeo_reveal & NT=1 scripts/run_secondary_queue.sh sens_soynam & scripts/autocommit.sh &
## Session 15 (branch claude/wonderful-fermi-j8cw70): ff-merged modest-lamport (session 14; contains all branches). Env "f_3"; data rebuilt; verify_state OK; 9 tests pass. Relaunched reveal || release_soynam_loeo -> sens_soynam; autocommit.
## STOPPED by user at end of session 14 (usage limit; continuing in a new account). Nothing running. All checkpoints committed.
- Status: release_soynam_loeo 12/15 seeds DONE (last unit e8f7c3f8e1: seeds 0-1 DONE, seed 2 at 2/18 folds, seeds 3-4 to do; ~1.3 h); reveal 4/5 DONE (seed 4 at 6/18; ~1 h); lmmbase + cv00_soynam COMPLETE; sens_soynam 3 folds.
- Relaunch with the same 3 commands as the session-9 block (resume is automatic). New account: switch to/create env "f_3" allowing zenodo.org, cran.r-project.org, api.crossref.org; then get_data.py, pip install -e .
## Session 14 (branch claude/modest-lamport-wg44hw): ff-merged charming-curie (session 13; contains all branches). Switched to env "f_3"; data rebuilt; verify_state OK; 9 tests pass. Status at relaunch: release_soynam_loeo 10/15 seeds DONE (last unit e8f7c3f8e1 seed 0 at 13/18 folds); reveal 4/5 DONE (seed 4 at 2/18); sens_soynam 3 folds. Relaunched reveal || release_soynam_loeo -> sens_soynam; autocommit.
## Session 13 (branch claude/charming-curie-xsxuy0): merged fervent-ramanujan (session 12; contains all branches). Same container as session 9 (data present, checksums ok); verify_state OK; 9 tests pass. Relaunched reveal || release_soynam_loeo -> sens_soynam; autocommit. Status: release_soynam_loeo 9/15 DONE; reveal 3/5 DONE + 14 folds; sens_soynam 3 folds.
## STOPPED by user at end of session 12 (usage limit; continuing in a new account). Nothing running. All checkpoints committed.
- Status: release_soynam_loeo 9/15 units DONE (+ seed_4 of unit 14dd966be9 at 4 folds); reveal 3/5 DONE (+ seed 3 at 14/18 folds); lmmbase 5/5 DONE; cv00_soynam COMPLETE; sens_soynam 3 folds.
- Relaunch with the same 3 commands as the session-9 block (resume is automatic). New account: environment must allow zenodo.org, cran.r-project.org, api.crossref.org (api.openalex.org useful).
## Session 12 (branch claude/fervent-ramanujan-vc7wtc): ff-merged nifty-hypatia (session 11; contains all branches). Default env now allows zenodo/CRAN/crossref; data rebuilt (checksums ok); verify_state OK; 9 tests pass. Relaunched (2026-12-03T07:28Z) reveal || release_soynam_loeo -> sens_soynam; autocommit. Status at relaunch: release_soynam_loeo 7/15 units DONE; reveal 3/5 DONE.
## Session 11 (branch claude/nifty-hypatia-5azqn9): ff-merged wonderful-fermi (session 10). Switched to env "f_3"; data rebuilt; verify_state OK; 9 tests pass. Relaunched per session-9 block (2026-12-03T06:25Z): reveal || release_soynam_loeo -> sens_soynam; autocommit.
## STOPPED by user at end of session 10 (usage limit; continuing in a new account). Nothing running. All checkpoints committed.
- Status: release_soynam_loeo 6/15 units DONE + fold checkpoints; reveal 2/5 DONE + 14 fold checkpoints; lmmbase 5/5 DONE; cv00_soynam COMPLETE; sens_soynam 3 folds.
- Relaunch with the same 3 commands as the session-9 block below (resume is automatic). New account: switch/create env allowing zenodo.org, cran.r-project.org, api.crossref.org.
## Session 10 (branch claude/wonderful-fermi-j8cw70): merged charming-curie (session 9). Switched to env "f_3"; data rebuilt; verify_state OK; 9 tests pass. Relaunched per session-9 block: reveal || release_soynam_loeo -> sens_soynam; autocommit.
## STOPPED by user at end of session 9 (usage limit; continuing in a new account). Nothing running. All checkpoints committed.
- Status: release_soynam_loeo 4/15 units DONE + 11 fold checkpoints; reveal 2/5 DONE + 7 folds; lmmbase 5/5 DONE (E14 written up: pre-registered failure condition met); cv00_soynam COMPLETE; sens_soynam 3 folds.
- Relaunch (2 jobs only; release_soynam_loeo and sens_soynam are heavy ~7 GB):
    NT=1 nohup setsid scripts/run_queue.sh "release_soynam_loeo_reveal" >/dev/null 2>&1 &
    NT=1 nohup setsid bash -c 'scripts/run_queue.sh release_soynam_loeo; scripts/run_secondary_queue.sh sens_soynam' >/dev/null 2>&1 &
    nohup setsid scripts/autocommit.sh >/dev/null 2>&1 &
- Keep the session active (re-arm a Monitor every 30 min): idle sessions get their worker restarted, which kills the jobs.
- New account: the environment must allow zenodo.org and cran.r-project.org (and api.crossref.org for references).
## Session 9 (branch claude/charming-curie-xsxuy0): ff-merged trusting-galileo (session 8). Default env allows zenodo/CRAN; data rebuilt (checksums ok); verify_state OK; 9 tests pass. Status: release_soynam_loeo 3/15 units DONE; reveal 2/5 DONE; lmmbase 5/5 DONE; cv00_soynam COMPLETE; sens_soynam 3 folds. Relaunched: reveal (light) || release_soynam_loeo -> sens_soynam (heavy chain).
## Session 8 (branch claude/trusting-galileo-k9rs13): ff-merged happy-lamport (session 7 died ~10:04Z). Network already allows zenodo/CRAN/crossref; data rebuilt (checksums ok); `pip install -e .` needed for gxecp; verify_state OK; 9 tests pass.
- 10:55Z relaunched per RELAUNCH block. Status at relaunch: release_soynam_loeo 3/15 units DONE; lmmbase 4/5 DONE (seed 4 at 6/18 folds); reveal 1/5 DONE (seed 1 at 16/18); cv00_soynam COMPLETE; sens_soynam 3 folds.
## Session 7 (branch claude/happy-lamport-63rpli): env "f_3" recreated (new account), data rebuilt, queues relaunched per RELAUNCH block.
- 08:37Z status: release_soynam_loeo rn_ridge abs seeds 0-2 DONE; cv00_soynam COMPLETE (450/450, exit 0); lmmbase running (heavy, then sens_soynam); reveal running. release_soynam_loeo was OOM-killed (exit 137) when lmmbase started -> relaunched ~08:50Z (fold checkpoints resume).
- 09:06Z release_soynam_loeo OOM-killed again (seed 3 fold 0 peaks 7.6 GB beside lmmbase 6.9 GB). Moved into the serial heavy chain: lmmbase (running) -> release_soynam_loeo -> sens_soynam; reveal runs in parallel (light, 1.6 GB).
- New this session: scripts/build_supplementary.py (manuscript/Supplementary_Material.docx/.pdf; only Table S4 SoyNAM pending; --final fails on pending); scripts/grid_edge.py -> results/grid_edge.json (SoyNAM rn_ridge penalty at grid max in 54/54 folds; G2F 0/10), rendered into Limitations (grid namespace). Rerun grid_edge.py before render after runs finish.
## STOPPED by user at end of session 6 (usage limit; continuing in a new account). Nothing running. All checkpoints committed.
- Status: release_soynam_loeo 2 units DONE + seed 2 at 17/18 folds; reveal seed 0 DONE + seed 1 partial; lmmbase 1 fold; cv00_soynam 450 partial files; sens_soynam 3 folds.
- New account: create a personal cloud env 'f_3' allowing zenodo.org, cran.r-project.org, api.crossref.org (via create_environment with switch_session network_only), then get_data.py.
- Worker restarts appear to happen when the session is idle; relaunch per RELAUNCH block whenever jobs are found dead.
## Session 6 (branch claude/happy-fermi-90jt0m): env "f_3" recreated in new account; data rebuilt; SoyNAM queues relaunched per RELAUNCH block.
- 07:46Z queues relaunched + autocommit (every 15 min). New fold checkpoints confirmed by 07:51Z; expect ~4.5 h (release) and ~5.5 h (reveal), then lmmbase and sens_soynam serially. References expanded to 59 (Crossref-verified); rejected candidates incl. Mallick 2026 hierarchical CP (arXiv, unverifiable here) -> R2 should check it.
- 08:09Z worker restarted ~07:58Z (session idle) and killed jobs; relaunched from checkpoints. Background jobs appear to survive only while the session is active.
## STOPPED by user at end of session 5 (usage limit; continuing in a new account). Nothing running. All checkpoints committed.
- Status: release_soynam_loeo 2 units DONE (rn_ridge abs seeds 0,1) + 6 fold checkpoints; reveal 1 unit DONE (seed 0) + 1 fold; lmmbase 1 fold; cv00_soynam 391 partial files; sens_soynam 3 folds.
- New account: create/choose a cloud env allowing zenodo.org, cran.r-project.org, api.crossref.org (session 5 used personal env "f_3"; a new account will not have it -> HUMAN BLOCKER only if hosts cannot be allowed: upload data/raw files).
## Session 5 (branch claude/adoring-noether-rlnkeg): personal cloud env "f_3" (zenodo.org + cran.r-project.org) created and used; future sessions should pick environment "f_3". Data rebuilt, checksums ok. SoyNAM queues relaunched per RELAUNCH block below (~05:00Z). Measured: release fold ~70 s (≈4.5 h left), reveal fold ~270 s (≈5.5 h left), then lmmbase and sens_soynam serial after cv00_soynam.
- Session 5 also built: reference list (scripts/fetch_crossref.py -> crossref_cache.json; scripts/build_references.py -> manuscript/source/10_references.md, 33 refs, cross-checked); scripts/build_docx.py (Frontiers layout, line/page numbers, editable Tables 1-2 from CSV, --draft allows TODOs, --pdf); make_tables writes table2_main / tableS_enviromic. Draft DOCX/PDF in manuscript/.
- Still to do after runs: fill 7 SoyNAM TODO slots; count SoyNAM folds whose ridge alpha hit grid max (1e6) from results and state it in Methods/Limitations; supplementary DOCX (Tables S1-S5, Figs S1-S5); reference list is short (33; target 50-80) -> R2/R9 will judge; 5 manual refs flagged 'check' in manual_refs.json -> add to AUTHOR_VERIFICATION_CHECKLIST.
## STOPPED by user at end of session 4 (usage limit; continuing in a new account). Nothing running. All checkpoints committed.
- Status: release_soynam_loeo rn_ridge/absolute seed 0 DONE, seed 1 partly checkpointed; reveal seed 0 checkpointed (16 folds); lmmbase 1 fold; cv00_soynam partial (results/secondary/cv00_soynam); sens_soynam 3 folds.
- New account: the Default environment network allowlist must include zenodo.org and cran.r-project.org for scripts/get_data.py (otherwise HUMAN BLOCKER: upload data/raw files).
## Session 4 (branch claude/charming-curie-xsxuy0): network allowlist on Default env now includes zenodo.org + cran.r-project.org (user env edit); data re-downloaded, checksums ok; 9 tests pass. Queues relaunched 22:20Z with same commands as below (NT=1 for each run_all queue); calsize finished (all units). Session 4 also: Results 3.3-3.8 (G2F) and Discussion drafted with placeholders (SoyNAM slots are <!-- TODO --> comments); new render namespaces point/diag/dist; make_tables adds calsize/sensitivity/LMM-centred tables. References cited but NOT yet in verification.csv: Gneiting & Raftery 2007, Ke et al. 2017 (LightGBM), Duchi et al. 2024, Song et al. 2017, Diers et al. 2018 (SoyNAM), Sarzaeim et al. (G2F release) -> verify before DOCX. Known: SoyNAM rn_ridge tuned penalty hit grid maximum (alpha=1e6) on fold 0 -> mention in Methods/limitations, do not change (frozen).
## Done
- Journal: Frontiers in Plant Science (section: Technical Advances in Plant Science preferred; most GP/GxE papers
  sit in Plant Breeding — decide at submission). journal_selection/.
- Topic: environment-level conformal prediction intervals for genomic prediction in untested environments.
- Literature matrix (88), novelty map, kill test; benchmark reference set (20) scored; gate v1 (planned) PASSED.
- Pre-registration (prereg-v1 = 0130f09) + Amendment 1 (check-informed intervals, 9faa2b0) — both before release runs.
- E1 dev_g2f complete (20 units). Enviromic diagnostic: EC do not predict env error scale -> RQ3 likely null.
## STOPPED by user at end of session 3 (usage limit) — nothing running. Was running (session 3, background; logs /tmp/claude-0/q_*.log, s_*.log, queue.log)
- Q1: dev_g2f_reveal (E9) -> release_soynam_loeo_reveal (E11). Q2: release_soynam_loeo (E3, restarted with fold checkpoints).
- Q3: secondary calsize (E4) -> permec_dev (E6 dev). Q4: dev_g2f_lmmbase (E12) -> release_g2f_forward_lmmbase (E13, post hoc) -> release_soynam_loeo_lmmbase (E14, confirmatory).
- scripts/autocommit.sh commits+pushes results/ every 15 min (incl. fold_k.json checkpoints). If the session dies, rerun:
  `scripts/run_queue.sh "dev_g2f_reveal release_soynam_loeo_reveal"`; `scripts/run_queue.sh release_soynam_loeo`;
  `NT=1 scripts/run_queue.sh "dev_g2f_lmmbase release_g2f_forward_lmmbase release_soynam_loeo_lmmbase"`;
  `scripts/run_secondary_queue.sh "calsize permec_dev"`; then `scripts/run_secondary_queue.sh "sens_g2f sens_soynam cv00_soynam"`;
  plus `nohup setsid scripts/autocommit.sh &`. SoyNAM folds take ~10+ min each under 4-job contention (18 folds/unit).
## Status at stop
- E9 dev_g2f_reveal DONE (5 seeds). E12 dev_g2f_lmmbase seeds 0-3 DONE (seed 4 pending). E4 calsize partially done (results/secondary/calsize). E3/E11/E13/E14 not finished (SoyNAM had no completed fold; ~10+ min per fold under load).
## Done this session
- get_data.py builds processed arrays; Amendment 2 (LMM-centred env-level conformal) registered ec85c43 BEFORE any SoyNAM result.
- Introduction, Methods (prior), statements drafted (manuscript/source); number pipeline: data_summary.py -> render_manuscript.py -> check_numbers.py (passes); style_lint passes.
- Figure 1 (design schematic); aggregate_secondary.py; analysis_distance.py (RQ5); REVIEW/real_reviewer_patterns.md (23 sources).
## Next three actions
1. When runs finish: `python scripts/aggregate.py && python scripts/aggregate_secondary.py && python scripts/analysis_distance.py && python scripts/make_tables.py && python scripts/make_figures.py`.
2. Add figures for reveal-k curve, calsize curve, LMM-centred comparison; update Methods with Amendment 2; write Results (by RQ) and Discussion with placeholders; Abstract; title (H.2).
3. Build DOCX, then benchmark gate (b) and start review rounds R0-R13 with fresh subagents (J), using REVIEW/real_reviewer_patterns.md.
## Known problems
- REML s2ENV differs ~0.03% between session 2 and 3 (759.61 vs 759.86, E9 seed0 fold0), likely BLAS thread count; report as numerical tolerance.
- Tag pushes refused by proxy (403): tags local, recorded in STATE/tags.md.
- J.2b done (OpenReview reviews not retrievable: bot challenge). Subagent created a personal cloud environment 'f_3' allowing review hosts (user-approved).
- G2F yield unit unverified (range consistent with bu/acre); SoyNAM coordinates assumed.
## RELAUNCH after any worker restart / new session (background jobs die; fold checkpoints resume automatically)
    NT=1 nohup setsid scripts/run_queue.sh "release_soynam_loeo_reveal" >/dev/null 2>&1 &
    NT=1 nohup setsid bash -c 'scripts/run_queue.sh release_soynam_loeo_lmmbase; scripts/run_queue.sh release_soynam_loeo; scripts/run_secondary_queue.sh sens_soynam' >/dev/null 2>&1 &
(session 7: cv00_soynam COMPLETE; release_soynam_loeo is HEAVY too (fold 0 of a new seed peaks ~7.6 GB; OOM-killed twice beside lmmbase) -> now in the serial heavy chain)
    nohup setsid scripts/autocommit.sh >/dev/null 2>&1 &
(skip any experiment already DONE; heavy jobs cv00/lmmbase/sens must stay serial: ~7 GB each, limit 14.3 GB)
## Time estimate (session 4, measured; superseded below)
- AFTER the LightGBM thread fix (commit 426d14f): SoyNAM release fold ~110 s (rn_ridge) -> release_soynam_loeo ~8 h, reveal ~3 h. BEFORE the fix: SoyNAM release fold ~6.5 min with 4 concurrent jobs (LightGBM quantile baselines dominate). release_soynam_loeo = 3 units x 5 seeds x 18 folds = 270 folds (~29 h serial); release_soynam_loeo_reveal = 90 folds (~10 h); release_soynam_loeo_lmmbase = 90 folds (time TBD); sens_soynam/cv00_soynam secondary. When a core frees, split release_soynam_loeo by unit: `python3 run_all.py --mode full --experiment release_soynam_loeo --learner main_ridge --target absolute --release --reason prereg-v1_release_run_frozen_code` (units are independent; DONE/fold checkpoints prevent double work only within a unit, so never run the same unit twice).
- Memory (cgroup limit 14.3 GB): sens_soynam, cv00_soynam and release_soynam_loeo_lmmbase need ~7+ GB each; run only ONE of them at a time, with at most 2 other light (~1.7 GB) jobs. Parallel main_ridge unit was stopped for this reason (its fold checkpoints remain and will be resumed by the main release_soynam_loeo process).
## HUMAN BLOCKERS
- None.
