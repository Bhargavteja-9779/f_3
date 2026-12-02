"""Build the reference list (Frontiers Harvard author-date) and cross-check it against in-text citations.

Inputs: manuscript/source/0*.md (citations), manuscript/references/citation_map.csv (cite -> key),
verification.csv (key -> DOI), crossref_cache.json (DOI metadata, from fetch_crossref.py),
manual_refs.json (entries without Crossref records).
Output: manuscript/source/10_references.md. Exit 1 if any citation is unmapped/unverified or any mapped
reference is never cited, or if the year in the text disagrees with the publication year."""
import csv, glob, html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = os.path.join(ROOT, "manuscript/references")
CITE_RE = re.compile(r"([A-Z][\w'\-éíóúñü]+(?: and (?:de los )?[A-Z][\w\-éíóúñü]+| et al\.)?),? \(?((?:19|20)\d\d)[a-z]?")


def cited_in_text():
    txt = "\n".join(open(f).read() for f in sorted(glob.glob(os.path.join(ROOT, "manuscript/source/0*.md"))))
    txt = re.sub(r"<!--.*?-->", "", txt, flags=re.S)
    return {f"{m.group(1).replace('et al.', 'et al.')} {m.group(2)}" for m in CITE_RE.finditer(txt)}


def pub_year(m):
    for k in ("published-print", "issued", "published-online"):
        if m.get(k) and m[k].get("date-parts") and m[k]["date-parts"][0][0]:
            return m[k]["date-parts"][0][0]


def authors(m, n=6):
    out = []
    for a in m.get("author") or []:
        fam = a.get("family") or a.get("name", "")
        giv = a.get("given", "")
        ini = " ".join(p[0].upper() + "." for p in re.split(r"[\s\-]+", giv) if p)
        out.append(f"{fam}, {ini}".strip(", "))
    if len(out) > n:
        return ", ".join(out[:n]) + ", et al."
    return out[0] if len(out) == 1 else ", ".join(out[:-1]) + ", and " + out[-1]


FIX_AUTHOR = {("10.1007/s00122-021-03972-2", "Sánchez"): ("Isidro y Sánchez", "J."),  # Crossref splits the compound surname
              ("10.1093/g3journal/jkag257", "Antonio de Godoy Filho"): ("de Godoy Filho", "Marcos Antonio")}  # middle name filed under family
FIX_JOURNAL = {"GENETICS": "Genetics"}


def fmt_crossref(m):
    for a in m.get("author") or []:
        fix = FIX_AUTHOR.get((m["DOI"].lower(), a.get("family")))
        if fix:
            a["family"], a["given"] = fix
    title = re.sub(r"\s+", " ", (m.get("title") or [""])[0]).strip().rstrip(".")
    title = html.unescape(re.sub(r"<[^>]+>", "", title))
    ct = m.get("container-title") or [""]
    jour = html.unescape(ct[0].replace("®", ""))
    jour = FIX_JOURNAL.get(jour, jour)
    vol, pages = m.get("volume"), m.get("page") or m.get("article-number")
    if m.get("type") == "book-chapter" and len(ct) > 1:  # proceedings volume in a book series
        jour = f"In {html.unescape(ct[1])}, {jour}" + (f" (Berlin, Heidelberg: {m['publisher'].replace(' Berlin Heidelberg', '')})" if m.get("publisher") else "")
    s = f"{authors(m)} ({pub_year(m)}). {title}. {jour}"
    if vol:
        s += f" {vol}"
    if pages:
        s += f", {pages.replace('-', '–')}"
    return s + f". doi: {m['DOI']}"


def main():
    ver = {r["key"]: r for r in csv.DictReader(open(os.path.join(R, "verification.csv")))}
    cache = json.load(open(os.path.join(R, "crossref_cache.json")))
    manual = json.load(open(os.path.join(R, "manual_refs.json")))
    cmap = {r["cite"]: r["key"] for r in csv.DictReader(open(os.path.join(R, "citation_map.csv")))}
    cited = cited_in_text()
    errors, entries = [], {}
    for c in sorted(cited):
        key = cmap.get(c)
        if key is None:
            errors.append(f"unmapped in-text citation: {c}"); continue
        if key in manual:
            entries[key] = manual[key]["text"]
        elif key in ver and ver[key]["doi_or_url"] in cache:
            m = cache[ver[key]["doi_or_url"]]
            if str(pub_year(m)) != c.split()[-1]:
                errors.append(f"year mismatch: text '{c}' vs publication {pub_year(m)} ({key})")
            entries[key] = fmt_crossref(m)
        else:
            errors.append(f"no verified metadata for {c} -> {key}")
        if key not in manual and not ver.get(key, {}).get("status", "").startswith("verified"):
            errors.append(f"not verified in verification.csv: {key}")
    for c, k in cmap.items():
        if c not in cited:
            errors.append(f"mapped but never cited: {c} ({k})")
    lines = sorted(entries.values(), key=lambda s: re.sub(r"[^a-z0-9 ]", "", s.lower().replace("é", "e").replace("í", "i")))
    with open(os.path.join(ROOT, "manuscript/source/10_references.md"), "w") as f:
        f.write("# References\n\n" + "\n\n".join(lines) + "\n")
    print(f"{len(lines)} references written; {len(cited)} distinct in-text citations")
    for e in errors:
        print("ERROR", e)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
