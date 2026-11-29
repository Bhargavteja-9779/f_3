# Journal comparison (Part D) — generated 2026-11-29

Data files: `frontiers_jcr2025_table.csv` (JCR 2025 quartiles as published by Frontiers), `timeline_samples/*.csv`
(scraped article pages), `timeline_summary.csv` (scripts/timeline_stats.py), `journal_scores.csv` (scripts/journal_scoring.py).

## D.1 Candidates considered (32)
Computational-friendly Frontiers journals from the prompt list plus every Q1 journal in the JCR 2025 table with a
plausible computational/public-data niche.

## D.2 Hard filter 1 — JCR 2025 quartile (Frontiers-reported JIF-rank quartile)
Rejected as not Q1 (JIF quartile Q2/Q3/none): Robotics and AI (Q2), Computer Science (Q3), Neurorobotics (Q2),
Neuroscience (Q2), Remote Sensing (Q2), Environmental Science (Q2), Earth Science (Q3), Energy Research (no JIF),
Ecology and Evolution (Q2), Genetics (Q2), Oncology (Q2), Psychiatry (Q2), Cardiovascular Medicine (Q2),
Sustainable Food Systems (Q2), Materials (Q3), Network Physiology (Q2), Climate (Q2), Water (Q2), Systems Neuroscience (Q2).

Q1 survivors sampled for timelines (20): Artificial Intelligence, Big Data, Digital Health, Bioinformatics,
Computational Neuroscience, Plant Science, Marine Science, Public Health, Medicine, Physiology, Microbiology,
Pharmacology, Human Neuroscience, Radiology, Forests and Global Change, Endocrinology, Aging Neuroscience,
Sustainable Cities, Agronomy, Soil Science.

## D.2 Hard filter 3 — measured median submission→acceptance ≤ 70 d (Original Research, published 2026-03-01..2026-11-29)
| journal | n | median | IQR | %≤50 | %≤70 | verdict |
|---|---|---|---|---|---|---|
| Endocrinology | 65 | 57.0 | 42–82 | 33.8 | 64.6 | pass |
| Plant Science | 73 | 57.0 | 42–77 | 39.7 | 69.9 | pass |
| Pharmacology | 38 | 57.5 | 41–111 | 39.5 | 60.5 | pass (n<40) |
| Microbiology | 64 | 58.0 | 43–98.5 | 35.9 | 60.9 | pass |
| Forests and Global Change | 77 | 62.0 | 45–91 | 35.1 | 55.8 | pass |
| Marine Science | 70 | 63.5 | 42–88 | 35.7 | 57.1 | pass |
| Physiology | 56 | 66.5 | 44–105 | 33.9 | 51.8 | pass |
| Public Health | 67 | 67.0 | 44.5–101.5 | 32.8 | 55.2 | pass |
| Soil Science | 72 | 68.5 | 50–94 | 26.4 | 55.6 | pass |
| Agronomy | 70 | 69.5 | 52–93 | 21.4 | 51.4 | pass |
| Big Data | 66 | 70.0 | 46–102 | 28.8 | 51.5 | pass (boundary) |
| Bioinformatics | 65 | 70.0 | 47–92 | 32.3 | 50.8 | pass (boundary) |
| Sustainable Cities | 57 | 70.0 | 49–92 | 26.3 | 52.6 | pass (boundary) |
| Human Neuroscience | 44 | 72.5 | 40–99 | 31.8 | 45.5 | REJECT |
| Radiology | 54 | 76.5 | 56–112 | 16.7 | 44.4 | REJECT |
| Medicine | 46 | 80.5 | 55–111 | 21.7 | 39.1 | REJECT |
| Computational Neuroscience | 53 | 84.0 | 54–112 | 24.5 | 41.5 | REJECT |
| Artificial Intelligence | 70 | 85.0 | 62–111 | 15.7 | 41.4 | REJECT |
| Digital Health | 39 | 86.0 | 51.5–119.5 | 23.1 | 33.3 | REJECT |
| Aging Neuroscience | 51 | 88.0 | 60.5–124 | 15.7 | 31.4 | REJECT |

No journal meets the preferred ≤ 50-day median; all survivors satisfy the ≤ 70-day hard limit.

## D.2 Hard filter 2 — Clarivate actions
No evidence found of suppression/on-hold for Plant Science (see journal_verification.md). Not checked in depth for the
others because they were outscored.

## D.4 Weighted scoring (survivors)
Weights: fit 30%, speed 25%, JIF/quartile 20%, similarity of recent papers 15%, reviewer-expectation risk 10%.
Speed and JIF scores are rule-based (scripts/journal_scoring.py); fit, similarity and risk are judgement scores:
- Plant Science fit 5: large computational sections (Plant Bioinformatics, Technical Advances in Plant Science,
  Plant Breeding, Sustainable and Intelligent Phytoprotection) and abundant public plant data (genomic prediction
  panels, expression atlases, image sets).
- Microbiology fit 4: good computational niche (AMR genomics, microbiome) but crowded with low-rigour ML.
- Endocrinology / Pharmacology / Public Health fit 3 and risk 3: computational papers there are dominated by
  NHANES/network-pharmacology/Mendelian-randomisation styles that reviewers increasingly treat sceptically.

| journal | weighted |
|---|---|
| Plant Science | 4.75 |
| Microbiology | 4.45 |
| Endocrinology | 3.90 |
| Forests and Global Change | 3.85 |
| Marine Science | 3.80 |
| Physiology | 3.75 |
| Agronomy | 3.60 |
| Soil Science | 3.50 |
| Pharmacology | 3.45 |
| Bioinformatics | 3.45 |
| Big Data | 3.30 |
| Public Health | 3.20 |
| Sustainable Cities | 2.55 |

Selected: **Frontiers in Plant Science** (specialty section fixed after the topic; see selected_journal.md).

## Limitation of timeline measurement
Only published articles are visible; rejected or withdrawn manuscripts are invisible, so these medians are a
lower-bound view of the author experience. Figures are submission→acceptance only; they are not first-decision or
review-duration figures, and acceptance→publication is excluded.
