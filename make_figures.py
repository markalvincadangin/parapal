import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Polygon, FancyArrowPatch, Ellipse
import os

OUT = os.path.join(os.path.dirname(__file__), "out")
os.makedirs(OUT, exist_ok=True)

BLUE, BLUE_D, BLUE_L = "#2a78d6", "#1d5fb5", "#dce9f8"
ORG, ORG_D, ORG_L = "#eb6834", "#b8441a", "#fde6dc"
AQ, AQ_D, AQ_L = "#1baf7a", "#0b7a55", "#d9f3e9"
VIO, VIO_L = "#6250d6", "#e6e2f9"
INK, INK2, GRID, GRAY_L = "#0b0b0b", "#52514e", "#d9d8d4", "#f1f0ed"
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK, "axes.edgecolor": GRID, "axes.labelcolor": INK2})


def save(fig, name):
    fig.savefig(os.path.join(OUT, name), dpi=220, facecolor="white", bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)


def box(ax, x, y, w, h, fc, ec=None, r=0.02, lw=1.2, z=2, ls="-"):
    p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=fc, ec=ec or fc, lw=lw, zorder=z, linestyle=ls)
    ax.add_patch(p)
    return p


def arrow(ax, p1, p2, color=INK2, lw=1.4, ms=10, z=3, style="-|>", cs=None):
    a = FancyArrowPatch(p1, p2, arrowstyle=style, mutation_scale=ms, color=color, lw=lw, zorder=z,
                        connectionstyle=cs or "arc3", shrinkA=0, shrinkB=0)
    ax.add_patch(a)


def canvas(w, h, xl=(0, 1), yl=(0, 1)):
    fig = plt.figure(figsize=(w, h))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(*xl); ax.set_ylim(*yl); ax.axis("off")
    return fig, ax


# ---------- 1. Market size funnel ----------
def market():
    fig, ax = canvas(6.4, 3.6, (0, 6.4), (0, 3.6))
    rows = [
        ("TAM", "≈ 2.5 million", "Filipinos who are blind or have moderate-to-severe\nvisual impairment (DOH, as reported 2013)", 6.2, BLUE_D, "white"),
        ("SAM", "≈ 11,500", "estimated blind / low-vision residents of Iloilo City\n(457,626 people in 2020 × ≈2.5% prevalence)", 4.9, BLUE, "white"),
        ("SOM", "200 – 300", "smartphone + TalkBack users who ride\njeepneys regularly (team assumption)", 3.6, BLUE_L, INK),
    ]
    y = 2.55
    for tag, num, desc, w, fc, tc in rows:
        x = (6.4 - w) / 2
        box(ax, x, y, w, 0.95, fc, r=0.08)
        ax.text(x + 0.18, y + 0.47, tag, color=tc, fontsize=10, fontweight="bold", va="center")
        ax.text(6.4 / 2, y + 0.66, num, color=tc, fontsize=15, fontweight="bold", va="center", ha="center")
        ax.text(6.4 / 2, y + 0.25, desc, color=tc, fontsize=7.2, va="center", ha="center", linespacing=1.25)
        y -= 1.05
    ax.text(3.2, 0.02, "Illustrative funnel, not drawn to scale. Android runs ≈ 87% of Philippine mobile devices (StatCounter, Jul 2026).",
            ha="center", fontsize=6.8, color=INK2)
    save(fig, "fig01_market.png")


# ---------- 2. Who pays / who uses ----------
def payers():
    fig, ax = canvas(6.4, 3.7, (0, 6.4), (0, 3.7))
    rows = [
        ("USER", "BVI jeepney commuters", "uses free", BLUE_D, BLUE_L),
        ("PAYER", "Families (Companion plan)", "pays ₱79 / month", ORG_D, ORG_L),
        ("PAYER", "LGU / PDAO (ParaPal for Cities)", "pays annual license, ₱250K", ORG_D, ORG_L),
        ("PAYER", "CSR sponsors", "sponsors rider seats, from ₱150K", ORG_D, ORG_L),
        ("PARTNER", "NGOs, schools, O&M trainers", "refer and train users", AQ_D, AQ_L),
    ]
    ys = [3.0 - i * 0.68 for i in range(5)]
    box(ax, 5.0, 0.12, 1.3, 3.46, BLUE_D, r=0.08)
    ax.text(5.65, 1.85, "ParaPal", color="white", fontsize=13, fontweight="bold", ha="center", va="center", rotation=90)
    for (tag, name, lab, dc, lc), y in zip(rows, ys):
        box(ax, 0.1, y - 0.25, 2.55, 0.56, lc, ec=dc, r=0.05, lw=1.1)
        ax.text(0.2, y + 0.17, tag, fontsize=6.3, fontweight="bold", color=dc, va="center")
        ax.text(0.2, y - 0.05, name, fontsize=8, color=INK, va="center")
        arrow(ax, (2.7, y + 0.03), (4.95, y + 0.03), color=dc, lw=1.6)
        ax.text(3.82, y + 0.12, lab, fontsize=7.6, color=INK, ha="center", va="bottom")
    save(fig, "fig02_payers.png")


