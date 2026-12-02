#!/usr/bin/env python3
"""Chapter 4 Loading Lane: ImageGen source proxy with selective native-grid signs.

The generated source and overall composition are not hand-authored native art.
Only the two text hints in v02 are drawn pixel-by-pixel at 314x206.
"""

from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SOURCE = HERE / "loading_lane_imagegen_source_v01.png"
OLD = ROOT / "assets/selected/art/scenes/grand_bellevue/loading_lane.png"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/conveniences_bureau.png"
CH5 = HERE.parent / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
DOCK = HERE.parent / "pilot12/loading_dock_v01_64c_1x.png"
SIZE, ZOOM = (314, 206), (1256, 824)
BG, WHITE, MINT, GOLD = (14, 31, 37), (233, 230, 219), (164, 205, 194), (224, 187, 127)

# Deliberately chunky 3x5 one-pixel bitmap font, painted on the actual game grid.
FONT = {
    "A": ("010", "101", "111", "101", "101"),
    "B": ("110", "101", "110", "101", "110"),
    "D": ("110", "101", "101", "101", "110"),
    "E": ("111", "100", "110", "100", "111"),
    "G": ("011", "100", "101", "101", "011"),
    "H": ("101", "101", "111", "101", "101"),
    "I": ("111", "010", "010", "010", "111"),
    "L": ("100", "100", "100", "100", "111"),
    "M": ("101", "111", "111", "101", "101"),
    "N": ("101", "111", "111", "111", "101"),
    "O": ("010", "101", "101", "101", "010"),
    "R": ("110", "101", "110", "101", "101"),
    "S": ("011", "100", "010", "001", "110"),
    "T": ("111", "010", "010", "010", "010"),
    "U": ("101", "101", "101", "101", "111"),
    "V": ("101", "101", "101", "101", "010"),
    " ": ("000", "000", "000", "000", "000"),
}


def rgb(path):
    with Image.open(path) as img:
        return img.convert("RGB")


