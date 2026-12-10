"""Give an SVG from pdftocairo a display size fit for the website.

pdftocairo writes the width and height in points, with no unit (read as pixels by browsers) or
with "pt", depending on its version:
a figure of the books (about 450 pt wide) then shows at 450 px, with its text at 7 px. This script
scales width and height so that the figure is WIDTH px wide; the viewBox is kept, so the drawing is
unchanged. On the page, Bootstrap's img-fluid fits it to the column; enlarged on click, it fills the
screen.

    python3 -I manuscripts/web/scale_svg.py site/figures/*.svg
"""
import re
import sys

WIDTH = 1400.0

for path in sys.argv[1:]:
    with open(path, encoding="utf-8") as f:
        text = f.read()
    tag = re.search(r"<svg\b[^>]*>", text)
    size = r'="([\d.]+)(?:pt|px)?"'
    w = float(re.search(r'\bwidth' + size, tag.group()).group(1))
    h = float(re.search(r'\bheight' + size, tag.group()).group(1))
    k = WIDTH / w
    new_tag = re.sub(r'\bwidth' + size, f'width="{WIDTH:.0f}"', tag.group(), count=1)
    new_tag = re.sub(r'\bheight' + size, f'height="{h * k:.0f}"', new_tag, count=1)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text[: tag.start()] + new_tag + text[tag.end():])