# ---------- 3. Concept map ----------
def conceptmap():
    fig, ax = canvas(6.4, 4.9, (0, 6.4), (0, 4.9))
    branches = [
        ("Voice first", BLUE_D, BLUE_L, ["Natural-language questions", "TalkBack-first controls", "Adaptive audio"]),
        ("Ride monitoring", ORG_D, ORG_L, ["Para Alert (staged alerts)", "Missed-stop recovery", "Journey progress"]),
        ("Local knowledge", AQ_D, AQ_L, ["Verified jeepney routes", "Non-visual landmark cues", "Offline route packs"]),
        ("Trust & safety", VIO, VIO_L, ["Honest uncertainty", "Companion arrival alerts"]),
        ("Community", INK2, GRAY_L, ["Verified rider feedback", "Partner onboarding"]),
    ]
    box(ax, 0.05, 2.1, 1.0, 0.7, INK, r=0.1)
    ax.text(0.55, 2.45, "ParaPal", color="white", fontsize=11, fontweight="bold", ha="center", va="center")
    ys = [4.25, 3.35, 2.45, 1.5, 0.6]
    for (name, dc, lc, leaves), y in zip(branches, ys):
        box(ax, 1.55, y - 0.2, 1.55, 0.42, dc, r=0.06)
        ax.text(2.325, y + 0.01, name, color="white", fontsize=8.6, fontweight="bold", ha="center", va="center")
        ax.plot([1.05, 1.3, 1.3, 1.55], [2.45, 2.45, y + 0.01, y + 0.01], color=dc, lw=1.5, zorder=1)
        n = len(leaves)
        for i, lf in enumerate(leaves):
            ly = y + 0.01 + (i - (n - 1) / 2) * 0.27 if n > 1 else y + 0.01
            ly = y + 0.01 + (i - (n - 1) / 2) * 0.27
            box(ax, 3.7, ly - 0.1, 2.6, 0.2, lc, ec=dc, r=0.04, lw=0.8)
            ax.text(3.8, ly, lf, fontsize=7.4, va="center")
            ax.plot([3.1, 3.4, 3.4, 3.7], [y + 0.01, y + 0.01, ly, ly], color=dc, lw=1.0, zorder=1)
    save(fig, "fig03_conceptmap.png")


# ---------- 4. Value proposition canvas ----------
def vpc():
    fig, ax = canvas(6.4, 4.1, (0, 6.4), (0, 4.1))
    ax.text(1.7, 3.95, "VALUE MAP: ParaPal", fontsize=9, fontweight="bold", ha="center")
    ax.text(4.7, 3.95, "CUSTOMER PROFILE: BVI jeepney commuter", fontsize=8.4, fontweight="bold", ha="center")

    def panel(x, y, w, h, title, items, dc, lc):
        box(ax, x, y, w, h, lc, ec=dc, r=0.06, lw=1.4)
        ax.text(x + 0.1, y + h - 0.13, title, fontsize=8, fontweight="bold", color=dc, va="top")
        ax.text(x + 0.1, y + h - 0.4, "\n".join("• " + i for i in items), fontsize=6.9, va="top", linespacing=1.4)

    panel(0.1, 0.2, 1.55, 3.6, "Products & services",
          ["Para Alert stop\n  alerts", "\"Where am I?\"\n  voice assistant", "Missed-stop\n  recovery", "Offline route\n  packs", "Companion arrival\n  alerts"], BLUE_D, BLUE_L)
    panel(1.75, 2.05, 1.55, 1.75, "Gain creators",
          ["Natural-language\n  voice access", "Staged alerts\n  before the stop", "Non-visual landmark\n  cues", "Family peace of\n  mind"], AQ_D, AQ_L)
    panel(1.75, 0.2, 1.55, 1.75, "Pain relievers",
          ["No need to rely\n  on the conductor", "Missed-stop\n  detection", "Works without\n  signal", "Honest when\n  uncertain"], ORG_D, ORG_L)
    panel(3.5, 2.05, 1.45, 1.75, "Gains",
          ["Confidence\n  travelling alone", "Right stop on\n  the first try", "Less dependence\n  on others", "Family peace of\n  mind"], AQ_D, AQ_L)
    panel(3.5, 0.2, 1.45, 1.75, "Pains",
          ["Passing the\n  intended stop", "Location\n  uncertainty", "Absent or unhelpful\n  strangers", "No signal;\n  visual-first apps"], ORG_D, ORG_L)
    panel(5.05, 0.2, 1.25, 3.6, "Customer jobs",
          ["Ride to work,\n  school, clinic", "Get off at the\n  right stop", "Know current\n  location", "Navigate\n  unfamiliar\n  routes"], INK2, GRAY_L)
    arrow(ax, (3.34, 2.93), (3.46, 2.93), color=AQ_D, lw=2, ms=9)
    arrow(ax, (3.34, 1.08), (3.46, 1.08), color=ORG_D, lw=2, ms=9)
    save(fig, "fig04_vpc.png")


