import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Polygon, FancyArrowPatch

OUT = os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUT, exist_ok=True)

# Unified brand palette (high-contrast, print-ready, WCAG-clean)
NAVY   = "#164A96"
BLUE   = "#2563EB"
BLUE_L = "#E8F0FE"
CORAL  = "#C2410C"
ORG    = "#EA580C"
ORG_L  = "#FFF1E6"
TEAL   = "#0F766E"
TEAL_L = "#E6F7F4"
VIO    = "#5B46D6"
VIO_L  = "#EFECFE"
INK    = "#0F172A"
INK2   = "#475569"
MUTED  = "#64748B"
GRID   = "#CBD5E1"
BG_L   = "#F8FAFC"
GRAY_B = "#94A3B8"

W_STD = 6.8  # Uniform width across all 14 figures (inches)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "text.color": INK,
    "axes.edgecolor": GRID,
    "axes.labelcolor": INK2,
    "figure.dpi": 300,
    "savefig.dpi": 300,
})


def save(fig, name):
    fig.savefig(os.path.join(OUT, name), dpi=300, facecolor="white", bbox_inches="tight", pad_inches=0.12)
    plt.close(fig)


def box(ax, x, y, w, h, fc, ec=None, r=0.05, lw=1.1, z=2, ls="-"):
    p = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0,rounding_size={r}",
        fc=fc, ec=ec or fc, lw=lw, zorder=z, linestyle=ls,
    )
    ax.add_patch(p)
    return p


def arrow(ax, p1, p2, color=INK2, lw=1.35, ms=9.5, z=3, style="-|>", cs=None):
    a = FancyArrowPatch(
        p1, p2, arrowstyle=style, mutation_scale=ms, color=color, lw=lw,
        zorder=z, connectionstyle=cs or "arc3", shrinkA=0, shrinkB=0,
    )
    ax.add_patch(a)


def canvas(w, h, title=None, subtitle=None):
    fig = plt.figure(figsize=(w, h))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis("off")
    if title:
        # Clean vertical accent bar + uniform header
        ax.add_patch(Rectangle((0.06, h - 0.44), 0.055, 0.34, fc=NAVY, ec="none", zorder=5))
        ax.text(0.18, h - 0.16, title, fontsize=10.2, fontweight="bold", color=INK, va="top", ha="left")
        if subtitle:
            ax.text(0.18, h - 0.37, subtitle, fontsize=7.4, color=INK2, va="top", ha="left")
    return fig, ax


def style_axes_header(fig, ax, title, subtitle=None):
    ax.set_title(title, loc="left", fontsize=10.0, fontweight="bold", color=INK, pad=18 if subtitle else 10)
    if subtitle:
        ax.text(0.0, 1.03, subtitle, transform=ax.transAxes, fontsize=7.4, color=INK2, ha="left", va="bottom")


# ---------- 1. Market size funnel ----------
def market():
    h = 4.35
    fig, ax = canvas(
        W_STD, h,
        "Market Sizing Funnel (Not to Scale)",
        "National prevalence narrowed to Iloilo City's Android + TalkBack commuter beachhead",
    )
    rows = [
        ("TAM", "~2.0 million", "Filipinos with visual impairment\n2018 Philippine Eye Disease Study (UP Manila PERI: 1.98% prevalence)", 6.45, NAVY, "white"),
        ("SAM", "~9,400", "Visually impaired residents of Iloilo City\n2024 PSA POPCEN-CBMS (473,728 residents x 1.98%); ~1,000 NCDA-registered", 5.25, BLUE, "white"),
        ("SOM", "200 to 300", "Iloilo City beachhead (Android + TalkBack regular jeepney riders)\nYear 3 scale target: 500 active riders across 5 licensed cities", 4.15, BLUE_L, INK),
    ]
    y = 2.68
    for tag, num, desc, bw, fc, tc in rows:
        x = (W_STD - bw) / 2
        box(ax, x, y, bw, 0.98, fc, ec=NAVY if tc == INK else fc, r=0.09, lw=1.1)
        ax.text(x + 0.22, y + 0.49, tag, color=tc, fontsize=9.8, fontweight="bold", va="center")
        ax.text(W_STD / 2 + 0.12, y + 0.69, num, color=tc, fontsize=14.8, fontweight="bold", va="center", ha="center")
        ax.text(W_STD / 2 + 0.12, y + 0.25, desc, color=tc, fontsize=6.8, va="center", ha="center", linespacing=1.28)
        y -= 1.08
    ax.text(
        W_STD / 2, 0.14,
        "Sources: UP Manila PEDS (2018), PSA 2024 Census, NCDA registry, StatCounter PH (Android 87.55%, iOS 12.45%).",
        ha="center", va="center", fontsize=6.6, color=MUTED,
    )
    save(fig, "fig01_market.png")


