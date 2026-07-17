#!/usr/bin/env python3
"""
make_diagrams.py  -  colorful AZ-900 study diagrams (PNG) via matplotlib.
Outputs alongside this script in diagrams/.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Wedge
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "diagrams"  # this script lives inside diagrams/, one level below ROOT
OUT.mkdir(exist_ok=True)

# Azure palette
AZ = "#0078D4"
AZ_D = "#004578"
CYAN = "#00A4EF"
GREEN = "#2ECC71"
AMBER = "#F5B301"
RED = "#E74C3C"
PURPLE = "#8E5CFF"
GREY = "#5B6B7F"
LIGHT = "#EAF3FF"
INK = "#12233B"

plt.rcParams["font.family"] = "DejaVu Sans"


def box(ax, x, y, w, h, text, fc, tc="white", fs=11, bold=True, round=0.02):
    p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.01,rounding_size={round}",
                       linewidth=1.2, edgecolor="white", facecolor=fc, zorder=2)
    ax.add_patch(p)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            color=tc, fontsize=fs, fontweight="bold" if bold else "normal",
            wrap=True, zorder=3)


def arrow(ax, x1, y1, x2, y2, color=INK):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
                 mutation_scale=18, linewidth=2, color=color, zorder=1))


def save(fig, name):
    path = OUT / name
    fig.savefig(path, dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"  [OK] {path.relative_to(ROOT)}")


def base(title, w=11, h=6.6):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")
    ax.text(50, 96, title, ha="center", va="top", fontsize=18, fontweight="bold", color=INK)
    return fig, ax


# --------------------------------------------------------------------------- #
def d_exam_weighting():
    fig, ax = plt.subplots(figsize=(7.5, 7))
    sizes = [27, 38, 35]
    labels = ["Cloud Concepts\n25-30%", "Architecture &\nServices 35-40%", "Management &\nGovernance 30-35%"]
    colors = [CYAN, AZ, PURPLE]
    wedges, _ = ax.pie(sizes, colors=colors, startangle=90,
                       wedgeprops=dict(width=0.42, edgecolor="white", linewidth=3))
    ax.legend(wedges, labels, loc="center", frameon=False, fontsize=12,
              handlelength=1.2, labelspacing=1.4)
    ax.set_title("AZ-900 Exam Domain Weighting", fontsize=18, fontweight="bold", color=INK, pad=16)
    ax.text(0, -1.28, "Domain 2 is the largest — prioritize it.", ha="center", fontsize=11, color=GREY,
            transform=ax.transData)
    save(fig, "01_exam_weighting.png")


def d_shared_responsibility():
    fig, ax = base("Shared Responsibility Model", 12, 7.2)
    cols = ["On-Prem", "IaaS", "PaaS", "SaaS"]
    rows = ["Data & access", "Identity", "Applications", "OS", "Network", "Physical hosts"]
    # who owns: C=customer, P=provider, S=shared
    grid = [
        ["C", "C", "C", "C"],   # data
        ["C", "C", "S", "S"],   # identity
        ["C", "C", "P", "P"],   # apps
        ["C", "C", "P", "P"],   # OS
        ["C", "S", "P", "P"],   # network
        ["C", "P", "P", "P"],   # physical
    ]
    cmap = {"C": (AZ, "You"), "P": (GREEN, "Microsoft"), "S": (AMBER, "Shared")}
    x0, y0, cw, ch = 24, 12, 17, 11
    for j, c in enumerate(cols):
        box(ax, x0 + j * cw, y0 + len(rows) * ch, cw - 1.5, 7, c, INK, fs=12)
    for i, r in enumerate(rows):
        yy = y0 + (len(rows) - 1 - i) * ch
        ax.text(x0 - 2, yy + ch / 2, r, ha="right", va="center", fontsize=11, fontweight="bold", color=INK)
        for j in range(4):
            fc, lab = cmap[grid[i][j]]
            box(ax, x0 + j * cw, yy, cw - 1.5, ch - 1.5, lab, fc, tc="white", fs=10)
    # legend
    for k, (key, (fc, lab)) in enumerate(cmap.items()):
        box(ax, 24 + k * 22, 3, 5, 4.5, "", fc)
        ax.text(30 + k * 22, 5.2, lab, va="center", fontsize=11, color=INK, fontweight="bold")
    ax.text(50, 90, "Data & identity are ALWAYS yours · Physical is ALWAYS Microsoft's",
            ha="center", fontsize=11, color=GREY)
    save(fig, "02_shared_responsibility.png")


def d_service_types():
    fig, ax = base("IaaS vs PaaS vs SaaS — Who Manages What", 12, 6.8)
    layers = ["Applications", "Runtime", "OS", "Virtualization", "Servers", "Storage", "Networking"]
    models = {
        "IaaS": [1, 1, 1, 0, 0, 0, 0],   # 1 = you manage
        "PaaS": [1, 0, 0, 0, 0, 0, 0],
        "SaaS": [0, 0, 0, 0, 0, 0, 0],
    }
    x0, cw = 20, 24
    lh = 8
    for mi, (m, arr) in enumerate(models.items()):
        xx = x0 + mi * cw
        box(ax, xx, 12 + len(layers) * lh, cw - 3, 6, m, INK, fs=14)
        for li, lay in enumerate(layers):
            yy = 12 + (len(layers) - 1 - li) * lh
            you = arr[li]
            fc = AZ if you else GREEN
            box(ax, xx, yy, cw - 3, lh - 1.5, lay, fc, tc="white", fs=9)
    ax.text(50, 8, "Blue = You manage    Green = Microsoft manages", ha="center",
            fontsize=12, color=INK, fontweight="bold")
    ax.text(50, 90, "Move IaaS → SaaS: responsibility shifts to Microsoft (control drops, convenience rises)",
            ha="center", fontsize=10.5, color=GREY)
    save(fig, "03_service_types.png")


def d_hierarchy():
    fig, ax = base("Azure Management Hierarchy (governance inherits downward)", 10, 7)
    levels = [
        ("Management Group", PURPLE, "Organize & govern many subscriptions (can nest)"),
        ("Subscription", AZ, "Billing + access boundary"),
        ("Resource Group", CYAN, "Logical container (can't nest, delete = delete all)"),
        ("Resource", GREEN, "VM, storage, database, IP ..."),
    ]
    y = 76
    for i, (name, fc, desc) in enumerate(levels):
        w = 66 - i * 6
        x = 50 - w / 2
        box(ax, x, y, w, 11, name, fc, tc="white", fs=15)
        ax.text(50, y - 2.4, desc, ha="center", fontsize=10, color=GREY)
        if i < len(levels) - 1:
            arrow(ax, 50, y - 4.5, 50, y - 8.5, INK)
        y -= 18
    save(fig, "04_hierarchy.png")


def d_regions_zones():
    fig, ax = base("Regions, Availability Zones & Region Pairs", 12, 6.6)
    # Region A with 3 zones
    box(ax, 6, 20, 40, 55, "", "#DDEBFB", tc=INK)
    ax.text(26, 71, "Region A (e.g., East US)", ha="center", fontsize=12, fontweight="bold", color=AZ_D)
    for i in range(3):
        box(ax, 10 + i * 12, 30, 10, 28, f"Zone {i+1}\n[DC]", AZ, fs=10)
    ax.text(26, 24, "AZs protect vs datacenter failure", ha="center", fontsize=9.5, color=GREY)
    # Region B
    box(ax, 60, 20, 34, 55, "", "#E6DFFb", tc=INK)
    ax.text(77, 71, "Region B (paired)", ha="center", fontsize=12, fontweight="bold", color="#5B34C9")
    box(ax, 66, 34, 22, 24, "Replica\n[DC] [DC]", PURPLE, fs=11)
    ax.text(77, 24, "Region pair protects vs region failure", ha="center", fontsize=9.5, color=GREY)
    # link
    arrow(ax, 47, 47, 59, 47, GREEN)
    ax.text(53, 51, "~300+ mi\nreplication", ha="center", fontsize=9, color=GREEN, fontweight="bold")
    save(fig, "05_regions_zones.png")


def d_storage_redundancy():
    fig, ax = base("Azure Storage Redundancy (durability increases →)", 12, 6.6)
    items = [
        ("LRS", "3 copies in\n1 datacenter", GREY),
        ("ZRS", "3 copies across\nzones (1 region)", CYAN),
        ("GRS", "6 copies across\n2 regions", AZ),
        ("GZRS", "ZRS + 2nd region\n(best)", GREEN),
    ]
    x0, cw = 8, 22
    for i, (name, desc, fc) in enumerate(items):
        xx = x0 + i * cw
        h = 26 + i * 9
        box(ax, xx, 20, cw - 4, h, name, fc, tc="white", fs=16)
        ax.text(xx + (cw - 4) / 2, 20 + h + 3.5, desc, ha="center", fontsize=9.5, color=INK)
        if i < 3:
            arrow(ax, xx + cw - 4, 30, xx + cw, 30, INK)
    ax.text(50, 12, "Prefix RA- (RA-GRS / RA-GZRS) = read access to the secondary region anytime",
            ha="center", fontsize=10.5, color=GREY)
    save(fig, "06_storage_redundancy.png")


def d_storage_tiers():
    fig, ax = base("Blob Access Tiers — cost vs access frequency", 12, 6)
    items = [
        ("HOT", "Frequent access\nHighest storage cost\nLowest access cost", RED),
        ("COOL", "Infrequent (30+ days)", AMBER),
        ("COLD", "Rare (90+ days)", CYAN),
        ("ARCHIVE", "Rare (180+ days)\nHours to retrieve\nLowest storage cost", AZ_D),
    ]
    x0, cw = 8, 22
    for i, (name, desc, fc) in enumerate(items):
        xx = x0 + i * cw
        box(ax, xx, 40, cw - 4, 20, name, fc, tc="white", fs=15)
        ax.text(xx + (cw - 4) / 2, 34, desc, ha="center", va="top", fontsize=9, color=INK)
    arrow(ax, 8, 68, 92, 68, INK)
    ax.text(12, 72, "Accessed often", fontsize=10, color=RED, fontweight="bold")
    ax.text(78, 72, "Rarely accessed", fontsize=10, color=AZ_D, fontweight="bold")
    save(fig, "07_storage_tiers.png")


def d_defense_in_depth():
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.set_xlim(-10, 10); ax.set_ylim(-10, 10); ax.axis("off")
    ax.set_title("Defense in Depth — layered security", fontsize=18, fontweight="bold", color=INK)
    layers = [
        ("Physical", 9.2, GREY),
        ("Identity & Access", 7.9, PURPLE),
        ("Perimeter", 6.6, AZ_D),
        ("Network", 5.3, AZ),
        ("Compute", 4.0, CYAN),
        ("Application", 2.7, GREEN),
        ("DATA", 1.4, AMBER),
    ]
    for name, r, c in layers:
        ax.add_patch(Circle((0, 0), r, facecolor=c, edgecolor="white", linewidth=2, zorder=1, alpha=0.92))
    for name, r, c in layers:
        ax.text(0, r - 0.62, name, ha="center", va="center", color="white",
                fontsize=11, fontweight="bold", zorder=3)
    ax.text(0, -9.6, "If one layer fails, the next still protects. Data is the core.",
            ha="center", fontsize=11, color=GREY)
    save(fig, "08_defense_in_depth.png")


def d_compute_flowchart():
    fig, ax = base("Which Azure Compute Service? (decision flow)", 11, 7.4)
    box(ax, 34, 84, 32, 9, "Start: what do you need?", INK, fs=12)
    # branches
    nodes = [
        (4, 64, "Full OS control?", AMBER, "Virtual Machines"),
        (40, 64, "Host a web app / API?", AMBER, "App Service"),
        (74, 64, "Event-driven code,\npay-per-run?", AMBER, "Azure Functions"),
        (4, 34, "Kubernetes at scale?", AMBER, "AKS"),
        (40, 34, "A few containers,\nno orchestration?", AMBER, "Container Instances"),
        (74, 34, "Serverless containers,\nno K8s?", AMBER, "Container Apps"),
    ]
    for x, y, q, fc, ans in nodes:
        box(ax, x, y, 24, 11, q, INK, tc="white", fs=9.5, )
        arrow(ax, x + 12, y - 0.5, x + 12, y - 5)
        box(ax, x, y - 16, 24, 10, ans, AZ, fs=10.5)
        arrow(ax, 50, 83, x + 12, y + 11.5, GREY)
    ax.text(50, 6, "Cloud desktops? → Azure Virtual Desktop", ha="center",
            fontsize=10.5, color=GREEN, fontweight="bold")
    save(fig, "09_compute_flowchart.png")


def d_monitoring():
    fig, ax = base("Monitoring & Health — which tool?", 12, 6)
    items = [
        ("Azure Advisor", "Recommendations for\nYOUR resources:\nCost · Security · Reliability\nOps · Performance", GREEN),
        ("Azure Service Health", "Is AZURE itself\nhaving issues?\nOutages · maintenance\nfor services you use", AMBER),
        ("Azure Monitor", "Collect metrics + logs\nAlerts · dashboards\nLog Analytics (KQL)\nApp Insights (APM)", AZ),
    ]
    x0, cw = 6, 31
    for i, (name, desc, fc) in enumerate(items):
        xx = x0 + i * cw
        box(ax, xx, 44, cw - 4, 14, name, fc, fs=13)
        box(ax, xx, 16, cw - 4, 26, desc, "#F0F5FC", tc=INK, fs=10, bold=False)
    save(fig, "10_monitoring_tools.png")


def d_cost_tools():
    fig, ax = base("Cost Tools — which one, when?", 12, 5.6)
    items = [
        ("Pricing Calculator", "Estimate cost\nBEFORE deploying", CYAN),
        ("TCO Calculator", "Compare\non-prem vs Azure", PURPLE),
        ("Cost Management", "Monitor spend +\nbudgets & alerts AFTER", GREEN),
    ]
    x0, cw = 8, 29
    for i, (name, desc, fc) in enumerate(items):
        xx = x0 + i * cw
        box(ax, xx, 40, cw - 5, 16, name, fc, tc="white", fs=13)
        ax.text(xx + (cw - 5) / 2, 33, desc, ha="center", va="top", fontsize=10.5, color=INK)
        if i < 2:
            arrow(ax, xx + cw - 5, 48, xx + cw, 48, INK)
    ax.text(50, 18, "Ingress (in) = free   ·   Egress (out) = charged   ·   Region affects price",
            ha="center", fontsize=11, color=GREY, fontweight="bold")
    save(fig, "11_cost_tools.png")


def main():
    print("Generating diagrams:")
    d_exam_weighting()
    d_shared_responsibility()
    d_service_types()
    d_hierarchy()
    d_regions_zones()
    d_storage_redundancy()
    d_storage_tiers()
    d_defense_in_depth()
    d_compute_flowchart()
    d_monitoring()
    d_cost_tools()
    print("Done.")


if __name__ == "__main__":
    main()
