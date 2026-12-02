#!/usr/bin/env python3
"""Render the Ballroom depth v05 generated source onto the game's true pixel grid."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SOURCE = HERE / "ballroom_depth_source_v05.png"
PREVIOUS_GIT = HERE.parent / "pilot11/ballroom_threshold_v03_sign_native_64c_1x.png"
BRIDAL = HERE.parent / "pilot36/bridal_dressing_quiet_v02_64c_1x.png"
CORRIDOR = HERE.parent / "pilot35/public_corridor_quiet_v02_64c_1x.png"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/maintenance_exit.png"
CH5 = HERE.parent / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
SIZE, FOUR = (314, 206), (1256, 824)
BG, WHITE, GOLD, MINT = (17, 32, 39), (238, 232, 222), (224, 180, 112), (158, 207, 190)


def rgb(path):
    with Image.open(path) as im:
        return im.convert("RGB")


def label(draw, xy, content, size=16, fill=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(xy, content, font=font, fill=fill)


def build():
    assert rgb(SOURCE).size == (1547, 1016), "This source preserves the 314:206 frame"
    for reference in (PREVIOUS_GIT, BRIDAL, CORRIDOR, CH2, CH5):
        assert rgb(reference).size == SIZE, reference
    nearest = rgb(SOURCE).resize(SIZE, Image.Resampling.NEAREST)
    for colors in (48, 64):
        scene = nearest.quantize(colors=colors, method=Image.Quantize.MEDIANCUT,
                                 dither=Image.Dither.NONE).convert("RGB")
        stem = f"ballroom_depth_v05_{colors}c"
        assert len(scene.getcolors(65536)) <= colors
        scene.save(HERE / f"{stem}_1x.png")
        up = scene.resize(FOUR, Image.Resampling.NEAREST)
        up.save(HERE / f"{stem}_exact4x.png")
        assert rgb(HERE / f"{stem}_exact4x.png").size == FOUR
        print(f"{stem}: {len(scene.getcolors(65536))} colors; 314x206; exact 4x")

    overview = Image.new("RGB", (1418, 704), BG)
    pen = ImageDraw.Draw(overview)
    label(pen, (22, 18), "CH4 BALLROOM / DEPTH-RESTORED v05", 22)
    label(pen, (22, 54), "Warm lamps, recessed arch, material shadows and floor tones / no added NPCs", 15, MINT)
    rows = [
        [("PILOT11 / v03", PREVIOUS_GIT), ("v05 / 48 COLORS", HERE / "ballroom_depth_v05_48c_1x.png"),
         ("v05 / 64 COLORS", HERE / "ballroom_depth_v05_64c_1x.png"), ("CH4 / BRIDAL APPROVED", BRIDAL)],
        [("CH2 / MAINT. EXIT", CH2), ("CH5 / APPROVED B10", CH5),
         ("CH4 / QUIET CORRIDOR", CORRIDOR), ("v05 / 64 COLORS", HERE / "ballroom_depth_v05_64c_1x.png")],
    ]
    for ri, row in enumerate(rows):
        y_caption, y_image = (112, 141) if ri == 0 else (394, 423)
        for ci, (heading, path) in enumerate(row):
            x = 24 + 347 * ci
            label(pen, (x, y_caption), heading, 14, GOLD)
            overview.paste(rgb(path), (x, y_image))
    label(pen, (24, 667), "Exact native grid / current selected assets unchanged", 14, MINT)
    overview.save(HERE / "ballroom_depth_v05_ch2_ch5_1x_comparison.png")

    review = Image.new("RGB", (1620, 1040), BG)
    pen = ImageDraw.Draw(review)
    label(pen, (20, 18), "CH4 BALLROOM / v05 / DEPTH AND LIGHTING / 64C", 22)
    label(pen, (20, 52), "Brass lit, arched recess shaded, foreground floor variation", 16, MINT)
    review.paste(rgb(HERE / "ballroom_depth_v05_64c_exact4x.png"), (20, 86))
    label(pen, (1305, 88), "NEW / 1x", 16, MINT)
    review.paste(rgb(HERE / "ballroom_depth_v05_64c_1x.png"), (1305, 119))
    label(pen, (1305, 370), "PILOT11 v03 / 1x", 16, GOLD)
    review.paste(rgb(PREVIOUS_GIT), (1305, 400))
    label(pen, (20, 947), "No smoothing or dithering; source-derived palette study, not hand-cleaned final pixel art.", 16)
    label(pen, (20, 978), "Awaiting owner approval; game scene registry unchanged.", 15, GOLD)
    review.save(HERE / "ballroom_depth_v05_64c_1x_exact4x_review.png")


if __name__ == "__main__":
    build()
