#!/usr/bin/env python3
"""Bridal Lavatory: one static three-shell background across seven story nodes.

Generated source-derived layout studies only. No selected/canonical art edits.
"""

from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SOURCE = HERE / "bridal_lavatory_imagegen_source_v01.png"
OLD = ROOT / "assets/selected/art/scenes/grand_bellevue/bridal_lavatory.png"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/conveniences_bureau.png"
CH5 = HERE.parent / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
STAFF = HERE.parent / "pilot16/staff_lavatory_v05_sold_integrated_64c_1x.png"
SIZE, ZOOM = (314, 206), (1256, 824)
BG, WHITE, MINT, GOLD = (14, 31, 37), (233, 230, 219), (164, 205, 194), (224, 187, 127)


def rgb(path):
    with Image.open(path) as im:
        return im.convert("RGB")


def label(draw, xy, words, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(xy, words, font=font, fill=color)


def save_pair(im, stem, limit):
    assert im.mode == "RGB" and im.size == SIZE
    actual = len(im.getcolors(65536))
    assert actual <= limit, (stem, actual)
    im.save(HERE / f"{stem}_1x.png")
    zoom = im.resize(ZOOM, Image.Resampling.NEAREST)
    zoom.save(HERE / f"{stem}_exact4x.png")
    assert ImageChops.difference(zoom, im.resize(ZOOM, Image.Resampling.NEAREST)).getbbox() is None
    print(f"{stem}: {actual} colors / 314x206 opaque RGB / exact nearest 4x")


def source_studies():
    high = rgb(SOURCE)
    assert high.width > 1000 and high.height > 700
    sampled = high.resize(SIZE, Image.Resampling.NEAREST)
    for count in (48, 64):
        reduced = sampled.quantize(colors=count, method=Image.Quantize.MEDIANCUT,
                                  dither=Image.Dither.NONE).convert("RGB")
        save_pair(reduced, f"bridal_lavatory_v01_{count}c", count)
    # A restrained-saturation alternate, preserving the same source geometry.
    muted = ImageEnhance.Color(sampled).enhance(0.79)
    muted = muted.quantize(colors=64, method=Image.Quantize.MEDIANCUT,
                          dither=Image.Dither.NONE).convert("RGB")
    save_pair(muted, "bridal_lavatory_v02_muted_64c", 64)


def comparison():
    canvas = Image.new("RGB", (1430, 832), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (26, 18), "CHAPTER 4 / BRIDAL LAVATORY / THREE SEASHELLS, NO TOILET", 25)
    label(d, (26, 58), "Seven story nodes / one shared background / larger distinct shells at real 1x", 16, MINT)
    rows = [
        [("SELECTED OLD", OLD),
         ("v01 / 48 COLORS", HERE / "bridal_lavatory_v01_48c_1x.png"),
         ("v01 / 64 COLORS", HERE / "bridal_lavatory_v01_64c_1x.png"),
         ("v02 / MUTED 64C", HERE / "bridal_lavatory_v02_muted_64c_1x.png")],
        [("CH2 / SELECTED", CH2),
         ("CH5 B10 / APPROVED", CH5),
         ("STAFF v05 / APPROVED STYLE", STAFF),
         ("BRIDAL v02 / REVIEW", HERE / "bridal_lavatory_v02_muted_64c_1x.png")],
    ]
    for row_index, row in enumerate(rows):
        y = 149 + 313 * row_index
        for x, (caption, path) in zip((27, 377, 727, 1077), row):
            label(d, (x, y - 29), caption, 14, GOLD)
            im = rgb(path)
            assert im.size == SIZE
            canvas.paste(im, (x, y))
    label(d, (27, 745), "Three independently readable handheld shells; discreet AI speaker; empty floor where toilet should be", 16, MINT)
    label(d, (27, 782), "UNSELECTED source-derived proxies. No toilet, sink, mirror, NPCs or gameplay changes.", 16, GOLD)
    canvas.save(HERE / "bridal_lavatory_v02_1x_ch2_ch5_comparison.png")


def review_zoom(stem):
    canvas = Image.new("RGB", (1650, 1090), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (26, 17), f"CH4 / BRIDAL LAVATORY / {stem} / EXACT 4x", 23)
    label(d, (26, 58), "No interaction-specific variants: all seven uses deliberately share one background", 16, GOLD)
    canvas.paste(rgb(HERE / f"{stem}_exact4x.png"), (28, 110))
    label(d, (1320, 110), "New / 1x", 18, MINT)
    canvas.paste(rgb(HERE / f"{stem}_1x.png"), (1320, 148))
    label(d, (1320, 391), "Old / 1x", 18, MINT)
    canvas.paste(rgb(OLD), (1320, 430))
    label(d, (1320, 685), "3 distinct shells", 15)
    label(d, (1320, 715), "No toilet fixture", 15)
    label(d, (1320, 745), "7 story nodes", 15)
    label(d, (1320, 775), "No baked people", 15)
    label(d, (28, 985), "Opaque RGB 314x206 / exact nearest-neighbor 1256x824 / no dithering", 16, GOLD)
    label(d, (28, 1022), "Generated source sampled into game pixels; not handcrafted final native-grid background art.", 16)
    canvas.save(HERE / f"{stem}_1x_4x_review.png")


def main():
    source_studies()
    comparison()
    review_zoom("bridal_lavatory_v01_64c")
    review_zoom("bridal_lavatory_v02_muted_64c")


if __name__ == "__main__":
    main()
