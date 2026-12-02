#!/usr/bin/env python3
"""Build the unselected Chapter 4 restroom base-scene design comparison.

The image-generation sources are downsampled as composition/cluster proxies;
these outputs do not satisfy independently authored native-grid pixel craft.
"""

from io import BytesIO
from pathlib import Path
import subprocess

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
CH2 = ROOT / "assets/selected/art/scenes/biology_park/conveniences_bureau.png"
SELECTED = ROOT / "assets/selected/art/scenes/grand_bellevue/restroom.png"
STATES = ROOT / "tools/prologue-art-lab/assets/approved/conditional-production-references/chapter-04/b2-18"
CH5 = HERE / "reference_ch5_b10_service_depot_approved_1x.png"
FIRST = HERE / "restroom_empty_layout_source_v01.png"
SECOND = HERE / "restroom_empty_material_source_v02.png"
THIRD = HERE / "restroom_empty_cluster_cleanup_source_v03.png"
SIZE = (314, 206)
ZOOM = (1256, 824)
BG = "#10212b"
WHITE = "#f5ebe0"
GOLD = "#edc289"
SEA = "#a7d9d0"
MUTED = "#bac7c8"


def font(size, bold=False):
    face = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{face}", size)


def label(draw, x, y, value, size=17, color=WHITE, bold=True):
    draw.text((x, y), value, font=font(size, bold), fill=color)


def wrap(draw, text, width, size=17):
    out, line = [], ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if draw.textbbox((0, 0), trial, font=font(size))[2] <= width:
            line = trial
        else:
            if line:
                out.append(line)
            line = word
    return out + ([line] if line else [])


def rgb(path):
    with Image.open(path) as image:
        return image.convert("RGB")


def make_preview(source, prefix, color_count):
    result = subprocess.run(
        ["magick", str(source), "-filter", "point", "-resize", "314x206!",
         "-dither", "none", "-colors", str(color_count), "png:-"],
        check=True, stdout=subprocess.PIPE,
    )
    with Image.open(BytesIO(result.stdout)) as image:
        one = image.convert("RGB")
    assert one.size == SIZE
    assert len(one.getcolors(65536) or []) <= color_count
    native = HERE / f"{prefix}_1x.png"
    zoom = HERE / f"{prefix}_exact4x.png"
    one.save(native)
    one.resize(ZOOM, Image.Resampling.NEAREST).save(zoom)
    assert ImageChops.difference(rgb(zoom), one.resize(ZOOM, Image.Resampling.NEAREST)).getbbox() is None
    return native, zoom


def one_overview(v01, v02, alternate, active):
    canvas = Image.new("RGB", (1830, 1220), BG)
    draw = ImageDraw.Draw(canvas)
    label(draw, 30, 20, "CHAPTER 4 / RESTROOM / NEXT REGENERATION PILOT", 30)
    label(draw, 30, 67, "Separate reusable empty room from plumber, leak, flood and stall-lift action states.", 18, GOLD, False)

    xs = [30, 392, 754, 1116, 1478]
    heads = ["CH4 / SELECTED", "v01 / 64 COLORS", "v03 / ACTIVE 40", "CH2 / SELECTED", "CH5 B10 / APPROVED"]
    paths = [SELECTED, v01, active, CH2, CH5]
    for x, head, path in zip(xs, heads, paths):
        label(draw, x, 137, head, 15, SEA if "CH" in head else WHITE)
        image = rgb(path)
        assert image.size == SIZE
        canvas.paste(image, (x, 171))
    label(draw, 30, 397, "v03 consolidates v02 speckled grime into broad clusters; previous 40/64 color trials remain visible.", 18, GOLD)
    for x, path, head in zip(xs[:2], [v02, alternate], ["v02 / PREVIOUS 40", "v02 / ALT 64"]):
        label(draw, x, 440, head, 15, WHITE)
        canvas.paste(rgb(path), (x, 474))

    label(draw, 30, 711, "EXISTING B2-18 CONDITIONAL RESTROOM STATES — geometry/state continuity references, NOT new v02 variants", 18, GOLD)
    state_names = ["restroom-active-leak-main.png", "restroom-contained-main.png", "restroom-flood-onset-main.png", "restroom-stall-lifting-main.png"]
    labels = ["ACTIVE LEAK", "CONTAINED", "FLOOD ONSET", "STALL LIFTING"]
    for x, name, desc in zip(xs[:4], state_names, labels):
        label(draw, x, 754, desc, 15, SEA)
        image = rgb(STATES / name)
        assert image.size == SIZE
        canvas.paste(image, (x, 788))
    label(draw, 30, 1030, "The stable base holds sinks, two stalls, toilet, pipes and tile. Effects and characters belong to conditional states.", 17, WHITE)
    label(draw, 30, 1072, "Source-derived 1x proxies only; do not replace existing approved chapter artwork or its leak/flood/lift states.", 17, GOLD)
    label(draw, 30, 1130, "MAIN SCENE 314x206 RGB / no dithering / exact 4x previews / Ch2 craft + latest approved Ch5 B10 design refs", 16, MUTED)
    canvas.save(HERE / "restroom_v01_v03_ch2_ch5_and_states_1x.png")


