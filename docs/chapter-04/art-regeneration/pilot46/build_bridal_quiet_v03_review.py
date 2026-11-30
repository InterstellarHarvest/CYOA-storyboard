#!/usr/bin/env python3
"""Rebuild the source-derived Chapter 4 Bridal Lavatory v03/v04 review set."""

from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
P17 = HERE.parent / "pilot17"
P45 = HERE.parent / "pilot45"
P05 = HERE.parent / "pilot05"
SOURCES = {
    "v03": HERE / "bridal_lavatory_quiet_source_v03.png",
    "v04": HERE / "bridal_lavatory_quiet_depth_source_v04.png",
}
SIZE, ZOOM = (314, 206), (1256, 824)
INK, WHITE, MINT, GOLD = (14, 31, 37), (234, 231, 218), (165, 203, 194), (225, 188, 128)


def rgb(path):
    with Image.open(path) as image:
        return image.convert("RGB")


def label(draw, position, value, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(position, value, font=font, fill=color)


def build_images():
    for version, path in SOURCES.items():
        source = rgb(path)
        assert source.width > 1000 and source.height > 700
        sampled = source.resize(SIZE, Image.Resampling.NEAREST)
        for colors in (40, 48):
            native = sampled.quantize(
                colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE
            ).convert("RGB")
            stem = f"bridal_lavatory_quiet_{version}_{colors}c"
            assert native.size == SIZE and native.mode == "RGB"
            assert len(native.getcolors(65536)) <= colors
            native.save(HERE / f"{stem}_1x.png")
            native.resize(ZOOM, Image.Resampling.NEAREST).save(HERE / f"{stem}_exact4x.png")
            assert ImageChops.difference(
                rgb(HERE / f"{stem}_exact4x.png"),
                native.resize(ZOOM, Image.Resampling.NEAREST),
            ).getbbox() is None
            print(f"{stem}: {len(native.getcolors(65536))} colors, RGB {SIZE}, exact 4x")


def comparison(filename, new_version):
    canvas = Image.new("RGB", (1430, 818), INK)
    d = ImageDraw.Draw(canvas)
    label(d, (27, 16), f"CH4 / BRIDAL LAVATORY / QUIET v03 AND DEPTH {new_version}", 24)
    label(d, (27, 56), "One background for seven story nodes / three shells and no toilet", 16, MINT)
    old = ROOT / "assets/selected/art/scenes/grand_bellevue/bridal_lavatory.png"
    rows = [
        [
            ("OLD / SELECTED", old),
            ("PRIOR v02 / MUTED 64C", P17 / "bridal_lavatory_v02_muted_64c_1x.png"),
            ("v03 / QUIET 40C", HERE / "bridal_lavatory_quiet_v03_40c_1x.png"),
            ("v04 / DEPTH 40C", HERE / f"bridal_lavatory_quiet_{new_version}_40c_1x.png"),
        ],
        [
            ("CH2 / SELECTED", ROOT / "assets/selected/art/scenes/biology_park/conveniences_bureau.png"),
            ("CH5 B10 / APPROVED", P05 / "reference_ch5_b10_service_depot_approved_1x.png"),
            ("STAFF v06 / APPROVED", P45 / "staff_lavatory_quiet_v06_sold_40c_1x.png"),
            ("BRIDAL v04 / REVIEW", HERE / "bridal_lavatory_quiet_v04_40c_1x.png"),
        ],
    ]
    for row_i, row in enumerate(rows):
        y = 145 + 304 * row_i
        for x, (caption, path) in zip((27, 377, 727, 1077), row):
            label(d, (x, y - 28), caption, 14, GOLD)
            im = rgb(path)
            assert im.size == SIZE, (path, im.size)
            canvas.paste(im, (x, y))
    label(d, (27, 729), "Exactly three distinct shells; matte floor; quiet lighting; no plumbing fixtures or NPCs", 15, MINT)
    label(d, (27, 763), "Source-derived, not hand-authored native-grid final art; canonical assets unchanged", 15, GOLD)
    canvas.save(HERE / filename)


def review(stem):
    canvas = Image.new("RGB", (1650, 1110), INK)
    d = ImageDraw.Draw(canvas)
    label(d, (28, 17), "CH4 / BRIDAL LAVATORY / 1x AND EXACT 4x", 23)
    label(d, (28, 58), "Reduced noise, three readable shells, one reusable room", 16, GOLD)
    canvas.paste(rgb(HERE / f"{stem}_exact4x.png"), (28, 105))
    label(d, (1320, 106), "New / 1x", 17, MINT)
    canvas.paste(rgb(HERE / f"{stem}_1x.png"), (1320, 143))
    label(d, (1320, 391), "v03 / 1x", 17, MINT)
    canvas.paste(rgb(HERE / "bridal_lavatory_quiet_v03_40c_1x.png"), (1320, 429))
    label(d, (28, 981), "314x206 opaque RGB / no dithering / exact nearest-neighbor 1256x824", 16, GOLD)
    label(d, (28, 1021), "Source-derived study; native-grid hand polish and selection remain a separate gate", 16)
    canvas.save(HERE / f"{stem}_1x_exact4x_review.png")


def main():
    build_images()
    comparison("bridal_lavatory_quiet_v03_1x_ch2_ch5_comparison.png", "v03")
    comparison("bridal_lavatory_quiet_v04_1x_ch2_ch5_comparison.png", "v04")
    for version in SOURCES:
        for count in (40, 48):
            review(f"bridal_lavatory_quiet_{version}_{count}c")


if __name__ == "__main__":
    main()
