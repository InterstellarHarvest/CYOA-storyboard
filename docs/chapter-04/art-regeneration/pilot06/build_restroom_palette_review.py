#!/usr/bin/env python3
"""Produce a geometry-locked, slightly less saturated Restroom v04 review.

This is a deterministic 40-color palette adjustment of the existing source-
derived v03 proxy, not new native-grid pixel-art authorship.
"""

from pathlib import Path
import subprocess

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
P5 = HERE.parent / "pilot05"
V03 = P5 / "restroom_empty_cluster_v03_40_1x.png"
V04 = HERE / "restroom_empty_approved_layout_muted_v04_1x.png"
FOUR = HERE / "restroom_empty_approved_layout_muted_v04_exact4x.png"
SHEET = HERE / "restroom_v03_vs_muted_v04_ch2_ch5_1x_4x.png"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/conveniences_bureau.png"
CH5 = P5 / "reference_ch5_b10_service_depot_approved_1x.png"
SIZE = (314, 206)
ZOOM = (1256, 824)
BG = "#10232b"
PAPER = "#f4eadd"
GOLD = "#edc28c"
SEA = "#addbd1"
MUTED = "#bccbd0"


def font(n, bold=False):
    return ImageFont.truetype(
        "/usr/share/fonts/truetype/dejavu/" + ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), n
    )


def label(draw, x, y, value, size=17, color=PAPER, bold=True):
    draw.text((x, y), value, fill=color, font=font(size, bold))


def rgb(path):
    with Image.open(path) as im:
        return im.convert("RGB")


def wrap(draw, text, max_width, size=17):
    current, lines = "", []
    for word in text.split():
        test = f"{current} {word}".strip()
        if draw.textbbox((0, 0), test, font=font(size))[2] <= max_width:
            current = test
        else:
            if current:
                lines.append(current)
            current = word
    return lines + ([current] if current else [])


def build():
    # ImageGen's color-only exploration was checked separately; this mechanical
    # 85% HSL saturation grade is used because it preserves APPROVED geometry.
    subprocess.run(
        ["magick", str(V03), "-modulate", "100,85,100", "-type", "TrueColor", str(V04)], check=True
    )
    before, after = rgb(V03), rgb(V04)
    assert before.size == after.size == SIZE
    assert len(after.getcolors(65536) or []) <= 40
    # Ensure the review master is stored as real opaque RGB rather than a PNG
    # indexed-palette encoding chosen automatically by ImageMagick.
    after.save(V04)

    # Every instance of an old palette color must become the SAME new color:
    # color-only changes, with no spatial resampling or geometry edits.
    remap = {}
    change_count = 0
    for old, new in zip(before.get_flattened_data(), after.get_flattened_data()):
        if old in remap:
            assert remap[old] == new
        else:
            remap[old] = new
        change_count += old != new
    assert len(remap) <= 40 and change_count > 100

    after.resize(ZOOM, Image.Resampling.NEAREST).save(FOUR)
    assert ImageChops.difference(rgb(FOUR), after.resize(ZOOM, Image.Resampling.NEAREST)).getbbox() is None
    return len(remap), change_count


def review_sheet():
    canvas = Image.new("RGB", (1700, 1350), BG)
    draw = ImageDraw.Draw(canvas)
    label(draw, 30, 20, "CHAPTER 4 / RESTROOM v04 / MUTED COLOR GRADE", 30)
    label(draw, 30, 70, "Owner accepted the room geometry; palette-only refinement, no fixture movement or pixel shape changes.", 18, GOLD, False)
    xs = [30, 362, 694, 1026]
    heads = ["v03 / TOO VIVID", "v04 / MUTED 85%", "CH2 / CRAFT", "CH5 B10 / APPROVED"]
    pics = [V03, V04, CH2, CH5]
    for x, head, path in zip(xs, heads, pics):
        label(draw, x, 128, head, 15, SEA if "CH" in head else PAPER)
        pic = rgb(path)
        assert pic.size == SIZE
        canvas.paste(pic, (x, 166))
    label(draw, 30, 400, "v04 / EXACT 4x / NO INTERPOLATION", 23)
    label(draw, 30, 442, "Every original 1x pixel is repeated as a crisp 4x4 block.", 16, MUTED, False)
    canvas.paste(rgb(FOUR), (30, 479))
    x, y = 1318, 487
    label(draw, x, y, "PALETTE QA", 20, SEA)
    y += 56
    for note in [
        "All 40 existing palette colors were mapped without any spatial transformation.",
        "Teal, brass, rusty orange, and maroon are more subdued; porcelain stays readable.",
        "Sinks, doors, stall/toilet geometry, floor cracks and grout lines match v03 exactly.",
        "No blur, new grain, dithering, invented objects or rearranged fixtures.",
        "This is a source-derived proxy color grade, NOT independently authored final pixel art.",
    ]:
        for line in wrap(draw, note, 345):
            label(draw, x, y, line, 17, PAPER, False)
            y += 27
        y += 22
    label(draw, x, y+28, "UNSELECTED REVIEW", 19, GOLD)
    label(draw, 30, 1316, "Native 314x206 RGB / 40-color non-dither palette / exact 4x nearest / selected Chapter 4 artwork unchanged", 15, GOLD)
    canvas.save(SHEET)


if __name__ == "__main__":
    palette_count, pixels = build()
    review_sheet()
    print(f"Restroom palette v04: {palette_count} source colors mapped; {pixels} of 64,684 pixels recolored, zero shape edits.")
