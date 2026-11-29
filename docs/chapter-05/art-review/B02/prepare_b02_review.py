#!/usr/bin/env python3
"""Prepare native-size B02 design references and exact nearest-neighbor review.

ImageGen sources are high-resolution *design sketches*, not independently
authored native pixel-art masters. Do not select these files as final art.
"""

from __future__ import annotations

from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SOURCES = {
    "pavilion_lawn": HERE / "pavilion_lawn_source_sketch_v01.webp",
    "brick_restroom_front": HERE / "brick_restroom_front_source_sketch_v01.webp",
}
CH2 = ROOT / "assets/selected/art/scenes/biology_park"
NATIVE = (314, 206)
UP = (1256, 824)


def f(size: int, bold=False):
    style = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{style}", size)


def label(draw, position, txt, size=22, color="#a9bdbe", bold=False):
    draw.text(position, txt, font=f(size, bold), fill=color)


def make_native_references():
    for scene, src in SOURCES.items():
        original = Image.open(src).convert("RGB")
        # Preserve full composition; generated 1547×1016 aspect is 0.1% from
        # game ratio, a negligible source-design squeeze, not production art.
        sample = original.resize(NATIVE, Image.Resampling.LANCZOS)
        reduced = sample.quantize(colors=64, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert("RGB")
        native = HERE / f"{scene}_design_v01_314x206.png"
        four = HERE / f"{scene}_design_v01_4x.png"
        reduced.save(native, optimize=True)
        reduced.resize(UP, Image.Resampling.NEAREST).save(four, optimize=True)
        # The bundled WebP is a high-res design sketch, sufficient to reproduce
        # these explicitly nonfinal reference PNGs without external files.
        assert Image.open(native).size == NATIVE
        assert Image.open(four).size == UP
        assert Image.open(four).tobytes() == reduced.resize(UP, Image.Resampling.NEAREST).tobytes()
        print(scene, "64 colors", sha256(native.read_bytes()).hexdigest())


def paste(canvas, path, at, size):
    im = Image.open(path).convert("RGB")
    assert im.size == size, (path, im.size)
    canvas.paste(im, at)
    ImageDraw.Draw(canvas).rectangle((at[0] - 1, at[1] - 1, at[0] + size[0], at[1] + size[1]), outline="#a7bdac")


def make_review_sheet():
    canvas = Image.new("RGB", (2720, 2070), "#111c26")
    d = ImageDraw.Draw(canvas)
    for rect in [(38, 157, 2680, 590), (38, 614, 2680, 1540), (38, 1564, 2680, 2022)]:
        d.rounded_rectangle(rect, radius=15, fill="#1e2d39")
    label(d, (65, 29), "OUT OF ORDER / CHAPTER 05 / B02", 45, "#f5e5c9", True)
    label(d, (65, 99), "TWO NEW DESIGN REFERENCES  •  NOT FINAL NATIVE ART  •  UNSELECTED", 23, "#e5b68a", True)
    scenes = ["pavilion_lawn", "brick_restroom_front"]
    display = ["A / PAVILION LAWN", "B / BRICK RESTROOM FRONT"]
    cols = [75, 1388]
    for x, scene, name in zip(cols, scenes, display):
        label(d, (x, 178), name, 31, "#f5e5c9", True)
        label(d, (x, 233), "GAME SIZE   314 × 206  •  TRUE 1×", 21, "#8edbb8", True)
        paste(canvas, HERE / f"{scene}_design_v01_314x206.png", (x, 272), NATIVE)
        label(d, (x + 365, 295), "64-color source-derived", 22)
        label(d, (x + 365, 336), "design reference only", 22)
        label(d, (x + 365, 381), "Native drawing pass pending", 20, "#e5b68a")
        label(d, (x, 633), name + "  /  EXACT 4×", 30, "#8edbb8", True)
        label(d, (x, 675), "1256 × 824   •   nearest-neighbor   •   no smoothing", 20)
        paste(canvas, HERE / f"{scene}_design_v01_4x.png", (x, 716), UP)
    label(d, (75, 1586), "APPROVED CHAPTER 2   /   ORIGINAL NATIVE ART FOR CRAFTSMANSHIP COMPARISON", 25, "#f5e5c9", True)
    paste(canvas, CH2 / "spore_garden.png", (75, 1650), NATIVE)
    paste(canvas, CH2 / "formal_entrance.png", (414, 1650), NATIVE)
    paste(canvas, CH2 / "moving_forest.png", (753, 1650), NATIVE)
    label(d, (1130, 1652), "B02 unchanged-scene reuse", 25, "#8edbb8", True)
    label(d, (1130, 1701), "Pavilion → stand + cabinet descriptions", 22)
    label(d, (1130, 1750), "Restroom front → inside transition narration", 22)
    label(d, (1130, 1799), "No dynamic people, shutter state or moving machinery", 20)
    label(d, (75, 1910), "Honest provenance: high-res AI source → Lanczos native reference → 64-color reduction. These are NOT final crafted native pixels.", 21)
    label(d, (75, 1954), "Compare style and layout; the native-pixel reconstruction stage comes after design approval.", 21, "#e5b68a")
    path = HERE / "b02_v01_native_1x_4x_ch2_review_sheet.png"
    canvas.save(path, optimize=True)
    print(path, canvas.size)


def make_equal_scale_ch2_sheet():
    canvas = Image.new("RGB", (2720, 1985), "#111c26")
    d = ImageDraw.Draw(canvas)
    label(d, (66, 25), "OUT OF ORDER / CH05 B02 / CHAPTER 2 STYLE CHECK", 42, "#f5e5c9", True)
    label(d, (66, 91), "ALL FOUR IMAGES: source native 314 × 206, shown at exact 4× nearest-neighbor, no filtering", 22)
    pairs = [
        ("pavilion_lawn", "PAVILION LAWN · NEW DESIGN", "spore_garden.png", "CH2 SPORE GARDEN · SELECTED"),
        ("brick_restroom_front", "BRICK RESTROOM · NEW DESIGN", "formal_entrance.png", "CH2 FORMAL ENTRANCE · SELECTED"),
    ]
    for row, (ours, ours_label, old, old_label) in enumerate(pairs):
        top = 154 + row * 903
        d.rounded_rectangle((39, top, 2680, top + 875), radius=15, fill="#1e2d39")
        label(d, (75, top + 17), ours_label, 27, "#e3b68a", True)
        label(d, (1388, top + 17), old_label, 27, "#8edbb8", True)
        paste(canvas, HERE / f"{ours}_design_v01_4x.png", (75, top + 48), UP)
        selected = Image.open(CH2 / old).convert("RGB")
        assert selected.size == NATIVE
        canvas.paste(selected.resize(UP, Image.Resampling.NEAREST), (1388, top + 48))
    label(d, (75, 1952), "New images are source-reduced layout concepts, not equivalent native-pixel craftsmanship or approved production assets.", 19, "#e3b68a")
    dest = HERE / "b02_v01_equal_4x_ch2_style_compare.png"
    canvas.save(dest, optimize=True)
    print(dest, canvas.size)


if __name__ == "__main__":
    make_native_references()
    make_review_sheet()
    make_equal_scale_ch2_sheet()
