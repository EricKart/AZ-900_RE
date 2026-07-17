#!/usr/bin/env python3
"""
build_pptx.py  -  colorful AZ-900 slide decks via python-pptx.

Outputs alongside this script in pptx/:
  AZ900-00-Exam-Strategy.pptx, AZ900-01-Cloud-Concepts.pptx,
  AZ900-02-Architecture-and-Services.pptx, AZ900-03-Management-and-Governance.pptx
"""
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "pptx"
OUT.mkdir(exist_ok=True)
DIAG = ROOT / "diagrams"

# palette
AZURE = RGBColor(0x00, 0x78, 0xD4)
AZURE_D = RGBColor(0x00, 0x45, 0x78)
CYAN = RGBColor(0x00, 0xA4, 0xEF)
INK = RGBColor(0x12, 0x23, 0x3B)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT = RGBColor(0xEA, 0xF3, 0xFF)
GREEN = RGBColor(0x2E, 0xCC, 0x71)
AMBER = RGBColor(0xF5, 0xB3, 0x01)
AMBER_BG = RGBColor(0xFF, 0xF7, 0xE0)
PURPLE = RGBColor(0x8E, 0x5C, 0xFF)
GREY = RGBColor(0x5B, 0x6B, 0x7F)
ROW_ALT = RGBColor(0xF4, 0xF9, 0xFF)

SW, SH = Inches(13.333), Inches(7.5)


