#!/usr/bin/env python3
"""Reproducible Maintenance source-derived concept review; never final masters."""

from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SOURCE = HERE / "maintenance_imagegen_source_v01.png"
OLD = ROOT / "assets/selected/art/scenes/grand_bellevue/maintenance.png"
CH2_A = ROOT / "assets/selected/art/scenes/biology_park/lower_irrigation.png"
CH2_B = ROOT / "assets/selected/art/scenes/biology_park/conveniences_bureau.png"
CH5 = HERE.parent / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
SALVAGE = HERE.parent / "pilot18/upper_salvage_v02_64c_1x.png"
SIZE, ZOOM = (314, 206), (1256, 824)
BG, WHITE, MINT, GOLD = (17, 32, 39), (236, 231, 219), (159, 206, 192), (221, 182, 123)


def rgb(path):
    with Image.open(path) as im:
        return im.convert("RGB")


def label(draw, xy, text, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(xy, text, font=font, fill=color)


def sample():
    high = rgb(SOURCE)
    assert high.width > 1000 and high.height > 700
    native_view = high.resize(SIZE, Image.Resampling.NEAREST)
    for count in (48, 64):
        output = native_view.quantize(colors=count, method=Image.Quantize.MEDIANCUT,
                                      dither=Image.Dither.NONE).convert("RGB")
        assert output.size == SIZE and output.mode == "RGB"
        actual = len(output.getcolors(65536))
        assert actual <= count
        stem = f"maintenance_v01_{count}c"
        output.save(HERE / f"{stem}_1x.png")
        exact = output.resize(ZOOM, Image.Resampling.NEAREST)
        exact.save(HERE / f"{stem}_exact4x.png")
        assert ImageChops.difference(exact, output.resize(ZOOM, Image.Resampling.NEAREST)).getbbox() is None
        print(f"{stem}: {actual} colors / 314x206 RGB / nearest 4x")


def overview():
    canvas = Image.new("RGB", (1430, 846), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (26, 17), "CHAPTER 4 / MAINTENANCE / EMPTY REUSABLE BACKGROUND TEST", 25)
    label(d, (26, 57), "Nine story nodes / keep water controls, boiler, rooms and stairs / remove baked-in crouching person", 16, MINT)
    rows = [
        [("OLD / SELECTED", OLD),
         ("v01 / 48 COLORS", HERE / "maintenance_v01_48c_1x.png"),
         ("v01 / 64 COLORS", HERE / "maintenance_v01_64c_1x.png"),
         ("CH2 / IRRIGATION", CH2_A)],
        [("CH2 / CONVENIENCES", CH2_B),
         ("CH5 B10 / APPROVED", CH5),
         ("CH4 UPPER SALVAGE v02", SALVAGE),
         ("v01 / 64C / REVIEW", HERE / "maintenance_v01_64c_1x.png")],
    ]
    for idx, row in enumerate(rows):
        y = 145 + idx * 310
        for x, (caption, path) in zip((27, 377, 727, 1077), row):
            label(d, (x, y - 28), caption, 14, GOLD)
            im = rgb(path)
            assert im.size == SIZE
            canvas.paste(im, (x, y))
    label(d, (27, 749), "IMPROVEMENTS: readable two-lever panel, uncluttered walkable route, consistent pipe/door geometry", 16, MINT)
    label(d, (27, 783), "REMAINING: exact signage, native-pixel finishing, conditional groom staging and portrait continuity", 16, GOLD)
    canvas.save(HERE / "maintenance_v01_1x_ch2_ch5_comparison.png")


def zoom_review():
    stem = "maintenance_v01_64c"
    canvas = Image.new("RGB", (1660, 1110), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (26, 17), "CH4 / MAINTENANCE / REVIEW v01 / EMPTY CORRIDOR", 24)
    label(d, (26, 58), "Actual 314x206 at exact nearest 4x / selected old at native 1x", 16, GOLD)
    canvas.paste(rgb(HERE / f"{stem}_exact4x.png"), (26, 114))
    label(d, (1305, 115), "NEW / 1x", 18, MINT)
    canvas.paste(rgb(HERE / f"{stem}_1x.png"), (1305, 151))
    label(d, (1305, 410), "OLD / 1x", 18, MINT)
    canvas.paste(rgb(OLD), (1305, 446))
    label(d, (26, 991), "Nine shared nodes / groom and worker are conditional, not permanently baked into the master", 16, MINT)
    label(d, (26, 1028), "UNSELECTED source-derived proxy, NOT hand-authored 314x206 native-pixel final art.", 16, GOLD)
    canvas.save(HERE / f"{stem}_1x_4x_review.png")


if __name__ == "__main__":
    sample()
    overview()
    zoom_review()
