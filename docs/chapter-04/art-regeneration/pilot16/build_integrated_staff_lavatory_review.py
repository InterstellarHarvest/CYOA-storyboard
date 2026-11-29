#!/usr/bin/env python3
"""Staff Lavatory v05 integrated-carton review, with one shared 64c palette.

Three high-res in-scene edits replace v04's flat native-grid box overlays.
The edits remain source-derived proxies, not independent native-pixel final art.
"""

from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PRIOR = HERE.parent / "pilot15"
SOURCES = {
    "storage": HERE / "staff_lavatory_storage_integrated_source_v05.png",
    "sold": HERE / "staff_lavatory_sold_integrated_source_v05.png",
    "permit": HERE / "staff_lavatory_permit_integrated_source_v05.png",
}
BASE_SOURCE = PRIOR / "staff_lavatory_imagegen_source_v01.png"
OLD_SELECTED = ROOT / "assets/selected/art/scenes/grand_bellevue/staff_lavatory.png"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/conveniences_bureau.png"
CH5 = HERE.parent / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
SIZE, ZOOM = (314, 206), (1256, 824)
BG, WHITE, MINT, GOLD = (14, 31, 37), (233, 230, 219), (164, 205, 194), (224, 187, 127)

# A tiny lot number, drawn only within the existing hanging paper label.
# The SOLD legal text is conveyed by narrative, not overlong micro-lettering.
FONT = {
    "5": ("111", "100", "110", "001", "110"),
    "8": ("111", "101", "111", "101", "111"),
    "S": ("011", "100", "010", "001", "110"),
    "O": ("010", "101", "101", "101", "010"),
    "L": ("100", "100", "100", "100", "111"),
    "D": ("110", "101", "101", "101", "110"),
}


def rgb(path):
    with Image.open(path) as im:
        return im.convert("RGB")