# ---------- 5. Storyboard ----------
def person(ax, x, y, s=1.0, cane=True, c=INK):
    ax.add_patch(Circle((x, y + 0.62 * s), 0.09 * s, fc="#f2c9a0", ec=c, lw=1, zorder=5))
    ax.plot([x, x], [y + 0.53 * s, y + 0.22 * s], color=c, lw=2.2, zorder=5)
    ax.plot([x, x - 0.09 * s], [y + 0.22 * s, y], color=c, lw=2, zorder=5)
    ax.plot([x, x + 0.09 * s], [y + 0.22 * s, y], color=c, lw=2, zorder=5)
    ax.plot([x, x + 0.12 * s], [y + 0.45 * s, y + 0.3 * s], color=c, lw=2, zorder=5)
    if cane:
        ax.plot([x + 0.12 * s, x + 0.3 * s], [y + 0.3 * s, y - 0.0], color="white", lw=2.6, zorder=4)
        ax.plot([x + 0.12 * s, x + 0.3 * s], [y + 0.3 * s, y - 0.0], color=INK2, lw=1.2, zorder=5)


def jeep(ax, x, y, w=1.1, color=BLUE):
    box(ax, x, y + 0.12, w, 0.42, color, ec=INK, r=0.05, lw=1, z=3)
    box(ax, x + 0.1, y + 0.4, w - 0.2, 0.2, color, ec=INK, r=0.04, lw=1, z=3)
    for i in range(3):
        ax.add_patch(Rectangle((x + 0.15 + i * (w - 0.4) / 3, y + 0.3), (w - 0.4) / 3 - 0.05, 0.14, fc="white", ec=INK, lw=0.6, zorder=4))
    for cx in (x + 0.22, x + w - 0.22):
        ax.add_patch(Circle((cx, y + 0.1), 0.08, fc=INK, zorder=4))


def bubble(ax, x, y, w, h, text, fc="white", ec=INK2, fs=6.4, tail=None):
    box(ax, x, y, w, h, fc, ec=ec, r=0.05, lw=1, z=6)
    ax.text(x + w / 2, y + h / 2, text, fontsize=fs, ha="center", va="center", zorder=7, linespacing=1.25)
    if tail:
        ax.add_patch(Polygon([(tail[0] - 0.05, y), (tail[0] + 0.05, y), (tail[0], y - 0.1)], fc=fc, ec=ec, lw=1, zorder=6))


