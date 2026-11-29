#!/usr/bin/env python3
"""B09 32-color source-derived design previews. NOT hand-authored native art."""

from pathlib import Path
import argparse

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SIZE = (314, 206)
ZOOM = (1256, 824)
SCENES = (
    ("property_return", "PROPERTY RETURN STATION"),
    ("later_park_paths", "THREE-WAY PARK JUNCTION"),
    ("closed_to_public_vignette", "CLOSED TO THE PUBLIC / DEATH VIGNETTE"),
)
BG, INK, MINT = "#101d27", "#f4e7d2", "#a1ddc0"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
NORMAL = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def source_native(path: Path) -> Image.Image:
    source = Image.open(path).convert("RGB")
    sampled = source.resize(SIZE, Image.Resampling.NEAREST)
    return sampled.quantize(colors=32, method=Image.Quantize.MEDIANCUT,
                            dither=Image.Dither.NONE).convert("RGB")


def native(path: Path) -> Image.Image:
    im = Image.open(path)
    assert im.mode == "RGB" and im.size == SIZE, (path, im.mode, im.size)
    assert len(im.getcolors(100000) or []) <= 32, path
    return im


def save_new(im: Image.Image, path: Path) -> None:
    if not path.exists():
        im.save(path, optimize=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--b08-dir", type=Path, default=None,
                        help="approved B08 review source directory, for comparisons")
    args = parser.parse_args()
    title = ImageFont.truetype(BOLD, 25)
    label = ImageFont.truetype(NORMAL, 16)
    small = ImageFont.truetype(NORMAL, 14)
    active = []

    for stem, name in SCENES:
        out = HERE / f"{stem}_design_v01_314x206.png"
        save_new(source_native(HERE / f"{stem}_source_v01.png"), out)
        im = native(out)
        exact = im.resize(ZOOM, Image.Resampling.NEAREST)
        zoom_path = HERE / f"{stem}_design_v01_4x.png"
        save_new(exact, zoom_path)
        assert Image.open(zoom_path).convert("RGB").tobytes() == exact.tobytes()
        sheet = HERE / f"{stem}_v01_1x_4x_review.png"
        if not sheet.exists():
            view = Image.new("RGB", (1712, 996), BG)
            d = ImageDraw.Draw(view)
            d.text((30, 21), f"B09 / {name} / NATIVE + EXACT 4X", font=title, fill=INK)
            d.text((30, 96), "TRUE 314x206", font=label, fill=MINT)
            d.text((405, 96), "1256x824 NEAREST-NEIGHBOR", font=label, fill=MINT)
            view.paste(im, (30, 134))
            view.paste(exact, (405, 134))
            save_new(view, sheet)
        active.append((name, im))

    ch2 = ROOT / "assets/selected/art/scenes/biology_park/conveniences_bureau.png"
    comparisons = active[:2]
    if args.b08_dir:
        comparisons += [
            ("APPROVED B08 / BIN", native(args.b08_dir / "bin_recess_design_v03_314x206.png")),
            ("APPROVED B08 / GATE", native(args.b08_dir / "internal_gate_design_v03_314x206.png")),
        ]
    comparisons.append(("SELECTED CH2 / CRAFT", Image.open(ch2).convert("RGB")))
    compact = HERE / "b09_native_vs_b08_ch2.png"
    if not compact.exists():
        width = 32 + len(comparisons) * (SIZE[0] + 26)
        sheet = Image.new("RGB", (width, 340), BG)
        d = ImageDraw.Draw(sheet)
        d.text((32, 20), "B09 / MAIN SCENE DETAIL AT NATIVE 1X", font=title, fill=INK)
        for i, (name, im) in enumerate(comparisons):
            x = 32 + i * (SIZE[0] + 26)
            d.text((x, 76), name, font=small, fill=MINT)
            sheet.paste(im, (x, 106))
        save_new(sheet, compact)

    deaths = [active[2]]
    if args.b08_dir:
        deaths.append(("APPROVED B08 / NOTHING TO HIDE", native(
            args.b08_dir / "nothing_to_hide_vignette_design_v01_314x206.png")))
    deaths += [
        ("SELECTED CH4 / PRESSED AND STEAMED", Image.open(
            ROOT / "assets/selected/art/deaths/pressed_and_steamed.png").convert("RGB")),
        ("SELECTED CH4 / FOLDED", Image.open(
            ROOT / "assets/selected/art/deaths/folded_for_convenience.png").convert("RGB")),
    ]
    death_sheet = HERE / "b09_death_vignette_vs_approved.png"
    if not death_sheet.exists():
        width = 32 + len(deaths) * (SIZE[0] + 26)
        view = Image.new("RGB", (width, 340), BG)
        d = ImageDraw.Draw(view)
        d.text((32, 20), "B09 / DEATH VIGNETTE / NATIVE 1X", font=title, fill=INK)
        for i, (name, im) in enumerate(deaths):
            x = 32 + i * (SIZE[0] + 26)
            d.text((x, 76), name, font=small, fill=MINT)
            view.paste(im, (x, 106))
        save_new(view, death_sheet)

    for stem, _ in SCENES:
        print(f"PASS {stem} — 314x206 RGB <=32 colors; exact 4x")


if __name__ == "__main__":
    main()
