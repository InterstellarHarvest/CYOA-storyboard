#!/usr/bin/env python3
"""B06 source-derived, 40-color design reviews and exact 4x QA.

Rich source artwork and image-edited corrections were made with ImageGen.
This is only a no-dither reduction/preview pipeline, NOT native-grid authorship.
Owner-reviewed PNGs already present are preserved byte-exact on rerun.
"""

from pathlib import Path
import subprocess

from PIL import Image, ImageDraw, ImageFont
from make_localized_revisions import make as make_localized_revisions
from make_native_sign_v03 import make as make_native_sign_v03


HERE = Path(__file__).resolve().parent
CH2 = HERE.parents[3] / "assets/selected/art/scenes/biology_park"
BG, CREAM, TEAL, LIGHT = "#101d27", "#f4e7d2", "#a1ddc0", "#b3c4c6"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REGULAR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
VERSIONS = (
    ("boat_onboard", "v01", "boat_onboard_corrected_source.png"),
    ("boat_onboard", "v02", "boat_onboard_final_source.png"),
    ("boat_onboard", "v03", "boat_onboard_bird_source_v03.png"),
    ("boathouse_far_bank", "v01", "boathouse_far_bank_corrected_source.png"),
    ("boathouse_far_bank", "v02", "boathouse_signs_source_v02.png"),
    ("boathouse_far_bank", "v03", "boathouse_signs_source_v03.png"),
)
ACTIVE = (
    ("ONBOARD SECURITY BOAT", "boat_onboard", "v03", "ref_b05_park_map_v01_314x206.png", "tour_tram.png"),
    ("FAR-BANK BOATHOUSE", "boathouse_far_bank", "v03", "ref_b05_lake_landing_v02_314x206.png", "formal_entrance.png"),
)
LOCALIZED = {("boat_onboard", "v03"), ("boathouse_far_bank", "v02"), ("boathouse_far_bank", "v03")}


def name(stem: str, version: str) -> str:
    return f"{stem}_design_{version}"


def native(stem: str, version: str) -> Path:
    return HERE / f"{name(stem, version)}_314x206.png"


def read(path: Path, dimensions=(314, 206)) -> Image.Image:
    opened = Image.open(path)
    assert opened.size == dimensions, (path, opened.size)
    return opened.convert("RGB")


def prepare() -> None:
    make_localized_revisions()
    make_native_sign_v03()
    for stem, version, source in VERSIONS:
        small = native(stem, version)
        zoom = HERE / f"{name(stem, version)}_4x.png"
        if not small.exists():
            assert (stem, version) not in LOCALIZED, f"missing localized candidate: {small}"
            subprocess.run(["convert", str(HERE / source), "-filter", "point", "-resize", "314x206!",
                            "-dither", "None", "-colors", "40", "-type", "TrueColor", "-depth", "8",
                            "-define", "png:color-type=2", str(small)], check=True)
        if not zoom.exists():
            subprocess.run(["convert", str(small), "-filter", "point", "-resize", "400%",
                            "-define", "png:color-type=2", str(zoom)], check=True)
        im = read(small)
        assert Image.open(small).mode == "RGB", small
        assert len(im.getcolors(100000) or []) <= 40
        assert read(zoom, (1256, 824)).tobytes() == im.resize((1256, 824), Image.Resampling.NEAREST).tobytes()


def native_compare() -> None:
    out = Image.new("RGB", (1080, 628), BG)
    d = ImageDraw.Draw(out)
    title = ImageFont.truetype(BOLD, 22)
    strong = ImageFont.truetype(BOLD, 17)
    normal = ImageFont.truetype(REGULAR, 14)
    d.text((33, 19), "CHAPTER 5 / B06 / SECURITY BOAT + FAR BANK", font=title, fill=CREAM)
    for x, label in ((33, "NEW B06 / 40 COLORS"), (383, "APPROVED B05 DIRECTION"), (733, "CH2 SELECTED / 64")):
        d.text((x, 67), label, font=normal, fill=TEAL)
    for i, (label, stem, version, b05, ch2) in enumerate(ACTIVE):
        y = 122 + i * 238
        d.text((33, y-27), label, font=strong, fill=CREAM)
        for x, path in zip((33, 383, 733), (native(stem, version), HERE / b05, CH2 / ch2)):
            out.paste(read(path), (x, y))
            d.rectangle((x-1, y-1, x+314, y+206), outline="#59737c")
    d.text((33, 598), "Exact 314×206 RGB native-format previews, not selected or independently hand-authored final pixel art.", font=normal, fill=LIGHT)
    out.save(HERE / "b06_compact_native_b05_ch2_comparison.png", optimize=True)


def fourx_ch2() -> None:
    out = Image.new("RGB", (2636, 1850), BG)
    d = ImageDraw.Draw(out)
    heading = ImageFont.truetype(BOLD, 35)
    labels = ImageFont.truetype(BOLD, 23)
    d.text((42, 18), "B06 / EXACT 4× / CHAPTER 2 CRAFT CHECK", font=heading, fill=CREAM)
    for i, (label, stem, version, _, ch2) in enumerate(ACTIVE):
        y = 102 + 900*i
        d.text((42, y-32), f"{label} / B06 DESIGN", font=labels, fill=TEAL)
        d.text((1342, y-32), "CHAPTER 2 / SELECTED", font=labels, fill=TEAL)
        for x, im in ((42, read(native(stem, version))), (1342, read(CH2 / ch2))):
            out.paste(im.resize((1256, 824), Image.Resampling.NEAREST), (x, y))
    out.save(HERE / "b06_exact_4x_vs_ch2.png", optimize=True)