def storyboard():
    fig, ax = canvas(6.4, 4.9, (0, 6.4), (0, 4.9))
    W, H = 2.0, 1.95
    caps = [
        "1  Tobo waits at an Iloilo\njeepney terminal, bound for\nPlaza Libertad.",
        "2  He asks ParaPal for the\ntrip and is told when it will\nsay para.",
        "3  Mid-ride: \"Where am I?\"\nParaPal names the landmark\nand the time left.",
        "4  Staged alert at 200 m:\n\"Say para now.\"",
        "5  Tobo says \"Para!\" and\nthe jeepney pulls over.",
        "6  He alights; his sister gets\nan arrival text.",
    ]
    for i in range(6):
        col, row = i % 3, i // 3
        x0 = 0.1 + col * 2.1
        y0 = 2.55 - row * 2.45
        box(ax, x0, y0 + 0.6, W, H, "#f7f6f3", ec=GRID, r=0.04, lw=1, z=1)
        ax.add_patch(Rectangle((x0, y0 + 0.6), W, 0.28, fc="#e3e1dc", ec="none", zorder=1.5))
        ax.text(x0 + 0.08, y0 + 0.5, "", fontsize=1)
        ax.text(x0 + 0.0, y0 + 0.5, caps[i], fontsize=6.5, va="top", linespacing=1.3)
        cx = x0 + 0.3
        base = y0 + 0.88
        if i == 0:
            jeep(ax, x0 + 0.9, base, 1.0, BLUE); jeep(ax, x0 + 0.5, base + 0.0, 0.0, BLUE) if False else None
            person(ax, cx + 0.15, base, 1.3)
            ax.text(x0 + 1.4, y0 + 2.2, "TERMINAL", fontsize=6, color=INK2, ha="center")
        elif i == 1:
            person(ax, cx, base, 1.3)
            bubble(ax, x0 + 0.5, y0 + 1.95, 1.4, 0.35, "\"ParaPal, Plaza\nLibertad.\"", fc=BLUE_L, ec=BLUE_D)
            bubble(ax, x0 + 0.5, y0 + 1.45, 1.4, 0.4, "\"Board a jeepney bound\nfor Plaza Libertad.\"", fc="white", ec=INK2)
        elif i == 2:
            jeep(ax, x0 + 0.3, base, 1.5, BLUE)
            ax.add_patch(Circle((x0 + 0.75, base + 0.38), 0.07, fc="#f2c9a0", ec=INK, lw=0.8, zorder=5))
            bubble(ax, x0 + 0.15, y0 + 1.85, 1.7, 0.5, "\"Passing SM City Iloilo.\nAbout 12 minutes to\nyour stop.\"", fc="white", ec=INK2)
        elif i == 3:
            jeep(ax, x0 + 0.3, base, 1.5, BLUE)
            ax.add_patch(Circle((x0 + 0.75, base + 0.38), 0.07, fc="#f2c9a0", ec=INK, lw=0.8, zorder=5))
            bubble(ax, x0 + 0.15, y0 + 1.85, 1.7, 0.5, "\"Plaza Libertad in 200\nmeters... Say para\nnow.\"", fc=ORG_L, ec=ORG_D)
        elif i == 4:
            jeep(ax, x0 + 0.9, base, 1.0, BLUE)
            person(ax, cx + 0.2, base, 1.3)
            bubble(ax, x0 + 0.1, y0 + 1.95, 0.8, 0.3, "\"Para!\"", fc=BLUE_L, ec=BLUE_D, fs=8)
        elif i == 5:
            jeep(ax, x0 + 1.05, base, 0.9, BLUE)
            person(ax, cx - 0.05, base, 1.3)
            box(ax, x0 + 0.6, y0 + 1.55, 0.62, 0.72, "white", ec=INK, r=0.05, lw=1.2, z=6)
            ax.text(x0 + 0.91, y0 + 1.91, "Tobo has\narrived at\nPlaza\nLibertad", fontsize=5.3, ha="center", va="center", zorder=7, linespacing=1.2)
            ax.text(x0 + 1.6, y0 + 1.91, "text to\nhis sister", fontsize=6.2, ha="center", va="center", color=INK2, zorder=7)
        ax.text(x0 + 0.08, y0 + 2.43, str(i + 1), fontsize=7, fontweight="bold", color="white", ha="center", va="center",
                bbox=dict(boxstyle="circle,pad=0.25", fc=BLUE_D, ec="none"), zorder=8)
    save(fig, "fig05_storyboard.png")