# ---------- 2. Who uses / who pays ----------
def payers():
    h = 4.25
    fig, ax = canvas(
        W_STD, h,
        "Multi-Sided User, Payer, and Partner Model",
        "BVI commuters ride free; institutions and families fund safety and verified route upkeep",
    )
    rows = [
        ("USER", "BVI jeepney commuters", "uses free (₱0 for PWD ID)", NAVY, BLUE_L),
        ("PAYER", "Families (Companion plan)", "pays ₱79 / month", CORAL, ORG_L),
        ("PAYER", "LGU / PDAO (ParaPal for Cities)", "pays ₱250,000 / city / yr", CORAL, ORG_L),
        ("PAYER", "Corporate CSR sponsors", "sponsors from ₱150,000 / yr", CORAL, ORG_L),
        ("PARTNER", "NGOs, SPED-ISEC, O&M trainers", "refer and onboard riders", TEAL, TEAL_L),
    ]
    ys = [3.22 - i * 0.68 for i in range(5)]
    box(ax, 5.45, 0.24, 1.22, 3.28, NAVY, r=0.09)
    ax.text(6.06, 1.88, "ParaPal", color="white", fontsize=13.5, fontweight="bold", ha="center", va="center", rotation=90)
    for (tag, name, lab, dc, lc), y in zip(rows, ys):
        box(ax, 0.12, y - 0.25, 2.72, 0.56, lc, ec=dc, r=0.06, lw=1.15)
        ax.text(0.24, y + 0.15, tag, fontsize=6.4, fontweight="bold", color=dc, va="center")
        ax.text(0.24, y - 0.08, name, fontsize=8.0, color=INK, va="center")
        arrow(ax, (2.88, y + 0.03), (5.38, y + 0.03), color=dc, lw=1.6)
        ax.text(4.12, y + 0.13, lab, fontsize=7.5, color=INK, ha="center", va="bottom")
    save(fig, "fig02_payers.png")


# ---------- 3. Concept map ----------
def conceptmap():
    h = 5.2
    fig, ax = canvas(
        W_STD, h,
        "ParaPal Concept Map",
        "Five product pillars built for hands-free, offline jeepney travel",
    )
    branches = [
        ("Voice first", NAVY, BLUE_L, ["Offline Hiligaynon, Tagalog & English", "Pocket earphone controls", "Know-before-you-go audio preview"]),
        ("Ride monitoring", CORAL, ORG_L, ["Speed-aware Para Alert", "Missed-stop return guide", "Live trip progress"]),
        ("Local knowledge", TEAL, TEAL_L, ["Iloilo's 25 official LPTRP routes", "Feel-the-road sensory cues", "Jeepney signboard reader"]),
        ("Trust & safety", VIO, VIO_L, ["Honest fallback when GPS drops", "Family arrival texts (Companion)"]),
        ("Community", INK2, BG_L, ["Donate-your-ride route updates", "PDAO & SPED workshops"]),
    ]
    box(ax, 0.10, 2.02, 1.05, 0.72, INK, r=0.10)
    ax.text(0.625, 2.38, "ParaPal", color="white", fontsize=11, fontweight="bold", ha="center", va="center")
    ys = [4.18, 3.28, 2.38, 1.46, 0.62]
    for (name, dc, lc, leaves), y in zip(branches, ys):
        box(ax, 1.65, y - 0.20, 1.62, 0.42, dc, r=0.06)
        ax.text(2.46, y + 0.01, name, color="white", fontsize=8.5, fontweight="bold", ha="center", va="center")
        ax.plot([1.15, 1.40, 1.40, 1.65], [2.38, 2.38, y + 0.01, y + 0.01], color=dc, lw=1.5, zorder=1)
        n = len(leaves)
        for i, lf in enumerate(leaves):
            ly = y + 0.01 + (i - (n - 1) / 2) * 0.27
            box(ax, 3.85, ly - 0.105, 2.82, 0.21, lc, ec=dc, r=0.04, lw=0.85)
            ax.text(3.96, ly, lf, fontsize=7.3, va="center", color=INK)
            ax.plot([3.27, 3.55, 3.55, 3.85], [y + 0.01, y + 0.01, ly, ly], color=dc, lw=1.0, zorder=1)
    save(fig, "fig03_conceptmap.png")


