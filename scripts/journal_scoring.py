#!/usr/bin/env python3
"""D.4: weighted scoring of journals that pass the hard filters.
Scores (1-5) are judgement calls documented in journal_comparison.md; speed and JIF scores are
derived from measured data by fixed rules below."""
import pandas as pd
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
tl = pd.read_csv(ROOT / "journal_selection/timeline_summary.csv").set_index("sample")
jcr = pd.read_csv(ROOT / "journal_selection/frontiers_jcr2025_table.csv")
name = {"plant_science": "Frontiers in Plant Science", "microbiology": "Frontiers in Microbiology",
        "endocrinology": "Frontiers in Endocrinology", "pharmacology": "Frontiers in Pharmacology",
        "forests_global_change": "Frontiers in Forests and Global Change", "marine_science": "Frontiers in Marine Science",
        "physiology": "Frontiers in Physiology", "public_health": "Frontiers in Public Health",
        "soil_science": "Frontiers in Soil Science", "agronomy": "Frontiers in Agronomy",
        "big_data": "Frontiers in Big Data", "bioinformatics": "Frontiers in Bioinformatics",
        "sustainable_cities": "Frontiers in Sustainable Cities"}
# judgement scores: fit (computational public-data study), similarity of recent papers, reviewer-risk (5 = low risk)
judg = {"plant_science": (5, 4, 4), "microbiology": (4, 4, 4), "endocrinology": (3, 3, 3), "pharmacology": (3, 3, 3),
        "forests_global_change": (4, 3, 4), "marine_science": (4, 4, 4), "physiology": (4, 4, 4),
        "public_health": (3, 3, 3), "soil_science": (3, 3, 4), "agronomy": (4, 3, 4), "big_data": (4, 3, 3),
        "bioinformatics": (4, 4, 3), "sustainable_cities": (2, 2, 3)}
def speed_score(med, n):
    s = 5 if med <= 60 else 4 if med <= 65 else 3 if med <= 70 else 1
    return s - (1 if n < 40 else 0)  # penalise samples below the n>=40 requirement
def jif_score(j): return 5 if j >= 5.5 else 4 if j >= 4.0 else 3 if j >= 3.0 else 2
rows = []
for k, (fit, sim, risk) in judg.items():
    t = tl.loc[k]; jif = float(jcr.set_index("journal").loc[name[k], "JIF_2025"])
    sp, js = speed_score(t["median"], t["n"]), jif_score(jif)
    total = 0.30 * fit + 0.25 * sp + 0.20 * js + 0.15 * sim + 0.10 * risk
    rows.append(dict(journal=name[k], n=int(t["n"]), median_days=t["median"], pct_le70=t["pct_le70"], JIF=jif,
                     fit=fit, speed=sp, jif_score=js, similarity=sim, risk=risk, weighted=round(total, 2)))
out = pd.DataFrame(rows).sort_values("weighted", ascending=False)
out.to_csv(ROOT / "journal_selection/journal_scores.csv", index=False)
print(out.to_string(index=False))