# ---------- 6. System flow ----------
def sysflow():
    fig, ax = canvas(6.4, 4.2, (0, 6.4), (0, 4.2))
    box(ax, 0.05, 0.05, 6.3, 4.1, "none", ec=BLUE_D, r=0.06, lw=1.3, ls=(0, (5, 3)), z=0)
    ax.text(0.15, 4.0, "ON THE PHONE: works offline once a route pack is downloaded", fontsize=6.8, color=BLUE_D, fontweight="bold", va="center")

    def node(x, y, w, h, t, fc=BLUE_L, ec=BLUE_D, fs=7):
        box(ax, x, y, w, h, fc, ec=ec, r=0.05, lw=1.2)
        ax.text(x + w / 2, y + h / 2, t, fontsize=fs, ha="center", va="center", linespacing=1.25)

    ax.text(0.15, 3.75, "A. Rider asks a question", fontsize=7.6, fontweight="bold")
    node(0.15, 3.0, 1.0, 0.6, "Voice\nquestion")
    node(1.4, 3.0, 1.15, 0.6, "Speech\nrecognition\n(Phase 2)", fc=GRAY_L, ec=INK2)
    node(2.8, 3.0, 1.2, 0.6, "Trip engine\nGPS + route pack")
    ax.add_patch(Polygon([(4.45, 3.3), (4.9, 3.7), (5.35, 3.3), (4.9, 2.9)], fc="#fff4cf", ec="#a06b00", lw=1.2, zorder=2))
    ax.text(4.9, 3.3, "Position\nconfident?", fontsize=5.8, ha="center", va="center")
    arrow(ax, (1.15, 3.3), (1.4, 3.3)); arrow(ax, (2.55, 3.3), (2.8, 3.3)); arrow(ax, (4.0, 3.3), (4.45, 3.3))
    node(5.6, 3.0, 0.7, 0.6, "Honest\nfallback", fc=ORG_L, ec=ORG_D, fs=6.2)
    arrow(ax, (5.35, 3.3), (5.6, 3.3), color=ORG_D)
    ax.text(5.47, 3.38, "no", fontsize=6, color=ORG_D, ha="center", va="bottom", fontweight="bold")
    arrow(ax, (4.9, 2.9), (4.9, 2.45), color=AQ_D)
    ax.text(4.8, 2.68, "yes: answer from\nverified route data", fontsize=6, ha="right", va="center", color=AQ_D)
    arrow(ax, (5.95, 3.0), (5.95, 2.45), color=ORG_D)

    node(0.15, 1.95, 6.15, 0.5, "Text-to-speech (the phone's own voice) speaks to the rider", fc=INK, ec=INK, fs=7.4)
    ax.texts[-1].set_color("white"); ax.texts[-1].set_fontweight("bold")

    ax.text(0.15, 1.75, "B. Automatic Para Alert", fontsize=7.6, fontweight="bold")
    node(0.15, 0.7, 1.0, 0.6, "GPS fix\n(every second)")
    node(1.4, 0.7, 1.15, 0.6, "Match position\nalong route")
    node(2.8, 0.7, 1.0, 0.6, "Distance\nto stop")
    arrow(ax, (1.15, 1.0), (1.4, 1.0)); arrow(ax, (2.55, 1.0), (2.8, 1.0)); arrow(ax, (3.8, 1.0), (4.05, 1.0))
    for t, x in [("~500 m\n\"Get ready\"", 4.05), ("~200 m\n\"Almost\nthere\"", 4.75), ("\"Say para\nnow\"", 5.45)]:
        hot = "para" in t
        node(x, 0.7, 0.65, 0.6, t, fc=ORG_L if hot else BLUE_L, ec=ORG_D if hot else BLUE_D, fs=5.6)
        arrow(ax, (x + 0.325, 1.3), (x + 0.325, 1.95), color=ORG_D if hot else BLUE_D, lw=1.2, ms=8)
    ax.text(0.15, 0.3, "Route matching replaces geofences: position is snapped to the route, so stops are never missed by a GPS wobble.",
            fontsize=5.8, color=INK2, va="center")
    save(fig, "fig06_sysflow.png")


# ---------- 7. Acquisition funnel ----------
def funnel():
    fig = plt.figure(figsize=(6.4, 3.2))
    ax = fig.add_axes([0.0, 0.0, 1, 1]); ax.axis("off"); ax.set_xlim(0, 6.4); ax.set_ylim(0, 3.2)
    st = [("Reached through partners", 150), ("Installed the app", 60), ("Completed a first guided ride", 42),
          ("Still riding at week 4", 30), ("Referred another rider", 9)]
    maxw = 3.6
    y = 2.75
    shades = [BLUE_D, "#2468c0", BLUE, "#6aa3e6", "#9cc2ef"]
    for i, ((lab, n), c) in enumerate(zip(st, shades)):
        w = max(maxw * n / 150, 0.5)
        x = 0.1 + (maxw - w) / 2
        box(ax, x, y - 0.22, w, 0.44, c, r=0.04)
        ax.text(x + w / 2, y, str(n), color="white" if i < 3 else INK, fontsize=10, fontweight="bold", ha="center", va="center")
        ax.text(3.95, y + (0.06 if i else 0), lab, fontsize=8, va="center")
        if i:
            pct = round(100 * n / st[i - 1][1])
            ax.text(3.95, y - 0.2, f"{pct}% of the previous step", fontsize=6.6, color=ORG_D, va="center", fontweight="bold")
        y -= 0.58
    save(fig, "fig07_funnel.png")


