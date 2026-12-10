"""Build the 1200x630 social card of the website (og:image / twitter:image): site/card.png.

    make card

Starts from the figure of the first book compiled by `make figures-web`
(build/web/history-employment-sectors.pdf). Needs pdftocairo, Pillow and the Inter font.
Run from manuscripts/.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
FONTS = Path("/usr/share/fonts/opentype/inter")
FIGURE = Path("build/web/history-employment-sectors.pdf")
OUT = Path("../site/card.png")

NAVY = (11, 31, 58)
GREY = (90, 96, 108)
BG = (255, 255, 255)


def main():
    if not FIGURE.exists():
        sys.exit(f"{FIGURE} is missing: run `make figures-web` first.")
    with tempfile.TemporaryDirectory() as tmp:
        stem = Path(tmp) / "figure"
        subprocess.run(["pdftocairo", "-png", "-singlefile", "-r", "300",
                        str(FIGURE), str(stem)], check=True)
        fig = Image.open(f"{stem}.png").convert("RGB")

    card = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(card)
    title = ImageFont.truetype(str(FONTS / "Inter-SemiBold.otf"), 58)
    sub = ImageFont.truetype(str(FONTS / "Inter-Regular.otf"), 26)
    d.text((60, 44), "AI Field Notes", font=title, fill=NAVY)
    d.text((62, 122), "What AI changes in society, starting from data and a simple model",
           font=sub, fill=GREY)

    top, margin = 178, 30
    box_w, box_h = W - 2 * margin, H - top - 20
    scale = min(box_w / fig.width, box_h / fig.height)
    fig = fig.resize((round(fig.width * scale), round(fig.height * scale)), Image.LANCZOS)
    card.paste(fig, ((W - fig.width) // 2, top + (box_h - fig.height) // 2))
    card.save(OUT, optimize=True)
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
