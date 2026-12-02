#!/usr/bin/env python3
"""Build honest source-derived Loading Dock composition proxies and QA sheets.

ImageGen's source is not native-grid pixel art. These deliberately unselected
previews test staging at the game's real 314x206 resolution; selected art stays
unchanged until a separate owner selection/native-grid redraw.
"""

from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SOURCE = HERE / "loading_dock_imagegen_source_v01.png"
OLD = ROOT / "assets/selected/art/scenes/grand_bellevue/loading_dock.png"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/conveniences_bureau.png"
CH5 = HERE.parent / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
BALLROOM = HERE.parent / "pilot11/ballroom_threshold_v03_sign_native_64c_1x.png"
SIZE = (314, 206)
ZOOM = (1256, 824)
BG, WHITE, MINT, GOLD = (14, 31, 37), (233, 230, 219), (164, 205, 194), (224, 187, 127)


def rgb(path):
    with Image.open(path) as image:
        return image.convert("RGB")


def label(draw, xy, words, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(xy, words, font=font, fill=color)


def make_proxies():
    original = rgb(SOURCE)
    assert original.width > 1000 and original.height > 700
    # No resampling blur and no artificial palette dithering. Neither operation
    # turns generated high-res source imagery into hand-authored native pixels.
    sampled = original.resize(SIZE, Image.Resampling.NEAREST)
    for colors in (48, 64, 96):
        proxy = sampled.quantize(colors=colors, method=Image.Quantize.MEDIANCUT,
                                 dither=Image.Dither.NONE).convert("RGB")
        assert proxy.size == SIZE and len(proxy.getcolors(65536)) <= colors
        name = f"loading_dock_v01_{colors}c"
        proxy.save(HERE / f"{name}_1x.png")
        enlarged = proxy.resize(ZOOM, Image.Resampling.NEAREST)
        enlarged.save(HERE / f"{name}_exact4x.png")
        assert ImageChops.difference(
            enlarged, proxy.resize(ZOOM, Image.Resampling.NEAREST)
        ).getbbox() is None
        print(f"{name}: {len(proxy.getcolors(65536))} RGB colors, exact 1x/4x")


def comparison():
    canvas = Image.new("RGB", (1430, 830), BG)
    draw = ImageDraw.Draw(canvas)
    label(draw, (26, 16), "CHAPTER 4 / LOADING DOCK / SOURCE-DERIVED STAGING STUDY", 25)
    label(draw, (26, 57), "1x 314x206 native-size comparisons. All new dock variants are UNSELECTED.", 17, MINT)
    rows = [
        [("SELECTED OLD", OLD),
         ("NEW v01 / 48 COLORS", HERE / "loading_dock_v01_48c_1x.png"),
         ("NEW v01 / 64 COLORS", HERE / "loading_dock_v01_64c_1x.png"),
         ("NEW v01 / 96 COLORS", HERE / "loading_dock_v01_96c_1x.png")],
        [("CH2 / SELECTED", CH2),
         ("CH5 B10 / APPROVED", CH5),
         ("BALLROOM v03 / REVIEW", BALLROOM),
         ("DOCK v01 / 64 COLORS", HERE / "loading_dock_v01_64c_1x.png")],
    ]
    for row_index, row in enumerate(rows):
        y = 145 + row_index * 313
        for x, (caption, path) in zip((27, 377, 727, 1077), row):
            label(draw, (x, y - 29), caption, 14, GOLD)
            image = rgb(path)
            assert image.size == SIZE
            canvas.paste(image, (x, y))
    label(draw, (27, 744), "Dock: two freight lifts / padded chandelier crate / piano trolley / staff passage / park side gate", 16, MINT)
    label(draw, (27, 781), "Concept proxy only. Zero NPCs. No selection, canonical art, story, game, or registry edits.", 16, GOLD)
    canvas.save(HERE / "loading_dock_v01_1x_ch2_ch5_comparison.png")


def review_zoom(colors):
    stem = f"loading_dock_v01_{colors}c"
    canvas = Image.new("RGB", (1650, 1090), BG)
    draw = ImageDraw.Draw(canvas)
    label(draw, (26, 17), f"CH4 / LOADING DOCK / v01 {colors}c / EXACT 4x", 25)
    label(draw, (26, 58), "New source-derived proxy: judge silhouettes, exits, proportions and pixel clusters", 16, GOLD)
    canvas.paste(rgb(HERE / f"{stem}_exact4x.png"), (28, 110))
    label(draw, (1320, 109), "New / 1x", 18, MINT)
    canvas.paste(rgb(HERE / f"{stem}_1x.png"), (1320, 147))
    label(draw, (1320, 390), "Old / 1x", 18, MINT)
    canvas.paste(rgb(OLD), (1320, 429))
    label(draw, (1320, 679), "3 dock nodes", 15)
    label(draw, (1320, 709), "No baked NPCs", 15)
    label(draw, (1320, 739), "Two exit routes", 15)
    label(draw, (1320, 769), "Single transport gag", 15)
    label(draw, (28, 984), "1x RGB = 314x206 / 4x = exactly 1256x824; no smoothing applied", 16, GOLD)
    label(draw, (28, 1020), "Generated source compressed to game resolution. Not native-grid hand-drawn production art.", 16)
    canvas.save(HERE / f"{stem}_1x_4x_review.png")


def main():
    make_proxies()
    comparison()
    for n in (48, 64, 96):
        review_zoom(n)


if __name__ == "__main__":
    main()
