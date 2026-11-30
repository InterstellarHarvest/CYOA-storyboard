#!/usr/bin/env python3
"""Make native-size Boiler Access review proxies; no selected assets are edited."""

from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SOURCE = HERE / "boiler_access_rebuild_source_v01.png"
SELECTED = ROOT / "assets/selected/art/scenes/grand_bellevue/boiler_access.png"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/lower_irrigation.png"
CH5 = HERE.parent / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
BOILER_ROOM = HERE.parent / "pilot30/boiler_room_rebuild_v02_48c_1x.png"
SIZE = (314, 206)
FOUR_X = (1256, 824)
EXPECTED_SOURCE_SHA = "c7e5eb215898ee1f6128cf321d1f295f3c6896e4764131bd0995c5ce36c2c93f"
BG = (16, 29, 35)
WHITE = (235, 237, 231)
GOLD = (210, 180, 119)
MINT = (147, 204, 181)


def rgb(path):
    with Image.open(path) as opened:
        return opened.convert("RGB")


def label(draw, xy, caption, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(xy, caption, font=font, fill=color)


def make_proxies():
    assert sha256(SELECTED.read_bytes()).hexdigest() == EXPECTED_SOURCE_SHA
    for path in (SELECTED, CH2, CH5, BOILER_ROOM):
        assert rgb(path).size == SIZE, path
    source = rgb(SOURCE)
    assert source.width >= 1000 and source.height >= 700
    at_native = source.resize(SIZE, Image.Resampling.NEAREST)
    for limit in (48, 64):
        new = at_native.quantize(colors=limit, method=Image.Quantize.MEDIANCUT,
                                 dither=Image.Dither.NONE).convert("RGB")
        assert len(new.getcolors(65536)) <= limit
        stem = f"boiler_access_rebuild_v01_{limit}c"
        new.save(HERE / f"{stem}_1x.png")
        new.resize(FOUR_X, Image.Resampling.NEAREST).save(HERE / f"{stem}_exact4x.png")
        print(stem, new.size, len(new.getcolors(65536)), "opaque colors")


def comparison():
    canvas = Image.new("RGB", (1406, 680), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (20, 18), "CH4 BOILER ACCESS / REBUILD CRAFT / REVIEW ONLY", 23)
    label(d, (20, 57), "Same selected Lot 31 doorway + porters + foreground boiler / unselected reconstruction", 15, MINT)
    rows = [
        [("CH4 / SELECTED ORIGINAL", SELECTED),
         ("ACCESS / v01 48C", HERE / "boiler_access_rebuild_v01_48c_1x.png"),
         ("ACCESS / v01 64C", HERE / "boiler_access_rebuild_v01_64c_1x.png"),
         ("CH2 / APPROVED CRAFT", CH2)],
        [("CH5 B10 / APPROVED STYLE", CH5),
         ("BOILER ROOM / DIRECTION", BOILER_ROOM),
         ("ACCESS / v01 48C", HERE / "boiler_access_rebuild_v01_48c_1x.png"),
         ("CH4 / ORIGINAL FOR READ", SELECTED)],
    ]
    for row_index, row in enumerate(rows):
        for i, (caption, path) in enumerate(row):
            x, y = 24 + 346 * i, 141 + 272 * row_index
            label(d, (x, y - 28), caption, 13, GOLD)
            canvas.paste(rgb(path), (x, y))
    label(d, (24, 644), "Native 314x206 / no original, narrative, scene registry or actor staging changed", 15, MINT)
    canvas.save(HERE / "boiler_access_rebuild_v01_ch2_ch5_1x_comparison.png")


def detail(limit):
    stem = f"boiler_access_rebuild_v01_{limit}c"
    canvas = Image.new("RGB", (1620, 1040), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (20, 18), f"CH4 BOILER ACCESS / v01 {limit}C / UNSELECTED EXACT 4x", 22)
    canvas.paste(rgb(HERE / f"{stem}_exact4x.png"), (20, 76))
    label(d, (1305, 82), "New at true 1x", 16, MINT)
    canvas.paste(rgb(HERE / f"{stem}_1x.png"), (1305, 112))
    label(d, (1305, 359), "Selected original 1x", 16, GOLD)
    canvas.paste(rgb(SELECTED), (1305, 388))
    label(d, (20, 942), "Generated layout-source reconstruction; requires native-grid pixel-cluster finishing.", 16)
    label(d, (20, 976), "Selected composition only approved. New treatment is a review candidate, not final art.", 15, GOLD)
    canvas.save(HERE / f"{stem}_1x_exact4x_review.png")


if __name__ == "__main__":
    make_proxies()
    comparison()
    detail(48)
    detail(64)
