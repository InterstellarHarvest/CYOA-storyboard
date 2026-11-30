#!/usr/bin/env python3
"""Build source-derived Ch4 Maintenance quiet brass v03 review; no canonical writes."""

from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
ART = HERE.parent
SOURCE = HERE / "maintenance_quiet_brass_levers_source_v03b.png"
STEM = "maintenance_quiet_brass_v03b"
SIZE, ZOOM = (314, 206), (1256, 824)
BG, WHITE, MINT, GOLD = (14, 31, 37), (233, 230, 219), (164, 205, 194), (224, 187, 127)


def rgb(path):
    with Image.open(path) as im:
        return im.convert("RGB")


def label(draw, position, message, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(position, message, font=font, fill=color)


def exports():
    source = rgb(SOURCE)
    assert source.width > 1000 and source.height > 700
    assert abs(source.width / source.height - SIZE[0] / SIZE[1]) < 0.01
    sample = source.resize(SIZE, Image.Resampling.NEAREST)
    for count in (40, 48):
        native = sample.quantize(
            colors=count, method=Image.Quantize.MEDIANCUT,
            dither=Image.Dither.NONE,
        ).convert("RGB")
        assert native.mode == "RGB" and native.size == SIZE
        assert len(native.getcolors(65536)) <= count
        stem = f"{STEM}_{count}c"
        native.save(HERE / f"{stem}_1x.png")
        exact4 = native.resize(ZOOM, Image.Resampling.NEAREST)
        exact4.save(HERE / f"{stem}_exact4x.png")
        assert ImageChops.difference(
            exact4, native.resize(ZOOM, Image.Resampling.NEAREST)
        ).getbbox() is None
        print(f"{stem}: {len(native.getcolors(65536))} colors, 314x206 opaque RGB, exact 4x")


def comparison():
    canvas = Image.new("RGB", (1430, 820), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (27, 17), "CH4 / MAINTENANCE / QUIET BRASS + CLEAN LEVER HUBS v03b", 23)
    label(d, (27, 55), "Nine reused story nodes / empty pipe corridor / stair route + two water-shutoff choices", 16, MINT)
    rows = [
        [
            ("OLD / SELECTED", ROOT / "assets/selected/art/scenes/grand_bellevue/maintenance.png"),
            ("RECOVERED v02 / 48C", ART / "pilot33/maintenance_recovered_v02_48c_1x.png"),
            ("v03b / CLEAN 48C", HERE / "maintenance_quiet_brass_v03b_48c_1x.png"),
            ("v03b / CLEAN 40C", HERE / "maintenance_quiet_brass_v03b_40c_1x.png"),
        ],
        [
            ("CH2 / LOWER IRRIGATION", ROOT / "assets/selected/art/scenes/biology_park/lower_irrigation.png"),
            ("CH5 B10 / APPROVED", ART / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"),
            ("STAFF v06 / APPROVED", ART / "pilot45/staff_lavatory_quiet_v06_sold_40c_1x.png"),
            ("v03b / 40C / REVIEW", HERE / "maintenance_quiet_brass_v03b_40c_1x.png"),
        ],
    ]
    for row_idx, row in enumerate(rows):
        y = 145 + row_idx * 304
        for x, (caption, path) in zip((27, 377, 727, 1077), row):
            label(d, (x, y - 28), caption, 14, GOLD)
            img = rgb(path)
            assert img.size == SIZE, path
            canvas.paste(img, (x, y))
    label(d, (27, 733), "Left: two distinct levers + blank plaque; boiler + coal scuttles; right: doors and rear stairs", 15, MINT)
    label(d, (27, 766), "UNSELECTED new art; lost native-polished v04 proof is NOT restored or re-approved", 15, GOLD)
    canvas.save(HERE / "maintenance_quiet_brass_v03b_1x_ch2_ch5_comparison.png")


def zoom(stem):
    canvas = Image.new("RGB", (1660, 1100), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (27, 17), f"CH4 / MAINTENANCE / {stem} / EXACT 4x", 22)
    label(d, (27, 58), "Inspect lever separation, brass tone, coal scuttles, pipe density, stairs and door scale", 16, GOLD)
    canvas.paste(rgb(HERE / f"{stem}_exact4x.png"), (27, 105))
    label(d, (1318, 110), "NEW / 1x", 17, MINT)
    canvas.paste(rgb(HERE / f"{stem}_1x.png"), (1318, 145))
    label(d, (1318, 392), "PRIOR v03 / 1x", 17, MINT)
    canvas.paste(rgb(HERE / "maintenance_quiet_brass_v03_40c_1x.png"), (1318, 430))
    label(d, (27, 981), "314x206 opaque RGB / undithered 40c or 48c / exact nearest-neighbor 1256x824", 16, GOLD)
    label(d, (27, 1021), "Source-derived sample; not hand-finished native-grid or the previously approved lost palette proof", 16)
    canvas.save(HERE / f"{stem}_1x_exact4x_review.png")


if __name__ == "__main__":
    exports()
    comparison()
    zoom("maintenance_quiet_brass_v03b_40c")
    zoom("maintenance_quiet_brass_v03b_48c")