# ---------- 4. Value proposition canvas ----------
def vpc():
    h = 4.6
    fig, ax = canvas(
        W_STD, h,
        "Value Proposition Canvas (Strategyzer Framework)",
        "Matching ParaPal's offline voice features directly to BVI jeepney commuter jobs, gains, and pains",
    )
    ax.text(1.78, 3.92, "VALUE MAP: ParaPal", fontsize=8.8, fontweight="bold", ha="center", color=NAVY)
    ax.text(5.02, 3.92, "CUSTOMER PROFILE: BVI Commuter", fontsize=8.6, fontweight="bold", ha="center", color=INK)

    def panel(x, y, w, h_box, title, items, dc, lc):
        box(ax, x, y, w, h_box, lc, ec=dc, r=0.06, lw=1.35)
        ax.text(x + 0.11, y + h_box - 0.13, title, fontsize=7.9, fontweight="bold", color=dc, va="top")
        ax.text(x + 0.11, y + h_box - 0.39, "\n".join("• " + i for i in items), fontsize=6.8, va="top", linespacing=1.38, color=INK)

    panel(0.10, 0.18, 1.62, 3.58, "Products & services",
          ["Speed-aware\n  Para Alert", "\"Where am I?\"\n  & route preview", "Jeepney signboard\n  reader", "Offline Iloilo\n  route packs", "Companion SMS\n  arrival texts"], NAVY, BLUE_L)
    panel(1.82, 2.02, 1.60, 1.74, "Gain creators",
          ["Timely alerts in\n  any traffic speed", "Speaks Hiligaynon,\n  Tagalog & English", "Feel-the-road\n  sensory landmarks", "Family arrival\n  peace of mind"], TEAL, TEAL_L)
    panel(1.82, 0.18, 1.60, 1.74, "Pain relievers",
          ["No reliance on\n  conductor memory", "Missed-stop alert\n  & return path", "100% offline;\n  zero mobile data", "Honest fallback\n  when GPS drops"], CORAL, ORG_L)
    panel(3.62, 2.02, 1.54, 1.74, "Gains",
          ["Confidence riding\n  independently", "Right stop on\n  the first try", "Less reliance on\n  strangers", "Family peace of\n  mind"], TEAL, TEAL_L)
    panel(3.62, 0.18, 1.54, 1.74, "Pains",
          ["Passing the\n  intended stop", "Mid-ride location\n  uncertainty", "Unresponsive\n  strangers", "Signal dropouts;\n  visual-first apps"], CORAL, ORG_L)
    panel(5.26, 0.18, 1.44, 3.58, "Customer jobs",
          ["Commute to work,\n  school, clinics", "Board right jeep\n  & alight on time", "Confirm current\n  location en route", "Navigate new\n  routes safely"], INK2, BG_L)
    arrow(ax, (3.44, 2.89), (3.60, 2.89), color=TEAL, lw=2.0, ms=9)
    arrow(ax, (3.44, 1.05), (3.60, 1.05), color=CORAL, lw=2.0, ms=9)
    save(fig, "fig04_vpc.png")


# ---------- 5. Storyboard ----------
def person(ax, x, y, s=1.0, cane=True, c=INK):
    ax.add_patch(Circle((x, y + 0.62 * s), 0.09 * s, fc="#f2c9a0", ec=c, lw=1, zorder=5))
    ax.plot([x, x], [y + 0.53 * s, y + 0.22 * s], color=c, lw=2.2, zorder=5)
    ax.plot([x, x - 0.09 * s], [y + 0.22 * s, y], color=c, lw=2.2, zorder=5)
    ax.plot([x, x + 0.09 * s], [y + 0.22 * s, y], color=c, lw=2.2, zorder=5)
    ax.plot([x, x + 0.12 * s], [y + 0.45 * s, y + 0.3 * s], color=c, lw=2.2, zorder=5)
    if cane:
        ax.plot([x + 0.12 * s, x + 0.3 * s], [y + 0.3 * s, y], color="white", lw=2.6, zorder=4)
        ax.plot([x + 0.12 * s, x + 0.3 * s], [y + 0.3 * s, y], color=INK2, lw=1.2, zorder=5)


def jeep(ax, x, y, w=1.1, color=BLUE):
    box(ax, x, y + 0.12, w, 0.42, color, ec=INK, r=0.05, lw=1, z=3)
    box(ax, x + 0.1, y + 0.40, w - 0.2, 0.20, color, ec=INK, r=0.04, lw=1, z=3)
    for i in range(3):
        ax.add_patch(Rectangle((x + 0.15 + i * (w - 0.4) / 3, y + 0.30), (w - 0.4) / 3 - 0.05, 0.14, fc="white", ec=INK, lw=0.6, zorder=4))
    for cx in (x + 0.22, x + w - 0.22):
        ax.add_patch(Circle((cx, y + 0.10), 0.08, fc=INK, zorder=4))


def bubble(ax, x, y, w, h_b, text, fc="white", ec=INK2, fs=6.4):
    box(ax, x, y, w, h_b, fc, ec=ec, r=0.05, lw=1, z=6)
    ax.text(x + w / 2, y + h_b / 2, text, fontsize=fs, ha="center", va="center", zorder=7, linespacing=1.25, color=INK)


