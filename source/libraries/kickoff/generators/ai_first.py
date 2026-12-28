"""Draws every AI-first picture: the growth bars, the two paths, the sentence pages, the flywheel, the setup and the article link card."""

import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "tools"))
from q4_common import (
    BLUE,
    CANVAS,
    DGREEN,
    GREEN,
    GREY,
    INK,
    LINE,
    MID,
    ORANGE,
    SEQ,
    block,
    svg,
    text,
    write,
)
from qr_svg import encode

ARROW = (
    '<defs><marker id="a" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4.5" markerHeight="4.5" orient="auto-start-reverse">'
    '<path d="M0 0L10 5L0 10z" fill="context-stroke"/></marker></defs>'
)


def growth():
    floor, unit = 560, 190
    low, high = unit, unit * 2.4
    b = f'<rect x="130" y="{floor - low:g}" width="220" height="{low:g}" rx="6" fill="{MID}"/>'
    b += f'<rect x="450" y="{floor - high:g}" width="220" height="{high:g}" rx="6" fill="{GREEN}"/>'
    b += f'<path d="M80 {floor}H720" stroke="{INK}" stroke-width="3"/>'
    b += text(240, floor - low - 24, "1x", 48, 700) + text(
        560, floor - high - 24, "2.4x", 64, 700, DGREEN
    )
    b += block(240, 612, ["Companies", "furthest behind"], 28, weight=600) + block(
        560, 612, ["The 7.5% of companies", "furthest along"], 28, weight=600
    )
    write("ai-first-growth.svg", svg(800, 670, b))


def two_paths():
    b = f'<path d="M110 40V560H1290" fill="none" stroke="{MID}" stroke-width="4"/>'
    b += f'<path d="M210 320C520 310 760 230 960 110" fill="none" stroke="{GREEN}" stroke-width="10" marker-end="url(#a)"/>'
    b += f'<path d="M210 320C520 330 760 400 960 490" fill="none" stroke="{ORANGE}" stroke-width="10" marker-end="url(#a)"/>'
    b += f'<circle cx="210" cy="320" r="15" fill="white" stroke="{BLUE}" stroke-width="7"/>'
    b += text(210, 285, "Same AI", 30, 700, BLUE)
    b += block(
        500, 185, ["Decide first what", "the capacity is for"], 32, weight=600
    ) + text(500, 440, "Never decide", 32, 600)
    b += block(
        1000,
        110,
        ["Customers", "choose you"],
        38,
        weight=700,
        fill=DGREEN,
        anchor="start",
    )
    b += block(
        1000,
        490,
        ["Race to", "the bottom"],
        38,
        weight=700,
        fill=ORANGE,
        anchor="start",
    )
    b += text(700, 612, "Capacity AI frees", 30, 600, GREY)
    b += text(
        -300, 70, "What sets you apart", 30, 600, GREY, extra=' transform="rotate(-90)"'
    )
    write("ai-first-two-paths.svg", svg(1400, 640, b, ARROW))


def sentence(name, first=None, second=None, corner=None):
    b = ""
    for y, lead, answer, colour in (
        (40, "We will use the capacity AI frees to", first, BLUE),
        (330, "so customers choose us because", second, GREEN),
    ):
        b += f'<rect x="40" y="{y}" width="1320" height="250" rx="14" fill="{CANVAS}" stroke="{LINE}" stroke-width="2"/><rect x="40" y="{y}" width="1320" height="8" rx="4" fill="{colour}"/>'
        b += text(80, y + 68, lead, 36, 600, INK, "start")
        if answer:
            b += block(
                80,
                y + 158,
                answer,
                36,
                50,
                weight=600,
                fill=colour if colour == BLUE else DGREEN,
                anchor="start",
            )
        else:
            b += "".join(
                f'<path d="M80 {y + d}H1320" stroke="{MID}" stroke-width="3" stroke-dasharray="4 10" stroke-linecap="round"/>'
                for d in (140, 210)
            )
    if corner:
        b += text(1330, 88, corner, 24, 600, GREY, "end")
    write(name, svg(1400, 620, b))


def flywheel():
    """A wheel of four thick arrows, each pushing the next, with the step names outside the rim."""
    cx, cy, r, half = 700, 340, 232, 42
    steps = [
        (["Decide what the", "capacity is for"], SEQ[0]),
        (["Challenge how", "you work"], SEQ[1]),
        (["Apply AI", "and software"], SEQ[3]),
        (["Use the capacity", "where you decided,", "and learn from it"], SEQ[4]),
    ]

    def at(deg, radius):
        a = math.radians(deg - 90)  # degrees run clockwise from the top
        return f"{cx + radius * math.cos(a):.1f} {cy + radius * math.sin(a):.1f}"

    b = ""
    for i, (lines, colour) in enumerate(steps):
        a0, a1, tip = i * 90 + 3, i * 90 + 78, i * 90 + 96
        out, inn = r + half, r - half
        b += (
            f'<path d="M{at(a0, out)}A{out} {out} 0 0 1 {at(a1, out)}L{at(a1, out + 26)}L{at(tip, r)}L{at(a1, inn - 26)}L{at(a1, inn)}'
            f'A{inn} {inn} 0 0 0 {at(a0, inn)}L{at(a0 + 15, r)}Z" fill="{colour}" stroke="white" stroke-width="5" stroke-linejoin="round"/>'
        )
        x, y = map(float, at(i * 90 + 47, r).split())
        b += text(x, y + 16, str(i + 1), 46, 700, "white")
        right, top = i in (0, 1), i in (0, 3)
        b += block(
            1010 if right else 390,
            150 if top else 530,
            lines,
            38,
            weight=700,
            anchor="start" if right else "end",
        )
    b += block(cx, cy, ["Momentum", "builds with", "every turn"], 32, weight=700)
    write("ai-first-flywheel.svg", svg(1400, 680, b))


