#!/usr/bin/env python3
"""Recreate Chapter 4 Loading Dock v02 review images at the native game grid."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SOURCE = HERE / "loading_dock_quiet_source_v02.png"
PREVIOUS = HERE.parent / "pilot12/loading_dock_v01_64c_1x.png"
OLD = ROOT / "assets/selected/art/scenes/grand_bellevue/loading_dock.png"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/maintenance_exit.png"
CH5 = HERE.parent / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
BALLROOM = HERE.parent / "pilot38/ballroom_depth_v05_64c_1x.png"
CORRIDOR = HERE.parent / "pilot35/public_corridor_quiet_v02_64c_1x.png"
SIZE, ZOOM = (314, 206), (1256, 824)
BG, WHITE, GOLD, MINT = (17, 32, 39), (238, 232, 222), (224, 180, 112), (158, 207, 190)


def rgb(path):
    with Image.open(path) as im:
        return im.convert("RGB")


def label(draw, xy, value, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(xy, value, font=font, fill=color)


def build():
    source_size = rgb(SOURCE).size
    assert min(source_size) >= 1000 and abs(source_size[0] / source_size[1] - SIZE[0] / SIZE[1]) < .01, "Unexpected imagegen aspect ratio"
    for reference in (PREVIOUS, OLD, CH2, CH5, BALLROOM, CORRIDOR):
        assert rgb(reference).size == SIZE, reference
    native = rgb(SOURCE).resize(SIZE, Image.Resampling.NEAREST)
    for colors in (48, 64):
        scene = native.quantize(colors=colors, method=Image.Quantize.MEDIANCUT,
                                dither=Image.Dither.NONE).convert("RGB")
        stem = f"loading_dock_quiet_v02_{colors}c"
        assert len(scene.getcolors(65536)) <= colors
        scene.save(HERE / f"{stem}_1x.png")
        up = scene.resize(ZOOM, Image.Resampling.NEAREST)
        assert up.size == ZOOM
        up.save(HERE / f"{stem}_exact4x.png")
        print(f"{stem}: {len(scene.getcolors(65536))} colors / {SIZE} / exact 4x")

    comparison = Image.new("RGB", (1418, 704), BG)
    pen = ImageDraw.Draw(comparison)
    label(pen, (22, 18), "CH4 LOADING DOCK / QUIET DEPTH REDRAW v02", 22)
    label(pen, (22, 54), "Two freight lifts, chandelier crate, stuck piano and separate exit; NPC-free", 15, MINT)
    rows = [
        [("BEFORE / v01 64C", PREVIOUS), ("NEW / 48C", HERE / "loading_dock_quiet_v02_48c_1x.png"),
         ("NEW / 64C", HERE / "loading_dock_quiet_v02_64c_1x.png"), ("SELECTED / OLD", OLD)],
        [("CH2 / MAINT. EXIT", CH2), ("CH5 / APPROVED B10", CH5),
         ("CH4 / BALLROOM APPROVED", BALLROOM), ("CH4 / QUIET CORRIDOR", CORRIDOR)],
    ]
    for i, row in enumerate(rows):
        y_label, y_image = (112, 141) if i == 0 else (394, 423)
        for j, (heading, path) in enumerate(row):
            x = 24 + 347 * j
            label(pen, (x, y_label), heading, 14, GOLD)
            comparison.paste(rgb(path), (x, y_image))
    label(pen, (24, 667), "Review candidate only / exact 314x206 / canonical art and narrative unchanged", 14, MINT)
    comparison.save(HERE / "loading_dock_quiet_v02_ch2_ch5_1x_comparison.png")

    review = Image.new("RGB", (1620, 1040), BG)
    pen = ImageDraw.Draw(review)
    label(pen, (20, 18), "CH4 LOADING DOCK / QUIET v02 / 64C / EXACT 4x", 22)
    label(pen, (20, 52), "Grounded wheeled piano, crane-suspended chandelier, lift and gate routes", 16, MINT)
    review.paste(rgb(HERE / "loading_dock_quiet_v02_64c_exact4x.png"), (20, 86))
    label(pen, (1305, 88), "NEW / 1x", 16, MINT)
    review.paste(rgb(HERE / "loading_dock_quiet_v02_64c_1x.png"), (1305, 119))
    label(pen, (1305, 370), "PRIOR v01 / 1x", 16, GOLD)
    review.paste(rgb(PREVIOUS), (1305, 400))
    label(pen, (20, 947), "Nearest reduction, palette capped at 64, zero dithering, pixel-accurate 4x.", 16)
    label(pen, (20, 978), "Generated-source study; still needs native-grid cleanup and owner approval.", 15, GOLD)
    review.save(HERE / "loading_dock_quiet_v02_64c_1x_exact4x_review.png")


if __name__ == "__main__":
    build()
