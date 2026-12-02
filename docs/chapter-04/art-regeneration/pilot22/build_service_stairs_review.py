#!/usr/bin/env python3
"""Service Stairs one-node staging test; composition only, not final art."""

from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SOURCE = HERE / "service_stairs_imagegen_source_v01.png"
OLD = ROOT / "assets/selected/art/scenes/grand_bellevue/service_stairs.png"
CH2_A = ROOT / "assets/selected/art/scenes/biology_park/maintenance_exit.png"
CH2_B = ROOT / "assets/selected/art/scenes/biology_park/concourse_crash.png"
CH5 = HERE.parent / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
DOCK = HERE.parent / "pilot12/loading_dock_v01_64c_1x.png"
SIZE, EXACT4 = (314, 206), (1256, 824)
BG, WHITE, MINT, GOLD = (17, 32, 39), (236, 231, 219), (159, 206, 192), (221, 182, 123)


def rgb(path):
    with Image.open(path) as im:
        return im.convert("RGB")


def label(draw, where, value, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(where, value, font=font, fill=color)


def proxies():
    high = rgb(SOURCE)
    assert high.width > 1000 and high.height > 700
    raw = high.resize(SIZE, Image.Resampling.NEAREST)
    for n in (48, 64):
        candidate = raw.quantize(colors=n, method=Image.Quantize.MEDIANCUT,
                                 dither=Image.Dither.NONE).convert("RGB")
        assert candidate.size == SIZE and candidate.mode == "RGB"
        count = len(candidate.getcolors(65536))
        assert count <= n
        stem = f"service_stairs_v01_{n}c"
        candidate.save(HERE / f"{stem}_1x.png")
        exact = candidate.resize(EXACT4, Image.Resampling.NEAREST)
        exact.save(HERE / f"{stem}_exact4x.png")
        assert ImageChops.difference(exact, candidate.resize(EXACT4, Image.Resampling.NEAREST)).getbbox() is None
        print(stem, count, "colors / RGB 314x206 / exact 4x")


def overview():
    sheet = Image.new("RGB", (1430, 844), BG)
    d = ImageDraw.Draw(sheet)
    label(d, (26, 17), "CHAPTER 4 / SERVICE STAIRS / RECOMPOSED DOCK ARRIVAL", 25)
    label(d, (26, 56), "One narrative node / foreman, cake trolley, grand piano and two freight lifts must read at 1x", 16, MINT)
    rows = [
        [("OLD / SELECTED", OLD),
         ("v01 / 48 COLORS", HERE / "service_stairs_v01_48c_1x.png"),
         ("v01 / 64 COLORS", HERE / "service_stairs_v01_64c_1x.png"),
         ("CH4 DOCK v01 / CONTINUITY", DOCK)],
        [("CH2 / MAINT. EXIT", CH2_A),
         ("CH2 / CONCOURSE", CH2_B),
         ("CH5 B10 / APPROVED", CH5),
         ("v01 / 64C / REVIEW", HERE / "service_stairs_v01_64c_1x.png")],
    ]
    for rowidx, row in enumerate(rows):
        y = 144 + 310 * rowidx
        for x, (title, path) in zip((27, 377, 727, 1077), row):
            label(d, (x, y - 28), title, 14, GOLD)
            img = rgb(path)
            assert img.size == SIZE
            sheet.paste(img, (x, y))
    label(d, (27, 749), "IMPROVEMENTS: functional stair rail, readable full-scale foreman, cake/piano and lift staging", 16, MINT)
    label(d, (27, 782), "REMAINING: native pixel painting, foreman pose, cart wheels and dock geometry alignment", 16, GOLD)
    sheet.save(HERE / "service_stairs_v01_1x_ch2_ch5_comparison.png")


def zoom():
    stem = "service_stairs_v01_64c"
    sheet = Image.new("RGB", (1660, 1110), BG)
    d = ImageDraw.Draw(sheet)
    label(d, (26, 17), "CH4 / SERVICE STAIRS / v01 / EXACT 4x REVIEW", 24)
    label(d, (26, 58), "Single-use action composition / foreground stair descends to loading dock", 16, GOLD)
    sheet.paste(rgb(HERE / f"{stem}_exact4x.png"), (26, 114))
    label(d, (1305, 115), "NEW / 1x", 18, MINT)
    sheet.paste(rgb(HERE / f"{stem}_1x.png"), (1305, 151))
    label(d, (1305, 410), "OLD / 1x", 18, MINT)
    sheet.paste(rgb(OLD), (1305, 446))
    label(d, (26, 991), "Only one foreman; no player body or face; maintain transition to the separate Loading Dock", 16, MINT)
    label(d, (26, 1028), "UNSELECTED source-derived concept, NOT independently painted native 314x206 pixel art", 16, GOLD)
    sheet.save(HERE / f"{stem}_1x_4x_review.png")


if __name__ == "__main__":
    proxies()
    overview()
    zoom()
