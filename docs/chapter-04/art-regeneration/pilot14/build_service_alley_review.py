#!/usr/bin/env python3
"""Service Alley reusable empty-room proxy plus native-grid facility placard.

Generated source is NOT handcrafted native pixel art. The placard is the sole
native-grid intervention; transport characters/props need separate overlays.
"""

from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SOURCE = HERE / "service_alley_imagegen_source_v01.png"
OLD = ROOT / "assets/selected/art/scenes/grand_bellevue/service_alley.png"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/conveniences_bureau.png"
CH5 = HERE.parent / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
LANE = HERE.parent / "pilot13/loading_lane_v02_native_signs_64c_1x.png"
SIZE, ZOOM = (314, 206), (1256, 824)
BG, WHITE, MINT, GOLD = (14, 31, 37), (233, 230, 219), (164, 205, 194), (224, 187, 127)

FONT = {
    "A": ("010", "101", "111", "101", "101"),
    "D": ("110", "101", "101", "101", "110"),
    "F": ("111", "100", "110", "100", "100"),
    "I": ("111", "010", "010", "010", "111"),
    "N": ("101", "111", "111", "111", "101"),
    "O": ("010", "101", "101", "101", "010"),
    "R": ("110", "101", "110", "101", "101"),
    "S": ("011", "100", "010", "001", "110"),
    "T": ("111", "010", "010", "010", "010"),
    "V": ("101", "101", "101", "101", "010"),
    " ": ("000", "000", "000", "000", "000"),
}


def rgb(path):
    with Image.open(path) as img:
        return img.convert("RGB")


def label(draw, xy, words, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(xy, words, font=font, fill=color)


def pixels(draw, word, x, y, color):
    for i, char in enumerate(word):
        for yy, bits in enumerate(FONT[char]):
            for xx, bit in enumerate(bits):
                if bit == "1":
                    draw.point((x + i * 4 + xx, y + yy), fill=color)


def save_pair(img, stem):
    assert img.size == SIZE and img.mode == "RGB"
    img.save(HERE / f"{stem}_1x.png")
    zoom = img.resize(ZOOM, Image.Resampling.NEAREST)
    zoom.save(HERE / f"{stem}_exact4x.png")
    assert ImageChops.difference(zoom, img.resize(ZOOM, Image.Resampling.NEAREST)).getbbox() is None
    print(f"{stem}: {len(img.getcolors(65536))} colors, opaque RGB 314x206/exact4x")


def proxies():
    source = rgb(SOURCE)
    assert source.width > 1000 and source.height > 700
    scaled = source.resize(SIZE, Image.Resampling.NEAREST)
    for n in (48, 64):
        image = scaled.quantize(colors=n, method=Image.Quantize.MEDIANCUT,
                                dither=Image.Dither.NONE).convert("RGB")
        save_pair(image, f"service_alley_v01_{n}c")


def native_sign():
    img = rgb(HERE / "service_alley_v01_64c_1x.png")
    palette = {color for _, color in img.getcolors(65536)}
    def nearest(target):
        return min(palette, key=lambda c: sum((c[j] - target[j]) ** 2 for j in range(3)))
    teal, brass, cream = nearest((20, 52, 49)), nearest((186, 142, 82)), nearest((237, 225, 179))
    d = ImageDraw.Draw(img)
    # Native-grid larger, legible alternative to the empty wall plaque.
    d.rectangle((276, 80, 311, 122), fill=teal, outline=brass, width=1)
    # Small pictogram over the mandated STAFF AND VISITORS wording.
    d.ellipse((287, 84, 290, 87), fill=cream)
    d.rectangle((287, 89, 290, 95), fill=cream)
    d.ellipse((296, 84, 299, 87), fill=cream)
    d.polygon(((296, 89), (299, 89), (301, 95), (294, 95)), fill=cream)
    d.line([(284, 97), (303, 97)], fill=brass)
    pixels(d, "STAFF", 285, 100, cream)
    pixels(d, "AND", 288, 107, cream)
    pixels(d, "VISITORS", 278, 114, cream)
    assert set(img.get_flattened_data()) <= palette
    save_pair(img, "service_alley_v02_staff_visitors_native_64c")


def comparison():
    canvas = Image.new("RGB", (1430, 831), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (26, 17), "CHAPTER 4 / SERVICE ALLEY / TWO CONDITIONED TRANSPORT BEATS", 25)
    label(d, (26, 58), "1x environment base studies; workers, sofa, flowers, truck and cake are NOT baked in", 16, MINT)
    rows = [
        [("SELECTED OLD", OLD),
         ("v01 / 48 COLORS", HERE / "service_alley_v01_48c_1x.png"),
         ("v01 / 64 COLORS", HERE / "service_alley_v01_64c_1x.png"),
         ("v02 / NATIVE PLAQUE", HERE / "service_alley_v02_staff_visitors_native_64c_1x.png")],
        [("CH2 / SELECTED", CH2),
         ("CH5 B10 / APPROVED", CH5),
         ("LANE v02 / REVIEW", LANE),
         ("ALLEY v02 / REVIEW", HERE / "service_alley_v02_staff_visitors_native_64c_1x.png")],
    ]
    for ri, row in enumerate(rows):
        y = 148 + ri * 313
        for x, (title, path) in zip((27, 377, 727, 1077), row):
            label(d, (x, y - 29), title, 14, GOLD)
            image = rgb(path)
            assert image.size == SIZE
            canvas.paste(image, (x, y))
    label(d, (27, 746), "Base: Pavilion exit on left, hotel loading door on right, unobstructed alley and route clue", 16, MINT)
    label(d, (27, 781), "UNSELECTED proxy. Branch-specific action props remain to be built. No canonical file changes.", 16, GOLD)
    canvas.save(HERE / "service_alley_v02_1x_ch2_ch5_comparison.png")


def zoom_review():
    stem = "service_alley_v02_staff_visitors_native_64c"
    canvas = Image.new("RGB", (1650, 1090), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (26, 18), "CH4 / SERVICE ALLEY / v02 FACILITIES PLAQUE / EXACT 4x", 25)
    label(d, (26, 58), "Generated environment; 3x5 pixel lettering and restroom symbol painted at 1x", 16, GOLD)
    canvas.paste(rgb(HERE / f"{stem}_exact4x.png"), (28, 110))
    label(d, (1320, 110), "New / 1x", 18, MINT)
    canvas.paste(rgb(HERE / f"{stem}_1x.png"), (1320, 149))
    label(d, (1320, 393), "Old / 1x", 18, MINT)
    canvas.paste(rgb(OLD), (1320, 432))
    label(d, (1320, 684), "Two story nodes", 15)
    label(d, (1320, 714), "Sofa/action overlays", 15)
    label(d, (1320, 744), "Truck/cake overlays", 15)
    label(d, (1320, 774), "Reusable blank lane", 15)
    label(d, (28, 985), "Opaque RGB 314x206 and exact nearest-neighbor 1256x824; no blur or dithering", 16, GOLD)
    label(d, (28, 1022), "Only sign pixels are hand-authored; rest is an unselected source-derived proxy.", 16)
    canvas.save(HERE / f"{stem}_1x_4x_review.png")


def main():
    proxies()
    native_sign()
    comparison()
    zoom_review()


if __name__ == "__main__":
    main()
