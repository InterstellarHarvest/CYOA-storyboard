#!/usr/bin/env python3
"""Chapter 5 B07 source-derived 1x/4x and continuity review package.

The art comes from high-resolution ImageGen compositions downsampled at one
fixed 314x206 grid with no dithering, not independently native-painted art.
Preserve any native review candidate already on disk byte-exact on rerun.
"""

from pathlib import Path
import hashlib
import subprocess

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
CH2 = HERE.parents[3] / "assets/selected/art/scenes/biology_park"
BG, CREAM, TEAL, LIGHT = "#101d27", "#f4e7d2", "#a1ddc0", "#b3c4c6"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REGULAR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
OUTSIDE = HERE / "ref_b06_boathouse_far_bank_v03_314x206.png"
SCENES = (
    ("BOATHOUSE STORAGE", "boathouse_storage", "sorting_conveyor.png"),
    ("OVER-WATER RESTROOM", "boathouse_restroom", "conveniences_bureau.png"),
)
ACTIVE = {"boathouse_storage": "v03", "boathouse_restroom": "v03",
          "boathouse_restroom_aftermath": "v02"}
VERSIONS = (
    ("boathouse_storage", "v01", 40),
    ("boathouse_storage", "v02", 30),
    ("boathouse_storage", "v03", 32),
    ("boathouse_restroom", "v01", 40),
    ("boathouse_restroom", "v02", 30),
    ("boathouse_restroom", "v03", 32),
    ("boathouse_restroom_aftermath", "v01", 30),
    ("boathouse_restroom_aftermath", "v02", 32),
)


def native(stem: str, version: str | None = None) -> Path:
    v = version or ACTIVE[stem]
    return HERE / f"{stem}_design_{v}_314x206.png"


def read(path: Path, dimensions=(314, 206)) -> Image.Image:
    im = Image.open(path)
    assert im.size == dimensions, (path, im.size)
    assert im.mode == "RGB", (path, im.mode)
    return im


def prepare() -> None:
    assert hashlib.sha256(OUTSIDE.read_bytes()).hexdigest() == (
        "cd5c666ebf882c56b6513915f496844649cca69c1ff96a986ff4e784ac00e422"
    )
    for stem, version, colors in VERSIONS:
        n = native(stem, version)
        if not n.exists():
            subprocess.run(
                ["convert", str(HERE / f"{stem}_source_{version}.png"),
                 "-filter", "point", "-resize", "314x206!", "-dither", "None",
                 "-colors", str(colors), "-type", "TrueColor", "-depth", "8",
                 "-define", "png:color-type=2", str(n)], check=True,
            )
        im = read(n)
        assert len(im.getcolors(100000) or []) <= colors, n
        zoom = HERE / f"{stem}_design_{version}_4x.png"
        if not zoom.exists():
            im.resize((1256, 824), Image.Resampling.NEAREST).save(zoom, optimize=True)
        assert read(zoom, (1256, 824)).tobytes() == im.resize(
            (1256, 824), Image.Resampling.NEAREST
        ).tobytes()


def compact() -> None:
    out = Image.new("RGB", (1080, 628), BG)
    d = ImageDraw.Draw(out)
    d.text((33, 19), "CHAPTER 5 / B07 / BOATHOUSE INTERIORS",
           font=ImageFont.truetype(BOLD, 22), fill=CREAM)
    for x, label in ((33, "REVISED B07 / 32 COLORS"), (383, "B06 / SAME BOATHOUSE"),
                     (733, "CH2 SELECTED / 64")):
        d.text((x, 67), label, font=ImageFont.truetype(REGULAR, 14), fill=TEAL)
    for i, (title, stem, ch2) in enumerate(SCENES):
        y = 122 + i * 238
        d.text((33, y-27), title, font=ImageFont.truetype(BOLD, 17), fill=CREAM)
        for x, path in zip((33, 383, 733), (native(stem), OUTSIDE, CH2 / ch2)):
            out.paste(read(path), (x, y))
            d.rectangle((x-1, y-1, x+314, y+206), outline="#59737c")
    d.text((33, 598), "Exact 314×206 previews; these are unselected source-derived design candidates.",
           font=ImageFont.truetype(REGULAR, 14), fill=LIGHT)
    out.save(HERE / "b07_compact_native_b06_ch2_comparison.png", optimize=True)


def fourx_ch2() -> None:
    out = Image.new("RGB", (2636, 1850), BG)
    d = ImageDraw.Draw(out)
    d.text((42, 18), "B07 / EXACT 4× / CHAPTER 2 CRAFT CHECK",
           font=ImageFont.truetype(BOLD, 35), fill=CREAM)
    for i, (title, stem, ch2) in enumerate(SCENES):
        y = 102 + 900 * i
        d.text((42, y-32), f"{title} / B07 DESIGN",
               font=ImageFont.truetype(BOLD, 23), fill=TEAL)
        d.text((1342, y-32), "CHAPTER 2 / SELECTED",
               font=ImageFont.truetype(BOLD, 23), fill=TEAL)
        for x, im in ((42, read(native(stem))), (1342, read(CH2 / ch2))):
            out.paste(im.resize((1256, 824), Image.Resampling.NEAREST), (x, y))
    out.save(HERE / "b07_exact_4x_vs_ch2.png", optimize=True)