class Deck:
    def __init__(self, accent=AZURE):
        self.prs = Presentation()
        self.prs.slide_width = SW
        self.prs.slide_height = SH
        self.accent = accent
        self.blank = self.prs.slide_layouts[6]

    def _slide(self):
        return self.prs.slides.add_slide(self.blank)

    def _rect(self, s, x, y, w, h, fill, line=None):
        shp = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill
        if line is None:
            shp.line.fill.background()
        else:
            shp.line.color.rgb = line
        shp.shadow.inherit = False
        return shp

    def _text(self, s, x, y, w, h, text, size=18, color=INK, bold=False,
              align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, font="Segoe UI"):
        tb = s.shapes.add_textbox(x, y, w, h)
        tf = tb.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = anchor
        p = tf.paragraphs[0]
        p.alignment = align
        r = p.add_run()
        r.text = text
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.color.rgb = color
        r.font.name = font
        return tb

    def _title_bar(self, s, title):
        self._rect(s, 0, 0, SW, Inches(1.15), self.accent)
        self._rect(s, 0, Inches(1.15), SW, Inches(0.06), CYAN)
        self._text(s, Inches(0.5), Inches(0.16), Inches(12.3), Inches(0.85),
                   title, size=28, color=WHITE, bold=True, anchor=MSO_ANCHOR.MIDDLE)

    def _footer(self, s, idx=None):
        self._text(s, Inches(0.5), Inches(7.05), Inches(9), Inches(0.35),
                   "AZ-900 Azure Fundamentals - Study Kit", size=9, color=GREY)

    # ---- slide types --------------------------------------------------
    def title_slide(self, badge, title, subtitle):
        s = self._slide()
        self._rect(s, 0, 0, SW, SH, AZURE_D)
        self._rect(s, 0, 0, SW, Inches(3.4), AZURE)
        self._rect(s, 0, Inches(3.36), SW, Inches(0.08), CYAN)
        # badge
        b = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(5.67), Inches(0.9),
                               Inches(2.0), Inches(0.9))
        b.fill.solid(); b.fill.fore_color.rgb = WHITE; b.line.fill.background()
        b.shadow.inherit = False
        tf = b.text_frame; tf.word_wrap = True
        p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
        r = p.add_run(); r.text = badge; r.font.bold = True; r.font.size = Pt(30); r.font.color.rgb = AZURE_D
        self._text(s, Inches(0.5), Inches(2.1), Inches(12.3), Inches(1.2), title,
                   size=40, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
        self._text(s, Inches(0.5), Inches(3.7), Inches(12.3), Inches(1.0), subtitle,
                   size=20, color=LIGHT, align=PP_ALIGN.CENTER)
        self._text(s, Inches(0.5), Inches(6.7), Inches(12.3), Inches(0.5),
                   "Independent study resource - not affiliated with Microsoft",
                   size=11, color=RGBColor(0x9D, 0xB4, 0xD4), align=PP_ALIGN.CENTER)
        return s

    def section(self, title, subtitle=""):
        s = self._slide()
        self._rect(s, 0, 0, SW, SH, self.accent)
        self._rect(s, 0, Inches(3.5), SW, Inches(0.08), CYAN)
        self._text(s, Inches(0.7), Inches(2.7), Inches(12), Inches(1.2), title,
                   size=36, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
        if subtitle:
            self._text(s, Inches(0.7), Inches(3.9), Inches(12), Inches(0.8), subtitle,
                       size=18, color=LIGHT, align=PP_ALIGN.CENTER)
        return s

    def bullets(self, title, items):
        """items: list of (text, level, color?) or str"""
        s = self._slide()
        self._title_bar(s, title)
        tb = s.shapes.add_textbox(Inches(0.6), Inches(1.5), Inches(12.1), Inches(5.3))
        tf = tb.text_frame; tf.word_wrap = True
        first = True
        for it in items:
            if isinstance(it, tuple):
                text, level = it[0], it[1]
                color = it[2] if len(it) > 2 else INK
            else:
                text, level, color = it, 0, INK
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.level = level
            r = p.add_run(); r.text = ("- " if level > 0 else "") + text
            r.font.size = Pt(20 - level * 2)
            r.font.color.rgb = color
            r.font.bold = (level == 0)
            r.font.name = "Segoe UI"
            p.space_after = Pt(6)
        self._footer(s)
        return s

    def table(self, title, rows, col_widths=None):
        s = self._slide()
        self._title_bar(s, title)
        nrows, ncols = len(rows), len(rows[0])
        gtbl = s.shapes.add_table(nrows, ncols, Inches(0.6), Inches(1.5),
                                  Inches(12.1), Inches(0.5) + Inches(0.42) * nrows).table
        if col_widths:
            total = sum(col_widths)
            for c, cw in enumerate(col_widths):
                gtbl.columns[c].width = Emu(int(Inches(12.1) * cw / total))
        for r in range(nrows):
            for c in range(ncols):
                cell = gtbl.cell(r, c)
                cell.text = rows[r][c]
                para = cell.text_frame.paragraphs[0]
                run = para.runs[0] if para.runs else para.add_run()
                run.font.size = Pt(13)
                run.font.name = "Segoe UI"
                if r == 0:
                    cell.fill.solid(); cell.fill.fore_color.rgb = AZURE
                    run.font.color.rgb = WHITE
                    run.font.bold = True
                else:
                    cell.fill.solid()
                    cell.fill.fore_color.rgb = ROW_ALT if r % 2 else WHITE
                    run.font.color.rgb = INK
                cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        self._footer(s)
        return s

    def image(self, title, img, caption=""):
        s = self._slide()
        self._title_bar(s, title)
        pic = s.shapes.add_picture(str(img), Inches(1.0), Inches(1.45), height=Inches(5.0))
        # center horizontally
        pic.left = int((SW - pic.width) / 2)
        if caption:
            self._text(s, Inches(0.6), Inches(6.7), Inches(12), Inches(0.4), caption,
                       size=12, color=GREY, align=PP_ALIGN.CENTER)
        self._footer(s)
        return s

    def callout(self, title, lines, kind="trap"):
        s = self._slide()
        self._title_bar(s, title)
        bg = AMBER_BG if kind == "trap" else LIGHT
        bar = AMBER if kind == "trap" else CYAN
        box = self._rect(s, Inches(0.8), Inches(1.7), Inches(11.7), Inches(4.9), bg)
        self._rect(s, Inches(0.8), Inches(1.7), Inches(0.14), Inches(4.9), bar)
        tb = s.shapes.add_textbox(Inches(1.2), Inches(1.95), Inches(11.0), Inches(4.4))
        tf = tb.text_frame; tf.word_wrap = True
        first = True
        for ln in lines:
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            r = p.add_run(); r.text = ln
            r.font.size = Pt(17); r.font.color.rgb = INK; r.font.name = "Segoe UI"
            p.space_after = Pt(9)
        self._footer(s)
        return s

    def save(self, name):
        path = OUT / name
        self.prs.save(str(path))
        print(f"  [OK] {path.relative_to(ROOT)} ({len(list(self.prs.slides))} slides)")


# =========================================================================== #
def deck_strategy():
    d = Deck(AZURE_D)
    d.title_slide("AZ-900", "Exam Strategy & Overview", "How the exam works and how to pass it")
    d.bullets("What AZ-900 proves", [
        "Foundational knowledge of cloud concepts and core Azure services",
        "How Azure is priced, governed, secured, and managed",
        ("It is awareness-level: no configuration or coding required", 1, GREY),
        ("Think like a decision-maker choosing the right service", 1, GREEN),
    ])
    d.table("Exam facts", [
        ["Item", "Detail"],
        ["Questions", "~40-60"],
        ["Time", "45 minutes"],
        ["Passing score", "700 / 1000 (scaled, not 70% of questions)"],
        ["Cost", "~$99 USD"],
        ["Prerequisites", "None"],
        ["Expiry", "Never (Fundamentals do not expire)"],
    ], col_widths=[1, 2.4])
    d.image("Exam domain weighting", DIAG / "01_exam_weighting.png",
            "Domain 2 is the largest - prioritize it")
    d.bullets("Question formats", [
        "Single choice (pick 1 of 4)",
        "Multiple response (select all that apply - no partial credit)",
        "Yes/No statement series",
        "Drag & drop, hot-area, and dropdowns",
        ("Tip: read the LAST sentence first - it states what is asked", 1, GREEN),
    ])
    d.bullets("Winning study strategy", [
        "Learn concepts first, memorize lists second",
        "Master the 'which service?' mapping (~40% of the exam)",
        "Do questions actively - quizzes then full practice tests",
        "Review every wrong answer and why the others are wrong",
        "Aim for 85%+ on practice tests before booking",
    ])
    d.callout("Exam-day tips", [
        "No penalty for guessing - never leave a question blank.",
        "Watch for absolutes: 'always / never / only' often signal a wrong option.",
        "Know what is FREE: Advisor, Policy, Cost Management, calculators, RGs, MGs, VNets.",
        "'Microsoft-managed' points to PaaS/SaaS; 'you patch/configure' points to IaaS.",
        "Flag and move on if stuck - manage your 45 minutes.",
    ])
    d.save("AZ900-00-Exam-Strategy.pptx")


def deck_cloud():
    d = Deck(CYAN)
    d.title_slide("1", "Cloud Concepts", "Domain 1 - 25 to 30% of the exam")
    d.bullets("What is cloud computing?", [
        "Delivery of computing services over the internet, pay-as-you-go",
        "Compute, storage, networking, databases, analytics, software",
        ("Analogy: like electricity - plug in, pay for what you use", 1, GREEN),
    ])
    d.table("CapEx vs OpEx", [
        ["", "CapEx", "OpEx"],
        ["What", "Upfront hardware purchase", "Ongoing pay-per-use"],
        ["Model", "On-premises", "Cloud"],
        ["Cash flow", "Big upfront", "Low upfront, scales with use"],
    ], col_widths=[0.8, 2, 2])
    d.image("Shared responsibility model", DIAG / "02_shared_responsibility.png",
            "Data & identity are always yours; physical is always Microsoft's")
    d.image("IaaS vs PaaS vs SaaS", DIAG / "03_service_types.png",
            "Move I->P->S: responsibility shifts to the provider")
    d.table("Service types at a glance", [
        ["Model", "You manage", "Azure example"],
        ["IaaS", "OS, runtime, apps, data", "Virtual Machines"],
        ["PaaS", "App + data", "App Service, SQL DB, Functions"],
        ["SaaS", "Data/settings only", "Microsoft 365"],
    ], col_widths=[0.8, 2.2, 2.2])
    d.table("Deployment models", [
        ["Model", "Key idea"],
        ["Public", "Shared, third-party, no CapEx, scalable"],
        ["Private", "One org, full control, compliance"],
        ["Hybrid", "Public + private together"],
        ["Multi-cloud", "Two or more providers (avoid lock-in)"],
    ], col_widths=[1, 3])
    d.bullets("Benefits (know the definitions)", [
        ("High availability = minimize downtime (SLAs)", 0),
        ("Reliability = recover from failure", 0),
        ("Scalability = can add resources: up (bigger) / out (more)", 0),
        ("Elasticity = add/remove automatically", 0),
        ("Predictability, security, governance, manageability", 0, GREY),
    ])
    d.callout("Exam traps", [
        "Physical security = provider (always). Data & identity = you (always).",
        "Reliability = failure recovery; High availability = uptime.",
        "Scalability = capability; Elasticity = automatic.",
        "Scale UP = bigger machine (vertical); scale OUT = more machines (horizontal).",
    ])
    d.save("AZ900-01-Cloud-Concepts.pptx")


def deck_arch():
    d = Deck(AZURE)
    d.title_slide("2", "Architecture & Services", "Domain 2 - 35 to 40% of the exam")
    d.image("Regions, zones & region pairs", DIAG / "05_regions_zones.png",
            "AZ protects vs datacenter failure; region pair protects vs region failure")
    d.image("Management hierarchy", DIAG / "04_hierarchy.png",
            "Governance (Policy/RBAC) inherits downward")
    d.bullets("Hierarchy facts", [
        "Management group > Subscription > Resource group > Resource",
        ("Resource group: logical, free, cannot nest, delete = delete all", 1),
        ("Subscription: billing + access boundary", 1),
        ("Management group: govern many subs, CAN nest", 1),
    ])
    d.image("Which compute service?", DIAG / "09_compute_flowchart.png",
            "Match the keyword in the question to the service")
    d.table("Networking essentials", [
        ["Service", "Purpose"],
        ["Virtual Network (VNet)", "Your private network (subnets, NSGs)"],
        ["VPN Gateway", "Encrypted tunnel over the public internet"],
        ["ExpressRoute", "Private dedicated line, NOT over the internet"],
        ["Azure DNS", "Host DNS domains / name resolution"],
    ], col_widths=[1.4, 3])
    d.table("Storage services", [
        ["Service", "Use for"],
        ["Blob", "Unstructured objects (files, images, backups)"],
        ["Files", "Managed SMB/NFS file shares"],
        ["Queue", "Async messages between components"],
        ["Table", "NoSQL key-value data"],
        ["Disk", "Managed disks for VMs"],
    ], col_widths=[1, 3])
    d.image("Blob access tiers", DIAG / "07_storage_tiers.png",
            "Hot -> Cool -> Cold -> Archive (cheaper storage, costlier/slower access)")
    d.image("Storage redundancy", DIAG / "06_storage_redundancy.png",
            "LRS < ZRS < GRS < GZRS; RA- adds read access to the secondary")
    d.bullets("Identity & access", [
        "Microsoft Entra ID = cloud identity (formerly Azure AD)",
        ("Authentication = who you are; Authorization = what you can do", 1),
        ("MFA = 2+ factors; SSO = sign in once; Conditional Access = allow/block by signals", 1),
        ("RBAC = least-privilege roles at a scope (Owner > Contributor > Reader)", 1),
    ])
    d.image("Defense in depth", DIAG / "08_defense_in_depth.png",
            "Layered security with DATA at the core; Zero Trust = never trust, always verify")
    d.callout("Exam traps", [
        "Datacenter failure -> Availability Zones; region failure -> region pair.",
        "Private, no internet -> ExpressRoute; encrypted over internet -> VPN Gateway.",
        "Petabytes offline -> Azure Data Box; migrate servers -> Azure Migrate.",
        "'Who?' Authentication; 'What can they do?' Authorization; least privilege -> RBAC.",
    ])
    d.save("AZ900-02-Architecture-and-Services.pptx")


def deck_mgmt():
    d = Deck(PURPLE)
    d.title_slide("3", "Management & Governance", "Domain 3 - 30 to 35% of the exam")
    d.bullets("What affects cost", [
        "Resource type & size, consumption, region, network egress, subscription type",
        ("Ingress (in) = free; Egress (out) = charged", 1, GREEN),
        ("Same resource costs differently by region", 1, GREY),
    ])
    d.image("Cost tools - which one, when?", DIAG / "11_cost_tools.png",
            "Estimate before / compare on-prem vs Azure / monitor after")
    d.table("Governance & compliance", [
        ["Tool", "Does what"],
        ["Azure Policy", "Enforce rules/compliance (audit or deny)"],
        ["Resource locks", "CanNotDelete / ReadOnly - prevent accidents"],
        ["Tags", "Name/value metadata for cost tracking & org"],
        ["Microsoft Purview", "Unified data governance & classification"],
        ["Service Trust Portal", "Compliance reports & audit docs (ISO, SOC)"],
    ], col_widths=[1.3, 3])
    d.table("Deploy & manage tools", [
        ["Tool", "Purpose"],
        ["Azure portal", "Web GUI"],
        ["Cloud Shell", "Browser Bash/PowerShell (no install)"],
        ["CLI / PowerShell", "Command-line scripting"],
        ["ARM templates / Bicep", "Declarative Infrastructure as Code"],
        ["Azure Arc", "Manage on-prem + multicloud with Azure tools"],
    ], col_widths=[1.4, 3])
    d.image("Monitoring & health tools", DIAG / "10_monitoring_tools.png",
            "Advisor = advice; Service Health = Azure status; Monitor = metrics/logs")
    d.bullets("Inside Azure Monitor", [
        "Log Analytics = query logs with KQL",
        "Application Insights = application performance monitoring (APM)",
        "Alerts = notify or auto-act on a condition",
    ])
    d.bullets("Free to use (common trap)", [
        "Advisor, Azure Policy, Cost Management, Pricing/TCO calculators",
        "Resource groups, management groups, VNets, Service Health, locks, tags",
        ("You still pay for the underlying resources they act on", 1, GREY),
    ])
    d.callout("Exam traps", [
        "Estimate before -> Pricing Calculator; on-prem vs Azure -> TCO Calculator.",
        "Budgets/alerts after deploy -> Microsoft Cost Management.",
        "Enforce config rules -> Azure Policy; stop deletion -> Resource lock.",
        "Recommendations -> Advisor; outage/maintenance -> Service Health; metrics/logs -> Monitor.",
    ])
    d.save("AZ900-03-Management-and-Governance.pptx")


def main():
    print("Generating PowerPoint decks:")
    deck_strategy()
    deck_cloud()
    deck_arch()
    deck_mgmt()
    print("Done.")


if __name__ == "__main__":
    main()
