#!/usr/bin/env python3
"""D.3: measure Frontiers submission->acceptance times from article pages.

Lists DOIs via Crossref (by ISSN, publication date window), samples them with a fixed
seed, fetches each Frontiers article page and parses the embedded JSON payload for
receivedDate, acceptedDate, articleType and section. Writes one CSV per journal.
Usage: scrape_timelines.py <slug> <issn> [--from 2026-03-01] [--until 2026-11-29] [--n 90] [--section-id ID]
"""
import argparse, csv, json, random, re, sys, time, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

UA = {"User-Agent": "research-timeline-sampler/1.0"}
OUT = Path(__file__).resolve().parents[1] / "journal_selection" / "timeline_samples"

def get(url, tries=3):
    for t in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=40) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as e:
            time.sleep(2 + 3 * t)
    return None

def crossref_dois(issn, frm, until):
    dois, cursor = [], "*"
    while True:
        q = urllib.parse.urlencode({"filter": f"from-pub-date:{frm},until-pub-date:{until},type:journal-article",
                                    "rows": 1000, "cursor": cursor, "select": "DOI,published"})
        js = get(f"https://api.crossref.org/journals/{issn}/works?{q}")
        if not js: break
        m = json.loads(js)["message"]
        items = m["items"]
        dois += [i["DOI"] for i in items]
        if len(items) < 1000: break
        cursor = m["next-cursor"]
    return sorted(set(dois))

def parse(doi):
    html = get(f"https://doi.org/{doi}") or get(f"https://www.frontiersin.org/articles/{doi}/full")
    if not html: return None
    m = re.search(r'<script[^>]*id="__NUXT_DATA__"[^>]*>(.*?)</script>', html, re.S)
    if not m: return None
    d = json.loads(m.group(1))
    R = lambda x: d[x] if isinstance(x, int) and 0 <= x < len(d) else x
    out = {"doi": doi}
    for v in d:
        if isinstance(v, dict) and "acceptedDate" in v and "receivedDate" in v:
            out["received"] = R(v["receivedDate"]); out["accepted"] = R(v["acceptedDate"])
            out["published"] = R(v.get("publicationDate"))
            at = R(v.get("articleType")); out["article_type"] = at if isinstance(at, str) else None
            break
    for v in d:
        if isinstance(v, dict) and "articleType" in v and "section" in v:
            sec = R(v["section"])
            if isinstance(sec, dict):
                out["section"] = R(sec.get("name")); out["section_id"] = R(sec.get("id"))
            at = R(v["articleType"])
            if isinstance(at, dict) and not out.get("article_type"): out["article_type"] = R(at.get("name"))
            break
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slug"); ap.add_argument("issn")
    ap.add_argument("--from", dest="frm", default="2026-03-01")
    ap.add_argument("--until", default="2026-11-29")
    ap.add_argument("--n", type=int, default=90)
    ap.add_argument("--seed", type=int, default=3)
    ap.add_argument("--section-id", type=int, default=None)
    ap.add_argument("--tag", default="")
    a = ap.parse_args()
    dois = crossref_dois(a.issn, a.frm, a.until)
    random.Random(a.seed).shuffle(dois)
    pool = dois if a.section_id else dois[: a.n]
    rows = []
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(parse, pool):
            if not r: continue
            if a.section_id and r.get("section_id") != a.section_id: continue
            rows.append(r)
            if a.section_id and len(rows) >= a.n: break
    OUT.mkdir(parents=True, exist_ok=True)
    fn = OUT / f"{a.slug}{a.tag}.csv"
    cols = ["doi", "section", "section_id", "article_type", "received", "accepted", "published"]
    with open(fn, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
    print(f"{a.slug}: crossref DOIs={len(dois)} parsed={len(rows)} -> {fn}")

if __name__ == "__main__":
    main()
