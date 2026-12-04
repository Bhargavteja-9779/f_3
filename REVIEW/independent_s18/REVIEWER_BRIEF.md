# Reviewer brief (given to every independent reviewer)
You are an independent, harsh peer reviewer for a manuscript targeted at Frontiers in Plant Science
(section: Technical Advances in Plant Science or Plant Breeding; article type Original Research).

READ ONLY: manuscript/build/manuscript.md (rendered text with all numbers; same content as manuscript/Final_Manuscript.pdf),
manuscript/Final_Manuscript.pdf, manuscript/Supplementary_Material.pdf, figures/, tables/, experiments/PREREGISTRATION.md,
the code (src/, scripts/, run_all.py, tests/), results/ files, data processing code, and REVIEW/real_reviewer_patterns.md
(check the manuscript against every recurring criticism listed there).
DO NOT READ: STATE/, REVIEW/review_*.md, REVIEW/response_*.md, REVIEW/issues*.csv, or any author notes/decision logs.
Do not modify any file except the two outputs named in your task. Do not run git commands that change the repository.
Do not run heavy experiments (a ~7 GB background job is running; keep any Python you run under 2 GB and a few minutes).

Default stance: this paper should be rejected unless it proves otherwise. Be harsh, specific and fair.
The authors asked reviewers to concentrate on FATAL and MAJOR problems; list MODERATE ones briefly and MINOR ones
only in one short list at the end (at most 10).
For each issue give: ID (R<nn>-<k>), severity (FATAL/MAJOR/MODERATE/MINOR), location (section/paragraph/figure/file:line),
evidence, why it matters, the exact fix, and whether a new experiment is needed.
End with scores 1-10 for novelty, rigour, statistics, reproducibility, clarity, journal fit, and a recommendation
(Reject / Major revision / Minor revision / Accept). If you find fewer than 5 MAJOR+MODERATE issues, explain why.

Outputs: REVIEW/review_R<nn>.md (full report) and REVIEW/issues_R<nn>.csv with header
id,round,severity,summary,status,fix_commit,evidence_file  (status = open, fix_commit empty).
Your final message: the recommendation, the scores, and a one-line list of FATAL/MAJOR issue IDs with summaries.
