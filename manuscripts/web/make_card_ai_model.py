"""Build the 1200x630 social card of the second book's page: site/card-ai-model.png.

    make card

Draws unemployment under the four scenarios and without AI, from data/model_figure_scenarios.csv
(written by scripts/ai_model.py), with the colors of the book's figures. Needs Pillow and the
Inter font. Run from manuscripts/.
"""
import csv
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

S = 2                      # supersampling: drawn at 2x, then reduced, for smooth lines
W, H = 1200, 630
FONTS = Path("/usr/share/fonts/opentype/inter")
DATA = Path("data/model_figure_scenarios.csv")
OUT = Path("../site/card-ai-model.png")

NAVY = (11, 31, 58)
GREY = (90, 96, 108)
LIGHT = (225, 228, 232)
BG = (255, 255, 255)
SHARED = (0, 184, 148)     # \definecolor{agri}, "sc prix" in the book
CAPTURED = (244, 114, 48)  # \definecolor{indus}, "sc central"
NOAI = (168, 168, 168)     # \definecolor{autres}, "sc sansia"

# Plot area, in card pixels.
X0, X1, Y0, Y1 = 118, 820, 196, 545
YEARS = (2025, 2050)
UMAX = 40


def font(weight, size):
    return ImageFont.truetype(str(FONTS / f"Inter-{weight}.otf"), size * S)


def read_series():
    with DATA.open() as f:
        rows = list(csv.DictReader(line for line in f if not line.startswith("#")))
    return {key: [(int(r["year"]), float(r[f"unemp_{key}"])) for r in rows]
            for key in ("noai", "slowsh", "fastsh", "slowcap", "fastcap")}


def to_px(year, u):
    x = X0 + (year - YEARS[0]) / (YEARS[1] - YEARS[0]) * (X1 - X0)
    y = Y1 - u / UMAX * (Y1 - Y0)
    return x * S, y * S


def polyline(d, points, color, width, dashed=False):
    pts = [to_px(*p) for p in points]
    if not dashed:
        d.line(pts, fill=color, width=width * S, joint="curve")
        return
    # Dashes of constant length along the curve.
    dash, gap, on, left = 16 * S, 10 * S, True, 16 * S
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

    d.text((60 * S, 38 * S), "Who Will Benefit from AI?", font=font("SemiBold", 54), fill=NAVY)
    d.text((62 * S, 112 * S), "Unemployment in France under four AI scenarios, 2025–2050",
           font=font("Regular", 26), fill=GREY)

    # Grid and axes.
    tick = font("Regular", 18)
    for u in range(0, UMAX + 1, 10):
        _, y = to_px(YEARS[0], u)
        d.line([(X0 * S, y), (X1 * S, y)], fill=LIGHT if u else GREY, width=S)
        d.text(((X0 - 14) * S, y), f"{u}%", font=tick, fill=GREY, anchor="rm")
    for year in range(2025, 2051, 5):
        x, _ = to_px(year, 0)
        d.text((x, (Y1 + 12) * S), str(year), font=tick, fill=GREY, anchor="mt")

    polyline(d, series["noai"], NOAI, 3)
    for key, color, dashed in (("slowsh", SHARED, False), ("fastsh", SHARED, True),
                               ("slowcap", CAPTURED, False), ("fastcap", CAPTURED, True)):
        polyline(d, series[key], color, 5, dashed)

    # Peaks of the two "captured" scenarios.
    label = font("SemiBold", 20)
    for key, dy in (("fastcap", -14), ("slowcap", -14)):
        year, u = max(series[key], key=lambda p: p[1])
        x, y = to_px(year, u)
        d.text((x, y + dy * S), f"{u:.0f}%", font=label, fill=CAPTURED, anchor="mb")

    # Legend and message, on the right.
    lx = 862
    big = font("SemiBold", 26)
    body = font("Regular", 20)
    d.text((lx * S, 200 * S), "Gains captured", font=big, fill=CAPTURED)
    d.text((lx * S, 234 * S), "kept as margins:\nunemployment stays high",
           font=body, fill=GREY, spacing=6 * S)
    d.text((lx * S, 320 * S), "Gains shared", font=big, fill=SHARED)
    d.text((lx * S, 354 * S), "passed into prices:\nunemployment falls back",
           font=body, fill=GREY, spacing=6 * S)

    key_y = 448
    for i, (text, dashed) in enumerate((("slow diffusion", False), ("fast diffusion", True))):
        y = key_y + i * 30
        seg = [(lx, y + 12), (lx + 44, y + 12)]
        if dashed:
            for a in (0, 26):
                d.line([((lx + a) * S, (y + 12) * S), ((lx + a + 16) * S, (y + 12) * S)],
                       fill=GREY, width=4 * S)
        else:
            d.line([(p[0] * S, p[1] * S) for p in seg], fill=GREY, width=4 * S)
        d.text(((lx + 58) * S, (y + 12) * S), text, font=body, fill=GREY, anchor="lm")
    y = key_y + 60
    d.line([(lx * S, (y + 12) * S), ((lx + 44) * S, (y + 12) * S)], fill=NOAI, width=3 * S)
    d.text(((lx + 58) * S, (y + 12) * S), "no AI", font=body, fill=GREY, anchor="lm")

    d.text((60 * S, 608 * S), "AI Field Notes · a simple model: illustrative scenarios, not forecasts",
           font=font("Regular", 17), fill=GREY, anchor="lm")

    card = card.resize((W, H), Image.LANCZOS)
    card.save(OUT, optimize=True)
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
