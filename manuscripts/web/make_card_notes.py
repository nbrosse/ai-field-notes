"""Build the 1200x630 social cards of two notes:

    site/card-three-channels.png   "Three channels, and the value of human attention"
    site/card-understanding.png    "Is understanding still necessary?"

    make card

Both are diagrams drawn from the text of the notes, with the colors of the books' figures.
No data: in the first card, the width of each channel only illustrates "very large",
"moderate" and "small". Needs Pillow and the Inter font. Run from manuscripts/.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

S = 2                      # supersampling: drawn at 2x, then reduced, for smooth shapes
W, H = 1200, 630
FONTS = Path("/usr/share/fonts/opentype/inter")
SITE = Path("../site")

NAVY = (11, 31, 58)
GREY = (90, 96, 108)
BG = (255, 255, 255)
MACHINE = (168, 168, 168)  # \definecolor{autres}
BLUE = (37, 125, 224)      # \definecolor{serv}
ORANGE = (244, 114, 48)    # \definecolor{indus}
GREEN = (0, 184, 148)      # \definecolor{agri}


def font(weight, size):
    return ImageFont.truetype(str(FONTS / f"Inter-{weight}.otf"), size * S)


def new_card(title, subtitle):
    card = Image.new("RGB", (W * S, H * S), BG)
    d = ImageDraw.Draw(card)
    d.text((60 * S, 38 * S), title, font=font("SemiBold", 54), fill=NAVY)
    d.text((62 * S, 112 * S), subtitle, font=font("Regular", 26), fill=GREY)
    return card, d


def save(card, d, footer, name):
    d.text((60 * S, 608 * S), footer, font=font("Regular", 17), fill=GREY, anchor="lm")
    out = SITE / name
    card.resize((W, H), Image.LANCZOS).save(out, optimize=True)
    print(f"wrote {out}")


def tint(color, t):
    """The color mixed with white: t = 0 gives white, t = 1 the color."""
    return tuple(round(255 + (c - 255) * t) for c in color)


def node(d, x, y, kind, color):
    """An agent (rounded square, "AI") or a person (disc, head and shoulders), centered on (x, y)."""
    r = 30
    if kind == "ai":
        d.rounded_rectangle([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S],
                            radius=9 * S, fill=color)
        d.text((x * S, y * S), "AI", font=font("SemiBold", 22), fill=BG, anchor="mm")
        return
    d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=color)
    d.ellipse([(x - 9) * S, (y - 19) * S, (x + 9) * S, (y - 1) * S], fill=BG)
    d.pieslice([(x - 17) * S, (y + 3) * S, (x + 17) * S, (y + 37) * S], 180, 360, fill=BG)


def three_channels():
    card, d = new_card("Three channels",
                       "When machines write and read most messages, who still reads?")
    name = font("SemiBold", 26)
    body = font("Regular", 20)
    xa, xb, tx = 290, 660, 740
    rows = (  # channel, ends, color, width of the pipe, what the note says
        ("AI–AI", ("ai", "ai"), MACHINE, 46, "most of the volume",
         "requests, offers, negotiations:\nno one reads them"),
        ("Human–AI", ("human", "ai"), BLUE, 18, "a few windows",
         "a person sets the goal,\napproves, disputes"),
        ("Human–human", ("human", "human"), ORANGE, 5, "the rarest, the most valuable",
         "texts and conversations that\nget a person's own attention"),
    )
    for i, (channel, ends, color, width, head, text) in enumerate(rows):
        y = 232 + i * 128
        d.text((60 * S, y * S), channel, font=name, fill=NAVY if i < 2 else ORANGE, anchor="lm")
        d.line([(xa * S, y * S), (xb * S, y * S)], fill=tint(color, 0.45), width=width * S)
        for x, kind in zip((xa, xb), ends):
            node(d, x, y, kind, MACHINE if kind == "ai" else color)
        d.text((tx * S, (y - 30) * S), head, font=name, fill=color if i else GREY, anchor="lm")
        d.text((tx * S, (y - 8) * S), text, font=body, fill=GREY, spacing=6 * S)
    save(card, d, "AI Field Notes · the widths illustrate the idea, they are not measurements",
         "card-three-channels.png")


def arrow(d, x0, x1, y, color, dashed=False):
    head = 12
    if dashed:
        x = x0
        while x < x1 - head:
            d.line([(x * S, y * S), (min(x + 10, x1 - head) * S, y * S)], fill=color, width=4 * S)
            x += 18
    else:
        d.line([(x0 * S, y * S), ((x1 - head) * S, y * S)], fill=color, width=4 * S)
    d.polygon([(x1 * S, y * S), ((x1 - head - 4) * S, (y - 9) * S),
               ((x1 - head - 4) * S, (y + 9) * S)], fill=color)


def understanding():
    card, d = new_card("Is understanding still necessary?",
                       "AI pulls apart three things that used to go together")
    name = font("SemiBold", 28)
    body = font("Regular", 20)
    small = font("Regular", 18)
    y, r = 268, 52
    steps = (  # level, color, position, the two examples of the note
        ("Producing", MACHINE, 170, "an agent writes a proof,\nproposes a molecule"),
        ("Verifying", BLUE, 520, "a proof assistant accepts it,\nexperiments confirm it"),
        ("Understanding", ORANGE, 990, "someone knows why it is true,\nand what difference it makes"),
    )
    for i, (level, color, x, text) in enumerate(steps):
        d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=tint(color, 0.18),
                  outline=color, width=4 * S)
        d.text((x * S, y * S), str(i + 1), font=font("SemiBold", 40), fill=color, anchor="mm")
        d.text((x * S, (y + r + 34) * S), level, font=name, fill=NAVY, anchor="mm")
        d.text((x * S, (y + r + 60) * S), text, font=body, fill=GREY, anchor="ma",
               align="center", spacing=6 * S)
    arrow(d, 170 + r + 16, 520 - r - 16, y, GREY)
    arrow(d, 520 + r + 16, 990 - r - 16, y, ORANGE, dashed=True)
    d.text(((520 + 990) // 2 * S, (y - 22) * S), "later, or never?", font=small, fill=ORANGE,
           anchor="mm")
    d.text((60 * S, 506 * S), "A lack of understanding is tolerable; a lack of verification is not.",
           font=font("SemiBold", 26), fill=NAVY, anchor="lm")
    d.text((60 * S, 544 * S), "But checking needs someone who understands what is being checked.",
           font=font("Regular", 22), fill=GREY, anchor="lm")
    save(card, d, "AI Field Notes", "card-understanding.png")


if __name__ == "__main__":
    three_channels()
    understanding()
