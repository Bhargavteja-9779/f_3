"""Assemble the Frontiers submission package: submission/<name>/ and submission/<name>.zip.
Contents: cover letter, manuscript (DOCX+PDF), supplementary material (DOCX+PDF), figures 1-9 as separate 300-dpi TIFF,
Supplementary Data Sheet 1 (code + results archive from git HEAD, without raw data), README. Refuses if any placeholder remains."""
import re, shutil, subprocess, sys, zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
NAME = "Frontiers_PlantSci_Submission_BhargavTeja_RagavanK"
OUT = ROOT / "submission" / NAME
FIGS = {1: "fig1_design", 2: "fig2_coverage", 3: "fig3_env_coverage", 4: "fig4_tradeoff", 5: "fig5_check_informed",
        6: "fig6_lmm_centred", 7: "fig7_n3_kcurve", 8: "fig8_n3_shift", 9: "fig9_n3_simulation"}
BAD = re.compile(r"\[pending\]|\[SECOND|\[CORRESP|\[AUTHOR|\[ORCID|TODO|XXX|\{\{|\}\}|on request|placeholder", re.I)

def text_of_docx(p):
    import docx
    d = docx.Document(p)
    t = "\n".join(x.text for x in d.paragraphs)
    for tb in d.tables:
        for r in tb.rows:
            t += "\n" + " ".join(c.text for c in r.cells)
    return t

def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "Figures").mkdir(parents=True)
    # cover letter
    subprocess.run(["pandoc", str(ROOT / "manuscript/cover/cover_letter.md"), "-o", str(OUT / "01_Cover_Letter.docx")], check=True)
    pairs = [("manuscript/Final_Manuscript.docx", "02_Manuscript.docx"), ("manuscript/Final_Manuscript.pdf", "02_Manuscript.pdf"),
             ("manuscript/Supplementary_Material.docx", "03_Supplementary_Material.docx"),
             ("manuscript/Supplementary_Material.pdf", "03_Supplementary_Material.pdf")]
    for src, dst in pairs:
        shutil.copy(ROOT / src, OUT / dst)
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(OUT), str(OUT / "01_Cover_Letter.docx")],
                   check=True, capture_output=True)
    for n, stem in FIGS.items():
        shutil.copy(ROOT / "figures" / f"{stem}.tiff", OUT / "Figures" / f"Figure{n}.tiff")
    # Data Sheet 1: tracked files at HEAD, minus raw data and review/state working files
    arc = OUT / "Supplementary_Data_Sheet_1_code_and_results.zip"
    subprocess.run(["git", "archive", "--format=zip", "-o", str(arc), "HEAD", "--", ".", ":(exclude)data/raw",
                    ":(exclude)STATE", ":(exclude)REVIEW", ":(exclude)submission", ":(exclude)MASTER_PROMPT.md",
                    ":(exclude)CLAUDE.md", ":(glob,exclude)results/runs/**/*pred*.csv.gz", ":(glob,exclude)results/runs/**/predictions.csv.gz", ":(exclude)journal_selection", ":(exclude)benchmark"], cwd=ROOT, check=True)
    # placeholder gate
    bad = []
    for f in ["01_Cover_Letter.docx", "02_Manuscript.docx", "03_Supplementary_Material.docx"]:
        for m in BAD.finditer(text_of_docx(OUT / f)):
            bad.append(f"{f}: {m.group(0)}")
    if bad:
        sys.exit("placeholders remain:\n" + "\n".join(sorted(set(bad))))
    (OUT / "README.txt").write_text(
        "Frontiers in Plant Science submission package (Original Research, Plant Breeding section)\n\n"
        "01_Cover_Letter.docx/.pdf      Cover letter to the editors\n"
        "02_Manuscript.docx/.pdf        Main manuscript (title page, abstract, text, statements, references, legends, tables)\n"
        "03_Supplementary_Material.*    Supplementary Tables S1-S5 and Figures S1-S5 (upload as Supplementary Material)\n"
        "Figures/Figure1-9.tiff         Main figures, separate files, 300 dpi (upload each as a Figure)\n"
        "Supplementary_Data_Sheet_1_code_and_results.zip  Code, splits, pre-registration, configs, logs, results\n"
        "                               (upload as Supplementary Data Sheet 1; raw data are public: see Data availability)\n")
    z = ROOT / "submission" / f"{NAME}.zip"
    if z.exists():
        z.unlink()
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in sorted(OUT.rglob("*")):
            if p.is_file():
                zf.write(p, p.relative_to(OUT.parent))
    print(f"package: {z} ({z.stat().st_size/1e6:.1f} MB)")

if __name__ == "__main__":
    main()
