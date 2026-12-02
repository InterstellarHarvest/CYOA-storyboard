#!/usr/bin/env python3
"""Build the unselected Chapter 4 Upper Salvage quieter v03 review sheets."""

from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
P18 = HERE.parent / "pilot18"
P45 = HERE.parent / "pilot45"
P05 = HERE.parent / "pilot05"
SOURCE = HERE / "upper_salvage_quiet_source_v03.png"
SIZE, ZOOM = (314, 206), (1256, 824)
BG, WHITE, MINT, GOLD = (14, 31, 37), (233, 230, 219), (164, 205, 194), (224, 187, 127)


def rgb(path):
    with Image.open(path) as image:
        return image.convert("RGB")


def label(draw, position, value, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(position, value, font=font, fill=color)


def exports():
    source = rgb(SOURCE)
    assert source.width > 1000 and source.height > 700
    sample = source.resize(SIZE, Image.Resampling.NEAREST)
    for count in (40, 48):
        native = sample.quantize(
            colors=count, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE
        ).convert("RGB")
        assert native.mode == "RGB" and native.size == SIZE
        assert len(native.getcolors(65536)) <= count
        stem = f"upper_salvage_quiet_v03_{count}c"
        native.save(HERE / f"{stem}_1x.png")
        up = native.resize(ZOOM, Image.Resampling.NEAREST)
        up.save(HERE / f"{stem}_exact4x.png")
        assert ImageChops.difference(up, native.resize(ZOOM, Image.Resampling.NEAREST)).getbbox() is None
        print(f"{stem}: {len(native.getcolors(65536))} colors, 314x206 RGB, exact 4x")


def comparison():
    canvas = Image.new("RGB", (1430, 818), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (27, 17), "CH4 / UPPER SALVAGE / QUIETER CRANE-STALLED BATHROOM v03", 23)
    label(d, (27, 55), "Two narrative uses / one fixed mezzanine / empty hanging stall / no people", 16, MINT)
    rows = [
        [
            ("OLD / SELECTED", ROOT / "assets/selected/art/scenes/grand_bellevue/upper_salvage.png"),
            ("PRIOR v02 / 64C", P18 / "upper_salvage_v02_64c_1x.png"),
            ("v03 / QUIET 48C", HERE / "upper_salvage_quiet_v03_48c_1x.png"),
            ("v03 / QUIET 40C", HERE / "upper_salvage_quiet_v03_40c_1x.png"),
        ],
        [
            ("CH2 / SELECTED", ROOT / "assets/selected/art/scenes/biology_park/conveniences_bureau.png"),
            ("CH5 B10 / APPROVED", P05 / "reference_ch5_b10_service_depot_approved_1x.png"),
            ("STAFF v06 / APPROVED", P45 / "staff_lavatory_quiet_v06_sold_40c_1x.png"),
            ("SALVAGE v03 / REVIEW", HERE / "upper_salvage_quiet_v03_40c_1x.png"),
        ],
    ]
    for row_i, row in enumerate(rows):
        y = 145 + 304 * row_i
        for x, (caption, path) in zip((27, 377, 727, 1077), row):
            label(d, (x, y - 28), caption, 14, GOLD)
            image = rgb(path)
            assert image.size == SIZE
            canvas.paste(image, (x, y))
    label(d, (27, 729), "2 crane cables; empty stall; left pipe hatch; salvage sinks/mirrors; stairs and blue door right", 15, MINT)
    label(d, (27, 763), "UNSELECTED source-derived study; no canonical assets, story, or game changes", 15, GOLD)
    canvas.save(HERE / "upper_salvage_quiet_v03_1x_ch2_ch5_comparison.png")


def zoom(stem):
    canvas = Image.new("RGB", (1650, 1100), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (28, 17), f"CH4 / UPPER SALVAGE / {stem} / EXACT 4x", 22)
    label(d, (28, 58), "Inspect empty-stall silhouette, foreground rail and floor pixel noise", 16, GOLD)
    canvas.paste(rgb(HERE / f"{stem}_exact4x.png"), (28, 105))
    label(d, (1320, 106), "New / 1x", 17, MINT)
    canvas.paste(rgb(HERE / f"{stem}_1x.png"), (1320, 143))
    label(d, (1320, 392), "Prior v02 / 1x", 17, MINT)
    canvas.paste(rgb(P18 / "upper_salvage_v02_64c_1x.png"), (1320, 429))
    label(d, (28, 981), "314x206 opaque RGB / undithered 40c or 48c / exact nearest-neighbor 1256x824", 16, GOLD)
    label(d, (28, 1021), "Source-derived pixel reduction, not a hand-authored production master", 16)
    canvas.save(HERE / f"{stem}_1x_exact4x_review.png")


if __name__ == "__main__":
    exports()
    comparison()
    zoom("upper_salvage_quiet_v03_40c")
    zoom("upper_salvage_quiet_v03_48c")