def scene_sheets() -> None:
    sheet_scenes = [(title, stem) for title, stem, _ in SCENES]
    sheet_scenes.append(("TOILET COLLAPSE / AFTERMATH", "boathouse_restroom_aftermath"))
    for title, stem in sheet_scenes:
        out = Image.new("RGB", (1710, 982), BG)
        d = ImageDraw.Draw(out)
        d.text((30, 20), f"B07 / {title} / NATIVE + EXACT 4×",
               font=ImageFont.truetype(BOLD, 30), fill=CREAM)
        d.text((30, 95), "TRUE 314×206", font=ImageFont.truetype(REGULAR, 22), fill=TEAL)
        d.text((405, 95), "1256×824 NEAREST-NEIGHBOR",
               font=ImageFont.truetype(REGULAR, 22), fill=TEAL)
        im = read(native(stem))
        out.paste(im, (30, 135))
        out.paste(im.resize((1256, 824), Image.Resampling.NEAREST), (405, 135))
        out.save(HERE / f"{stem}_1x_4x_review.png", optimize=True)


def continuity() -> None:
    out = Image.new("RGB", (1080, 324), BG)
    d = ImageDraw.Draw(out)
    d.text((30, 18), "B06 → B07 / FAR BANK → STORAGE → FRAGILE RESTROOM",
           font=ImageFont.truetype(BOLD, 23), fill=CREAM)
    for x, label, path in (
        (30, "B06 / LAKESIDE ARRIVAL", OUTSIDE),
        (381, "B07 / INSIDE THE BOATHOUSE", native("boathouse_storage")),
        (732, "B07 / RESTROOM BEFORE COLLAPSE", native("boathouse_restroom")),
    ):
        d.text((x, 80), label, font=ImageFont.truetype(BOLD, 15), fill=TEAL)
        out.paste(read(path), (x, 111))
    out.save(HERE / "b07_boathouse_continuity_triptych.png", optimize=True)


def texture_revision() -> None:
    out = Image.new("RGB", (1431, 628), BG)
    d = ImageDraw.Draw(out)
    d.text((33, 19), "B07 / BUSY TEXTURE → CLEANER PALETTE",
           font=ImageFont.truetype(BOLD, 22), fill=CREAM)
    for x, label in ((33, "V01 / 40 / BUSY"), (383, "V02 / 30 / TOO FLAT"),
                     (733, "V03 / 32 / BALANCED"), (1083, "CH2 SELECTED / 64")):
        d.text((x, 67), label, font=ImageFont.truetype(REGULAR, 14), fill=TEAL)
    for i, (title, stem, ch2) in enumerate(SCENES):
        y = 122 + i * 238
        d.text((33, y-27), title, font=ImageFont.truetype(BOLD, 17), fill=CREAM)
        for x, path in zip((33, 383, 733, 1083),
                           (native(stem, "v01"), native(stem, "v02"),
                            native(stem, "v03"), CH2 / ch2)):
            out.paste(read(path), (x, y))
            d.rectangle((x-1, y-1, x+314, y+206), outline="#59737c")
    d.text((33, 598), "All B07 versions are source-derived; the 32-color v03 is the proposed active review candidate.",
           font=ImageFont.truetype(REGULAR, 14), fill=LIGHT)
    out.save(HERE / "b07_texture_revision_native_comparison.png", optimize=True)


def restroom_payoff() -> None:
    out = Image.new("RGB", (730, 340), BG)
    d = ImageDraw.Draw(out)
    d.text((30, 18), "B07 / TOILET COLLAPSE / TWO DISTINCT FRAMES",
           font=ImageFont.truetype(BOLD, 21), fill=CREAM)
    for x, label, stem in (
        (30, "BEFORE / ONE INTACT TOILET", "boathouse_restroom"),
        (381, "AFTER / BOW + FLOOR HOLE", "boathouse_restroom_aftermath"),
    ):
        d.text((x, 72), label, font=ImageFont.truetype(BOLD, 14), fill=TEAL)
        out.paste(read(native(stem)), (x, 101))
    out.save(HERE / "b07_restroom_before_aftermath_native.png", optimize=True)


def four_stage_continuity() -> None:
    out = Image.new("RGB", (1431, 322), BG)
    d = ImageDraw.Draw(out)
    d.text((30, 18), "B06 → B07 / EXTERIOR → STORAGE → INTACT → AFTERMATH",
           font=ImageFont.truetype(BOLD, 23), fill=CREAM)
    for x, label, path in (
        (30, "B06 / FAR BANK", OUTSIDE),
        (381, "B07 / STORAGE", native("boathouse_storage")),
        (732, "B07 / RESTROOM INTACT", native("boathouse_restroom")),
        (1083, "B07 / COLLAPSE RESULT", native("boathouse_restroom_aftermath")),
    ):
        d.text((x, 80), label, font=ImageFont.truetype(BOLD, 15), fill=TEAL)
        out.paste(read(path), (x, 111))
    out.save(HERE / "b07_four_stage_continuity.png", optimize=True)


if __name__ == "__main__":
    prepare()
    compact()
    fourx_ch2()
    scene_sheets()
    continuity()
    texture_revision()
    restroom_payoff()
    four_stage_continuity()
