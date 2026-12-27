"""Build the 1200x630 social card of the website (og:image / twitter:image): site/card.png.

    make card

Two panels, one question each: the books (who benefits?), with the share of employment by
sector in France from 1856 to 2025, from data/history_employment.csv; the notes (where do we
still need a human?), with the four answers given on the home page. Same colors and line
styles as card-history.png. Needs Pillow and the Inter font. Run from manuscripts/.
"""
import csv
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

S = 2                      # supersampling: drawn at 2x, then reduced, for smooth shapes
W, H = 1200, 630
FONTS = Path("/usr/share/fonts/opentype/inter")
DATA = Path("data/history_employment.csv")
OUT = Path("../site/card.png")

NAVY = (11, 31, 58)
GREY = (90, 96, 108)
BG = (255, 255, 255)
AGRI = (0, 184, 148)       # \definecolor{agri}
INDUS = (244, 114, 48)     # \definecolor{indus}
SERV = (37, 125, 224)      # \definecolor{serv}

TOP, BOTTOM = 180, 574     # the two panels
LEFT, RIGHT = (60, 590), (610, 1140)
X0, X1, Y0, Y1 = 88, 444, 312, 516  # plot area, in card pixels
YEARS = (1856, 2025)
SMAX = 85


def font(weight, size):
    return ImageFont.truetype(str(FONTS / f"Inter-{weight}.otf"), size * S)


def tint(color, t):
    """The color mixed with white: t = 0 gives white, t = 1 the color."""
    return tuple(round(255 + (c - 255) * t) for c in color)


def panel(d, span, color, label, question):
    x0, x1 = span
    d.rectangle([x0 * S, TOP * S, x1 * S, BOTTOM * S], fill=tint(color, 0.09))
    d.rectangle([x0 * S, TOP * S, x1 * S, (TOP + 5) * S], fill=color)
    d.text(((x0 + 28) * S, (TOP + 38) * S), label, font=font("Regular", 21), fill=GREY, anchor="lm")
    d.text(((x0 + 28) * S, (TOP + 76) * S), question, font=font("SemiBold", 29), fill=NAVY,
           anchor="lm")


def to_px(year, share):
    x = X0 + (year - YEARS[0]) / (YEARS[1] - YEARS[0]) * (X1 - X0)
    return x * S, (Y1 - share / SMAX * (Y1 - Y0)) * S


def polyline(d, pts, color, width, dashed=False):
    if not dashed:
        d.line(pts, fill=color, width=width * S, joint="curve")
        return
    # Dashes of constant length along the curve.
    dash, gap, on, left = 10 * S, 7 * S, True, 10 * S
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        seg = ((xb - xa) ** 2 + (yb - ya) ** 2) ** 0.5
        pos = 0.0
        while pos < seg:
            step = min(left, seg - pos)
            if on:
                t0, t1 = pos / seg, (pos + step) / seg
                d.line([(xa + (xb - xa) * t0, ya + (yb - ya) * t0),
                        (xa + (xb - xa) * t1, ya + (yb - ya) * t1)], fill=color, width=width * S)
            pos += step
            left -= step
            if left <= 0:
                on = not on
                left = dash if on else gap


def employment(d):
    with DATA.open() as f:
        rows = list(csv.DictReader(line for line in f if not line.startswith("#")))
    label = font("SemiBold", 18)
    small = font("Regular", 17)
    d.line([to_px(YEARS[0], 0), to_px(YEARS[1], 0)], fill=GREY, width=S)
    for sector, name, color in (("ind", "industry", INDUS), ("serv", "services", SERV),
                                ("agri", "agriculture", AGRI)):
        for kind, dashed in (("rec", True), ("off", False)):
            col = f"fr_{sector}_{kind}"
            series = [(int(r["year"]), float(r[col])) for r in rows if r[col]]
            polyline(d, [to_px(*p) for p in series], color, 3 if dashed else 5, dashed)
        x, y = to_px(*series[-1])
        d.text((x + 9 * S, y), f"{name} {series[-1][1]:.0f}%", font=label, fill=color,
               anchor="lm")
    d.text((X0 * S, (Y1 + 10) * S), str(YEARS[0]), font=small, fill=GREY, anchor="lt")
    d.text((X1 * S, (Y1 + 10) * S), str(YEARS[1]), font=small, fill=GREY, anchor="rt")
    d.text(((X0 + X1) // 2 * S, (Y1 + 10) * S), "jobs in France", font=small, fill=GREY,
           anchor="mt")


def person(d, x, y, color):
    """A disc with head and shoulders, centered on (x, y), as in the cards of the notes."""
    r = 30
    d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=color)
    d.ellipse([(x - 9) * S, (y - 19) * S, (x + 9) * S, (y - 1) * S], fill=BG)
    d.pieslice([(x - 17) * S, (y + 3) * S, (x + 17) * S, (y + 37) * S], 180, 360, fill=BG)


def main():
    card = Image.new("RGB", (W * S, H * S), BG)
    d = ImageDraw.Draw(card)
    d.text((60 * S, 34 * S), "AI Field Notes", font=font("SemiBold", 58), fill=NAVY)
    d.text((62 * S, 112 * S), "What AI changes in society, starting from data and a simple model",
           font=font("Regular", 26), fill=GREY)

    panel(d, LEFT, SERV, "The books", "Who benefits?")
    employment(d)

    panel(d, RIGHT, INDUS, "The notes", "Where do we still need a human?")
    answers = ("to understand", "to pay attention", "to judge", "to choose")
    for i, answer in enumerate(answers):
        x, y = RIGHT[0] + 58 + (i % 2) * 236, 362 + (i // 2) * 112
        person(d, x, y, INDUS)
        d.text(((x + 44) * S, y * S), answer, font=font("SemiBold", 21), fill=NAVY, anchor="lm")

    d.text((60 * S, 604 * S), "Dashes: censuses; solid lines: national accounts (INSEE)",
           font=font("Regular", 17), fill=GREY, anchor="lm")
    card.resize((W, H), Image.LANCZOS).save(OUT, optimize=True)
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