def storyboard():
    h = 5.75
    fig, ax = canvas(
        W_STD, h,
        "Commuter Journey Storyboard: Iman's Ride to Plaza Libertad",
        "End-to-end hands-free trip from boarding through staged Para Alert and family arrival text",
    )
    W, H = 2.08, 1.92
    caps = [
        "1  Iman waits at an Iloilo\njeepney terminal, bound for\nPlaza Libertad.",
        "2  He selects Plaza Libertad\nand hears which route to\nboard.",
        "3  Mid-ride: \"Where am I?\"\nParaPal announces nearby\nlandmarks and time left.",
        "4  Speed-aware alert:\n\"Plaza Libertad in 200 m...\nSay para now.\"",
        "5  Iman calls \"Para!\" and\nthe jeepney pulls into\nthe loading bay.",
        "6  He alights safely; his\nsister receives an arrival\ntext via Companion.",
    ]
    for i in range(6):
        col, row = i % 3, i // 3
        x0 = 0.14 + col * 2.22
        y0 = 2.52 - row * 2.42
        box(ax, x0, y0 + 0.58, W, H, BG_L, ec=GRID, r=0.05, lw=1, z=1)
        ax.add_patch(Rectangle((x0, y0 + 0.58), W, 0.26, fc="#E2E8F0", ec="none", zorder=1.5))
        ax.text(x0 + 0.02, y0 + 0.48, caps[i], fontsize=6.6, va="top", linespacing=1.3, color=INK)
        cx = x0 + 0.32
        base = y0 + 0.84
        if i == 0:
            jeep(ax, x0 + 0.94, base, 1.0, BLUE)
            person(ax, cx + 0.14, base, 1.28)
            ax.text(x0 + 1.44, y0 + 2.18, "TERMINAL", fontsize=6.0, color=INK2, ha="center", fontweight="bold")
        elif i == 1:
            person(ax, cx, base, 1.28)
            bubble(ax, x0 + 0.54, y0 + 1.92, 1.44, 0.36, "\"ParaPal, Plaza\nLibertad.\"", fc=BLUE_L, ec=NAVY)
            bubble(ax, x0 + 0.54, y0 + 1.42, 1.44, 0.40, "\"Board a Route 5 jeepney\nto Plaza Libertad.\"", fc="white", ec=INK2)
        elif i == 2:
            jeep(ax, x0 + 0.30, base, 1.54, BLUE)
            ax.add_patch(Circle((x0 + 0.78, base + 0.38), 0.07, fc="#f2c9a0", ec=INK, lw=0.8, zorder=5))
            bubble(ax, x0 + 0.16, y0 + 1.82, 1.76, 0.50, "\"Passing SM City Iloilo.\nAbout 12 minutes to\nyour stop.\"", fc="white", ec=INK2)
        elif i == 3:
            jeep(ax, x0 + 0.30, base, 1.54, BLUE)
            ax.add_patch(Circle((x0 + 0.78, base + 0.38), 0.07, fc="#f2c9a0", ec=INK, lw=0.8, zorder=5))
            bubble(ax, x0 + 0.16, y0 + 1.82, 1.76, 0.50, "\"Plaza Libertad in 200\nmeters... Say para\nnow.\"", fc=ORG_L, ec=CORAL)
        elif i == 4:
            jeep(ax, x0 + 0.94, base, 1.0, BLUE)
            person(ax, cx + 0.18, base, 1.28)
            bubble(ax, x0 + 0.12, y0 + 1.92, 0.84, 0.32, "\"Para!\"", fc=BLUE_L, ec=NAVY, fs=8.0)
        elif i == 5:
            jeep(ax, x0 + 1.08, base, 0.90, BLUE)
            person(ax, cx - 0.04, base, 1.28)
            box(ax, x0 + 0.62, y0 + 1.52, 0.64, 0.72, "white", ec=INK, r=0.05, lw=1.2, z=6)
            ax.text(x0 + 0.94, y0 + 1.88, "Iman has\narrived at\nPlaza\nLibertad", fontsize=5.4, ha="center", va="center", zorder=7, linespacing=1.2)
            ax.text(x0 + 1.66, y0 + 1.88, "SMS to\nhis sister", fontsize=6.3, ha="center", va="center", color=INK2, zorder=7)
        ax.text(
            x0 + 0.10, y0 + 2.40, str(i + 1), fontsize=7.0, fontweight="bold", color="white",
            ha="center", va="center", bbox=dict(boxstyle="circle,pad=0.25", fc=NAVY, ec="none"), zorder=8,
        )
    save(fig, "fig05_storyboard.png")


