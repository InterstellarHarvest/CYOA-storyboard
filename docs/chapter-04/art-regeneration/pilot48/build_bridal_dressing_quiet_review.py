#!/usr/bin/env python3
"""Build unselected Bridal Dressing Room quiet v02 composition review art.

These are native-size, source-derived samples, *not* manually pixel-authored
production masters. No selected assets or story/game files are modified.
"""

from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
P19 = HERE.parent / "pilot19"
P45 = HERE.parent / "pilot45"
P05 = HERE.parent / "pilot05"
SOURCE = HERE / "bridal_dressing_quiet_source_v02.png"
SIZE, ZOOM = (314, 206), (1256, 824)
BG, WHITE, MINT, GOLD = (14, 31, 37), (233, 230, 219), (164, 205, 194), (224, 187, 127)


def rgb(path):
    with Image.open(path) as im:
        return im.convert("RGB")


def label(draw, position, value, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(position, value, font=font, fill=color)


def export_samples():
    source = rgb(SOURCE)
    assert source.width > 1000 and source.height > 700
    assert abs(source.width / source.height - SIZE[0] / SIZE[1]) < 0.01
    sampled = source.resize(SIZE, Image.Resampling.NEAREST)
    for palette_size in (40, 48):
        native = sampled.quantize(
            colors=palette_size, method=Image.Quantize.MEDIANCUT,
            dither=Image.Dither.NONE,
        ).convert("RGB")
        assert native.size == SIZE and native.mode == "RGB"
        colors = len(native.getcolors(65536))
        assert colors <= palette_size
        stem = f"bridal_dressing_quiet_v02_{palette_size}c"
        native.save(HERE / f"{stem}_1x.png")
        enlarged = native.resize(ZOOM, Image.Resampling.NEAREST)
        enlarged.save(HERE / f"{stem}_exact4x.png")
        assert ImageChops.difference(
            enlarged, native.resize(ZOOM, Image.Resampling.NEAREST)
        ).getbbox() is None
        print(f"{stem}: {colors} colors, 314x206 opaque RGB, exact nearest 4x")


def comparison():
    canvas = Image.new("RGB", (1430, 822), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (27, 17), "CH4 / BRIDAL DRESSING ROOM / QUIETER GOWN + SMART DOOR v02", 23)
    label(d, (27, 55), "14 story-node uses / one empty room / impossible AutoFit waist / locked handleless door", 16, MINT)
    rows = [
        [
            ("OLD / SELECTED", ROOT / "assets/selected/art/scenes/grand_bellevue/bridal_dressing_room.png"),
            ("PRIOR v01 / 64C", P19 / "bridal_dressing_room_v01_64c_1x.png"),
            ("v02 / QUIET 48C", HERE / "bridal_dressing_quiet_v02_48c_1x.png"),
            ("v02 / QUIET 40C", HERE / "bridal_dressing_quiet_v02_40c_1x.png"),
        ],
        [
            ("CH2 / AUTHORIZATION", ROOT / "assets/selected/art/scenes/biology_park/authorization_archive.png"),
            ("CH5 B10 / APPROVED", P05 / "reference_ch5_b10_service_depot_approved_1x.png"),
            ("STAFF v06 / APPROVED", P45 / "staff_lavatory_quiet_v06_sold_40c_1x.png"),
            ("v02 / 40C / REVIEW", HERE / "bridal_dressing_quiet_v02_40c_1x.png"),
        ],
    ]
    for row_idx, row in enumerate(rows):
        y = 145 + 304 * row_idx
        for x, (caption, path) in zip((27, 377, 727, 1077), row):
            label(d, (x, y - 28), caption, 14, GOLD)
            image = rgb(path)
            assert image.size == SIZE, path
            canvas.paste(image, (x, y))
    label(d, (27, 732), "Gown stays on wheeled rail; handleless door + brass camera/lock panel; no people", 16, MINT)
    label(d, (27, 766), "UNSELECTED source-derived test, not hand-authored native pixels; canonical art untouched", 16, GOLD)
    canvas.save(HERE / "bridal_dressing_quiet_v02_1x_ch2_ch5_comparison.png")


def zoom(stem):
    canvas = Image.new("RGB", (1660, 1100), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (27, 17), f"CH4 / BRIDAL DRESSING ROOM / {stem} / EXACT 4x", 22)
    label(d, (27, 58), "Inspect gown folds/waist, door absence of a handle, and camera-lock symbols", 16, GOLD)
    canvas.paste(rgb(HERE / f"{stem}_exact4x.png"), (27, 105))
    label(d, (1318, 110), "v02 / 1x", 17, MINT)
    canvas.paste(rgb(HERE / f"{stem}_1x.png"), (1318, 145))
    label(d, (1318, 392), "PRIOR v01 / 1x", 17, MINT)
    canvas.paste(rgb(P19 / "bridal_dressing_room_v01_64c_1x.png"), (1318, 430))
    label(d, (27, 980), "314x206 opaque RGB / undithered 40c or 48c / exact nearest-neighbor 1256x824", 16, GOLD)
    label(d, (27, 1020), "Source-derived pixel reduction, not a hand-authored production master", 16)
    canvas.save(HERE / f"{stem}_1x_exact4x_review.png")


if __name__ == "__main__":
    export_samples()
    comparison()
    zoom("bridal_dressing_quiet_v02_40c")
    zoom("bridal_dressing_quiet_v02_48c")
