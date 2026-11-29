#!/usr/bin/env python3
"""Equal-scale B01 versus previous-chapter art comparison contact sheet.

Every image is the unchanged 314×206 selected or review PNG, presented by
integer 4× nearest-neighbor scaling. Review evidence only, not a game asset.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
OUT = HERE / "b01_v06_chapter2_native_quality_compare_4x.png"
WIDTH, HEIGHT = 2720, 3060


def f(size: int, bold: bool = False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/" + name, size)


def text(draw, xy, words, size=24, color="#b1bec4", bold=False):
    draw.text(xy, words, font=f(size, bold), fill=color)


def fourfold(canvas, path, x, y):
    src = Image.open(path).convert("RGB")
    assert src.size == (314, 206), (path, src.size)
    zoom = src.resize((1256, 824), Image.Resampling.NEAREST)
    canvas.paste(zoom, (x, y))
    ImageDraw.Draw(canvas).rectangle((x - 1, y - 1, x + 1256, y + 824), outline="#a7bab8", width=1)


def main():
    canvas = Image.new("RGB", (WIDTH, HEIGHT), "#111c26")
    draw = ImageDraw.Draw(canvas)
    text(draw, (70, 28), "OUT OF ORDER  /  CH05 B01 — CHAPTER 2 STYLE CHECK", size=43, color="#efe3cb", bold=True)
    text(draw, (70, 95), "ALL FRAMES: original 314 × 206 rendered at exact 4× nearest-neighbor. Same scale in each column.", size=23)

    pairs = [
        (
            170,
            "CH5  PARK EDGE  ·  v06 native material pass",
            HERE / "park_edge_native_material_review_v06_314x206.png",
            "CH2  SPORE GARDEN  ·  approved",
            ROOT / "assets/selected/art/scenes/biology_park/spore_garden.png",
        ),
        (
            1110,
            "CH5  SECLUDED SHRUBS  ·  v06 native material pass",
            HERE / "secluded_shrubs_native_material_review_v06_314x206.png",
            "CH2  MOVING FOREST  ·  approved",
            ROOT / "assets/selected/art/scenes/biology_park/moving_forest.png",
        ),
        (
            2050,
            "CH2  JUNGLE JUNCTION  ·  approved",
            ROOT / "assets/selected/art/scenes/biology_park/jungle_junction.png",
            "CH2  FORMAL ENTRANCE  ·  approved",
            ROOT / "assets/selected/art/scenes/biology_park/formal_entrance.png",
        ),
    ]
    for y, name_a, path_a, name_b, path_b in pairs:
        draw.rounded_rectangle((40, y, WIDTH - 40, y + 906), radius=15, fill="#1e2d38")
        text(draw, (75, y + 17), name_a, size=29, color="#e6bc8f" if "native material pass" in name_a else "#96d0b7", bold=True)
        text(draw, (1388, y + 17), name_b, size=29, color="#96d0b7", bold=True)
        fourfold(canvas, path_a, 75, y + 70)
        fourfold(canvas, path_b, 1388, y + 70)

    text(draw, (75, 2990), "v06 includes a reproducible native material paintover; whole-scene independent authorship is not claimed.", size=21)
    text(draw, (75, 3022), "Review candidates remain UNSELECTED. All Chapter 2 reference PNGs are unchanged approved assets.", size=19)
    canvas.save(OUT, optimize=True)
    print(f"{OUT}: {WIDTH}×{HEIGHT} RGB")


if __name__ == "__main__":
    main()