# ---------- 6. System flow (Plain Business / Product Flow) ----------
def sysflow():
    h = 4.9
    fig, ax = canvas(
        W_STD, h,
        "How ParaPal Works on the Phone (100% Offline)",
        "Runs locally without mobile data or cloud fees, from pre-boarding scan to safe arrival",
    )
    box(ax, 0.08, 0.10, W_STD - 0.16, 4.18, "none", ec=NAVY, r=0.07, lw=1.25, ls=(0, (5, 3)), z=0)
    ax.text(0.20, 4.10, "ON THE RIDER'S PHONE (works in airplane mode once route packs are saved)", fontsize=6.8, color=NAVY, fontweight="bold", va="center")

    def node(x, y, w, h_n, t, fc=BLUE_L, ec=NAVY, fs=6.7, tc=INK, fw="normal"):
        box(ax, x, y, w, h_n, fc, ec=ec, r=0.05, lw=1.15)
        ax.text(x + w / 2, y + h_n / 2, t, fontsize=fs, ha="center", va="center", linespacing=1.22, color=tc, fontweight=fw)

    # Track A: Rider queries & Boarding
    ax.text(0.20, 3.82, "A. Before Boarding & Mid-Ride Questions (Pocket Mode)", fontsize=7.5, fontweight="bold", color=INK)
    node(0.20, 3.02, 1.18, 0.62, "Earphone button\nor TalkBack\n(\"Where am I?\")")
    node(1.62, 3.02, 1.28, 0.62, "Signboard Reader\n& Audio Route\nPreview", fc=VIO_L, ec=VIO)
    node(3.14, 3.02, 1.22, 0.62, "Verified Route Pack\n& Clock-Face\nReturn Guide")
    ax.add_patch(Polygon([(4.66, 3.33), (5.14, 3.74), (5.62, 3.33), (5.14, 2.92)], fc="#FEF3C7", ec="#B45309", lw=1.15, zorder=2))
    ax.text(5.14, 3.33, "Position\nreliable?", fontsize=6.1, ha="center", va="center", color=INK, fontweight="bold")
    arrow(ax, (1.38, 3.33), (1.62, 3.33))
    arrow(ax, (2.90, 3.33), (3.14, 3.33))
    arrow(ax, (4.36, 3.33), (4.66, 3.33))
    node(5.84, 3.02, 0.78, 0.62, "Honest\nfallback\n(no guess)", fc=ORG_L, ec=CORAL, fs=6.2)
    arrow(ax, (5.62, 3.33), (5.84, 3.33), color=CORAL)
    ax.text(5.73, 3.41, "no", fontsize=6.0, color=CORAL, ha="center", va="bottom", fontweight="bold")
    arrow(ax, (5.14, 2.92), (5.14, 2.48), color=TEAL)
    ax.text(5.04, 2.70, "yes: verified\nlocal landmark", fontsize=5.9, ha="right", va="center", color=TEAL, fontweight="bold")
    arrow(ax, (6.23, 3.02), (6.23, 2.48), color=CORAL)

    # Central Offline Voice Engine
    node(
        0.20, 1.94, W_STD - 0.40, 0.54,
        "Offline Voice & Haptics Engine\nSpeaks clearly in native Hiligaynon, Tagalog, or English directly on the phone (zero data needed)",
        fc=INK, ec=INK, fs=6.5, tc="white", fw="bold",
    )

    # Track B: Automatic Speed-Aware Para Alert
    ax.text(0.20, 1.72, "B. Automatic Speed-Aware Para Alert (Screen Off in Pocket)", fontsize=7.5, fontweight="bold", color=INK)
    node(0.20, 0.80, 1.15, 0.66, "Phone GPS +\nRoad-Bump &\nTurn Sensing", fc=TEAL_L, ec=TEAL)
    node(1.58, 0.80, 1.38, 0.66, "Snap Position\nto Jeepney Route\n(filters drift)")
    node(3.18, 0.80, 1.32, 0.66, "Speed-Aware\nLead Timing\n(traffic vs highway)")
    arrow(ax, (1.35, 1.13), (1.58, 1.13))
    arrow(ax, (2.96, 1.13), (3.18, 1.13))
    arrow(ax, (4.50, 1.13), (4.70, 1.13))

    for t, x, hot in [("~500 m\nApproaching", 4.70, False), ("~200 m\nGet ready", 5.36, False), ("On time\n\"Say para!\"", 6.02, True)]:
        node(x, 0.80, 0.60, 0.66, t, fc=ORG_L if hot else BLUE_L, ec=CORAL if hot else NAVY, fs=5.5, fw="bold" if hot else "normal")
        arrow(ax, (x + 0.30, 1.46), (x + 0.30, 1.94), color=CORAL if hot else NAVY, lw=1.2, ms=8)

    ax.text(
        0.20, 0.34,
        "Snapping position to the jeepney route prevents GPS wobble from missing stops; faster roads automatically trigger earlier warnings.",
        fontsize=6.2, color=INK2, va="center",
    )
    save(fig, "fig06_sysflow.png")


# ---------- 7. Acquisition funnel ----------
def funnel():
    h = 3.75
    fig, ax = canvas(
        W_STD, h,
        "Year 1 Pilot Acquisition Funnel (Planning Targets)",
        "Partner-led onboarding through PDAO, SPED-ISEC, O&M trainers, and BVI organizations",
    )
    st = [
        ("Reached through partners and local radio", 150),
        ("Installed ParaPal during workshops", 60),
        ("Completed first guided jeepney ride", 42),
        ("Still riding with ParaPal at week 4", 30),
        ("Referred another BVI commuter", 9),
    ]
    maxw = 3.55
    y = 2.86
    shades = [NAVY, "#1E56B0", BLUE, "#60A5FA", "#93C5FD"]
    for i, ((lab, n), c) in enumerate(zip(st, shades)):
        bw = max(maxw * n / 150, 0.56)
        x = 0.14 + (maxw - bw) / 2
        box(ax, x, y - 0.22, bw, 0.44, c, r=0.05)
        ax.text(x + bw / 2, y, str(n), color="white" if i < 3 else INK, fontsize=10.2, fontweight="bold", ha="center", va="center")
        ax.text(3.98, y + (0.07 if i else 0.0), lab, fontsize=8.0, va="center", color=INK)
        if i:
            pct = round(100 * n / st[i - 1][1])
            ax.text(3.98, y - 0.18, f"{pct}% of previous step", fontsize=6.8, color=CORAL, va="center", fontweight="bold")
        y -= 0.60
    save(fig, "fig07_funnel.png")


