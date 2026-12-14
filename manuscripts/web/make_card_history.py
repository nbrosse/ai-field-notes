"""Build the 1200x630 social card of the first book's page: site/card-history.png.

    make card

Draws the share of employment by sector in France from 1800 to 2025, from
data/history_employment.csv (written by scripts/derive_figure_data.py), with the colors and
line styles of the book's figures: a dot for the indirect estimate of 1800, dashes for the
censuses, a solid line for the national accounts. Needs Pillow and the Inter font.
Run from manuscripts/.
"""
import csv
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

S = 2                      # supersampling: drawn at 2x, then reduced, for smooth lines
W, H = 1200, 630
FONTS = Path("/usr/share/fonts/opentype/inter")
DATA = Path("data/history_employment.csv")
OUT = Path("../site/card-history.png")

NAVY = (11, 31, 58)
GREY = (90, 96, 108)
LIGHT = (225, 228, 232)
BG = (255, 255, 255)
AGRI = (0, 184, 148)       # \definecolor{agri}
INDUS = (244, 114, 48)     # \definecolor{indus}
SERV = (37, 125, 224)      # \definecolor{serv}

# Plot area, in card pixels.
X0, X1, Y0, Y1 = 118, 740, 196, 545
YEARS = (1800, 2025)
SMAX = 100


def font(weight, size):
    return ImageFont.truetype(str(FONTS / f"Inter-{weight}.otf"), size * S)


def read_series():
    with DATA.open() as f:
        rows = list(csv.DictReader(line for line in f if not line.startswith("#")))
    return {col: [(int(r["year"]), float(r[col])) for r in rows
                  if r[col] and int(r["year"]) >= YEARS[0]]
            for col in rows[0] if col != "year"}


def to_px(year, share):
    x = X0 + (year - YEARS[0]) / (YEARS[1] - YEARS[0]) * (X1 - X0)
    y = Y1 - share / SMAX * (Y1 - Y0)
    return x * S, y * S


def polyline(d, points, color, width, dashed=False):
    pts = [to_px(*p) for p in points]
    if not dashed:
        d.line(pts, fill=color, width=width * S, joint="curve")
        return
    # Dashes of constant length along the curve.
    dash, gap, on, left = 12 * S, 8 * S, True, 12 * S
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


def main():
    series = read_series()
    card = Image.new("RGB", (W * S, H * S), BG)
    d = ImageDraw.Draw(card)

    d.text((60 * S, 38 * S), "Who Benefits from Progress?", font=font("SemiBold", 54), fill=NAVY)
    d.text((62 * S, 112 * S), "Where people work in France, 1800–2025 (share of employment)",
           font=font("Regular", 26), fill=GREY)

    # Grid and axes.
    tick = font("Regular", 18)
    for share in range(0, SMAX + 1, 20):
        _, y = to_px(YEARS[0], share)
        d.line([(X0 * S, y), (X1 * S, y)], fill=LIGHT if share else GREY, width=S)
        d.text(((X0 - 14) * S, y), f"{share}%", font=tick, fill=GREY, anchor="rm")
    for year in range(1800, 2001, 50):
        x, _ = to_px(year, 0)
        d.text((x, (Y1 + 12) * S), str(year), font=tick, fill=GREY, anchor="mt")
    x, _ = to_px(2025, 0)
    d.text((x, (Y1 + 12) * S), "2025", font=tick, fill=GREY, anchor="mt")

    for sector, color in (("ind", INDUS), ("serv", SERV), ("agri", AGRI)):
        polyline(d, series[f"fr_{sector}_rec"], color, 4, dashed=True)
        polyline(d, series[f"fr_{sector}_off"], color, 5)

    # The estimate of 1800, a dot as in the book.
    label = font("SemiBold", 20)
    year, share = series["fr_agri_est"][-1]
    x, y = to_px(year, share)
    r = 7 * S
    d.ellipse([x - r, y - r, x + r, y + r], fill=AGRI)
    d.text((x + 14 * S, y), f"{share:.0f}% on the land in 1800", font=label, fill=AGRI, anchor="lm")

    # Sector names and last values, at the end of each line.
    for sector, name, color in (("serv", "services", SERV), ("ind", "industry", INDUS),
                                ("agri", "agriculture", AGRI)):
        year, share = series[f"fr_{sector}_off"][-1]
        x, y = to_px(year, share)
        d.text((x + 12 * S, y), f"{name} {share:.0f}%", font=label, fill=color, anchor="lm")

    # Message, on the right.
    lx = 930
    big = font("SemiBold", 26)
    body = font("Regular", 20)
    d.text((lx * S, 250 * S), "A very recent\nsociety", font=big, fill=NAVY, spacing=6 * S)
    d.text((lx * S, 334 * S), "Two centuries ago,\nsix workers in ten\nworked the land.\n\n"
                              "Today, eight in ten\nwork in services.",
           font=body, fill=GREY, spacing=6 * S)

    d.text((60 * S, 608 * S),
           "AI Field Notes · dot: estimate; dashes: censuses; solid line: national accounts (INSEE)",
           font=font("Regular", 17), fill=GREY, anchor="lm")

    card = card.resize((W, H), Image.LANCZOS)
    card.save(OUT, optimize=True)
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