def scene_sheets() -> None:
    for label, stem, version, _, _ in ACTIVE:
        out = Image.new("RGB", (1710, 982), BG)
        d = ImageDraw.Draw(out)
        heading = ImageFont.truetype(BOLD, 30)
        normal = ImageFont.truetype(REGULAR, 22)
        d.text((30, 20), f"B06 / {label} / NATIVE + EXACT 4×", font=heading, fill=CREAM)
        d.text((30, 95), "TRUE 314×206", font=normal, fill=TEAL)
        d.text((405, 95), "1256×824 NEAREST-NEIGHBOR", font=normal, fill=TEAL)
        im = read(native(stem, version))
        out.paste(im, (30, 135))
        out.paste(im.resize((1256, 824), Image.Resampling.NEAREST), (405, 135))
        out.save(HERE / f"{stem}_1x_4x_review.png", optimize=True)


def continuity() -> None:
    out = Image.new("RGB", (1080, 324), BG)
    d = ImageDraw.Draw(out)
    heading = ImageFont.truetype(BOLD, 23)
    labels = ImageFont.truetype(BOLD, 15)
    d.text((30, 18), "B05 → B06 / ONE LAKE, ONE BOAT, SAME FAR-BANK BOATHOUSE", font=heading, fill=CREAM)
    for x, label, path in (
        (30, "B05 / NEAR-SHORE LANDING", HERE / "ref_b05_lake_landing_v02_314x206.png"),
        (381, "B06 / ONBOARD AFTER DEPARTURE", native("boat_onboard", "v03")),
        (732, "B06 / ARRIVAL AT FAR BANK", native("boathouse_far_bank", "v03")),
    ):
        d.text((x, 80), label, font=labels, fill=TEAL)
        out.paste(read(path), (x, 111))
    out.save(HERE / "b06_b05_lake_continuity_triptych.png", optimize=True)


def bird_correction() -> None:
    out = Image.new("RGB", (920, 728), BG)
    d = ImageDraw.Draw(out)
    heading = ImageFont.truetype(BOLD, 27)
    labels = ImageFont.truetype(BOLD, 17)
    note = ImageFont.truetype(REGULAR, 16)
    d.text((35, 18), "B06 / BIRD ON BOW / SIZE CORRECTION", font=heading, fill=CREAM)
    for x, label, version in ((35, "V02 / BEFORE", "v02"), (470, "V03 / BIRD ENLARGED", "v03")):
        im = read(native("boat_onboard", version))
        d.text((x, 68), label, font=labels, fill=TEAL)
        out.paste(im, (x, 99))
        detail = im.crop((143, 101, 180, 132)).resize((370, 310), Image.Resampling.NEAREST)
        d.text((x, 325), "BOW / PIXEL-EXACT 10×", font=note, fill=TEAL)
        out.paste(detail, (x, 359))
    out.save(HERE / "boat_bird_v02_v03_comparison.png", optimize=True)


def sign_correction() -> None:
    out = Image.new("RGB", (920, 660), BG)
    d = ImageDraw.Draw(out)
    heading = ImageFont.truetype(BOLD, 27)
    labels = ImageFont.truetype(BOLD, 17)
    note = ImageFont.truetype(REGULAR, 16)
    d.text((35, 18), "B06 / BOATHOUSE / LETTERING + WC SIGN", font=heading, fill=CREAM)
    for x, label, version in ((35, "V01 / BEFORE", "v01"), (470, "V02 / CLEANER SIGNS", "v02")):
        im = read(native("boathouse_far_bank", version))
        d.text((x, 68), label, font=labels, fill=TEAL)
        out.paste(im, (x, 99))
        detail = im.crop((144, 43, 238, 105)).resize((376, 248), Image.Resampling.NEAREST)
        d.text((x, 324), "LETTERING + WC / EXACT 4×", font=note, fill=TEAL)
        out.paste(detail, (x, 358))
    out.save(HERE / "boathouse_signs_v01_v02_comparison.png", optimize=True)


def sign_revision() -> None:
    out = Image.new("RGB", (1305, 672), BG)
    d = ImageDraw.Draw(out)
    heading = ImageFont.truetype(BOLD, 27)
    labels = ImageFont.truetype(BOLD, 17)
    note = ImageFont.truetype(REGULAR, 16)
    d.text((35, 18), "B06 / SIGNS / THREE NATIVE-GRID REVIEW VERSIONS", font=heading, fill=CREAM)
    for x, label, version in (
        (35, "V01 / INITIAL", "v01"),
        (452, "V02 / TOO BLOCKY", "v02"),
        (869, "V03 / REFINED", "v03"),
    ):
        im = read(native("boathouse_far_bank", version))
        d.text((x, 68), label, font=labels, fill=TEAL)
        out.paste(im, (x, 99))
        detail = im.crop((144, 43, 238, 105)).resize((376, 248), Image.Resampling.NEAREST)
        d.text((x, 324), "SIGN DETAIL / EXACT 4×", font=note, fill=TEAL)
        out.paste(detail, (x, 358))
    out.save(HERE / "boathouse_signs_v01_v02_v03_comparison.png", optimize=True)


if __name__ == "__main__":
    prepare()
    native_compare()
    fourx_ch2()
    scene_sheets()
    continuity()
    bird_correction()
    sign_correction()
    sign_revision()
