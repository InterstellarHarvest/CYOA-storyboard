#!/usr/bin/env python3
"""Recreate game-grid proofs from recovered, previously generated Ch4 sources.

This is an emergency repeatable reconstruction after a scratch environment
restart. Do not infer approval for a lost palette-specific later edit.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
SIZE, FOUR = (314, 206), (1256, 824)
BG, WHITE, GOLD, MINT = (17, 32, 39), (236, 231, 219), (221, 182, 123), (159, 206, 192)

SOURCES = [
    ("pilot33", "maintenance_rebuild_source_v02.png", "maintenance_recovered_v02"),
    ("pilot34", "service_stairs_quiet_rebuild_source_v02.png", "service_stairs_quiet_rebuild_v02"),
    ("pilot34", "service_stairs_scale_sign_source_v03.png", "service_stairs_scale_sign_v03"),
    ("pilot35", "public_corridor_quiet_rebuild_source_v02.png", "public_corridor_quiet_v02"),
    ("pilot35", "public_corridor_flood_matched_source_v02.png", "public_corridor_flood_v02"),
    ("pilot35", "public_corridor_flood_attendant_edge_source_v03.png", "public_corridor_flood_attendant_v03"),
]


def rgb(path):
    with Image.open(path) as im:
        return im.convert("RGB")


def label(draw, pos, value, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(pos, value, font=font, fill=color)


def render_one(folder, source, stem):
    base = HERE / folder
    raw = rgb(base / source)
    assert raw.width >= 1000 and raw.height >= 700, source
    sample = raw.resize(SIZE, Image.Resampling.NEAREST)
    for count in (48, 64):
        scene = sample.quantize(colors=count, method=Image.Quantize.MEDIANCUT,
                                dither=Image.Dither.NONE).convert("RGB")
        assert len(scene.getcolors(65536)) <= count
        name = f"{stem}_{count}c"
        scene.save(base / f"{name}_1x.png")
        nearest = scene.resize(FOUR, Image.Resampling.NEAREST)
        nearest.save(base / f"{name}_exact4x.png")
        assert nearest.size == FOUR
        print(folder, name, len(scene.getcolors(65536)), "colors")


def review_sheet(folder, stem, before, title, out):
    base = HERE / folder
    current = rgb(base / f"{stem}_64c_1x.png")
    reference = rgb(before)
    assert current.size == reference.size == SIZE
    canvas = Image.new("RGB", (1620, 1020), BG)
    draw = ImageDraw.Draw(canvas)
    label(draw, (20, 18), title, 22)
    label(draw, (20, 52), "Recovered source-derived 64-color sample; full exact nearest 4x", 15, MINT)
    canvas.paste(current.resize(FOUR, Image.Resampling.NEAREST), (20, 87))
    label(draw, (1305, 88), "RECOVERED / 1x", 16, MINT)
    canvas.paste(current, (1305, 120))
    label(draw, (1305, 376), "REFERENCE / 1x", 16, GOLD)
    canvas.paste(reference, (1305, 408))
    label(draw, (20, 945), "Master game assets remain unchanged; this sheet is a draft-review artifact.", 15, GOLD)
    canvas.save(base / out)


if __name__ == "__main__":
    for item in SOURCES:
        render_one(*item)
    review_sheet("pilot34", "service_stairs_scale_sign_v03",
                 HERE / "pilot34/service_stairs_quiet_rebuild_v02_64c_1x.png",
                 "CH4 SERVICE STAIRS / RECOVERED FOREMAN SCALE + LEFT SIGN",
                 "service_stairs_scale_sign_v03_64c_1x_exact4x_review.png")
    review_sheet("pilot35", "public_corridor_quiet_v02",
                 ROOT / "assets/selected/art/scenes/grand_bellevue/public_corridor.png",
                 "CH4 PUBLIC CORRIDOR / RECOVERED DRY BASE",
                 "public_corridor_quiet_v02_64c_1x_exact4x_review.png")
    review_sheet("pilot35", "public_corridor_flood_attendant_v03",
                 HERE / "pilot35/public_corridor_flood_v02_64c_1x.png",
                 "CH4 PUBLIC CORRIDOR / RECOVERED ATTENDANT EDGE FIX",
                 "public_corridor_flood_attendant_v03_64c_1x_exact4x_review.png")
