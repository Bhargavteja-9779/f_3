"""Fetch Crossref metadata for every DOI in manuscript/references/verification.csv (B.8).
Cache: manuscript/references/crossref_cache.json (committed, so the reference list is rebuildable offline)."""
import csv, json, os, sys, time, urllib.request, urllib.parse
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VER = os.path.join(ROOT, "manuscript/references/verification.csv")
CACHE = os.path.join(ROOT, "manuscript/references/crossref_cache.json")

def fetch(doi):
    url = "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="/")
    req = urllib.request.Request(url, headers={"User-Agent": "gxecp-reference-check/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)["message"]

def main():
    cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    for row in csv.DictReader(open(VER)):
        doi = row["doi_or_url"].strip()
        if not doi.startswith("10.") or doi in cache:
            continue
        try:
            m = fetch(doi)
        except Exception as e:  # record failure, do not invent metadata
            print("FAIL", row["key"], doi, e, file=sys.stderr); continue
        keep = {k: m.get(k) for k in ("DOI", "title", "author", "container-title", "volume", "issue",
                                       "page", "article-number", "issued", "published-print",
                                       "published-online", "publisher", "type", "editor")}
        cache[doi] = keep
        time.sleep(0.2)
    json.dump(cache, open(CACHE, "w"), indent=1, ensure_ascii=False, sort_keys=True)
    print(len(cache), "DOIs cached")

if __name__ == "__main__":
    main()
