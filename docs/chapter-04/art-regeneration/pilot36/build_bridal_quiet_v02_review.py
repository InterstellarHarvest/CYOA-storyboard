#!/usr/bin/env python3
"""Regenerate the owner-reviewed Bridal Dressing Room v02 scene at game grid."""

from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SOURCE = HERE / "bridal_dressing_quiet_source_v02.png"
OLD = ROOT / "assets/selected/art/scenes/grand_bellevue/bridal_dressing_room.png"
V01 = HERE.parent / "pilot19/bridal_dressing_room_v01_64c_1x.png"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/maintenance_exit.png"
CH2B = ROOT / "assets/selected/art/scenes/biology_park/authorization_archive.png"
CH5 = HERE.parent / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
CH4 = HERE.parent / "pilot35/public_corridor_quiet_v02_64c_1x.png"
OLD_SHA = "f2718d729a28138a88cf51b6ef3c511bdf6d7de0d500654d975b1ab0249bdf49"
SIZE, FOUR = (314, 206), (1256, 824)
BG, WHITE, GOLD, MINT = (17, 32, 39), (236, 231, 219), (221, 182, 123), (159, 206, 192)


def rgb(path):
    with Image.open(path) as im:
        return im.convert("RGB")


def label(draw, point, value, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(point, value, font=font, fill=color)


def build():
    assert sha256(OLD.read_bytes()).hexdigest() == OLD_SHA
    assert rgb(SOURCE).width >= 1000 and rgb(SOURCE).height >= 700
    for ref in (OLD, V01, CH2, CH2B, CH5, CH4):
        assert rgb(ref).size == SIZE, ref
    sampled = rgb(SOURCE).resize(SIZE, Image.Resampling.NEAREST)
    for colors in (48, 64):
        image = sampled.quantize(colors=colors, method=Image.Quantize.MEDIANCUT,
                                 dither=Image.Dither.NONE).convert("RGB")
        stem = f"bridal_dressing_quiet_v02_{colors}c"
        assert image.size == SIZE and len(image.getcolors(65536)) <= colors
        image.save(HERE / f"{stem}_1x.png")
        four = image.resize(FOUR, Image.Resampling.NEAREST)
        four.save(HERE / f"{stem}_exact4x.png")
        assert four.size == FOUR
        print(stem, len(image.getcolors(65536)), "colors / 314x206 / exact 4x")

    overview = Image.new("RGB", (1418, 704), BG)
    draw = ImageDraw.Draw(overview)
    label(draw, (22, 17), "CH4 BRIDAL DRESSING ROOM / QUIETER REDRAW v02", 23)
    label(draw, (22, 57), "Owner-reviewed: narrow-waist gown, rack and locked smart bathroom door preserved", 16, MINT)
    rows = [
        [("v01 / BEFORE", V01), ("v02 / 48C", HERE / "bridal_dressing_quiet_v02_48c_1x.png"),
         ("v02 / 64C", HERE / "bridal_dressing_quiet_v02_64c_1x.png"), ("CH4 / SELECTED", OLD)],
        [("CH2 / MAINT. EXIT", CH2), ("CH2 / AUTHORIZATION", CH2B),
         ("CH5 B10 / APPROVED", CH5), ("CH4 / QUIET CORRIDOR", CH4)],
    ]
    for ri, row in enumerate(rows):
        y_label, y_img = (112, 141) if ri == 0 else (395, 424)
        for ci, (title, path) in enumerate(row):
            x = 24 + 347 * ci
            label(draw, (x, y_label), title, 14, GOLD)
            overview.paste(rgb(path), (x, y_img))
    label(draw, (24, 669), "True 314x206 tiles / original selected master unchanged", 14, MINT)
    overview.save(HERE / "bridal_dressing_quiet_v02_ch2_ch5_1x_comparison.png")

    zoom = Image.new("RGB", (1620, 1040), BG)
    draw = ImageDraw.Draw(zoom)
    label(draw, (20, 18), "CH4 BRIDAL DRESSING ROOM / v02 64C / EXACT 4x", 22)
    label(draw, (20, 52), "Empty gown on wheeled rack, locked bathroom door and brass console", 16, MINT)
    zoom.paste(rgb(HERE / "bridal_dressing_quiet_v02_64c_exact4x.png"), (20, 86))
    label(draw, (1305, 88), "NEW / 1x", 16, MINT)
    zoom.paste(rgb(HERE / "bridal_dressing_quiet_v02_64c_1x.png"), (1305, 119))
    label(draw, (1305, 370), "BEFORE / 1x", 16, GOLD)
    zoom.paste(rgb(V01), (1305, 400))
    label(draw, (20, 947), "Connected ivory fabric clusters, uncluttered room surfaces, no baked NPCs.", 16)
    label(draw, (20, 977), "Review sample derived from generated source; not hand-painted native-grid art.", 15, GOLD)
    zoom.save(HERE / "bridal_dressing_quiet_v02_64c_1x_exact4x_review.png")


if __name__ == "__main__":
    build()
