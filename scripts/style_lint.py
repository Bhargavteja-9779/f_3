#!/usr/bin/env python3
"""Part I.2 style linter. Usage: style_lint.py <file.md|file.docx> [--strict]
Reports banned phrases, rationed words, em-dash density, sentence-length variance, repeated sentence
openers, rhetorical questions, and Results/Discussion paragraphs lacking any number or citation."""
import re, sys, statistics
from collections import Counter

BANNED = [r"\bdelv\w*", r"\btapestr\w*", r"\brealm\b", r"\blandscape\b", r"\bintricate\w*", r"\bmeticulous\w*",
          r"\bpivotal\b", r"\bparamount\b", r"\bseamless\w*", r"\bcutting-edge\b", r"\bgroundbreaking\b",
          r"\brevolutionary\b", r"\bunprecedented\b", r"\bgame-changer\b", r"\bharness(es|ing)? the power\b",
          r"\bunlock\w*", r"\bshed(s|ding)? light on\b", r"\bpave(s|d)? the way\b", r"\ba testament to\b",
          r"\bplays? an? (crucial|vital) role\b", r"\bin today's world\b", r"\bin the era of\b",
          r"\bit is worth noting\b", r"\bit is important to note\b", r"(^|\.\s+)Notably,", r"\bleverag\w*",
          r"(^|\n)In conclusion,"]
RATION = {r"\bnovel\b": 2, r"\bnot only\b": 1}
FLAG_WORDS = [r"\brobust\w*", r"\bsignificant\w*"]  # reported for manual check of correct use
CHAIN = re.compile(r"\b(Moreover|Furthermore|Additionally)\b")

def read(path):
    if path.endswith(".docx"):
        import docx
        return "\n\n".join(p.text for p in docx.Document(path).paragraphs)
    return open(path, encoding="utf-8").read()

def main():
    path = sys.argv[1]; strict = "--strict" in sys.argv
    text = read(path)
    # drop references section and placeholders/code blocks
    body = re.split(r"\n#+\s*References\b|\nReferences\n", text)[0]
    body = re.sub(r"```.*?```", "", body, flags=re.S)
    problems = 0
    print(f"== style_lint {path}")
    for pat in BANNED:
        hits = re.findall(pat, body, flags=re.I | re.M)
        if hits:
            problems += len(hits); print(f"BANNED  {pat}: {len(hits)}")
    for pat, mx in RATION.items():
        n = len(re.findall(pat, body, flags=re.I))
        if n > mx: problems += 1; print(f"RATION  {pat}: {n} > {mx}")
    for pat in FLAG_WORDS:
        n = len(re.findall(pat, body, flags=re.I))
        if n: print(f"CHECK   {pat}: {n} (verify each use is measured/statistical)")
    words = len(body.split()); pages = max(1, words / 500)
    em = body.count("—")
    if em > pages: problems += 1; print(f"EMDASH  {em} em-dashes for ~{pages:.0f} pages (limit 1/page)")
    chains = len(CHAIN.findall(body))
    if chains > 3: problems += 1; print(f"CHAIN   Moreover/Furthermore/Additionally used {chains} times")
    rq = [s for s in re.findall(r"[^.!?\n]*\?", re.sub(r"(?m)^#+ .*$", "", body)) if len(s.split()) > 3 and not s.strip().startswith("#")]
    if rq: problems += len(rq); print(f"RHETQ   {len(rq)} question sentences")
    sents = [s for s in re.split(r"(?<=[.!?])\s+", re.sub(r"\s+", " ", body)) if len(s.split()) > 2]
    lens = [len(s.split()) for s in sents]
    if len(lens) > 5:
        print(f"SENTLEN mean {statistics.mean(lens):.1f}, sd {statistics.pstdev(lens):.1f} (aim sd >= 6)")
        if statistics.pstdev(lens) < 6: problems += 1
    openers = Counter(" ".join(s.split()[:2]).lower() for s in sents)
    for o, c in openers.most_common(5):
        if c >= 4: problems += 1; print(f"OPENER  '{o}' starts {c} sentences")
    # Results / Discussion paragraphs without numbers or citations
    m = re.search(r"\n#+\s*(\d+\s*)?Results\b(.*?)(\n#+\s*(\d+\s*)?(Conclusion|Data availability)|\Z)", body, flags=re.S | re.I)
    if m:
        for para in re.split(r"\n\s*\n", m.group(2)):
            p = para.strip()
            if not p or p.startswith("#") or p.startswith("|") or len(p.split()) < 25: continue
            if not re.search(r"\d|\(\w[^)]*\d{4}[a-z]?\)|\{\{", p):
                problems += 1; print(f"NOEVID  paragraph without number/citation: '{p[:80]}...'")
    print(f"== {problems} problem(s), {words} words")
    sys.exit(1 if (strict and problems) else 0)

if __name__ == "__main__":
    main()