def label(draw, xy, words, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(xy, words, font=font, fill=color)


def draw_pixels(draw, text, x, y, color):
    for i, ch in enumerate(text):
        for yy, bits in enumerate(FONT[ch]):
            for xx, bit in enumerate(bits):
                if bit == "1":
                    draw.point((x + 4 * i + xx, y + yy), fill=color)


def shared_palette():
    """One palette for all three story states prevents avoidable color drift."""
    originals = [BASE_SOURCE, *SOURCES.values()]
    atlas = Image.new("RGB", (SIZE[0], SIZE[1] * len(originals)))
    for i, source in enumerate(originals):
        im = rgb(source)
        assert im.width > 1000 and im.height > 700
        atlas.paste(im.resize(SIZE, Image.Resampling.NEAREST), (0, i * SIZE[1]))
    return atlas.quantize(colors=64, method=Image.Quantize.MEDIANCUT,
                          dither=Image.Dither.NONE)


def save_pair(im, stem):
    assert im.mode == "RGB" and im.size == SIZE
    actual = len(im.getcolors(65536))
    assert actual <= 64
    im.save(HERE / f"{stem}_1x.png")
    zoom = im.resize(ZOOM, Image.Resampling.NEAREST)
    zoom.save(HERE / f"{stem}_exact4x.png")
    assert ImageChops.difference(zoom, im.resize(ZOOM, Image.Resampling.NEAREST)).getbbox() is None
    print(f"{stem}: {actual} colors, 314x206 opaque RGB, exact nearest 4x")


def preview_states():
    palette = shared_palette()
    for name, source in [("empty", BASE_SOURCE), *SOURCES.items()]:
        sampled = rgb(source).resize(SIZE, Image.Resampling.NEAREST)
        im = sampled.quantize(palette=palette, dither=Image.Dither.NONE).convert("RGB")
        if name == "sold":
            colors = {v for _, v in im.getcolors(65536)}
            def nearest(target):
                return min(colors, key=lambda c: sum((c[j] - target[j]) ** 2 for j in range(3)))
            ink = nearest((67, 50, 44))
            d = ImageDraw.Draw(im)
            # The generated paper tag, hanging to the right of the lid, already
            # has perspective, string and cast shadows; only ink is overlaid.
            draw_pixels(d, "58", 175, 130, ink)
            assert set(im.get_flattened_data()) <= colors
        save_pair(im, f"staff_lavatory_v05_{name}_integrated_64c")


def comparison():
    canvas = Image.new("RGB", (1430, 834), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (25, 17), "CHAPTER 4 / STAFF LAVATORY v05 / PROPS IN PERSPECTIVE", 25)
    label(d, (25, 57), "Corrected box depth, ground contact and shadows / three coherent review states", 16, MINT)
    rows = [
        [("OLD SELECTED / STORAGE", OLD_SELECTED),
         ("v05 STORAGE / INTEGRATED", HERE / "staff_lavatory_v05_storage_integrated_64c_1x.png"),
         ("v05 SOLD / INTEGRATED", HERE / "staff_lavatory_v05_sold_integrated_64c_1x.png"),
         ("v05 PERMIT / INTEGRATED", HERE / "staff_lavatory_v05_permit_integrated_64c_1x.png")],
        [("CH2 / SELECTED CRAFT", CH2),
         ("CH5 B10 / APPROVED", CH5),
         ("v04 SOLD / FLAT BOXES", PRIOR / "staff_lavatory_v03_sold_tag_63c_1x.png"),
         ("v05 / EMPTY ROOM BASE", HERE / "staff_lavatory_v05_empty_integrated_64c_1x.png")],
    ]
    for ri, row in enumerate(rows):
        y = 149 + 313 * ri
        for x, (caption, path) in zip((27, 377, 727, 1077), row):
            label(d, (x, y - 29), caption, 13, GOLD)
            im = rgb(path)
            assert im.size == SIZE
            canvas.paste(im, (x, y))
    label(d, (27, 748), "v05 carton tops follow floor perspective; stacks cast contact shadows and stay against room edges", 15, MINT)
    label(d, (27, 784), "Unselected source-derived proxies. Architecture still requires final native-grid pixel work.", 16, GOLD)
    canvas.save(HERE / "staff_lavatory_v05_three_state_1x_ch2_ch5_comparison.png")


def zoom_review(name):
    stem = f"staff_lavatory_v05_{name}_integrated_64c"
    canvas = Image.new("RGB", (1650, 1090), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (26, 18), f"CH4 STAFF LAVATORY / v05 {name.upper()} / EXACT 4x", 25)
    label(d, (26, 59), "Cartons integrated into full-res scene before game-size reduction; no pasted 1x rectangles", 16, GOLD)
    canvas.paste(rgb(HERE / f"{stem}_exact4x.png"), (28, 111))
    label(d, (1320, 111), "New v05 / 1x", 17, MINT)
    canvas.paste(rgb(HERE / f"{stem}_1x.png"), (1320, 151))
    label(d, (1320, 394), "Old v04 / 1x", 17, MINT)
    old_name = {"storage": "v02_storage_boxes", "sold": "v03_sold_tag",
                "permit": "v04_permit_clipboard"}[name]
    canvas.paste(rgb(PRIOR / f"staff_lavatory_{old_name}_63c_1x.png"), (1320, 432))
    label(d, (1320, 685), "Grounded boxes", 15)
    label(d, (1320, 715), "Consistent scale", 15)
    label(d, (1320, 745), "No baked assistant", 15)
    label(d, (1320, 775), "Review only", 15)
    label(d, (28, 985), "1x: 314x206 opaque RGB / exact nearest 4x: 1256x824 / shared <=64c palette", 16, GOLD)
    label(d, (28, 1022), "Generated source edits retain minor per-state pixel drift; final selection needs native-grid cleanup.", 16)
    canvas.save(HERE / f"{stem}_1x_4x_review.png")


def main():
    preview_states()
    comparison()
    for name in SOURCES:
        zoom_review(name)


if __name__ == "__main__":
    main()
