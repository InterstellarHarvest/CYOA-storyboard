#!/usr/bin/env python3
"""Upper Salvage: crane-hoisted EMPTY stall, with cleaner floor design study.

ImageGen-derived scene proxies only; final native-grid art remains unselected.
"""

from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SOURCES = {
    "v01": HERE / "upper_salvage_imagegen_source_v01_grated.png",
    "v02": HERE / "upper_salvage_imagegen_source_v02_clean_deck.png",
}
OLD = ROOT / "assets/selected/art/scenes/grand_bellevue/upper_salvage.png"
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
    for revision, source in SOURCES.items():
        high = rgb(source)
        assert high.width > 1000 and high.height > 700
        sampled = high.resize(SIZE, Image.Resampling.NEAREST)
        for n in ((64,) if revision == "v01" else (48, 64)):
            im = sampled.quantize(colors=n, method=Image.Quantize.MEDIANCUT,
                                  dither=Image.Dither.NONE).convert("RGB")
            save_pair(im, f"upper_salvage_{revision}_{n}c", n)


def comparison():
    canvas = Image.new("RGB", (1430, 832), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (26, 18), "CHAPTER 4 / UPPER SALVAGE / SUSPENDED EMPTY STALL", 25)
    label(d, (26, 59), "Two story nodes / one room; v02 replaces fine grated visual noise with broad metal decking", 16, MINT)
    rows = [
        [("SELECTED OLD", OLD),
         ("v01 / NOISY GRATE 64C", HERE / "upper_salvage_v01_64c_1x.png"),
         ("v02 / CLEAN DECK 48C", HERE / "upper_salvage_v02_48c_1x.png"),
         ("v02 / CLEAN DECK 64C", HERE / "upper_salvage_v02_64c_1x.png")],
        [("CH2 / SELECTED", CH2),
         ("CH5 B10 / APPROVED", CH5),
         ("STAFF v05 / APPROVED", STAFF),
         ("SALVAGE v02 / REVIEW", HERE / "upper_salvage_v02_64c_1x.png")],
    ]
    for ri, row in enumerate(rows):
        y = 148 + 313 * ri
        for x, (caption, path) in zip((27, 377, 727, 1077), row):
            label(d, (x, y - 29), caption, 13, GOLD)
            im = rgb(path)
            assert im.size == SIZE
            canvas.paste(im, (x, y))
    label(d, (27, 747), "Empty stall hangs from two crane cables / pipe hatch left / salvage shelf / service stairs right", 16, MINT)
    label(d, (27, 783), "UNSELECTED source-derived concepts; no toilet inside stall, no baked salvage clerk.", 16, GOLD)
    canvas.save(HERE / "upper_salvage_v02_1x_ch2_ch5_comparison.png")


def review_zoom(stem):
    canvas = Image.new("RGB", (1650, 1090), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (26, 17), f"CH4 / UPPER SALVAGE / {stem} / EXACT 4x", 23)
    label(d, (26, 58), "Examine empty-stall silhouette, hanging clearance and metal floor pixel clutter", 16, GOLD)
    canvas.paste(rgb(HERE / f"{stem}_exact4x.png"), (28, 110))
    label(d, (1320, 110), "New / 1x", 18, MINT)
    canvas.paste(rgb(HERE / f"{stem}_1x.png"), (1320, 148))
    label(d, (1320, 391), "Old / 1x", 18, MINT)
    canvas.paste(rgb(OLD), (1320, 430))
    label(d, (1320, 683), "2 dialogue nodes", 15)
    label(d, (1320, 713), "No toilet in stall", 15)
    label(d, (1320, 743), "Clerk not baked", 15)
    label(d, (1320, 773), "Two exit routes", 15)
    label(d, (28, 985), "Opaque RGB 314x206 / exact nearest-neighbor 1256x824 / no dithering", 16, GOLD)
    label(d, (28, 1022), "Source-derived proxy; not hand-authored native-grid final background art.", 16)
    canvas.save(HERE / f"{stem}_1x_4x_review.png")


def main():
    source_studies()
    comparison()
    review_zoom("upper_salvage_v01_64c")
    review_zoom("upper_salvage_v02_64c")


if __name__ == "__main__":
    main()
