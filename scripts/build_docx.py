#!/usr/bin/env python3
"""Build manuscript/Final_Manuscript.docx (K.3) from manuscript/build/manuscript.md (rendered by render_manuscript.py).

Frontiers layout: title block, word/figure/table counts, Abstract, main text, end statements, References, figure legends,
tables (editable). Figures are submitted as separate files (figures/*.tiff) per the author guidelines, so only their legends
appear here. `[[table: path.csv]]` lines are replaced by editable tables built from the CSV written by make_tables.py.
Post-processing: single spacing, Times New Roman 12 pt, continuous line numbers, page numbers in the footer.
With --pdf also converts the DOCX to PDF via LibreOffice. Leftover TODO comments make the build fail unless --draft.
--final (submission build) also refuses while AUTHOR_VERIFICATION_CHECKLIST.md has unticked items."""
import re, subprocess, sys, tempfile
from pathlib import Path
import pandas as pd
import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "manuscript/build/manuscript.md"
OUT = ROOT / "manuscript/Final_Manuscript.docx"
MAIN = re.compile(r"^\d+ ")  # numbered main-text sections
END_ORDER = ["Data availability statement", "Ethics statement", "Author contributions", "Funding", "Acknowledgments",
             "Conflict of interest", "Generative AI statement", "Supplementary material", "References",
             "Figure legends", "Tables"]


def sections(md):
    parts = re.split(r"^# (.+)$", md, flags=re.M)
    title_block, out = parts[0], []
    for i in range(1, len(parts), 2):
        out.append((parts[i].strip(), parts[i + 1]))
    return title_block, out


def csv_table(m):
    df = pd.read_csv(ROOT / m.group(1).strip(), dtype=str).fillna("")
    if df.empty:
        return "*[table pending: no results yet]*"
    if "Dataset" in df.columns:  # one sub-header row per dataset instead of a repeated column
        rows = []
        for ds, g in df.groupby("Dataset", sort=False):
            rows.append({c: (f"**{ds}**" if i == 0 else "") for i, c in enumerate(df.columns[1:])})
            rows += g.drop(columns="Dataset").to_dict("records")
        df = pd.DataFrame(rows)
    return df.to_markdown(index=False, tablefmt="pipe")


def words(text):
    return len(re.findall(r"[A-Za-z0-9][\w\-–.,%/]*", text))


def assemble(md, draft):
    todos = re.findall(r"<!--\s*TODO.*?-->", md, flags=re.S)
    if todos and not draft:
        sys.exit(f"{len(todos)} TODO comments left in the manuscript; use --draft to build anyway")
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
    md = re.sub(r"^\[\[table:\s*(.+?)\]\]\s*$", csv_table, md, flags=re.M)
    head, secs = sections(md)
    title = re.search(r"^# (.+)$", head, flags=re.M)
    if title is None:  # title is the first '# ' heading -> first section
        title_text, head_body = secs[0]
        secs = secs[1:]
    else:
        title_text, head_body = title.group(1), head
    d = dict(secs)
    main = [(t, b) for t, b in secs if MAIN.match(t)]
    n_words = sum(words(re.sub(r"^#+ .*$", "", b, flags=re.M)) for _, b in main)
    n_fig = len(re.findall(r"^\*\*Figure \d+\.\*\*", d.get("Figure legends", ""), flags=re.M))
    n_tab = len(re.findall(r"^\*\*Table \d+\.\*\*", d.get("Tables", ""), flags=re.M))
    counts = f"Word count (main text): {n_words}. Figures: {n_fig}. Tables: {n_tab}."
    body = [f"# {title_text}\n", head_body.strip() + "\n", counts + "\n"]
    body.append(f"# Abstract\n{d['Abstract']}")
    body += [f"# {t}\n{b}" for t, b in main]
    for t in END_ORDER:
        if t in d:
            body.append(f"# {t}\n{d[t]}")
    missing = [t for t, _ in secs if t != "Abstract" and not MAIN.match(t) and t not in END_ORDER]
    if missing:
        sys.exit(f"sections not placed: {missing}")
    if draft and todos:
        body.insert(1, f"**DRAFT: {len(todos)} result slots still pending (SoyNAM runs).**\n")
    return "\n\n".join(body), n_words


def line_numbers_and_footer(doc):
    for s in doc.sections:
        ln = OxmlElement("w:lnNumType")
        ln.set(qn("w:countBy"), "1"); ln.set(qn("w:restart"), "continuous")
        s._sectPr.append(ln)
        p = s.footer.paragraphs[0] if s.footer.paragraphs else s.footer.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        for tag, txt in (("begin", None), (None, "PAGE"), ("end", None)):
            if tag:
                el = OxmlElement("w:fldChar"); el.set(qn("w:fldCharType"), tag)
            else:
                el = OxmlElement("w:instrText"); el.set(qn("xml:space"), "preserve"); el.text = txt
            run._r.append(el)


def style(doc):
    for name in ("Normal", "Body Text", "First Paragraph", "Compact", "Title", "Heading 1", "Heading 2", "Heading 3"):
        try:
            st = doc.styles[name]
        except KeyError:
            continue
        st.font.name = "Times New Roman"
        st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman") if st.element.rPr is not None and st.element.rPr.rFonts is not None else None
        st.font.size = Pt(16 if name == "Title" else 12)
        if name.startswith("Heading") or name == "Title":
            st.font.bold = True
            st.font.color.rgb = RGBColor(0, 0, 0)
        pf = st.paragraph_format
        pf.line_spacing = 1.0
        pf.space_after = Pt(6)
    for t in doc.tables:
        t.style = doc.styles["Table Grid"] if "Table Grid" in [s.name for s in doc.styles] else t.style
        for row in t.rows:
            for c in row.cells:
                for p in c.paragraphs:
                    for r in p.runs:
                        r.font.size = Pt(9)


def main():
    draft = "--draft" in sys.argv
    if "--final" in sys.argv:  # submission build: the AI statement asserts author verification, so it must be true
        cl = (ROOT / "manuscript/AUTHOR_VERIFICATION_CHECKLIST.md").read_text()
        open_items = len(re.findall(r"^\s*- \[ \]", cl, flags=re.M))
        if open_items or draft:
            sys.exit(f"--final refused: {open_items} unticked items in AUTHOR_VERIFICATION_CHECKLIST.md "
                     "(the Generative AI statement asserts that the authors verified the content)")
    md, n_words = assemble(SRC.read_text(), draft)
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "ms.md"
        src.write_text(md)
        subprocess.run(["pandoc", str(src), "-f", "markdown+pipe_tables", "-o", str(OUT)], check=True)
    doc = docx.Document(OUT)
    style(doc)
    line_numbers_and_footer(doc)
    doc.save(OUT)
    print(f"wrote {OUT.relative_to(ROOT)} ({n_words} main-text words{', DRAFT' if draft else ''})")
    if "--pdf" in sys.argv:
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(OUT.parent), str(OUT)],
                       check=True, capture_output=True)
        print("wrote", OUT.with_suffix(".pdf").relative_to(ROOT))


if __name__ == "__main__":
    main()
