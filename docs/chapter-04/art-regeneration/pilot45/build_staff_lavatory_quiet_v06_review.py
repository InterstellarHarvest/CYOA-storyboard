#!/usr/bin/env python3
"""Quiet Staff Lavatory v06 — three state exports with locked architecture.

Reconstructed from the original preserved generated sources and the approved
40-color construction parameters. Only the central prop zone changes between
states; surrounding walls and fittings stay pixel-identical.
"""

import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent / "pilot14"))
from build_service_alley_review import FONT as LETTERS  # noqa: E402

SOURCES = {
    "storage": HERE / "staff_lavatory_storage_quiet_source_v06.png",
    "sold": HERE / "staff_lavatory_sold_quiet_source_v06.png",
    "permit": HERE / "staff_lavatory_permit_quiet_source_v06b.png",
}
PRIOR = HERE.parent / "pilot16"
OLD = ROOT / "assets/selected/art/scenes/grand_bellevue/staff_lavatory.png"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/conveniences_bureau.png"
CH5 = HERE.parent / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
SIZE, ZOOM = (314, 206), (1256, 824)
BG, WHITE, GOLD, MINT = (17, 32, 39), (238, 232, 222), (224, 180, 112), (158, 207, 190)
NUMBERS = {
    "5": ("111", "100", "110", "001", "110"),
    "8": ("111", "101", "111", "101", "111"),
}


def rgb(path):
    with Image.open(path) as im:
        return im.convert("RGB")


def native(path):
    src = rgb(path)
    assert abs(src.width / src.height - SIZE[0] / SIZE[1]) < 0.006, (path, src.size)
    return src.resize(SIZE, Image.Resampling.NEAREST)


