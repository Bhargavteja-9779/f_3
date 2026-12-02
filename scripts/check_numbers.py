#!/usr/bin/env python3
"""Part I.3: every number in the manuscript must come from a results file (placeholder) or be a declared design
constant. Reads manuscript/build/manuscript_marked.md (placeholders wrapped in ⟦ ⟧ by render_manuscript.py); removes
marked values, citation years, section/table/figure/equation references and headings; every remaining number must be
listed in manuscript/number_whitelist.json (design constants fixed in PREREGISTRATION.md, data-source facts, with
justification). With --docx FILE, also checks that every rendered value appears in the DOCX text. Exit 1 on failure."""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
NUM = re.compile(r"(?<![\w.])[-−]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?%?")


def strip(text):
    text = re.sub(r"^# References\s*$.*?(?=^# |\Z)", " ", text, flags=re.M | re.S)  # bibliography only
    text = re.sub(r"⟦[^⟧]*⟧", " ", text)                       # rendered values
    text = re.sub(r"^#+ .*$", " ", text, flags=re.M)                           # headings
    text = re.sub(r"\b(1[89]\d\d|20[0-3]\d)[a-z]?(?=[);,]|\s*[;)])", " ", text)  # citation years (Author, 2017)
    text = re.sub(r"(et al\.,?|and \w+,?|\w+,)\s+(1[89]\d\d|20[0-3]\d)[a-z]?", " ", text)
    text = re.sub(r"\b(Sections?|Tables?|Figures?|Fig\.|Equations?|Eq\.|S)\s*S?\d+(\.\d+)*(\s*(and|,|–|-)\s*S?\d+(\.\d+)*)*", " ", text)
    text = re.sub(r"10\.\d{4,}/\S+", " ", text)                                # DOIs
    text = re.sub(r"\b(commit|record)\s+\S+", " ", text)                       # commit hashes / record ids
    text = re.sub(r"[A-Za-z]+[- ]\d+(\.\d+)+\b", " ", text)                     # versions (SoyNAM 1.6.1, CC-BY-4.0)
    text = re.sub(r"\b(19|20)\d\d[–-](19|20)?\d\d\b", " ", text)               # year ranges
    return text


def main():
    wl = json.load(open(ROOT / "manuscript/number_whitelist.json"))
    allowed = {k for k in wl}
    text = strip((ROOT / "manuscript/build/manuscript_marked.md").read_text())
    bad = sorted({m.group(0) for m in NUM.finditer(text)} - allowed)
    ok = not bad
    if bad:
        print("numbers not traceable to results/ or whitelist:", bad)
    if "--docx" in sys.argv:
        import docx
        dtext = "\n".join(p.text for p in docx.Document(sys.argv[sys.argv.index("--docx") + 1]).paragraphs)
        vals = json.load(open(ROOT / "manuscript/build/rendered_values.json"))
        miss = [v for v in vals if v["value"] not in dtext]
        if miss:
            ok = False; print(f"{len(miss)} rendered values missing from DOCX, e.g. {miss[:5]}")
    print("check_numbers OK" if ok else "check_numbers FAILED"); sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
