#!/usr/bin/env python3
"""Build B11 native-resolution death-vignette candidates and review sheets."""

from pathlib import Path
import argparse

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SIZE = (314, 206)
ZOOM = (1256, 824)
COLORS = 40
VIGNETTES = (
    ("perimeter_complete", "PERIMETER COMPLETE"),
    ("please_remain_dispersed", "PLEASE REMAIN DISPERSED"),
)
BG, INK, MINT = "#101d27", "#f4e7d2", "#a1ddc0"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
NORMAL = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def save_new(im: Image.Image, path: Path) -> None:
    """Keep each generated version immutable and reproducible."""
    if path.exists():
        previous = Image.open(path).convert("RGB")
        assert previous.size == im.size and previous.tobytes() == im.tobytes(), path
    else:
        im.save(path, optimize=True)


def checked_native(path: Path) -> Image.Image:
    im = Image.open(path)
    assert im.mode == "RGB" and im.size == SIZE, (path, im.mode, im.size)
    return im


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--b08-dir", type=Path, required=True)
    args = parser.parse_args()
    title = ImageFont.truetype(BOLD, 25)
    label = ImageFont.truetype(NORMAL, 16)
    small = ImageFont.truetype(NORMAL, 14)
    active = []

    for stem, name in VIGNETTES:
        source = Image.open(HERE / f"{stem}_source_v01.png").convert("RGB")
        sample = source.resize(SIZE, Image.Resampling.NEAREST)
        im = sample.quantize(colors=COLORS, method=Image.Quantize.MEDIANCUT,
                             dither=Image.Dither.NONE).convert("RGB")
        native_path = HERE / f"{stem}_design_v01_314x206.png"
        save_new(im, native_path)
        assert checked_native(native_path).tobytes() == im.tobytes()
        assert len(im.getcolors(100000) or []) <= COLORS
        enlarged = im.resize(ZOOM, Image.Resampling.NEAREST)
        save_new(enlarged, HERE / f"{stem}_design_v01_4x.png")
        assert Image.open(HERE / f"{stem}_design_v01_4x.png").convert("RGB").tobytes() == enlarged.tobytes()

        sheet = Image.new("RGB", (1712, 996), BG)
        d = ImageDraw.Draw(sheet)
        d.text((30, 21), f"B11 / {name} / FATALITY VIGNETTE / NATIVE + EXACT 4X",
               font=title, fill=INK)
        d.text((30, 96), "TRUE 314x206", font=label, fill=MINT)
        d.text((405, 96), "1256x824 NEAREST-NEIGHBOR", font=label, fill=MINT)
        sheet.paste(im, (30, 134))
        sheet.paste(enlarged, (405, 134))
        save_new(sheet, HERE / f"{stem}_v01_1x_4x_review.png")
        active.append((f"B11 / {name}", im))
        print(f"PASS {stem}: native RGB {SIZE}, <= {COLORS} colors, exact nearest-neighbor 4x")

    precedents = active + [
        ("APPROVED B08 / NOTHING TO HIDE", checked_native(args.b08_dir / "nothing_to_hide_vignette_design_v01_314x206.png")),
        ("SELECTED CH4 / PRESSED", checked_native(ROOT / "assets/selected/art/deaths/pressed_and_steamed.png")),
        ("SELECTED CH4 / FOLDED", checked_native(ROOT / "assets/selected/art/deaths/folded_for_convenience.png")),
    ]
    width = 32 + len(precedents) * (SIZE[0] + 26)
    sheet = Image.new("RGB", (width, 340), BG)
    d = ImageDraw.Draw(sheet)
    d.text((32, 20), "B11 / TWO DEATH VIGNETTES VS APPROVED B08 + SELECTED CH4 / NATIVE 1X", font=title, fill=INK)
    for i, (name, im) in enumerate(precedents):
        x = 32 + i * (SIZE[0] + 26)
        d.text((x, 76), name, font=small, fill=MINT)
        sheet.paste(im, (x, 106))
    save_new(sheet, HERE / "b11_death_vignettes_vs_b08_ch4_native.png")


if __name__ == "__main__":
    main()