def label(draw, xy, value, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(xy, value, font=font, fill=color)


def nearest(palette, target):
    return min(palette, key=lambda c: sum((c[i] - target[i]) ** 2 for i in range(3)))


def pixel_letters(draw, word, x, y, color):
    for i, glyph in enumerate(word):
        matrix = LETTERS.get(glyph) or NUMBERS[glyph]
        for yy, row in enumerate(matrix):
            for xx, bit in enumerate(row):
                if bit == "1":
                    draw.point((x + 4 * i + xx, y + yy), fill=color)


def shared_palette(native_images, n):
    atlas = Image.new("RGB", (SIZE[0], SIZE[1] * len(native_images)))
    for i, im in enumerate(native_images.values()):
        atlas.paste(im, (0, SIZE[1] * i))
    # Save three slots for vivid red ink in the SOLD scene only. Without
    # localized application, copper-pipe highlights would also become red.
    reduced = atlas.quantize(colors=n - 3, method=Image.Quantize.MEDIANCUT,
                             dither=Image.Dither.NONE)
    raw = reduced.getpalette()
    base_colors = [tuple(raw[i * 3:i * 3 + 3]) for i in range(n - 3)]
    colors = base_colors + [base_colors[0]] * (256 - len(base_colors))
    palette = Image.new("P", (1, 1))
    palette.putpalette([v for color in colors for v in color])
    return palette


def lock_background(quantized):
    """Use the SOLD room as an unchanged architectural master."""
    master = quantized["sold"]
    scenes = {"sold": master.copy()}
    masks = {
        "storage": [(120, 109), (163, 109), (199, 122), (199, 184),
                    (120, 184)],
        "permit": [(134, 76), (183, 76), (188, 87), (188, 141),
                   (178, 153), (175, 169), (140, 169), (136, 154),
                   (130, 144), (130, 109)],
    }
    for name, points in masks.items():
        mask = Image.new("L", SIZE, 0)
        ImageDraw.Draw(mask).polygon(points, fill=255)
        candidate = master.copy()
        candidate.paste(quantized[name], (0, 0), mask)
        scenes[name] = candidate
        exterior = ImageChops.difference(master, candidate)
        exterior.paste((0, 0, 0), (0, 0, SIZE[0], SIZE[1]), mask)
        assert exterior.getbbox() is None
    return scenes


def native_ink(img, name, source):
    scene = img.copy()
    palette = {c for _, c in scene.getcolors(65536)}
    ink = nearest(palette, (112, 79, 53))
    muted = nearest(palette, (168, 124, 76))
    pen = ImageDraw.Draw(scene)
    if name == "storage":
        pen.rectangle((146, 142, 176, 153), outline=muted, width=1)
        pixel_letters(pen, "FAVORS", 150, 145, ink)
    elif name == "sold":
        reds = [(110, 37, 36), (190, 53, 47), (225, 91, 71)]
        for y in range(111, 142):
            for x in range(132, 187):
                color = source.getpixel((x, y))
                if color[0] > 110 and color[0] > color[1] * 1.8 and color[0] > color[2] * 1.6:
                    scene.putpixel((x, y), nearest(reds, color))
        pixel_letters(pen, "58", 174, 136, ink)
    assert len(scene.getcolors(65536)) <= len(palette) + (3 if name == "sold" else 0)
    return scene


def stem(name, colors):
    return f"staff_lavatory_quiet_v06_{name}_{colors}c"


def save_pair(scene, name, maximum):
    assert scene.size == SIZE and scene.mode == "RGB"
    count = len(scene.getcolors(65536))
    assert count <= maximum
    scene.save(HERE / f"{name}_1x.png")
    zoom = scene.resize(ZOOM, Image.Resampling.NEAREST)
    assert zoom.size == ZOOM
    zoom.save(HERE / f"{name}_exact4x.png")
    print(name, count, "colors / native 314x206 / exact 4x")


def review_state(name):
    prefix = stem(name, 40)
    canvas = Image.new("RGB", (1620, 1040), BG)
    pen = ImageDraw.Draw(canvas)
    label(pen, (20, 17), f"CH4 STAFF LAVATORY / {name.upper()} STATE / QUIET v06 40C", 22)
    label(pen, (20, 51), "Grounded boxes, clean dimensional fixtures; 314x206 native and exact nearest 4x", 15, MINT)
    canvas.paste(rgb(HERE / f"{prefix}_exact4x.png"), (20, 85))
    label(pen, (1305, 88), "NEW / 1x", 16, MINT)
    canvas.paste(rgb(HERE / f"{prefix}_1x.png"), (1305, 119))
    label(pen, (1305, 369), "PRIOR / 1x", 16, GOLD)
    canvas.paste(rgb(PRIOR / f"staff_lavatory_v05_{name}_integrated_64c_1x.png"), (1305, 400))
    label(pen, (20, 947), "40-color shared palette, no dithering, no baked-in assistant character.", 16)
    label(pen, (20, 979), "OWNER APPROVED / review branch; selected game art remains unchanged.", 15, GOLD)
    canvas.save(HERE / f"{prefix}_1x_exact4x_review.png")


def comparison():
    canvas = Image.new("RGB", (1418, 705), BG)
    pen = ImageDraw.Draw(canvas)
    label(pen, (22, 18), "CH4 STAFF LAVATORY / QUIETER THREE-STATE STUDY v06", 22)
    label(pen, (22, 54), "Shared 40-color palette; Chapter 5 style large forms; no assistant baked in", 15, MINT)
    first = [("OLD SELECTED", OLD)] + [(f"NEW / {n.upper()}", HERE / f"{stem(n,40)}_1x.png") for n in SOURCES]
    second = [("CH2 / SELECTED", CH2), ("CH5 / APPROVED B10", CH5),
              ("PRIOR / SOLD 64C", PRIOR / "staff_lavatory_v05_sold_integrated_64c_1x.png"),
              ("NEW / SOLD 48C", HERE / f"{stem('sold',48)}_1x.png")]
    for ri, row in enumerate((first, second)):
        y_text, y_image = (112, 141) if ri == 0 else (394, 423)
        for ci, (caption, path) in enumerate(row):
            x = 24 + 347 * ci
            label(pen, (x, y_text), caption, 14, GOLD)
            canvas.paste(rgb(path), (x, y_image))
    label(pen, (24, 667), "Shared architecture is pixel-identical outside the three-state prop masks.", 14, MINT)
    canvas.save(HERE / "staff_lavatory_quiet_v06_1x_ch2_ch5_comparison.png")


def build():
    originals = {name: native(path) for name, path in SOURCES.items()}
    for n in (40, 48):
        palette = shared_palette(originals, n)
        sampled = {name: im.quantize(palette=palette, dither=Image.Dither.NONE).convert("RGB")
                   for name, im in originals.items()}
        locked = lock_background(sampled)
        for name, im in originals.items():
            save_pair(native_ink(locked[name], name, im), stem(name, n), n)
    comparison()
    for name in SOURCES:
        review_state(name)


if __name__ == "__main__":
    build()
