#!/usr/bin/env python3
"""Draw the front page for Saturday, 28 November 2026.

Reads the day's briefs from news.json and paints a newspaper front page,
1024 by 1024 pixels: a masthead, one lead story and a grid of briefs.
Deterministic: fixed layout, fixed fonts, no clock, no randomness, no network.
"""

import json
import os

from PIL import Image, ImageDraw, ImageFont

WIDTH = 1024
HEIGHT = 1024
MARGIN = 48
FRAME = 24
INK = (17, 17, 17)
PAPER = (255, 255, 255)
RED = (176, 0, 32)
GREY = (102, 102, 102)
LIGHT_RULE = (204, 204, 204)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def load_font(name, size):
    """Load a DejaVu font by file name, falling back to PIL's default."""
    path = os.path.join(FONT_DIR, name)
    try:
        return ImageFont.truetype(path, size)
    except (OSError, IOError):
        return ImageFont.load_default()


def wrap_text(draw, text, font, max_width):
    """Split text into lines that fit max_width in the given font."""
    lines = []
    current = ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def centred(draw, y, text, font, fill):
    """Draw one line of text centred on the page at height y."""
    width = draw.textlength(text, font=font)
    draw.text(((WIDTH - width) / 2, y), text, font=font, fill=fill)


def rule(draw, y, x0, x1, width=2, fill=INK):
    """Draw a horizontal rule."""
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def draw_lead(draw, lead, y):
    """Draw the lead story; return the y just below it."""
    tag_font = load_font("DejaVuSans-Bold.ttf", 22)
    head_font = load_font("DejaVuSerif-Bold.ttf", 38)
    body_font = load_font("DejaVuSans.ttf", 21)
    draw.text((MARGIN, y), lead["tag"], font=tag_font, fill=RED)
    y += 34
    for line in wrap_text(draw, lead["headline"], head_font, WIDTH - 2 * MARGIN)[:2]:
        draw.text((MARGIN, y), line, font=head_font, fill=INK)
        y += 46
    y += 6
    for line in wrap_text(draw, lead["body"], body_font, WIDTH - 2 * MARGIN)[:3]:
        draw.text((MARGIN, y), line, font=body_font, fill=INK)
        y += 28
    return y


def draw_brief(draw, brief, x, y, width):
    """Draw one brief in a grid cell; return the y just below it."""
    tag_font = load_font("DejaVuSans-Bold.ttf", 18)
    head_font = load_font("DejaVuSerif-Bold.ttf", 22)
    body_font = load_font("DejaVuSans.ttf", 17)
    draw.text((x, y), brief["tag"], font=tag_font, fill=RED)
    y += 28
    for line in wrap_text(draw, brief["headline"], head_font, width)[:2]:
        draw.text((x, y), line, font=head_font, fill=INK)
        y += 28
    y += 4
    for line in wrap_text(draw, brief["body"], body_font, width)[:3]:
        draw.text((x, y), line, font=body_font, fill=INK)
        y += 23
    return y


def build_front_page(news, out_path):
    """Render the front page described by news and write it to out_path."""
    image = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    draw = ImageDraw.Draw(image)
    draw.rectangle(
        [FRAME, FRAME, WIDTH - FRAME, HEIGHT - FRAME], outline=INK, width=3
    )

    mast_font = load_font("DejaVuSerif-Bold.ttf", 62)
    date_font = load_font("DejaVuSans.ttf", 24)
    centred(draw, 62, news["masthead"].upper(), mast_font, INK)
    rule(draw, 142, MARGIN, WIDTH - MARGIN, width=2)
    centred(draw, 154, news["date"], date_font, INK)
    rule(draw, 190, MARGIN, WIDTH - MARGIN, width=1, fill=LIGHT_RULE)

    y = draw_lead(draw, news["lead"], 206)
    rule(draw, y + 14, MARGIN, WIDTH - MARGIN, width=1, fill=LIGHT_RULE)

    grid_y = y + 20
    col_width = (WIDTH - 2 * MARGIN - 48) // 2
    row_height = 152
    for index, brief in enumerate(news["briefs"]):
        col = index % 2
        row = index // 2
        x = MARGIN + col * (col_width + 48)
        cell_y = grid_y + row * row_height
        draw_brief(draw, brief, x, cell_y, col_width)

    footer_y = grid_y + 3 * row_height + 6
    rule(draw, footer_y, MARGIN, WIDTH - MARGIN, width=2)
    also_font = load_font("DejaVuSans.ttf", 17)
    also = "Also today: " + "  ·  ".join(news["also"])
    for line in wrap_text(draw, also, also_font, WIDTH - 2 * MARGIN)[:1]:
        centred(draw, footer_y + 12, line, also_font, GREY)
        footer_y += 20
    credit_font = load_font("DejaVuSans.ttf", 14)
    centred(draw, footer_y + 12, "Compiled from wire reports", credit_font, GREY)

    image.save(out_path, format="PNG")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "news.json"), "r", encoding="utf-8") as fh:
        news = json.load(fh)
    build_front_page(news, os.path.join(here, "entry.png"))
    print("wrote entry.png")


if __name__ == "__main__":
    main()