# ---------- Helper for clean horizontal bar charts ----------
def hbar(name, labels, vals, total, title, subtitle, unit_fmt, colors, note=None, h=3.25):
    fig, ax = plt.subplots(figsize=(W_STD, h))
    y = list(range(len(vals)))[::-1]
    ax.barh(y, vals, color=colors, height=0.58)
    for yy, v in zip(y, vals):
        ax.text(v + max(vals) * 0.018, yy, f"{unit_fmt(v)}  ({100 * v / total:.0f}%)", va="center", fontsize=8.0, color=INK, fontweight="bold")
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=8.2, color=INK)
    ax.set_xlim(0, max(vals) * 1.38)
    ax.xaxis.set_visible(False)
    for s in ("top", "right", "bottom"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color(GRID)
    ax.tick_params(axis="y", length=0)
    style_axes_header(fig, ax, title, subtitle)
    if note:
        fig.text(0.0, -0.04, note, fontsize=6.8, color=MUTED)
    save(fig, name)


# ---------- 8. Year 1 Cost Allocation ----------
def cost():
    items = [
        ("Acquisition (radio, Braille flyers, pilot workshops)", 60000),
        ("Field mapping of 3 pilot routes", 60000),
        ("Contingency (~16% of total)", 53500),
        ("Research (BVI tester honoraria & QA)", 50000),
        ("Product (2 test devices, CDN sync, SMS)", 46300),
        ("Platform (Play Store fee, cloud hosting)", 37500),
        ("Legal (Data Privacy Act RA 10173, MOAs)", 30000),
    ]
    cols = [NAVY] * len(items)
    cols[2] = GRAY_B
    hbar(
        "fig08_cost.png",
        [i[0] for i in items],
        [i[1] for i in items],
        337300,
        "Year 1 Cost Allocation (Total: ₱337,300)",
        "Fixed ₱311,500 + Variable ₱25,800 (on-device AI eliminates cloud API bills)",
        lambda v: f"₱{v:,.0f}",
        cols,
        h=3.45,
    )


# ---------- 9. 3-Year Revenue vs Total Cost ----------
def revcost():
    fig, ax = plt.subplots(figsize=(W_STD, 3.85))
    yrs = ["Year 1 (2027)", "Year 2 (2028)", "Year 3 (2029)"]
    rev, cst = [153, 934, 2364], [337, 1371, 2325]
    res = ["Op. loss: -₱185K", "Op. loss: -₱437K", "Op. profit: +₱39K"]
    xs = range(3)
    bw = 0.34
    b1 = ax.bar([x - bw / 2 - 0.015 for x in xs], rev, bw, color=NAVY, label="Operating revenue")
    b2 = ax.bar([x + bw / 2 + 0.015 for x in xs], cst, bw, color=ORG, label="Total cost (fixed + variable)")
    for b, v in zip(list(b1) + list(b2), rev + cst):
        ax.text(b.get_x() + b.get_width() / 2, v + 45, f"₱{v:,}K", ha="center", fontsize=8.0, color=INK, fontweight="bold")
    ax.set_xticks(list(xs))
    ax.set_xticklabels([f"{y}\n{r}" for y, r in zip(yrs, res)], fontsize=8.1, color=INK)
    ax.set_ylim(0, 2800)
    ax.set_ylabel("₱ thousands", fontsize=8.2, color=INK2)
    ax.yaxis.grid(True, color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", labelsize=7.6, length=0)
    ax.tick_params(axis="x", length=0, pad=6)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.legend(frameon=False, fontsize=8.0, loc="upper left")
    style_axes_header(
        fig, ax,
        "3-Year Base-Case Projection: Operating Revenue vs. Total Cost",
        "Grants (₱850K across Years 1 to 3) excluded from revenue; annual break-even reached in Year 3",
    )
    save(fig, "fig09_revcost.png")


# ---------- 10. Year 3 Revenue Mix ----------
def mix():
    items = [
        ("ParaPal for Cities (5 LGU licenses)", 1250),
        ("Corporate CSR sponsorships", 700),
        ("Route-data API license", 300),
        ("ParaPal Companion (120 families)", 114),
    ]
    hbar(
        "fig10_mix.png",
        [i[0] for i in items],
        [i[1] for i in items],
        2364,
        "Year 3 Operating Revenue Mix (Total: ₱2,364K)",
        "Grants excluded; institutional city licenses drive 53% of operating revenue",
        lambda v: f"₱{v:,}K",
        [NAVY, BLUE, TEAL, VIO],
        h=2.55,
    )


# ---------- 11. Competitive positioning ----------
def positioning():
    fig, ax = plt.subplots(figsize=(W_STD, 4.55))
    ax.set_xlim(0, 1.05)
    ax.set_ylim(0, 1.05)
    ax.add_patch(Rectangle((0.5, 0.5), 0.55, 0.55, fc=BLUE_L, alpha=0.55, zorder=0))
    ax.add_patch(Rectangle((0, 0.5), 0.5, 0.55, fc=BG_L, zorder=0))
    ax.add_patch(Rectangle((0.5, 0), 0.55, 0.5, fc=BG_L, zorder=0))
    ax.add_patch(Rectangle((0, 0), 0.5, 0.5, fc="#F1F5F9", zorder=0))
    ax.axvline(0.5, color=GRID, lw=1.1, ls="--", zorder=1)
    ax.axhline(0.5, color=GRID, lw=1.1, ls="--", zorder=1)

    ax.text(1.01, 1.01, "TARGET SPACE", fontsize=7.4, fontweight="bold", color=NAVY, ha="right", va="top")
    ax.text(0.03, 1.01, "Accessible but generic", fontsize=7.4, color=INK2, ha="left", va="top")
    ax.text(0.03, 0.03, "Generic tools", fontsize=7.4, color=INK2, ha="left", va="bottom")
    ax.text(1.01, 0.03, "Local routes, not built for BVI", fontsize=7.4, color=INK2, ha="right", va="bottom")

    pts = [
        ("ParaPal", 0.88, 0.90, NAVY, 120, (-12, -16), "bold"),
        ("Malabay (Android & iOS)", 0.90, 0.24, CORAL, 60, (-88, 9), "bold"),
        ("Sa Lugar", 0.82, 0.14, INK2, 48, (-6, -13), "normal"),
        ("PARA (beta)", 0.74, 0.12, INK2, 48, (-54, -3), "normal"),
        ("Sakay.ph", 0.58, 0.16, INK2, 45, (7, 4), "normal"),
        ("Asking conductors", 0.66, 0.40, INK2, 45, (7, -3), "normal"),
        ("Moovit", 0.10, 0.70, INK2, 45, (7, -3), "normal"),
        ("Lazarillo", 0.18, 0.74, INK2, 45, (7, -3), "normal"),
        ("BlindSquare", 0.12, 0.82, INK2, 45, (7, -3), "normal"),
        ("Be My Eyes / Gemini", 0.26, 0.88, INK2, 45, (7, -3), "normal"),
        ("WeWALK", 0.24, 0.61, INK2, 45, (7, -3), "normal"),
        ("Google Maps", 0.34, 0.32, INK2, 45, (7, -3), "normal"),
    ]
    for name, x, y, col, sz, (dx, dy), wt in pts:
        ax.scatter([x], [y], s=sz, c=col, edgecolors="white", linewidths=1.0, zorder=4)
        ax.annotate(
            name, (x, y), xytext=(dx, dy), textcoords="offset points",
            fontsize=7.8 if name == "ParaPal" else 7.0, fontweight=wt,
            color=col if wt == "bold" else INK, zorder=5,
        )

    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlabel("Iloilo jeepney route knowledge (Low → High)", fontsize=8.3, labelpad=6, color=INK)
    ax.set_ylabel("Built for blind / screen-off use (Low → High)", fontsize=8.3, labelpad=6, color=INK)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    style_axes_header(
        fig, ax,
        "Competitive Positioning Matrix: Where ParaPal Fits",
        "Team assessment based on public product features in Iloilo City (late 2026)",
    )
    save(fig, "fig11_positioning.png")


# ---------- 12. Interview synthesis (n = 5) ----------
def interviews():
    items = [
        ("Location uncertainty while travelling (P01 partial, P02 to P05)", 4.5),
        ("Unhelpful or unavailable strangers (P02 partial, P03 to P05)", 3.5),
        ("Wants spoken location announcements (P02, P04, P05)", 3.0),
        ("Smartphone + screen reader user or learner (P01, P02, P04, P05)", 3.0),
        ("Navigation apps failed without mobile data (P02, P04)", 2.0),
        ("Regularly passes intended jeepney stop (P02)", 1.0),
    ]
    labels = [i[0] for i in items]
    vals = [i[1] for i in items]
    fig, ax = plt.subplots(figsize=(W_STD, 3.25))
    y = list(range(len(vals)))[::-1]
    cols = [NAVY, BLUE, BLUE, TEAL, ORG, CORAL]
    ax.barh(y, vals, color=cols, height=0.58)
    txt_labs = ["4 full, 1 partial / 5", "3 full, 1 partial / 5", "3 / 5", "2 fluent, 2 learning / 5", "2 / 5", "1 / 5 (sharpest pain)"]
    for yy, v, tl in zip(y, vals, txt_labs):
        ax.text(v + 0.12, yy, tl, va="center", fontsize=7.6, color=INK, fontweight="bold")
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=7.8, color=INK)
    ax.set_xlim(0, 6.8)
    ax.xaxis.set_visible(False)
    for s in ("top", "right", "bottom"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color(GRID)
    ax.tick_params(axis="y", length=0)
    style_axes_header(
        fig, ax,
        "Customer Discovery Signals from Initial Interviews (n = 5)",
        "Primary interviews with P01 Christian, P02 Crister, P03 Jenny, P04 Ariel, and P05 Leo (Oct 2026)",
    )
    fig.text(0.0, -0.04, "Preliminary qualitative findings; expressed interest is treated as a hypothesis until pilot behavior confirms it.", fontsize=6.6, color=MUTED)
    save(fig, "fig12_interviews.png")


# ---------- 13. AARRR Pirate Metrics ----------
def metrics():
    h = 2.65
    fig, ax = canvas(
        W_STD, h,
        "Actionable Cohort Metrics Funnel (AARRR)",
        "Tracked per onboarding workshop cohort to separate real retention from vanity downloads",
    )
    stages = [
        ("ACQUISITION", "Partner\nreferrals", "30 riders (Y1)\n150 (Y2)", NAVY, BLUE_L),
        ("ACTIVATION", "First guided\nride", "≥70% within\n7 days", BLUE, BLUE_L),
        ("RETENTION", "Week-4\nactive", "≥50% riding\n≥3 trips/wk", TEAL, TEAL_L),
        ("REFERRAL", "Peer word\nof mouth", "≥30% refer\nanother rider", VIO, VIO_L),
        ("REVENUE", "Payer\nconversion", "1 pilot MOA Y1\n2 LGUs Y2", CORAL, ORG_L),
    ]
    bw = 1.15
    gap = 0.21
    x = 0.11
    for i, (top, mid, bot, dc, lc) in enumerate(stages):
        box(ax, x, 0.22, bw, 1.66, lc, ec=dc, r=0.06, lw=1.25)
        box(ax, x, 1.48, bw, 0.40, dc, ec=dc, r=0.05, lw=1.0)
        ax.text(x + bw / 2, 1.68, top, color="white", fontsize=6.8, fontweight="bold", ha="center", va="center")
        ax.text(x + bw / 2, 1.14, mid, color=INK, fontsize=7.2, fontweight="bold", ha="center", va="center", linespacing=1.22)
        ax.text(x + bw / 2, 0.56, bot, color=INK2, fontsize=6.8, ha="center", va="center", linespacing=1.3)
        if i < len(stages) - 1:
            arrow(ax, (x + bw + 0.025, 1.05), (x + bw + gap - 0.025, 1.05), color=INK2, lw=1.4, ms=9)
        x += bw + gap
    save(fig, "fig13_metrics.png")


# ---------- 14. Execution Roadmap ----------
def roadmap():
    fig, ax = plt.subplots(figsize=(W_STD, 3.65))
    tasks = [
        ("1. Partner outreach & PDAO request letters", 0.0, 2.0, NAVY, "Validate"),
        ("2. Early offline prototype (25 routes, local voice)", 0.2, 1.3, TEAL, "Built"),
        ("3. Field-verify 3 pilot routes with BVI testers", 1.5, 2.2, BLUE, "Build"),
        ("4. Secure pilot MOA / letter of support", 1.5, 2.0, NAVY, "Validate"),
        ("5. Pilot with 20 to 30 BVI riders (E1 to E6)", 4.5, 2.5, ORG, "Pilot"),
        ("6. Iterate alert timing & Hiligaynon voice UX", 6.5, 2.0, ORG, "Pilot"),
        ("7. Launch Companion family plan (July 2027)", 8.0, 1.5, VIO, "Scale"),
        ("8. Verify all 25 Iloilo LPTRP routes + landmarks", 8.0, 6.0, BLUE, "Scale"),
        ("9. First paid ParaPal for Cities LGU license", 14.0, 2.2, CORAL, "Scale"),
    ]
    ys = list(range(len(tasks)))[::-1]
    for y, (lab, start, dur, col, tag) in zip(ys, tasks):
        ax.barh(y, dur, left=start, height=0.56, color=col, alpha=0.92)
        ax.text(start + dur + 0.16, y, tag, va="center", fontsize=7.0, color=col, fontweight="bold")
    ax.set_yticks(ys)
    ax.set_yticklabels([t[0] for t in tasks], fontsize=7.7, color=INK)
    ticks = [0, 2, 5, 8, 11, 14, 16]
    tick_labs = ["Nov\n2026", "Jan\n2027", "Apr\n2027", "Jul\n2027", "Oct\n2027", "Jan\n2028", "Mar\n2028"]
    ax.set_xticks(ticks)
    ax.set_xticklabels(tick_labs, fontsize=7.4, color=INK2)
    ax.set_xlim(0, 17.8)
    ax.xaxis.grid(True, color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color(GRID)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(axis="y", length=0)
    style_axes_header(
        fig, ax,
        "Execution Roadmap (November 2026 to March 2028)",
        "Phased validation, field build, 30-rider pilot, Companion launch, and first paid LGU license",
    )
    save(fig, "fig14_roadmap.png")


if __name__ == "__main__":
    for f in (market, payers, conceptmap, vpc, storyboard, sysflow, funnel, cost, revcost, mix, positioning, interviews, metrics, roadmap):
        f()
    print(sorted(os.listdir(OUT)))
