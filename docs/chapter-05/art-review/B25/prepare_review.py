#!/usr/bin/env python3
"""Build reproducible B25 fatality-vignette design previews and QA sheets.

These are image-source-derived review candidates, not hand-pixeled masters.
Gameplay death popup shows exact nearest-neighbor 2x, not inspection 4x.
"""

from pathlib import Path
import argparse

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
NATIVE = (314, 206)
GAME = (628, 412)
ZOOM = (1256, 824)
SLUGS = (
    "squeaky_clean", "read_only", "clear_the_deck",
    "bycatch", "under_cover", "padded_for_your_protection",
)
REVISIONS = {"clear_the_deck": 2, "bycatch": 2}
LABELS = (
    "SQUEAKY CLEAN", "READ ONLY", "CLEAR THE DECK",
    "BYCATCH", "UNDER COVER", "PADDED FOR YOUR PROTECTION",
)
INK = "#f3e7d7"
MINT = "#a2ddc4"
BG = "#101e27"
FONT_REGULAR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def save_checked(image: Image.Image, dest: Path):
    if dest.exists():
        existing = Image.open(dest).convert("RGB")
        assert image.size == existing.size and image.tobytes() == existing.tobytes(), dest
    else:
        image.save(dest, optimize=True)


def native_source(slug: str) -> Image.Image:
    revision = REVISIONS.get(slug, 1)
    source = Image.open(HERE / f"{slug}_source_v{revision:02d}.png").convert("RGB")
    # A true native-grid review uses a one-time nearest reduction and a fixed
    # palette with explicitly disabled dithering (no Floyd-Steinberg pattern).
    raw = source.resize(NATIVE, Image.Resampling.NEAREST)
    image = raw.quantize(colors=34, method=Image.Quantize.MEDIANCUT,
                         dither=Image.Dither.NONE).convert("RGB")
    colors = len(image.getcolors(1000000) or [])
    assert 15 <= colors <= 34, (slug, colors)
    return image


def native_reference(path: Path) -> Image.Image:
    im = Image.open(path)
    assert im.size == NATIVE and im.mode == "RGB", (path, im.size, im.mode)
    return im


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--b08-dir", type=Path, required=True)
    parser.add_argument("--b11-dir", type=Path, required=True)
    parser.add_argument("--b23-dir", type=Path, required=True)
    args = parser.parse_args()

    regular = ImageFont.truetype(FONT_REGULAR, 15)
    bold = ImageFont.truetype(FONT_BOLD, 23)
    natives = []
    doubles = []
    for slug, label in zip(SLUGS, LABELS):
        native = native_source(slug)
        rev = REVISIONS.get(slug, 1)
        double = native.resize(GAME, Image.Resampling.NEAREST)
        quadruple = native.resize(ZOOM, Image.Resampling.NEAREST)
        save_checked(native, HERE / f"{slug}_vignette_design_v{rev:02d}_314x206.png")
        save_checked(double, HERE / f"{slug}_vignette_design_v{rev:02d}_2x.png")
        save_checked(quadruple, HERE / f"{slug}_vignette_design_v{rev:02d}_4x.png")
        assert double.tobytes() == native.resize(GAME, Image.Resampling.NEAREST).tobytes()
        assert quadruple.tobytes() == native.resize(ZOOM, Image.Resampling.NEAREST).tobytes()
        natives.append(native)
        doubles.append(double)

        sheet = Image.new("RGB", (1690, 975), BG)
        d = ImageDraw.Draw(sheet)
        d.text((25, 20), f"B25 / {label} / FATALITY VIGNETTE", font=bold, fill=INK)
        d.text((25, 91), "TRUE NATIVE 314x206", font=regular, fill=MINT)
        d.text((405, 91), "1256x824 EXACT 4X / PIXEL INSPECTION ONLY", font=regular, fill=MINT)
        sheet.paste(native, (25, 135))
        sheet.paste(quadruple, (405, 135))
        save_checked(sheet, HERE / f"{slug}_native_and_exact4x_review_v{rev:02d}.png")

    native_sheet = Image.new("RGB", (1052, 665), BG)
    d = ImageDraw.Draw(native_sheet)
    d.text((25, 20), "B25 / SIX MISSING FATALITIES / TRUE 314x206", font=bold, fill=INK)
    d.text((25, 57), "SOURCE-DERIVED DESIGN CANDIDATES / APPROVAL NEEDED / NO UI", font=regular, fill=MINT)
    for i, (label, native) in enumerate(zip(LABELS, natives)):
        col, row = i % 3, i // 3
        x, y = 24 + col * 344, 118 + row * 268
        d.text((x, y - 27), label, font=regular, fill=MINT)
        native_sheet.paste(native, (x, y))
    save_checked(native_sheet, HERE / "b25_all_six_fatalities_true_native_review_v02.png")

    gameplay = Image.new("RGB", (1964, 1110), BG)
    d = ImageDraw.Draw(gameplay)
    d.text((25, 20), "B25 / SIX FATALITIES / ACTUAL GAMEPLAY 2X", font=bold, fill=INK)
    d.text((25, 58), "628x412 EACH / EXACT NEAREST-NEIGHBOR / NO UI BAKED IN", font=regular, fill=MINT)
    for i, (label, double) in enumerate(zip(LABELS, doubles)):
        col, row = i % 3, i // 3
        x, y = 24 + col * 646, 113 + row * 503
        d.text((x, y - 27), label, font=regular, fill=MINT)
        gameplay.paste(double, (x, y))
    save_checked(gameplay, HERE / "b25_all_six_actual_gameplay_2x_review_v02.png")

    approved = [
        ("B08 / BIN", native_reference(args.b08_dir / "nothing_to_hide_vignette_design_v03_314x206.png")),
        ("B11 / FENCE", native_reference(args.b11_dir / "perimeter_complete_design_v03_314x206.png")),
        ("B11 / FOAM", native_reference(args.b11_dir / "please_remain_dispersed_design_v01_314x206.png")),
        ("B23 / OFF TARGET", native_reference(args.b23_dir / "off_target_vignette_design_v01_314x206.png")),
    ]
    comparison = Image.new("RGB", (1735, 675), BG)
    d = ImageDraw.Draw(comparison)
    d.text((24, 17), "B25 SIX NEW / APPROVED CH5 FATALITY COMPARISON / TRUE NATIVE 1X", font=bold, fill=INK)
    all_images = list(zip(LABELS, natives)) + approved
    for i, (label, pic) in enumerate(all_images):
        col, row = i % 5, i // 5
        x, y = 25 + col * 340, 124 + row * 278
        d.text((x, y - 27), label, font=regular, fill=MINT)
        comparison.paste(pic, (x, y))
    save_checked(comparison, HERE / "b25_vs_approved_ch5_deaths_true_native_review_v02.png")
    for slug, native in zip(SLUGS, natives):
        assert native.mode == "RGB" and native.size == NATIVE
        print(f"PASS {slug}: RGB {NATIVE[0]}x{NATIVE[1]}, "
              f"{len(native.getcolors(1000000) or [])} colors, exact 2x/4x")


if __name__ == "__main__":
    main()
