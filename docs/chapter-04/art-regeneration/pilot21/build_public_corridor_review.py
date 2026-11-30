#!/usr/bin/env python3
"""Public Corridor dry-base composition review; never overwrite selected art."""

from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SOURCE = HERE / "public_corridor_imagegen_source_v01.png"
OLD = ROOT / "assets/selected/art/scenes/grand_bellevue/public_corridor.png"
CH2_A = ROOT / "assets/selected/art/scenes/biology_park/conveniences_bureau.png"
CH2_B = ROOT / "assets/selected/art/scenes/biology_park/maintenance_exit.png"
CH5 = HERE.parent / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
STAFF = HERE.parent / "pilot16/staff_lavatory_v05_empty_integrated_64c_1x.png"
SIZE = (314, 206)
ZOOM = (1256, 824)
BG, WHITE, MINT, GOLD = (17, 32, 39), (236, 231, 219), (159, 206, 192), (221, 182, 123)


def rgb(path):
    with Image.open(path) as im:
        return im.convert("RGB")


def label(d, xy, value, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    d.text(xy, value, font=font, fill=color)


def build_proxies():
    high = rgb(SOURCE)
    assert high.width > 1000 and high.height > 700
    raw = high.resize(SIZE, Image.Resampling.NEAREST)
    for count in (48, 64):
        im = raw.quantize(colors=count, method=Image.Quantize.MEDIANCUT,
                          dither=Image.Dither.NONE).convert("RGB")
        assert im.mode == "RGB" and im.size == SIZE
        assert len(im.getcolors(65536)) <= count
        stem = f"public_corridor_v01_{count}c"
        im.save(HERE / f"{stem}_1x.png")
        zoom = im.resize(ZOOM, Image.Resampling.NEAREST)
        zoom.save(HERE / f"{stem}_exact4x.png")
        assert ImageChops.difference(zoom, im.resize(ZOOM, Image.Resampling.NEAREST)).getbbox() is None
        print(stem, len(im.getcolors(65536)), "colors / RGB / 1x and exact 4x")


def overview():
    sheet = Image.new("RGB", (1430, 844), BG)
    d = ImageDraw.Draw(sheet)
    label(d, (26, 17), "CHAPTER 4 / PUBLIC CORRIDOR / DRY REUSABLE BASE STUDY", 25)
    label(d, (26, 56), "Two story uses: dry after stall removal; flood variant needs a matched state/overlay", 16, MINT)
    rows = [
        [("OLD / SELECTED", OLD),
         ("v01 / 48 COLORS", HERE / "public_corridor_v01_48c_1x.png"),
         ("v01 / 64 COLORS", HERE / "public_corridor_v01_64c_1x.png"),
         ("CH2 / CONVENIENCES", CH2_A)],
        [("CH2 / MAINT. EXIT", CH2_B),
         ("CH5 B10 / APPROVED", CH5),
         ("STAFF v05 / DIRECTION", STAFF),
         ("v01 / 64C / REVIEW", HERE / "public_corridor_v01_64c_1x.png")],
    ]
    for ri, row in enumerate(rows):
        y = 144 + ri * 310
        for x, (title, path) in zip((27, 377, 727, 1077), row):
            label(d, (x, y - 28), title, 14, GOLD)
            img = rgb(path)
            assert img.size == SIZE, path
            sheet.paste(img, (x, y))
    label(d, (27, 749), "IMPROVEMENTS: consistent stair treads, wall moldings, carpet border, strong exit geometry", 16, MINT)
    label(d, (27, 782), "REMAINING: exact flood overlay, native-grid material finish, STAFF lettering and adjacent-scene QA", 16, GOLD)
    sheet.save(HERE / "public_corridor_v01_1x_ch2_ch5_comparison.png")


def zoom():
    stem = "public_corridor_v01_64c"
    sheet = Image.new("RGB", (1660, 1110), BG)
    d = ImageDraw.Draw(sheet)
    label(d, (26, 17), "CH4 / PUBLIC CORRIDOR / DRY BASE v01 / EXACT 4x", 24)
    label(d, (26, 58), "One reusable dry main scene; plan aligned flooded state separately", 16, GOLD)
    sheet.paste(rgb(HERE / f"{stem}_exact4x.png"), (26, 114))
    label(d, (1305, 115), "NEW / 1x", 18, MINT)
    sheet.paste(rgb(HERE / f"{stem}_1x.png"), (1305, 151))
    label(d, (1305, 410), "OLD / 1x", 18, MINT)
    sheet.paste(rgb(OLD), (1305, 446))
    label(d, (26, 991), "Keep STAFF door left, collection stairs center, outside passage right, no baked actors", 16, MINT)
    label(d, (26, 1028), "UNSELECTED source-derived proxy, NOT hand-authored native-grid production artwork", 16, GOLD)
    sheet.save(HERE / f"{stem}_1x_4x_review.png")


if __name__ == "__main__":
    build_proxies()
    overview()
    zoom()
