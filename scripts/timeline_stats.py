#!/usr/bin/env python3
"""D.3: compute submission->acceptance statistics for Original Research articles."""
import glob, json, sys
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
rows = []
for fn in sorted(glob.glob(str(ROOT / "journal_selection/timeline_samples/*.csv"))):
    df = pd.read_csv(fn)
    df = df[df.article_type == "Original Research"].dropna(subset=["received", "accepted"])
    d = (pd.to_datetime(df.accepted) - pd.to_datetime(df.received)).dt.days
    if len(d) == 0: continue
    rows.append(dict(sample=Path(fn).stem, n=len(d), median=d.median(), q25=d.quantile(.25), q75=d.quantile(.75),
                     p10=d.quantile(.1), p90=d.quantile(.9), pct_le50=round(100*(d <= 50).mean(), 1),
                     pct_le70=round(100*(d <= 70).mean(), 1)))
out = pd.DataFrame(rows).sort_values("median")
out.to_csv(ROOT / "journal_selection/timeline_summary.csv", index=False)
print(out.to_string(index=False))
