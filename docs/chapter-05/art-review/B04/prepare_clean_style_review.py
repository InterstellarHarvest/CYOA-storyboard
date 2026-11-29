#!/usr/bin/env python3
"""Regenerate the B04 low-speckle review assets and compact comparison.

ImageGen created the two cleaned-up lossless sources; only native-size conversion,
palette reduction, exact nearest-neighbor enlargement and contact-sheet layout
are automated here. These remain design references, not final native pixel art.
"""

from pathlib import Path
import subprocess

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
CH2 = HERE.parents[3] / "assets/selected/art/scenes/biology_park"
ROWS = [
    ("BEHIND THE STANDS", "behind_stands", "behind_stands_clean_v02", "moving_forest.png"),
    ("MECHANICAL DOG / SCALED", "demonstration_yard", "demonstration_yard_clean_scaled_v03", "spore_garden.png"),
]


def convert(source: Path, destination: Path, *args: str) -> None:
    subprocess.run(["convert", str(source), *args, str(destination)], check=True)


def prepare() -> None:
    for _, _, clean, _ in ROWS:
        native = HERE / f"{clean}_314x206.png"
        enlarged = HERE / f"{clean}_4x.png"
        convert(
            HERE / f"{clean}_lossless_source.webp",
            native,
            "-filter", "point", "-resize", "314x206!",
            "-dither", "None", "-colors", "40",
            "-type", "TrueColor", "-depth", "8",
        )
        convert(native, enlarged, "-filter", "point", "-resize", "400%")
        image = Image.open(native).convert("RGB")
        assert image.size == (314, 206)
        assert len(image.getcolors(100000) or []) == 40
        assert Image.open(enlarged).convert("RGB").tobytes() == image.resize((1256, 824), Image.Resampling.NEAREST).tobytes()


def sheet() -> None:
    canvas = Image.new("RGB", (1080, 612), "#111d25")
    draw = ImageDraw.Draw(canvas)
    bold = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    regular = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    fb = ImageFont.truetype(bold, 18)
    fs = ImageFont.truetype(regular, 15)
    ft = ImageFont.truetype(bold, 23)
    draw.text((36, 20), "CHAPTER 5 / B04 / LESS DITHER + CORRECT DOG SCALE", fill="#fae7d0", font=ft)
    xs = (36, 383, 730)
    column_headers = ("PREVIOUS / 64 COLORS", "CLEAN REVISION / 40", "CH2 SELECTED / 64")
    for col, title in enumerate(column_headers):
        draw.text((xs[col], 65), title, fill=("#f3b48b" if col == 0 else "#9fe2bf"), font=fs)
    for i, (label, old, clean, ch2) in enumerate(ROWS):
        y = 112 + i * 245
        draw.text((36, y-25), label, fill="#f6e6cb", font=fb)
        paths = [HERE / f"{old}_crisp_design_v01_314x206.png", HERE / f"{clean}_314x206.png", CH2 / ch2]
        for x, path in zip(xs, paths):
            art = Image.open(path).convert("RGB")
            assert art.size == (314, 206)
            canvas.paste(art, (x, y))
            draw.rectangle((x-1, y-1, x+314, y+206), outline="#6c8a8b")
    draw.text((36, 591), "Every panel is native 314x206. Exact 4x files provided separately. Style review, not final game selection.", fill="#a9bdc0", font=fs)
    canvas.save(HERE / "b04_clean_style_compact_1x_compare.png", optimize=True)


if __name__ == "__main__":
    prepare()
    sheet()