# ---------- 8. Cost bars ----------
def hbar(name, labels, vals, total, title, unit_fmt, colors, note=None, w=6.4, h=3.0):
    fig, ax = plt.subplots(figsize=(w, h))
    y = list(range(len(vals)))[::-1]
    ax.barh(y, vals, color=colors, height=0.6)
    for yy, v in zip(y, vals):
        ax.text(v + max(vals) * 0.015, yy, f"{unit_fmt(v)}  ({100 * v / total:.0f}%)", va="center", fontsize=8, color=INK)
    ax.set_yticks(y); ax.set_yticklabels(labels, fontsize=8.5)
    ax.set_xlim(0, max(vals) * 1.35); ax.xaxis.set_visible(False)
    for s in ("top", "right", "bottom"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color(GRID); ax.tick_params(axis="y", length=0)
    ax.set_title(title, loc="left", fontsize=9.5, fontweight="bold", color=INK)
    if note:
        fig.text(0.0, -0.02, note, fontsize=6.8, color=INK2)
    save(fig, name)


def cost():
    items = [("Acquisition (workshops, radio, flyers)", 100000), ("Product (test devices, AI API, SMS)", 79000),
             ("Field mapping of pilot routes", 60000), ("Contingency (~15%)", 53500),
             ("Research (BVI testers, accessibility)", 50000), ("Platform (Play account, hosting)", 37500),
             ("Legal (Data Privacy Act, MOAs)", 30000)]
    cols = [BLUE_D] * len(items)
    cols[3] = "#9a9993"
    hbar("fig08_cost.png", [i[0] for i in items], [i[1] for i in items], 410000,
         "Year 1 cost allocation: total ₱410,000", lambda v: f"₱{v:,.0f}", cols)


def mix():
    items = [("ParaPal for Cities (LGU licenses)", 1250), ("CSR sponsorships", 700), ("Route-data license", 300), ("ParaPal Companion", 114)]
    hbar("fig10_mix.png", [i[0] for i in items], [i[1] for i in items], 2364,
         "Year 3 operating revenue mix: total ₱2,364K (grants excluded)", lambda v: f"₱{v:,}K", [BLUE_D] * 4, w=6.4, h=2.2)


# ---------- 9. Revenue vs cost ----------
def revcost():
    fig, ax = plt.subplots(figsize=(6.4, 3.5))
    yrs = ["Year 1", "Year 2", "Year 3"]
    rev, cst = [153, 934, 2364], [410, 1371, 2325]
    res = ["−₱257K", "−₱437K", "+₱39K"]
    xs = range(3); bw = 0.34
    b1 = ax.bar([x - bw / 2 - 0.01 for x in xs], rev, bw, color=BLUE_D, label="Operating revenue")
    b2 = ax.bar([x + bw / 2 + 0.01 for x in xs], cst, bw, color=ORG, label="Total cost")
    for b, v in zip(list(b1) + list(b2), rev + cst):
        ax.text(b.get_x() + b.get_width() / 2, v + 40, f"{v:,}", ha="center", fontsize=8, color=INK)
    ax.set_xticks(list(xs)); ax.set_xticklabels([f"{y}\noperating result {r}" for y, r in zip(yrs, res)], fontsize=8)
    ax.set_ylim(0, 2750); ax.set_ylabel("₱ thousands", fontsize=8)
    ax.yaxis.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True)
    ax.tick_params(axis="y", labelsize=7.5, length=0); ax.tick_params(axis="x", length=0)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.legend(frameon=False, fontsize=8, loc="upper left")
    ax.set_title("Operating revenue vs. total cost (illustrative projection)", loc="left", fontsize=9.5, fontweight="bold")
    save(fig, "fig09_revcost.png")


if __name__ == "__main__":
    for f in (market, payers, conceptmap, vpc, storyboard, sysflow, funnel, cost, revcost, mix):
        f()
    print(sorted(os.listdir(OUT)))
