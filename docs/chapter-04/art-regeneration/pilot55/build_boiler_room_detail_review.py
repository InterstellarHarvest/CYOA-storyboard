#!/usr/bin/env python3
"""Pilot 55: review-only sampled Boiler Room detail experiment.

Do not promote these generated-source derivatives into selected game assets.
"""

from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
ORIGINAL = ROOT / "assets/selected/art/scenes/grand_bellevue/boiler_room.png"
PRIOR = HERE.parent / "pilot30/boiler_room_rebuild_v02_48c_1x.png"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/lower_irrigation.png"
CH5 = HERE.parent / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
SOURCE = HERE / "boiler_room_craft_detail_source_v03.png"
SELECTED_SHA256 = "c4441ea36243bf1b6161359b4d5d3956b70e612a293bd144f7fef107e29e121c"
SIZE = (314, 206)
ZOOM = (1256, 824)
BG = (16, 29, 35)
GOLD = (210, 180, 119)
WHITE = (235, 237, 231)
MINT = (147, 204, 181)


def rgb(path):
    with Image.open(path) as im:
        return im.convert("RGB")


def label(draw, xy, words, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(xy, words, font=font, fill=color)


def verify_inputs():
    assert sha256(ORIGINAL.read_bytes()).hexdigest() == SELECTED_SHA256
    for reference in (ORIGINAL, PRIOR, CH2, CH5):
        with Image.open(reference) as im:
            assert im.size == SIZE and im.mode == "RGB", reference
    with Image.open(SOURCE) as im:
        assert im.mode == "RGB" and im.width >= 1000 and im.height >= 700


def build():
    verify_inputs()
    sampled = rgb(SOURCE).resize(SIZE, Image.Resampling.NEAREST)
    for n in (48, 64):
        base = HERE / f"boiler_room_detail_v03_{n}c"
        frame = sampled.quantize(colors=n, method=Image.Quantize.MEDIANCUT,
                                 dither=Image.Dither.NONE).convert("RGB")
        assert frame.mode == "RGB" and frame.size == SIZE
        assert len(frame.getcolors(65536)) <= n
        frame.save(f"{base}_1x.png")
        enlarged = frame.resize(ZOOM, Image.Resampling.NEAREST)
        enlarged.save(f"{base}_exact4x.png")
        assert enlarged.resize(SIZE, Image.Resampling.NEAREST).tobytes() == frame.tobytes()
        detail(base.name)
    comparison()


def comparison():
    canvas = Image.new("RGB", (1406, 680), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (20, 17), "CH4 / BOILER ROOM DETAIL TEST / REVIEW ONLY", 23)
    label(d, (20, 55), "Pilot 30 style direction retained; v03 is unselected", 16, MINT)
    row1 = [
        ("SELECTED ORIGINAL", ORIGINAL),
        ("P30 / v02 / 48c", PRIOR),
        ("P55 / v03 / 48c", HERE / "boiler_room_detail_v03_48c_1x.png"),
        ("CH2 / SELECTED", CH2),
    ]
    row2 = [
        ("CH5 B10 / APPROVED", CH5),
        ("P30 / LIKED DIRECTION", PRIOR),
        ("P55 / v03 / 64c", HERE / "boiler_room_detail_v03_64c_1x.png"),
        ("P55 / v03 / 48c", HERE / "boiler_room_detail_v03_48c_1x.png"),
    ]
    for y, items in ((112, row1), (386, row2)):
        for i, (caption, path) in enumerate(items):
            x = 24 + 346 * i
            label(d, (x, y), caption, 13, GOLD)
            canvas.paste(rgb(path), (x, y + 27))
    label(d, (24, 645), "Actual 314x206 | source-derived preview | NO canonical/registry/story changes", 15, MINT)
    canvas.save(HERE / "boiler_room_detail_v03_ch2_ch5_1x_comparison.png")


def detail(stem):
    canvas = Image.new("RGB", (1620, 1040), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (20, 18), f"CH4 BOILER ROOM / {stem} / UNSELECTED EXACT 4x", 21)
    canvas.paste(rgb(HERE / f"{stem}_exact4x.png"), (20, 76))
    label(d, (1305, 82), "Candidate at true 1x", 15, MINT)
    canvas.paste(rgb(HERE / f"{stem}_1x.png"), (1305, 112))
    label(d, (1305, 361), "Pilot 30 v02 / 1x", 15, GOLD)
    canvas.paste(rgb(PRIOR), (1305, 391))
    label(d, (20, 944), "Review: door mesh, chain, forearm, feet and perspective at the logical pixel grid.", 16)
    label(d, (20, 980), "Generated-source refinement; not independently native-painted or owner-selected.", 15, GOLD)
    canvas.save(HERE / f"{stem}_1x_exact4x_review.png")


if __name__ == "__main__":
    build()
