#!/usr/bin/env python3
"""
mdpdf.py  -  a small, purpose-built Markdown -> ReportLab flowables converter.

Handles the subset of Markdown used in this repo:
  headings (#..####), paragraphs with **bold**/`code`, tables, - bullet lists,
  > blockquotes (rendered as colored callouts), ``` fenced code, and --- rules.
Emoji / box-drawing characters are stripped so the PDF stays clean with core fonts.
"""
import re
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    Paragraph, Spacer, Table, TableStyle, Preformatted, HRFlowable, KeepTogether
)

# ---- palette ----
AZURE = colors.HexColor("#0078D4")
AZURE_D = colors.HexColor("#004578")
CYAN = colors.HexColor("#00A4EF")
INK = colors.HexColor("#12233B")
LIGHT = colors.HexColor("#EAF3FF")
CALLOUT_BG = colors.HexColor("#FFF7E0")
CALLOUT_BAR = colors.HexColor("#F5B301")
CODE_BG = colors.HexColor("#F2F4F8")
ROW_ALT = colors.HexColor("#F4F9FF")
GREY = colors.HexColor("#5B6B7F")

_REPL = {
    "—": "-", "–": "-", "’": "'", "‘": "'",
    "“": '"', "”": '"', "→": "->", "←": "<-",
    "≥": ">=", "≤": "<=", "×": "x", "…": "...",
    "✓": "[x]", "•": "-", "≠": "!=", "≈": "~",
}


def sanitize(s: str) -> str:
    for k, v in _REPL.items():
        s = s.replace(k, v)
    # drop emoji / non latin-1 glyphs the core fonts can't draw
    return s.encode("latin-1", "ignore").decode("latin-1").strip()


def _inline(text: str) -> str:
    """Escape XML then apply bold/code inline markup for Paragraph."""
    text = sanitize(text)
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"`(.+?)`", r'<font face="Courier" size="8.5">\1</font>', text)
    text = re.sub(r"\[(.+?)\]\((.+?)\)", r"\1", text)  # links -> plain text
    return text


def make_styles():
    ss = getSampleStyleSheet()
    styles = {
        "h1": ParagraphStyle("h1", parent=ss["Heading1"], fontSize=20, textColor=AZURE_D,
                             spaceBefore=6, spaceAfter=10, leading=24),
        "h2": ParagraphStyle("h2", parent=ss["Heading2"], fontSize=15, textColor=AZURE,
                             spaceBefore=12, spaceAfter=6, leading=19),
        "h3": ParagraphStyle("h3", parent=ss["Heading3"], fontSize=12.5, textColor=INK,
                             spaceBefore=9, spaceAfter=4, leading=16),
        "h4": ParagraphStyle("h4", parent=ss["Heading4"], fontSize=11, textColor=GREY,
                             spaceBefore=7, spaceAfter=3),
        "body": ParagraphStyle("body", parent=ss["BodyText"], fontSize=9.8, leading=14,
                               textColor=INK, spaceAfter=5),
        "bullet": ParagraphStyle("bullet", parent=ss["BodyText"], fontSize=9.8, leading=13.5,
                                 textColor=INK, leftIndent=14, bulletIndent=4, spaceAfter=2),
        "callout": ParagraphStyle("callout", fontSize=9.5, leading=13, textColor=INK),
        "cell": ParagraphStyle("cell", fontSize=8.6, leading=11, textColor=INK),
        "cellh": ParagraphStyle("cellh", fontSize=8.9, leading=11.5, textColor=colors.white,
                                fontName="Helvetica-Bold"),
        "code": ParagraphStyle("code", fontName="Courier", fontSize=6.6, leading=7.8,
                               textColor=INK),
        "caption": ParagraphStyle("caption", fontSize=10, textColor=AZURE_D,
                                   fontName="Helvetica-Bold", spaceBefore=6, spaceAfter=4),
    }
    return styles


