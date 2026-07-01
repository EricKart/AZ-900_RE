#!/usr/bin/env python3
"""
generate_pdfs.py  -  build colorful PDF books from the Markdown sources.

Outputs to pdfs/:
  * AZ-900-Complete-Study-Guide.pdf   (cover + all modules + diagram appendix)
  * AZ-900-Cheat-Sheets.pdf           (cover + every cheat sheet)
  * AZ-900-Tricks-and-Mnemonics.pdf   (memory hooks)
"""
import sys
from pathlib import Path

from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, Image
)
from reportlab.lib.utils import ImageReader

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mdpdf import md_to_flowables, make_styles, AZURE, AZURE_D, CYAN, INK

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "pdfs"
OUT.mkdir(exist_ok=True)

PAGE = letter
MARGIN = 0.7 * inch
AVAIL_W = PAGE[0] - 2 * MARGIN


def draw_cover(c, doc, title, subtitle, tagline):
    w, h = PAGE
    c.saveState()
    c.setFillColor(AZURE_D)
    c.rect(0, 0, w, h, fill=1, stroke=0)
    c.setFillColor(AZURE)
    c.rect(0, h * 0.55, w, h * 0.45, fill=1, stroke=0)
    c.setFillColor(CYAN)
    c.rect(0, h * 0.52, w, 8, fill=1, stroke=0)
    # badge
    c.setFillColor(colors.white)
    c.roundRect(w / 2 - 70, h * 0.78, 140, 44, 10, fill=1, stroke=0)
    c.setFillColor(AZURE_D)
    c.setFont("Helvetica-Bold", 26)
    c.drawCentredString(w / 2, h * 0.79 + 8, "AZ-900")
    # title
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 30)
    for k, ln in enumerate(title):
        c.drawCentredString(w / 2, h * 0.66 - k * 34, ln)
    c.setFont("Helvetica", 15)
    c.setFillColor(colors.HexColor("#DDEBFB"))
    c.drawCentredString(w / 2, h * 0.44, subtitle)
    c.setFont("Helvetica-Oblique", 11)
    c.drawCentredString(w / 2, h * 0.10, tagline)
    c.setFont("Helvetica", 9)
    c.setFillColor(colors.HexColor("#9DB4D4"))
    c.drawCentredString(w / 2, h * 0.06, "Independent study resource - not affiliated with Microsoft")
    c.restoreState()


def decorate(c, doc):
    w, h = PAGE
    c.saveState()
    c.setStrokeColor(CYAN)
    c.setLineWidth(1.2)
    c.line(MARGIN, h - MARGIN + 12, w - MARGIN, h - MARGIN + 12)
    c.setFont("Helvetica", 8)
    c.setFillColor(colors.HexColor("#9DB4D4"))
    c.drawString(MARGIN, h - MARGIN + 16, "AZ-900 Azure Fundamentals - Study Kit")
    c.drawRightString(w - MARGIN, 0.42 * inch, f"Page {doc.page - 1}")
    c.setStrokeColor(colors.HexColor("#C9D8EC"))
    c.setLineWidth(0.5)
    c.line(MARGIN, 0.55 * inch, w - MARGIN, 0.55 * inch)
    c.restoreState()


def build_doc(path, title, subtitle, tagline, story):
    doc = SimpleDocTemplate(str(path), pagesize=PAGE,
                            leftMargin=MARGIN, rightMargin=MARGIN,
                            topMargin=MARGIN + 6, bottomMargin=MARGIN)
    full = [PageBreak()] + story  # page 1 is the painted cover
    doc.build(
        full,
        onFirstPage=lambda c, d: draw_cover(c, d, title, subtitle, tagline),
        onLaterPages=decorate,
    )
    print(f"  [OK] {path.relative_to(ROOT)}")


def load(md_path, styles):
    text = md_path.read_text(encoding="utf-8")
    return md_to_flowables(text, styles, AVAIL_W)


def diagrams_appendix(styles):
    flow = [PageBreak(), Paragraph("Appendix: Visual Diagrams", styles["h1"])]
    from mdpdf import HRFlowable
    flow.append(HRFlowable(width="100%", thickness=1.5, color=CYAN, spaceAfter=10))
    captions = {
        "01_exam_weighting.png": "Exam domain weighting",
        "02_shared_responsibility.png": "Shared responsibility model",
        "03_service_types.png": "IaaS vs PaaS vs SaaS",
        "04_hierarchy.png": "Azure management hierarchy",
        "05_regions_zones.png": "Regions, availability zones & region pairs",
        "06_storage_redundancy.png": "Storage redundancy options",
        "07_storage_tiers.png": "Blob access tiers",
        "08_defense_in_depth.png": "Defense in depth",
        "09_compute_flowchart.png": "Which compute service? (decision flow)",
        "10_monitoring_tools.png": "Monitoring & health tools",
        "11_cost_tools.png": "Cost tools",
    }
    dpath = ROOT / "diagrams"
    for name in sorted(captions):
        p = dpath / name
        if not p.exists():
            continue
        iw, ih = ImageReader(str(p)).getSize()
        w = min(AVAIL_W, 6.6 * inch)
        h = w * ih / iw
        if h > 4.6 * inch:
            h = 4.6 * inch
            w = h * iw / ih
        flow.append(Paragraph(captions[name], styles["caption"]))
        flow.append(Image(str(p), width=w, height=h))
        flow.append(Spacer(1, 14))
    return flow


def main():
    styles = make_styles()
    print("Generating PDFs:")

    # 1) Complete study guide book
    story = []
    sg = ROOT / "study-guide"
    for i, name in enumerate(["00-exam-overview.md", "01-cloud-concepts.md",
                              "02-azure-architecture-services.md", "03-management-governance.md"]):
        story += load(sg / name, styles)
        story.append(PageBreak())
    story += diagrams_appendix(styles)
    build_doc(OUT / "AZ-900-Complete-Study-Guide.pdf",
              ["Complete", "Study Guide"],
              "Azure Fundamentals - every exam topic, explained",
              "Concepts - Architecture - Management & Governance",
              story)

    # 2) Cheat sheets
    story = []
    cs = ROOT / "cheat-sheets"
    for name in ["00-master-cheatsheet.md", "01-cloud-concepts-cheatsheet.md",
                 "02-architecture-services-cheatsheet.md", "03-management-governance-cheatsheet.md"]:
        story += load(cs / name, styles)
        story.append(PageBreak())
    build_doc(OUT / "AZ-900-Cheat-Sheets.pdf",
              ["Cheat", "Sheets"],
              "Rapid-reference for last-minute revision",
              "Print it - read it the morning of the exam",
              story)

    # 3) Tricks & mnemonics
    story = load(ROOT / "tricks-mnemonics" / "README.md", styles)
    build_doc(OUT / "AZ-900-Tricks-and-Mnemonics.pdf",
              ["Tricks &", "Mnemonics"],
              "Memory hooks that make the answer obvious",
              "Learn the trick, beat the trap",
              story)

    print("Done.")


if __name__ == "__main__":
    main()
