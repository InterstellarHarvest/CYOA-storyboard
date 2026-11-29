#!/usr/bin/env python3
"""Reproduce Chapter 5 B05's source-derived design review, not final native art.

ImageGen supplied the two rich pixel-friendly source compositions. This script
does only image-format normalization, non-dither palette limiting, nearest-neighbor
display enlargement, and evidence-sheet assembly. Do not infer native-grid
hand-authorship or selection from the resulting dimensions.
"""

from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
CH2 = HERE.parents[3] / "assets/selected/art/scenes/biology_park"
ROWS = (
    ("PARK MAP", "park_map", "ref_b04_behind_stands_clean_v02_314x206.png", "conveniences_bureau.png"),
    ("LAKE LANDING", "lake_landing", "ref_b04_demonstration_yard_clean_scaled_v03_314x206.png", "moving_forest.png"),
)
BG = "#101d27"
CREAM = "#f3e8d4"
TEAL = "#a1ddc0"
LIGHT = "#afc1c3"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REGULAR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def art_path(stem: str) -> Path:
    version = "v02" if stem == "lake_landing" else "v01"
    return HERE / f"{stem}_clean_design_{version}_314x206.png"


def image(path: Path, dimensions=(314, 206)) -> Image.Image:
    opened = Image.open(path)
    assert opened.size == dimensions, (path, opened.size)
    return opened.convert("RGB")


def setup() -> None:
    for _, stem, _, _ in ROWS:
        src = HERE / f"{stem}_source.png"
        native = HERE / f"{stem}_clean_design_v01_314x206.png"
        enlarged = HERE / f"{stem}_clean_design_v01_4x.png"
        # Preserve the original owner-reviewed v01 file bytes on reruns.
        if not native.exists():
            subprocess.run(
                ["convert", str(src), "-filter", "point", "-resize", "314x206!",
                 "-dither", "None", "-colors", "40", "-type", "TrueColor",
                 "-depth", "8", "-define", "png:color-type=2", str(native)], check=True
            )
        if not enlarged.exists():
            subprocess.run(
                ["convert", str(native), "-filter", "point", "-resize", "400%",
                 "-define", "png:color-type=2", str(enlarged)], check=True
            )
        im = image(native)
        assert Image.open(native).mode == "RGB", native
        colors = im.getcolors(100000)
        assert colors is not None and len(colors) <= 40
        zoom = image(enlarged, (1256, 824))
        assert zoom.tobytes() == im.resize((1256, 824), Image.Resampling.NEAREST).tobytes()


def sign_cleanup() -> None:
    """Integrate the image-editing result only inside the sign; lock every other pixel."""
    original = HERE / "lake_landing_source.png"
    edited = HERE / "lake_landing_sign_edit_raw_v02.png"
    source_v02 = HERE / "lake_landing_sign_cleanup_source_v02.png"
    old_native = HERE / "lake_landing_clean_design_v01_314x206.png"
    new_native = art_path("lake_landing")
    new_4x = HERE / "lake_landing_clean_design_v02_4x.png"
    with TemporaryDirectory() as temp_dir:
        temp = Path(temp_dir)
        big_mask = temp / "sign_large_mask.png"
        big_layer = temp / "sign_large_layer.png"
        native_mask = temp / "sign_native_mask.png"
        remapped = temp / "sign_native_remap.png"
        native_layer = temp / "sign_native_layer.png"
        # Polygon encloses the wooden front panel only; dock, water and legs remain old bytes.
        subprocess.run(["convert", "-size", "1548x1016", "xc:black", "+antialias",
                        "-fill", "white", "-draw", "polygon 1230,652 1503,674 1465,907 1178,872",
                        str(big_mask)], check=True)
        subprocess.run(["convert", str(edited), str(big_mask), "-alpha", "off",
                        "-compose", "CopyOpacity", "-composite", str(big_layer)], check=True)
        subprocess.run(["convert", str(original), str(big_layer), "-compose", "Over",
                        "-composite", "-define", "png:color-type=2", str(source_v02)], check=True)
        # The v01 palette is the authority: no new colors and no global remapping.
        subprocess.run(["convert", str(source_v02), "-filter", "point", "-resize", "314x206!",
                        "-dither", "None", "-remap", str(old_native), "-type", "TrueColor",
                        "-depth", "8", "-define", "png:color-type=2", str(remapped)], check=True)
        subprocess.run(["convert", "-size", "314x206", "xc:black", "+antialias",
                        "-fill", "white", "-draw", "polygon 249,132 305,137 297,184 239,177",
                        str(native_mask)], check=True)
        subprocess.run(["convert", str(remapped), str(native_mask), "-alpha", "off",
                        "-compose", "CopyOpacity", "-composite", str(native_layer)], check=True)
        subprocess.run(["convert", str(old_native), str(native_layer), "-compose", "Over",
                        "-composite", "-define", "png:color-type=2", str(new_native)], check=True)
        subprocess.run(["convert", str(new_native), "-filter", "point", "-resize", "400%",
                        "-define", "png:color-type=2", str(new_4x)], check=True)
        old = image(old_native)
        new = image(new_native)
        mask = Image.open(native_mask).convert("L")
        changed = 0
        for y in range(206):
            for x in range(314):
                if mask.getpixel((x, y)) == 0:
                    assert old.getpixel((x, y)) == new.getpixel((x, y)), (x, y)
                elif old.getpixel((x, y)) != new.getpixel((x, y)):
                    changed += 1
        assert changed > 100, changed
        assert len(new.getcolors(100000) or []) <= 40
        assert Image.open(new_native).mode == "RGB"
        assert image(new_4x, (1256, 824)).tobytes() == new.resize((1256, 824), Image.Resampling.NEAREST).tobytes()


