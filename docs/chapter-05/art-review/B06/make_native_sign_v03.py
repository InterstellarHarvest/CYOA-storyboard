#!/usr/bin/env python3
"""Small native-grid sign detail pass for the B06 far-bank review candidate.

The sign design is guided by the original and the slim ImageGen v03 edit, but
only the lettering and WC plaque's inner pixels are manually reconstructed.
All pixels outside those two small regions remain byte-identical to v01.
The whole scene remains a source-derived design, not a native-painted master.
"""

from pathlib import Path

from PIL import Image, ImageDraw


HERE = Path(__file__).resolve().parent
BASE = HERE / "boathouse_far_bank_design_v01_314x206.png"
OUTPUT = HERE / "boathouse_far_bank_design_v03_314x206.png"

# Condensed, hand-placed 3x5 uppercase glyphs: 57px total, one native pixel
# per stroke. This fits the already-existing small plaque, unlike bold fonts.
GLYPHS = {
    "A": (".#.", "#.#", "###", "#.#", "#.#"),
    "E": ("###", "#..", "##.", "#..", "###"),
    "F": ("###", "#..", "##.", "#..", "#.."),
    "I": ("###", ".#.", ".#.", ".#.", "###"),
    "M": ("#.#", "###", "###", "#.#", "#.#"),
    "N": ("##.", "#.#", "#.#", "#.#", ".##"),
    "S": ("###", "#..", "###", "..#", "###"),
    "T": ("###", ".#.", ".#.", ".#.", ".#."),
}


def render_words(draw: ImageDraw.ImageDraw) -> None:
    ink = (46, 100, 90)
    x, y = 151, 53
    for word_index, word in enumerate(("STAFF", "AMENITIES")):
        if word_index:
            x += 3  # Word space, including its left/right rhythm.
        for index, letter in enumerate(word):
            if index:
                x += 1
            for dy, row in enumerate(GLYPHS[letter]):
                for dx, dot in enumerate(row):
                    if dot == "#":
                        draw.point((x + dx, y + dy), fill=ink)
            x += 3
    assert x == 208, f"plaque glyph width changed: {x}"


def render_wc(draw: ImageDraw.ImageDraw) -> None:
    white = (240, 233, 221)
    blue = (31, 140, 173)
    # Clean only the interior, retaining the original rounded white outline.
    draw.rectangle((204, 73, 227, 95), fill=blue)

    # Fine but readable male figure: rounded head, separated narrow limbs.
    draw.ellipse((207, 74, 210, 77), fill=white)
    draw.rectangle((207, 79, 210, 87), fill=white)
    draw.line((205, 80, 205, 86), fill=white)
    draw.line((212, 80, 212, 86), fill=white)
    draw.line((206, 79, 211, 79), fill=white)
    draw.line((208, 88, 208, 94), fill=white)
    draw.line((210, 88, 210, 94), fill=white)

    # Slender woman with a clear A-line skirt, also in single-pixel strokes.
    draw.ellipse((220, 74, 223, 77), fill=white)
    draw.rectangle((220, 79, 223, 83), fill=white)
    draw.line((218, 80, 216, 85), fill=white)
    draw.line((225, 80, 227, 85), fill=white)
    draw.polygon(((220, 81), (223, 81), (225, 88), (218, 88)), fill=white)
    draw.line((220, 89, 220, 94), fill=white)
    draw.line((223, 89, 223, 94), fill=white)


def make() -> None:
    if OUTPUT.exists():
        return  # Preserve the reviewed candidate on reruns.
    original = Image.open(BASE).convert("RGB")
    assert original.size == (314, 206)
    revised = original.copy()
    draw = ImageDraw.Draw(revised)
    draw.rectangle((150, 53, 208, 58), fill=(235, 203, 170))
    render_words(draw)
    render_wc(draw)

    mask = Image.new("L", original.size, 0)
    md = ImageDraw.Draw(mask)
    md.rectangle((150, 53, 208, 58), fill=255)
    md.rectangle((204, 73, 227, 95), fill=255)
    assert Image.composite(original, revised, mask).tobytes() == original.tobytes()
    assert revised.mode == "RGB" and len(revised.getcolors(100000) or []) <= 40
    revised.save(OUTPUT, optimize=True)


if __name__ == "__main__":
    make()