def label(draw, xy, words, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(xy, words, font=font, fill=color)


def write_pixels(draw, text, x, y, color):
    for pos, char in enumerate(text):
        for yy, bits in enumerate(FONT[char]):
            for xx, bit in enumerate(bits):
                if bit == "1":
                    draw.point((x + pos * 4 + xx, y + yy), fill=color)


def source_study():
    source = rgb(SOURCE)
    assert source.width > 1000 and source.height > 700
    sampled = source.resize(SIZE, Image.Resampling.NEAREST)
    for colors in (48, 64):
        proxy = sampled.quantize(colors=colors, method=Image.Quantize.MEDIANCUT,
                                 dither=Image.Dither.NONE).convert("RGB")
        save_pair(proxy, f"loading_lane_v01_{colors}c")


def save_pair(img, stem):
    assert img.size == SIZE and img.mode == "RGB"
    img.save(HERE / f"{stem}_1x.png")
    zoom = img.resize(ZOOM, Image.Resampling.NEAREST)
    zoom.save(HERE / f"{stem}_exact4x.png")
    assert ImageChops.difference(zoom, img.resize(ZOOM, Image.Resampling.NEAREST)).getbbox() is None
    print(f"{stem}: {len(img.getcolors(65536))} colors, RGB 314x206 / exact 4x")


def native_signs():
    img = rgb(HERE / "loading_lane_v01_64c_1x.png")
    palette = {value for _, value in img.getcolors(65536)}
    def nearest(target):
        return min(palette, key=lambda c: sum((c[i] - target[i]) ** 2 for i in range(3)))
    cream, brass, teal = nearest((239, 220, 170)), nearest((177, 138, 68)), nearest((21, 51, 48))
    draw = ImageDraw.Draw(img)
    # Source's dark empty hotel nameplate becomes two lines with exact letters.
    # The marquee rises toward the right in perspective: keep both rows
    # inside its sloping inner field, away from the stone cornice.
    write_pixels(draw, "GRAND BELLEVUE", 220, 34, cream)
    write_pixels(draw, "HOTEL", 238, 42, brass)
    # Small separate rectangular RESTROOMS hint beyond the workers in the open bay.
    # This panel belongs on the interior wall over the far right doorway.
    draw.rectangle((249, 79, 299, 89), fill=teal, outline=brass, width=1)
    write_pixels(draw, "RESTROOMS", 257, 82, cream)
    assert set(img.get_flattened_data()) <= palette
    save_pair(img, "loading_lane_v02_native_signs_64c")


def comparison():
    canvas = Image.new("RGB", (1430, 832), BG)
    draw = ImageDraw.Draw(canvas)
    label(draw, (26, 18), "CHAPTER 4 / LOADING LANE / TRUCK STAIRCASE & HOTEL ROUTE", 25)
    label(draw, (26, 59), "1x game-size studies: v02 has native-grid signs; overall image is source-derived", 16, MINT)
    rows = [
        [("SELECTED OLD", OLD),
         ("v01 / 48 COLORS", HERE / "loading_lane_v01_48c_1x.png"),
         ("v01 / 64 COLORS", HERE / "loading_lane_v01_64c_1x.png"),
         ("v02 / NATIVE SIGNS", HERE / "loading_lane_v02_native_signs_64c_1x.png")],
        [("CH2 / SELECTED", CH2),
         ("CH5 B10 / APPROVED", CH5),
         ("DOCK v01 / REVIEW", DOCK),
         ("LANE v02 / REVIEW", HERE / "loading_lane_v02_native_signs_64c_1x.png")],
    ]
    for i, row in enumerate(rows):
        y = 148 + i * 313
        for x, (name, path) in zip((28, 378, 728, 1078), row):
            label(draw, (x, y - 29), name, 14, GOLD)
            im = rgb(path)
            assert im.size == SIZE
            canvas.paste(im, (x, y))
    label(draw, (28, 750), "One truck, one staircase on a rolling platform, broad ramp and open service entrance", 16, MINT)
    label(draw, (28, 786), "No baked workmen. UNSELECTED proxy; selected art, story, registry and game untouched.", 16, GOLD)
    canvas.save(HERE / "loading_lane_v02_1x_ch2_ch5_comparison.png")


def review_zoom(stem):
    canvas = Image.new("RGB", (1650, 1090), BG)
    draw = ImageDraw.Draw(canvas)
    label(draw, (26, 17), f"CH4 / LOADING LANE / {stem} / EXACT 4x", 23)
    label(draw, (26, 58), "Generated source downsampled to game-size; only v02 signage uses hand-drawn pixel clusters", 15, GOLD)
    canvas.paste(rgb(HERE / f"{stem}_exact4x.png"), (28, 110))
    label(draw, (1320, 110), "New / 1x", 18, MINT)
    canvas.paste(rgb(HERE / f"{stem}_1x.png"), (1320, 149))
    label(draw, (1320, 393), "Old / 1x", 18, MINT)
    canvas.paste(rgb(OLD), (1320, 432))
    label(draw, (1320, 684), "One story node", 15)
    label(draw, (1320, 714), "No baked people", 15)
    label(draw, (1320, 744), "Loose staircase", 15)
    label(draw, (1320, 774), "Service / WC route", 15)
    label(draw, (28, 985), "1x RGB = 314x206 / 4x = exactly 1256x824 / no blur or dithering", 16, GOLD)
    label(draw, (28, 1022), "Composition is still source-derived, not native-grid hand-authored final pixel art.", 16)
    canvas.save(HERE / f"{stem}_1x_4x_review.png")


def main():
    source_study()
    native_signs()
    comparison()
    review_zoom("loading_lane_v01_64c")
    review_zoom("loading_lane_v02_native_signs_64c")


if __name__ == "__main__":
    main()