def full_sheet(active, original):
    canvas = Image.new("RGB", (1690, 1360), BG)
    draw = ImageDraw.Draw(canvas)
    label(draw, 28, 21, "CHAPTER 4 / RESTROOM EMPTY BASE / CLUSTER v03", 30)
    label(draw, 28, 74, "UNSELECTED SOURCE-DERIVED CONCEPT — no native-grid production authorship", 18, GOLD, False)
    label(draw, 28, 118, "ORIGINAL SELECTED / 1x", 16)
    label(draw, 382, 118, "v03 EMPTY / 1x", 16, SEA)
    canvas.paste(rgb(original), (28, 151))
    canvas.paste(rgb(active), (382, 151))
    label(draw, 28, 407, "v03 EMPTY / EXACT 4x / NEAREST", 23)
    big = HERE / "restroom_empty_cluster_v03_40_exact4x.png"
    canvas.paste(rgb(big), (28, 467))
    x, y = 1313, 477
    label(draw, x, y, "DESIGN GATE", 20, SEA)
    y += 58
    for note in [
        "No permanently baked-in workers: plumber and other figures become conditional only.",
        "Left sinks, mirrors, two stalls and visible right-hand toilet preserve basic geography.",
        "Muted tile wear and tarnished pipes carry the well-used hotel mood.",
        "Dry base; leak, containment, flood and crane-lift require separate states.",
        "The 40-color trial follows approved Chapter 5 B10 palette discipline.",
        "Next: native pixel craft, then exact registration of existing narrative states.",
    ]:
        for line in wrap(draw, note, 345):
            label(draw, x, y, line, 17, WHITE, False)
            y += 27
        y += 16
    label(draw, x, y+24, "UNSELECTED", 20, GOLD)
    label(draw, 28, 1328, "Every source pixel in this sheet's 4x image is a nearest-neighbor 4x4 block; this is diagnostic, not pixel authorship.", 15, GOLD)
    canvas.save(HERE / "restroom_v03_40_1x_4x_review.png")


if __name__ == "__main__":
    v01, _ = make_preview(FIRST, "restroom_empty_layout_v01_64", 64)
    v02, _ = make_preview(SECOND, "restroom_empty_material_v02_40", 40)
    alternate, _ = make_preview(SECOND, "restroom_empty_material_v02_64", 64)
    active, _ = make_preview(THIRD, "restroom_empty_cluster_v03_40", 40)
    one_overview(v01, v02, alternate, active)
    full_sheet(active, SELECTED)
    print("Built Restroom v01/v02/v03 1x, exact-4x and state comparisons (v03 40-color active).")
