#!/usr/bin/env python3
"""Service Alley v05 — legible native lettering on the source perspective plaque."""

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent / "pilot14"))
from build_service_alley_review import FONT  # noqa: E402

SOURCE = HERE / "service_alley_pneumatic_source_v05.png"
PRIOR = HERE.parent / "pilot43/service_alley_pneumatic_v04_40c_sign_1x.png"
CH5 = HERE.parent / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/maintenance_exit.png"
SIZE = (314, 206)
ZOOM = (1256, 824)
BG, WHITE, MINT, GOLD = (17, 32, 39), (238, 232, 222), (158, 207, 190), (224, 180, 112)


def rgb(path):
    with Image.open(path) as im:
        return im.convert("RGB")


def nearest(palette, wanted):
    return min(palette, key=lambda c: sum((c[i] - wanted[i]) ** 2 for i in range(3)))


def pixel_text(pen, word, top, color, width=30):
    """Proportional 3x5 bitmap font, including a narrow I.

    Unlike the earlier 3px no-gap font, every glyph still has breathing room.
    Two slender I's make VISITORS exactly 27 native pixels wide.
    """
    glyphs = []
    for letter in word:
        if letter == "I":
            glyphs.append(("1", "1", "1", "1", "1"))
        else:
            glyphs.append(FONT[letter])
    total = sum(len(g[0]) for g in glyphs) + len(glyphs) - 1
    assert total <= width - 2, (word, total)
    x = (width - total) // 2
    for glyph in glyphs:
        for yy, row in enumerate(glyph):
            for xx, bit in enumerate(row):
                if bit == "1":
                    pen.point((x + xx, top + yy), fill=color)
        x += len(glyph[0]) + 1


def native_wall_sign(blank):
    result = blank.copy()
    palette = {rgb_color for _, rgb_color in blank.getcolors(65536)}
    cream = nearest(palette, (237, 225, 179))
    brass = nearest(palette, (186, 142, 82))

    # Keep the source's real brass-framed, subtly trapezoidal wall plaque.
    # Letter strokes must be square on the actual native raster: projecting
    # individual 3x5 glyphs made strokes disappear and shortened the words.
    sign = Image.new("RGBA", (30, 33), (0, 0, 0, 0))
    pen = ImageDraw.Draw(sign)
    pen.line((11, 4, 18, 4), fill=brass)
    pixel_text(pen, "STAFF", 8, cream)
    pixel_text(pen, "AND", 16, cream)
    pixel_text(pen, "VISITORS", 24, cream)
    result.paste(sign, (282, 80), sign)
    assert set(result.get_flattened_data()) <= palette
    return result


def save_pair(scene, stem):
    assert scene.size == SIZE and scene.mode == "RGB"
    scene.save(HERE / f"{stem}_1x.png")
    scene.resize(ZOOM, Image.Resampling.NEAREST).save(HERE / f"{stem}_exact4x.png")
    print(stem, len(scene.getcolors(65536)), "colors / native 314x206 / exact 4x")


def label(pen, xy, value, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    pen.text(xy, value, font=font, fill=color)


def build():
    original = rgb(SOURCE)
    assert original.size == (1547, 1016)
    base = original.resize(SIZE, Image.Resampling.NEAREST)
    for n in (40, 48):
        blank = base.quantize(colors=n, method=Image.Quantize.MEDIANCUT,
                              dither=Image.Dither.NONE).convert("RGB")
        save_pair(native_wall_sign(blank), f"service_alley_pneumatic_v05_{n}c_sign")

    current = HERE / "service_alley_pneumatic_v05_40c_sign_1x.png"
    review = Image.new("RGB", (1620, 1040), BG)
    pen = ImageDraw.Draw(review)
    label(pen, (20, 18), "CH4 SERVICE ALLEY / v05 / PERSPECTIVE SIGN CLEANUP", 22)
    label(pen, (20, 52), "Source wall plaque preserved; proportional native lettering; pneumatic tube unchanged", 16, MINT)
    review.paste(rgb(HERE / "service_alley_pneumatic_v05_40c_sign_exact4x.png"), (20, 86))
    label(pen, (1305, 88), "NEW / 1x", 16, MINT)
    review.paste(rgb(current), (1305, 119))
    label(pen, (1305, 370), "PRIOR / 1x", 16, GOLD)
    review.paste(rgb(PRIOR), (1305, 400))
    label(pen, (20, 947), "314x206; 40 colors; no dithering; 4x nearest-neighbor.", 16)
    label(pen, (20, 978), "Review candidate; no canonical, narrative, or selected-art changes.", 15, GOLD)
    review.save(HERE / "service_alley_pneumatic_v05_40c_1x_exact4x_review.png")

    sheet = Image.new("RGB", (1418, 358), BG)
    pen = ImageDraw.Draw(sheet)
    label(pen, (24, 16), "v05 SIGN / VIEWED AT NATIVE 1x AGAINST PRIOR + APPROVED REFS", 19)
    for i, (heading, path) in enumerate((("v04 / PRIOR", PRIOR), ("v05 / NEW", current),
                                        ("CH2 / SELECTED", CH2), ("CH5 / APPROVED", CH5))):
        x = 24 + 347 * i
        label(pen, (x, 72), heading, 15, GOLD if i == 0 else MINT)
        sheet.paste(rgb(path), (x, 101))
    sheet.save(HERE / "service_alley_pneumatic_v05_1x_comparison.png")


if __name__ == "__main__":
    build()
