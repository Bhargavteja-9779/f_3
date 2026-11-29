# Journal metric verification (D.5) — all accessed 2026-11-29

| metric | value | source | notes |
|---|---|---|---|
| JCR 2025 JIF + JIF-rank quartile for all Frontiers journals | table in frontiers_jcr2025_table.csv | https://www.frontiersin.org/about/impact ("Following the 2026 release of the ... Journal Citation Report (JCR 2025)") | Publisher-reported; parsed by script from HTML |
| Plant Science JIF 2025 | 5.9 | Frontiers impact page | publisher-reported |
| Plant Science JCR category / rank / quartile | Plant Sciences (SCIE), JIF rank 33/286, Q1 | https://www.letpub.com/journal-selector/journal/9448 (independent mirror of JCR data) | page does not print the JCR year; CiteScore shown (10.8) matches the 2025 CiteScore on the Frontiers page, consistent with current data. 33/286 = top 11.5% → Q1 |
| JCR 2026 release date | 17 June 2026 | https://www.aap.com.au/aapreleases/cision20260617ae85359/ (Clarivate press release) | |
| Suppression / on-hold status, Plant Science | none found | web searches (Retraction Watch, Clarivate pages); LetPub lists SCIE indexing | Clarivate's 2026 suppressed-title list (zendesk) returned HTTP 403; listed as UNVERIFIABLE in selected_journal.md. Human must check Master Journal List. |
| Submission→acceptance timelines | timeline_summary.csv | Frontiers article pages (Received/Accepted dates in embedded JSON), DOIs listed by Crossref API | scripts/scrape_timelines.py, seed 3 |
| Word limit (Original Research) | 12,000 | https://www.frontiersin.org/journals/plant-science/for-authors/article-types | |
| Reference style | Harvard (author-date) | verified on a 2026 Plant Science article (10.3389/fpls.2026.1811992) in-text citations "(Ahmed et al., 1992 ; ...)" | |
| APC | up to CHF 3,150 (DOAJ); USD 2,950 (researcher.life) | https://doaj.org/toc/1664-462X ; third-party | Fees page renders client-side; exact current A-type fee UNVERIFIED |
| Other JCR quartiles (Microbiology, Endocrinology, ...) | per Frontiers table | Frontiers impact page only | not independently verified (journals not selected) |