def setup():
    """The article's setup drawing, laid out wide: the same boxes, names and arrows."""

    def box(x, y, w, h, fill="white", edge=MID, extra=""):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{edge}" stroke-width="3"{extra}/>'

    def arrow(path, colour=GREY, width=6):
        return f'<path d="{path}" fill="none" stroke="{colour}" stroke-width="{width}" marker-end="url(#a)"/>'

    pale_blue, pale_green = "#e3ecf7", "#e0f1e5"
    b = box(280, 12, 750, 70, pale_blue, BLUE) + text(
        655, 58, "Your people and AI tools (any vendor)", 30, 600
    )
    b += arrow("M435 84V126") + arrow("M875 84V126")
    for x, name, rows in (
        (
            280,
            "The second brain",
            (
                ("Rules", "GitHub"),
                ("Drafts", "Claude Docs"),
                ("Raw originals", "Google Drive"),
            ),
        ),
        (
            720,
            "Software you build",
            (
                ("Code", "GitHub"),
                ("Hosting", "Cloudflare"),
                ("Database", "Cloudflare D1"),
            ),
        ),
    ):
        b += box(x, 136, 310, 424, "none", GREY, ' stroke-dasharray="14 9"') + text(
            x + 155, 184, name, 30, 700
        )
        for i, (what, product) in enumerate(rows):
            y = 206 + i * 115
            b += box(
                x + 18,
                y,
                274,
                104,
                pale_green if i == 0 else CANVAS,
                GREEN if i == 0 else MID,
            )
            b += text(x + 155, y + 45, what, 28, 600) + text(
                x + 155, y + 80, product, 25, 500, GREY
            )
    b += arrow("M572 258H728", GREEN, 8) + text(
        655,
        238,
        "governs",
        26,
        600,
        DGREEN,
        extra=' stroke="white" stroke-width="8" paint-order="stroke"',
    )
    b += (
        box(10, 250, 210, 200, CANVAS)
        + block(115, 305, ["Systems", "of record"], 28, weight=700)
        + block(115, 398, ["CRM, accounting,", "orders"], 22, fill=GREY)
    )
    b += (
        arrow("M278 350H232") + arrow("M1032 350H1088") + arrow("M435 562V612H1245V498")
    )
    b += box(1100, 210, 290, 276, pale_blue, BLUE) + text(
        1245, 254, "Kept safe", 30, 700
    )
    b += text(1245, 306, "Passwords and keys:", 25, 600) + text(
        1245, 340, "protected store", 25, 500, GREY
    )
    b += text(1245, 398, "Off-site backups:", 25, 600) + text(
        1245, 432, "another provider", 25, 500, GREY
    )
    write("ai-first-setup.svg", svg(1400, 630, b, ARROW))


def link_card():
    url = "https://www.darlison.com/ai-first-is-table-stakes/"
    grid = encode(url)
    n, size, x0, y0 = len(grid), 400, 120, 190
    cell = size / n
    path = "".join(
        f"M{x0 + c * cell:.3f} {y0 + r * cell:.3f}h{cell:.3f}v{cell:.3f}h-{cell:.3f}z"
        for r, row in enumerate(grid)
        for c, on in enumerate(row)
        if on
    )
    b = f'<rect x="20" y="20" width="600" height="660" rx="14" fill="white" stroke="{LINE}" stroke-width="2"/><rect x="20" y="20" width="600" height="8" rx="4" fill="{GREEN}"/>'
    b += text(320, 88, "Read the article", 38, 700) + text(
        320, 136, "AI-First Is Table Stakes", 28, 500, GREY
    )
    b += f'<path d="{path}" fill="{INK}" shape-rendering="crispEdges"/>' + text(
        320, 645, "darlison.com", 26, 600, DGREEN
    )
    write("ai-first-link.svg", svg(640, 700, b))


growth()
two_paths()
sentence("ai-first-sentence.svg")
sentence(
    "ai-first-sentence-example.svg",
    [
        "work alongside every new customer until they",
        "finish their first job in Crewbook,",
    ],
    ["we help them get that first job done."],
    "Example: Crewbook",
)
flywheel()
setup()
link_card()
