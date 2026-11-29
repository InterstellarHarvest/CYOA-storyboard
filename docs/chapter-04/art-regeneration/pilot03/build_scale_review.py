#!/usr/bin/env python3
"""Build scale-correction review evidence, not production game artwork.

The generated source is sampled and quantized only to test legibility at native
display dimensions. The result is NOT independently drawn 314x206 pixel art.
"""

from io import BytesIO
from pathlib import Path
import subprocess

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
PILOT02 = HERE.parent / "pilot02"
PILOT01 = HERE.parent / "pilot01"
ROOT = HERE.parents[3]
CH2 = ROOT / "assets/selected/art/scenes/biology_park/concourse_crash.png"

SOURCE = HERE / "service_passage_action_scale_corrected_source_v03.png"
OLD = PILOT02 / "service_passage_action_v02_sharp_style_1x.png"
CH5 = PILOT01 / "reference_ch5_b08_internal_gate_v03.png"
ONE = HERE / "service_passage_action_scale_corrected_v03_1x.png"
FOUR = HERE / "service_passage_action_scale_corrected_v03_exact4x.png"
SHEET = HERE / "porter_scale_v02_vs_v03_review.png"
DETAIL = HERE / "porter_doorway_scale_exact4x_details.png"

SIZE = (314, 206)
ZOOM = (1256, 824)
INK = "#11232c"
PAPER = "#f4ece0"
GOLD = "#e9be7e"
SEA = "#a8d9d0"
MUTED = "#b9c9cb"


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", size)


def label(draw, xy, text, size=18, color=PAPER, bold=True):
    draw.text(xy, text, fill=color, font=font(size, bold))


def rgb(path):
    with Image.open(path) as source:
        return source.convert("RGB")


def wrap(draw, text, width, size=18):
    words, current, result = text.split(), "", []
    for word in words:
        trial = f"{current} {word}".strip()
        if draw.textbbox((0, 0), trial, font=font(size))[2] <= width:
            current = trial
        else:
            if current:
                result.append(current)
            current = word
    if current:
        result.append(current)
    return result


def native_size_diagnostics():
    # These are diagnostic proxy conversions, not pixel craft or a production master.
    result = subprocess.run(
        ["magick", str(SOURCE), "-filter", "point", "-resize", "314x206!",
         "-dither", "none", "-colors", "64", "png:-"],
        stdout=subprocess.PIPE, check=True,
    )
    with Image.open(BytesIO(result.stdout)) as source:
        one = source.convert("RGB")
    assert one.size == SIZE
    assert len(one.getcolors(65536) or []) <= 64
    one.save(ONE)

    four = one.resize(ZOOM, Image.Resampling.NEAREST)
    four.save(FOUR)
    assert four.size == ZOOM
    assert ImageChops.difference(rgb(FOUR), four).getbbox() is None


def overview():
    canvas = Image.new("RGB", (1710, 1360), INK)
    draw = ImageDraw.Draw(canvas)
    label(draw, (32, 23), "CHAPTER 4 / SERVICE PASSAGE / PORTER SCALE v03", 32)
    label(draw, (32, 76), "Corrected to read against the STAFF doorway. Chair/dolly dimensions retained.", 18, GOLD, False)

    x_positions = [32, 445, 858, 1271]
    pictures = [OLD, ONE, CH2, CH5]
    titles = ["v02 / UNDERSIZED", "v03 / SCALE CORRECTED", "CH2 / SELECTED CRAFT", "CH5 B08 / DESIGN"]
    for x, title, path in zip(x_positions, titles, pictures):
        label(draw, (x, 132), title, 16, SEA if "CH" in title else PAPER)
        image = rgb(path)
        assert image.size == SIZE, (path, image.size)
        canvas.paste(image, (x, 166))

    label(draw, (32, 400), "v03 / NATIVE 1x SOURCE PROXY SHOWN AT EXACT 4x", 23)
    label(draw, (32, 439), "Every sample pixel is a 4x4 block; no enlargement interpolation.", 16, MUTED, False)
    canvas.paste(rgb(FOUR), (32, 480))

    note_x, y = 1320, 489
    label(draw, (note_x, y), "SCALE GATE", 21, SEA)
    y += 56
    for note in [
        "STAFF doorway is the local perspective reference.",
        "v02 porter was noticeably too short relative to the door, despite standing nearer.",
        "v03 porter is roughly four-fifths of the door height, with feet on the aisle plane.",
        "Chair/dolly remain in the same position and at comparable size.",
        "The action remains a conditional variant, not the reusable empty scene.",
        "Any final variant must match the empty master on the actual pixel grid.",
    ]:
        for line in wrap(draw, note, 348, 17):
            label(draw, (note_x, y), line, 17, PAPER, False)
            y += 27
        y += 18
    label(draw, (note_x, y + 26), "UNSELECTED REVIEW ART", 19, GOLD)
    label(draw, (32, 1327), "64-COLOR, NO-DITHER DOWNSAMPLE IS DIAGNOSTIC ONLY; THIS IS NOT INDEPENDENTLY AUTHORED NATIVE PIXEL ART", 15, GOLD)
    canvas.save(SHEET)


def doorway_detail():
    # Same fixed crop from the same 1x coordinate system for direct comparison.
    crop = (44, 50, 182, 175)
    old = rgb(OLD).crop(crop).resize((552, 500), Image.Resampling.NEAREST)
    new = rgb(ONE).crop(crop).resize((552, 500), Image.Resampling.NEAREST)
    canvas = Image.new("RGB", (1510, 660), INK)
    draw = ImageDraw.Draw(canvas)
    label(draw, (30, 23), "PORTER + STAFF DOORWAY / IDENTICAL AREA / EXACT 4x", 27)
    label(draw, (30, 70), "v02 / BEFORE", 19, GOLD)
    label(draw, (610, 70), "v03 / CORRECTED", 19, SEA)
    canvas.paste(old, (30, 108))
    canvas.paste(new, (610, 108))
    label(draw, (1195, 109), "WHAT TO CHECK", 18, SEA)
    y = 160
    for sentence in [
        "Compare the cap against the STAFF door lintel.",
        "Compare boots against the doorway threshold and floor plane.",
        "The chair stays full-size in the conditional action.",
        "Both crops use the same 1x box and exact nearest enlargement.",
    ]:
        for line in wrap(draw, sentence, 280, 17):
            label(draw, (1195, y), line, 17, PAPER, False)
            y += 27
        y += 24
    label(draw, (30, 626), "CONCEPT SCALE REVIEW ONLY — production pixel authorship and scene registration remain pending", 16, GOLD)
    canvas.save(DETAIL)


if __name__ == "__main__":
    native_size_diagnostics()
    overview()
    doorway_detail()
    print("Built v03 corrected porter scale 1x, exact 4x, overview and identical-area comparison.")
