#!/usr/bin/env python3
"""Convertit un CV ou une lettre écrits en markdown simple en .docx compatible ATS,
puis en .pdf avec LibreOffice.

Usage :
    python3 scripts/md2docx.py cv     chemin/cv.md      [--pdf]
    python3 scripts/md2docx.py lettre chemin/lettre.md  [--pdf]

Syntaxe reconnue (une instruction par ligne) :
    # Nom                      nom en tête (CV)
    > texte                    ligne d'en-tête sous le nom (titre, accroche, coordonnées)
    ## SECTION                 titre de section standard (PROFIL, EXPÉRIENCES PROFESSIONNELLES...)
    ### Intitulé de poste      intitulé en gras
    @ Entreprise, dates        ligne entreprise et dates
    #### Sous-titre            sous-titre en gras (client, mission)
    - puce                     puce Word standard (style List Bullet)
    texte                      paragraphe
    ligne vide                 ignorée en mode CV, séparation de paragraphe en mode lettre

Mise en forme : une colonne, Calibri, pas de tableau, pas de zone de texte, pas d'image.
"""
import subprocess
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt

FONT = "Calibri"


def set_base(doc, size):
    st = doc.styles["Normal"]
    st.font.name = FONT
    st.font.size = Pt(size)
    rpr = st.element.get_or_add_rPr()
    rfonts = rpr.find("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}rFonts")
    if rfonts is not None:
        for k in ("ascii", "hAnsi", "cs", "eastAsia"):
            rfonts.set("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}" + k, FONT)
    lb = doc.styles["List Bullet"]
    lb.font.name = FONT
    lb.font.size = Pt(size)
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(1.9)
    sec.top_margin = sec.bottom_margin = Cm(1.6)


def para(doc, text, size=None, bold=False, italic=False, before=0, after=2, style=None, align=None):
    p = doc.add_paragraph(style=style)
    r = p.add_run(text)
    r.bold = bold
    r.italic = italic
    if size:
        r.font.size = Pt(size)
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    if align:
        p.alignment = align
    return p


def build_cv(lines, out):
    doc = Document()
    set_base(doc, 10.5)
    first_header = True
    for raw in lines:
        line = raw.rstrip()
        if not line.strip():
            continue
        if line.startswith("#### "):
            para(doc, line[5:], size=10.5, bold=True, before=4, after=1)
        elif line.startswith("### "):
            para(doc, line[4:], size=11, bold=True, before=8, after=0)
        elif line.startswith("## "):
            para(doc, line[3:].upper(), size=11.5, bold=True, before=10, after=3)
        elif line.startswith("# "):
            para(doc, line[2:], size=17, bold=True, after=2)
        elif line.startswith("> "):
            if first_header:
                para(doc, line[2:], size=13, bold=True, after=2)
                first_header = False
            else:
                para(doc, line[2:], size=10.5, after=2)
        elif line.startswith("@ "):
            para(doc, line[2:], size=10.5, italic=True, after=2)
        elif line.startswith("- "):
            para(doc, line[2:], style="List Bullet", after=1)
        else:
            p = para(doc, line, after=3)
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    doc.save(out)


def build_letter(lines, out):
    doc = Document()
    set_base(doc, 11)
    block = []
    blocks = []
    for raw in lines + [""]:
        if raw.strip():
            block.append(raw.rstrip())
        elif block:
            blocks.append(block)
            block = []
    for b in blocks:
        if b[0].startswith("> "):  # bloc d'en-tête : lignes sans espacement
            for l in b:
                para(doc, l[2:], after=0)
            doc.paragraphs[-1].paragraph_format.space_after = Pt(12)
        elif b[0].startswith(">> "):  # bloc aligné à droite (lieu, date)
            for l in b:
                para(doc, l[3:], after=0, align=WD_ALIGN_PARAGRAPH.RIGHT)
            doc.paragraphs[-1].paragraph_format.space_after = Pt(12)
        else:
            p = para(doc, " ".join(b), after=10)
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    doc.save(out)


def to_pdf(docx_path):
    outdir = str(Path(docx_path).parent)
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", outdir, str(docx_path)],
                   check=True, capture_output=True, timeout=180)
    pdf = Path(docx_path).with_suffix(".pdf")
    try:
        from pypdf import PdfReader
        n = len(PdfReader(str(pdf)).pages)
    except Exception:
        out = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout
        n = int([l for l in out.splitlines() if l.startswith("Pages:")][0].split()[1])
    return pdf, n


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ("cv", "lettre"):
        print(__doc__)
        sys.exit(1)
    mode, src = sys.argv[1], Path(sys.argv[2])
    lines = src.read_text(encoding="utf-8").splitlines()
    out = src.with_suffix(".docx")
    (build_cv if mode == "cv" else build_letter)(lines, out)
    print(f"docx : {out}")
    if "--pdf" in sys.argv:
        pdf, n = to_pdf(out)
        limite = 2 if mode == "cv" else 1
        statut = "OK" if n <= limite else f"TROP LONG (max {limite})"
        print(f"pdf  : {pdf} ({n} page(s), {statut})")
        if n > limite:
            sys.exit(2)


if __name__ == "__main__":
    main()