def sign_comparison() -> None:
    canvas = Image.new("RGB", (920, 726), BG)
    d = ImageDraw.Draw(canvas)
    heading = ImageFont.truetype(BOLD, 27)
    labels = ImageFont.truetype(BOLD, 18)
    notes = ImageFont.truetype(REGULAR, 16)
    d.text((34, 18), "B05 LAKE LANDING / TRY ME SIGN CLEANUP", font=heading, fill=CREAM)
    old = image(HERE / "lake_landing_clean_design_v01_314x206.png")
    new = image(art_path("lake_landing"))
    for x, label, im in ((35, "V01 / ORIGINAL", old), (470, "V02 / CLEANED", new)):
        d.text((x, 68), label, font=labels, fill=TEAL)
        canvas.paste(im, (x, 99))
        detail = im.crop((238, 132, 307, 188)).resize((414, 336), Image.Resampling.NEAREST)
        d.text((x, 323), "SIGN DETAIL / PIXEL-EXACT 6×", font=notes, fill=TEAL)
        canvas.paste(detail, (x, 356))
    d.text((35, 704), "Outside the sign, v02 native pixels are byte-identical to v01.", font=notes, fill=LIGHT)
    canvas.save(HERE / "lake_landing_sign_v01_v02_comparison.png", optimize=True)


def compact_sheet() -> None:
    canvas = Image.new("RGB", (1080, 628), BG)
    d = ImageDraw.Draw(canvas)
    heading = ImageFont.truetype(BOLD, 22)
    labels = ImageFont.truetype(BOLD, 17)
    notes = ImageFont.truetype(REGULAR, 14)
    d.text((32, 18), "CHAPTER 5 / B05 / MAP + LAKE LANDING", font=heading, fill=CREAM)
    headers = ((32, "NEW DESIGN / 40 COLORS"), (382, "CH5 CLEAN B04 / 40"), (732, "CH2 SELECTED / 64"))
    for x, name in headers:
        d.text((x, 66), name, font=notes, fill=TEAL)
    for i, (label, stem, b04, ch2) in enumerate(ROWS):
        y = 122 + 238 * i
        d.text((32, y-28), label, font=labels, fill=CREAM)
        sources = (art_path(stem), HERE / b04, CH2 / ch2)
        for x, path in zip((32, 382, 732), sources):
            im = image(path)
            canvas.paste(im, (x, y))
            d.rectangle((x - 1, y - 1, x + 314, y + 206), outline="#547078")
    d.text((32, 596), "All are true 314×206 RGB. B05 is design-reference art, not selected or hand-painted native masters.", font=notes, fill=LIGHT)
    canvas.save(HERE / "b05_compact_native_b04_ch2_comparison.png", optimize=True)


def fourx_sheet() -> None:
    canvas = Image.new("RGB", (2636, 1782), BG)
    d = ImageDraw.Draw(canvas)
    heading = ImageFont.truetype(BOLD, 36)
    labels = ImageFont.truetype(BOLD, 25)
    notes = ImageFont.truetype(REGULAR, 23)
    d.text((42, 19), "B05 / EXACT 4× / APPROVED CHAPTER 2 STYLE COMPARISON", font=heading, fill=CREAM)
    for i, (label, stem, _, ch2) in enumerate(ROWS):
        y = 102 + 844 * i
        d.text((42, y-33), f"{label} / B05 DESIGN", font=labels, fill=TEAL)
        d.text((1342, y-33), "CHAPTER 2 / SELECTED CANONICAL", font=labels, fill=TEAL)
        novel = image(art_path(stem)).resize((1256, 824), Image.Resampling.NEAREST)
        previous = image(CH2 / ch2).resize((1256, 824), Image.Resampling.NEAREST)
        canvas.paste(novel, (42, y))
        canvas.paste(previous, (1342, y))
    canvas.save(HERE / "b05_exact_4x_vs_ch2.png", optimize=True)


def single_scene_sheet() -> None:
    for label, stem, _, _ in ROWS:
        canvas = Image.new("RGB", (1710, 982), BG)
        d = ImageDraw.Draw(canvas)
        heading = ImageFont.truetype(BOLD, 31)
        notes = ImageFont.truetype(REGULAR, 23)
        d.text((30, 20), f"B05 / {label} / TRUE 1× + EXACT 4×", font=heading, fill=CREAM)
        d.text((30, 95), "NATIVE 314×206", font=notes, fill=TEAL)
        d.text((405, 95), "1256×824 / NEAREST-NEIGHBOR", font=notes, fill=TEAL)
        native = image(art_path(stem))
        canvas.paste(native, (30, 135))
        canvas.paste(native.resize((1256, 824), Image.Resampling.NEAREST), (405, 135))
        canvas.save(HERE / f"{stem}_1x_4x_review.png", optimize=True)


if __name__ == "__main__":
    setup()
    sign_cleanup()
    sign_comparison()
    compact_sheet()
    fourx_sheet()
    single_scene_sheet()
