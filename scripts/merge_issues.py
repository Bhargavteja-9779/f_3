"""Merge raw reviewer issue lists (REVIEW/raw/issues_*.csv and group-D markdown) into REVIEW/issues.csv (J.2)."""
import csv, glob, re, pathlib
root = pathlib.Path(__file__).resolve().parents[1]
rows = {}
for f in sorted(glob.glob(str(root / "REVIEW/raw/issues_*.csv"))):
    for r in csv.DictReader(open(f)):
        rid = r["id"].strip()
        rows[rid] = dict(id=rid, round=r.get("round", "1"), severity=r["severity"].strip().upper(),
                         summary=r["summary"].strip(), needs_experiment=r.get("needs_experiment", ""),
                         evidence_file=f"REVIEW/review_{rid.split('-')[0]}.md")
pat_h = re.compile(r"^### (R\d\d-\d+) (FATAL|MAJOR|MODERATE|MINOR): (.+)$")
pat_m = re.compile(r"^- (R\d\d-\d+) (FATAL|MAJOR|MODERATE|MINOR): (.+)$")
for md in ["R04", "R06", "R08"]:
    p = root / f"REVIEW/review_{md}.md"
    for line in p.read_text().splitlines():
        m = pat_h.match(line) or pat_m.match(line)
        if m and m.group(1) not in rows:
            rows[m.group(1)] = dict(id=m.group(1), round="1", severity=m.group(2), summary=m.group(3).strip(),
                                    needs_experiment="", evidence_file=f"REVIEW/review_{md}.md")
old = {}
out = root / "REVIEW/issues.csv"
if out.exists():
    old = {r["id"]: r for r in csv.DictReader(open(out))}
cols = ["id", "round", "severity", "summary", "status", "fix_commit", "evidence_file", "needs_experiment"]
key = lambda i: (int(i.split("-")[0][1:]), int(i.split("-")[1]))
with open(out, "w", newline="") as fh:
    w = csv.DictWriter(fh, cols); w.writeheader()
    for rid in sorted(rows, key=key):
        r = rows[rid]; o = old.get(rid, {})
        r["status"] = o.get("status", "open"); r["fix_commit"] = o.get("fix_commit", "")
        w.writerow({c: r.get(c, "") for c in cols})
from collections import Counter
c = Counter(r["severity"] for r in rows.values())
print(len(rows), dict(c))