def _table(rows, styles, avail_width):
    header, body = rows[0], rows[1:]
    ncol = len(header)
    # proportional widths based on content length
    maxlen = [max(len(sanitize(r[c])) if c < len(r) else 0 for r in rows) for c in range(ncol)]
    total = sum(maxlen) or 1
    widths = [max(0.9 * inch, avail_width * (m / total)) for m in maxlen]
    scale = avail_width / sum(widths)
    widths = [w * scale for w in widths]

    data = []
    data.append([Paragraph(_inline(h), styles["cellh"]) for h in header])
    for r in body:
        cells = [Paragraph(_inline(r[c]) if c < len(r) else "", styles["cell"]) for c in range(ncol)]
        data.append(cells)

    t = Table(data, colWidths=widths, repeatRows=1)
    ts = [
        ("BACKGROUND", (0, 0), (-1, 0), AZURE),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#C9D8EC")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ]
    for i in range(1, len(data)):
        if i % 2 == 0:
            ts.append(("BACKGROUND", (0, i), (-1, i), ROW_ALT))
    t.setStyle(TableStyle(ts))
    return t


def _callout(lines, styles):
    text = "<br/>".join(_inline(l) for l in lines)
    p = Paragraph(text, styles["callout"])
    t = Table([[p]], colWidths=[None])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), CALLOUT_BG),
        ("LINEBEFORE", (0, 0), (0, -1), 3, CALLOUT_BAR),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    return t


def md_to_flowables(md_text, styles, avail_width):
    flow = []
    lines = md_text.split("\n")
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        stripped = line.strip()

        # fenced code
        if stripped.startswith("```"):
            block = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                block.append(sanitize(lines[i]).replace("\t", "    "))
                i += 1
            i += 1
            if block:
                txt = "\n".join(block)
                pre = Preformatted(txt, styles["code"])
                wrap = Table([[pre]], colWidths=[avail_width])
                wrap.setStyle(TableStyle([
                    ("BACKGROUND", (0, 0), (-1, -1), CODE_BG),
                    ("LEFTPADDING", (0, 0), (-1, -1), 6),
                    ("TOPPADDING", (0, 0), (-1, -1), 5),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                ]))
                flow.append(wrap)
                flow.append(Spacer(1, 5))
            continue

        # tables
        if stripped.startswith("|") and i + 1 < n and re.match(r"^\|?[\s:|-]+\|?$", lines[i + 1].strip()) and "-" in lines[i + 1]:
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                raw = lines[i].strip().strip("|")
                if re.match(r"^[\s:|-]+$", raw):
                    i += 1
                    continue
                cells = [c.strip() for c in raw.split("|")]
                rows.append(cells)
                i += 1
            if rows:
                flow.append(_table(rows, styles, avail_width))
                flow.append(Spacer(1, 7))
            continue

        # blockquote / callout
        if stripped.startswith(">"):
            block = []
            while i < n and lines[i].strip().startswith(">"):
                block.append(lines[i].strip()[1:].strip())
                i += 1
            block = [b for b in block if b]
            if block:
                flow.append(_callout(block, styles))
                flow.append(Spacer(1, 6))
            continue

        # headings
        if stripped.startswith("#"):
            m = re.match(r"^(#{1,6})\s+(.*)$", stripped)
            level = min(len(m.group(1)), 4)
            txt = _inline(m.group(2))
            flow.append(Paragraph(txt, styles[f"h{level}"]))
            if level == 1:
                flow.append(HRFlowable(width="100%", thickness=1.5, color=CYAN,
                                       spaceBefore=2, spaceAfter=8))
            i += 1
            continue

        # horizontal rule
        if re.match(r"^(-{3,}|\*{3,}|_{3,})$", stripped):
            flow.append(HRFlowable(width="100%", thickness=0.6, color=colors.HexColor("#C9D8EC"),
                                   spaceBefore=4, spaceAfter=8))
            i += 1
            continue

        # bullet list
        if re.match(r"^[-*]\s+", stripped):
            while i < n and re.match(r"^[-*]\s+", lines[i].strip()):
                txt = re.sub(r"^[-*]\s+", "", lines[i].strip())
                flow.append(Paragraph(_inline(txt), styles["bullet"], bulletText="•"))
                i += 1
            flow.append(Spacer(1, 4))
            continue

        # numbered list
        if re.match(r"^\d+\.\s+", stripped):
            while i < n and re.match(r"^\d+\.\s+", lines[i].strip()):
                num = re.match(r"^(\d+)\.", lines[i].strip()).group(1)
                txt = re.sub(r"^\d+\.\s+", "", lines[i].strip())
                flow.append(Paragraph(_inline(txt), styles["bullet"], bulletText=f"{num}."))
                i += 1
            flow.append(Spacer(1, 4))
            continue

        # blank
        if not stripped:
            i += 1
            continue

        # paragraph
        flow.append(Paragraph(_inline(stripped), styles["body"]))
        i += 1

    return flow
