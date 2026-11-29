#!/usr/bin/env python3
"""Prepare B14 native scene proofs using exact approved Ch5 color swatches.

Two new 314x206 RGB main scenes. V01-V03 record color-balancing pilots;
the proposed V04 uses the calibrated source image and a palette assembled
only from actual RGB pixels in three approved Chapter 5 scenes. No dithering.
"""

from pathlib import Path
import argparse

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SIZE = (314, 206)
ZOOM = (1256, 824)
BG, INK, MINT = "#101d27", "#f4e7d2", "#a1ddc0"
TITLE_FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
TEXT_FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SCENES = (
    ("keeper_hut", "KEEPER HUT", "B03 / POND"),
    ("runoff_channel_path", "RUNOFF CHANNEL PATH", "B09 / PROPERTY RETURN"),
)


def save_new(image: Image.Image, path: Path) -> None:
    if path.exists():
        old = Image.open(path)
        assert image.mode == old.mode and image.size == old.size and image.tobytes() == old.tobytes(), path
    else:
        image.save(path, optimize=True)


def load_native(path: Path) -> Image.Image:
    image = Image.open(path).convert("RGB")
    assert image.size == SIZE, (path, image.size)
    return image


def nearest_4x(native: Image.Image, path: Path) -> None:
    enlarged = native.resize(ZOOM, Image.Resampling.NEAREST)
    save_new(enlarged, path)
    actual = Image.open(path)
    assert actual.size == ZOOM and actual.mode == "RGB" and actual.tobytes() == enlarged.tobytes()


def palette_from_approved(b03: Image.Image, b07: Image.Image, b09: Image.Image) -> tuple[Image.Image, set[tuple[int, int, int]]]:
    """Exactly 40 real Ch5 reference RGB swatches; no invented palette colors."""
    sources = (b03, b07, b09)
    all_colors: set[tuple[int, int, int]] = set()
    for source in sources:
        all_colors.update(rgb for _, rgb in source.getcolors(1000000) or [])
    assert len(all_colors) >= 40

    sample = Image.new("RGB", (SIZE[0] * 2, SIZE[1] * 2))
    for point, source in zip(((0, 0), (314, 0), (0, 206), (314, 206)),
                             (b03, b07, b09, b03)):
        sample.paste(source, point)
    reduced = sample.quantize(colors=36, method=Image.Quantize.MEDIANCUT,
                              dither=Image.Dither.NONE)
    centers = [tuple(reduced.getpalette()[3*i:3*i+3]) for i in range(36)]

    def closest(c: tuple[int, int, int], candidates: set[tuple[int, int, int]]) -> tuple[int, int, int]:
        return min(candidates, key=lambda x: sum((a-b)**2 for a, b in zip(c, x)))

    # Important hue families are represented by their closest actual approved
    # scene pixels so yellows/sky/water do not disappear in common-color bins.
    anchors = ((215, 177, 32), (54, 161, 222), (30, 128, 165), (32, 78, 57))
    chosen: list[tuple[int, int, int]] = []
    for c in (*anchors, *centers):
        candidate = closest(c, all_colors - set(chosen))
        chosen.append(candidate)
    assert len(chosen) == 40 and len(set(chosen)) == 40
    colors = [value for rgb in chosen for value in rgb]
    palette = Image.new("P", (1, 1))
    # Pillow considers all 256 palette indices during nearest-color mapping.
    # Repeat an approved swatch in the unused slots; zero padding would
    # inadvertently introduce black, which is not necessarily in Ch5 art.
    padding = list(chosen[0]) * ((768 - len(colors)) // 3)
    palette.putpalette(colors + padding)
    return palette, set(chosen)


def line(draw: ImageDraw.ImageDraw, value: str, x: int, y: int, font=None) -> None:
    if font is None:
        font = ImageFont.truetype(TEXT_FONT, 16)
    draw.text((x, y), value, font=font, fill=MINT)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--b03-dir", type=Path, required=True)
    parser.add_argument("--b07-dir", type=Path, required=True)
    parser.add_argument("--b09-dir", type=Path, required=True)
    args = parser.parse_args()

    b03 = load_native(args.b03_dir / "keeper_pond_clean_v02_314x206.png")
    b07 = load_native(args.b07_dir / "boathouse_storage_design_v03_314x206.png")
    b09 = load_native(args.b09_dir / "property_return_design_v02_314x206.png")
    palette, reference_swatches = palette_from_approved(b03, b07, b09)
    title = ImageFont.truetype(TITLE_FONT, 25)
    label = ImageFont.truetype(TEXT_FONT, 15)
    active = []

    for key, name, reference in SCENES:
        # Original ImageGen design preserved for visual before/after only.
        source_v01 = Image.open(HERE / f"{key}_source_v01.png").convert("RGB")
        original = source_v01.resize(SIZE, Image.Resampling.NEAREST)
        original = original.quantize(colors=40, method=Image.Quantize.MEDIANCUT,
                                      dither=Image.Dither.NONE).convert("RGB")
        assert original.size == SIZE and len(original.getcolors(1000000) or []) <= 40
        save_new(original, HERE / f"{key}_design_v01_314x206.png")

        source_v02 = Image.open(HERE / f"{key}_source_v02.png").convert("RGB")
        prepared = source_v02.resize(SIZE, Image.Resampling.NEAREST)
        native = prepared.quantize(palette=palette, dither=Image.Dither.NONE).convert("RGB")
        actual_colors = set(rgb for _, rgb in native.getcolors(1000000) or [])
        assert native.mode == "RGB" and native.size == SIZE and len(actual_colors) <= 40
        assert actual_colors <= reference_swatches, key
        save_new(native, HERE / f"{key}_design_v02_314x206.png")
        nearest_4x(native, HERE / f"{key}_design_v02_4x.png")

        # Alternative: take the untouched original composition through the
        # same literal approved-Ch5 swatches. This keeps more of the bright
        # small accents while replacing all unapproved source colors.
        matched_original = source_v01.resize(SIZE, Image.Resampling.NEAREST)
        matched_original = matched_original.quantize(palette=palette,
            dither=Image.Dither.NONE).convert("RGB")
        assert set(rgb for _, rgb in matched_original.getcolors(1000000) or []) <= reference_swatches
        save_new(matched_original, HERE / f"{key}_design_v03_314x206.png")
        nearest_4x(matched_original, HERE / f"{key}_design_v03_4x.png")

        calibrated_source = Image.open(HERE / f"{key}_source_v03.png").convert("RGB")
        calibrated = calibrated_source.resize(SIZE, Image.Resampling.NEAREST)
        calibrated = calibrated.quantize(palette=palette, dither=Image.Dither.NONE).convert("RGB")
        assert set(rgb for _, rgb in calibrated.getcolors(1000000) or []) <= reference_swatches
        save_new(calibrated, HERE / f"{key}_design_v04_314x206.png")
        nearest_4x(calibrated, HERE / f"{key}_design_v04_4x.png")

        sheet = Image.new("RGB", (1712, 994), BG)
        d = ImageDraw.Draw(sheet)
        d.text((30, 20), f"B14 / {name} / APPROVED CH5 PALETTE / 1X + EXACT 4X", font=title, fill=INK)
        line(d, "TRUE 314x206 / 40 CH5 SWATCHES MAX", 30, 94)
        line(d, "1256x824 / NEAREST-NEIGHBOR", 405, 94)
        sheet.paste(calibrated, (30, 134))
        sheet.paste(calibrated.resize(ZOOM, Image.Resampling.NEAREST), (405, 134))
        save_new(sheet, HERE / f"{key}_v04_native_and_4x_review.png")
        active.append((key, name, reference, original, calibrated))
        v04_colors = set(rgb for _, rgb in calibrated.getcolors(1000000) or [])
        print(f"PASS B14 {key}: native RGB 314x206 / {len(v04_colors)} actual Ch5 swatches / exact nearest 4x")

        alternatives = Image.new("RGB", (1054, 342), BG)
        alt_draw = ImageDraw.Draw(alternatives)
        alt_draw.text((26, 20), f"B14 / {name} / COLORWAY PILOT AT TRUE 1X", font=title, fill=INK)
        for col, (caption, im) in enumerate((("V01 / ORIGINAL", original),
                                             ("V02 / MUTED + CH5", native),
                                             ("V03 / ORIGINAL + CH5", matched_original))):
            x = 26 + col * 340
            line(alt_draw, caption, x, 76, label)
            alternatives.paste(im, (x, 111))
        save_new(alternatives, HERE / f"{key}_v01_v02_v03_palette_pilot.png")

        calibrated_proof = Image.new("RGB", (1054, 342), BG)
        cal_draw = ImageDraw.Draw(calibrated_proof)
        cal_draw.text((26, 20), f"B14 / {name} / CH5 PALETTE BALANCE / TRUE 1X", font=title, fill=INK)
        for col, (caption, im) in enumerate((("V02 / TOO MUTED", native),
                                             ("V03 / TOO BRIGHT", matched_original),
                                             ("V04 / CALIBRATED CH5", calibrated))):
            x = 26 + col * 340
            line(cal_draw, caption, x, 76, label)
            calibrated_proof.paste(im, (x, 111))
        save_new(calibrated_proof, HERE / f"{key}_v02_v03_v04_palette_calibration.png")

    # Two rows: original over-bright pass, proposed V04, and the approved
    # continuity reference. All images pasted at native pixel size.
    comparisons = Image.new("RGB", (1054, 722), BG)
    d = ImageDraw.Draw(comparisons)
    d.text((26, 19), "B14 / ORIGINAL VS APPROVED CH5 PALETTE / TRUE 314x206", font=title, fill=INK)
    refs = (b03, b09)
    for row, ((key, name, reference, original, native), exemplar) in enumerate(zip(active, refs)):
        y = 110 + row * 302
        for col, (caption, im) in enumerate((("V01 / TOO BRIGHT", original),
                                            ("V04 / MATCHED CH5", native),
                                            (reference, exemplar))):
            x = 26 + col * 340
            line(d, caption, x, y - 29, label)
            comparisons.paste(im, (x, y))
        line(d, name, 26, y + 215, label)
    save_new(comparisons, HERE / "b14_v01_vs_v04_approved_palette_native.png")

    compare = Image.new("RGB", (2060, 340), BG)
    d = ImageDraw.Draw(compare)
    d.text((26, 20), "B14 / NEW MAIN SCENES VS SELECTED CH5 + CH2 / TRUE NATIVE", font=title, fill=INK)
    ch2 = load_native(ROOT / "assets/selected/art/scenes/biology_park/maintenance_exit.png")
    imgs = [
        ("B14 / KEEPER HUT", active[0][4]),
        ("B14 / RUNOFF PATH", active[1][4]),
        ("B03 / POND", b03),
        ("B07 / WOOD", b07),
        ("B09 / RETURN", b09),
        ("CH2 / SELECTED", ch2),
    ]
    for n, (caption, im) in enumerate(imgs):
        x = 26 + n * 340
        line(d, caption, x, 77, label)
        compare.paste(im, (x, 108))
    save_new(compare, HERE / "b14_v04_vs_ch5_ch2_true_native.png")

    swatches = Image.new("RGB", (760, 154), BG)
    d = ImageDraw.Draw(swatches)
    d.text((24, 13), "B14 / 40 RGB SWATCHES DRAWN FROM B03 + B07 + B09", font=title, fill=INK)
    for i, rgb in enumerate(sorted(reference_swatches)):
        d.rectangle((24 + (i % 20) * 36, 58 + (i // 20) * 38,
                     55 + (i % 20) * 36, 88 + (i // 20) * 38), fill=rgb)
    save_new(swatches, HERE / "b14_exact_approved_ch5_palette.png")


if __name__ == "__main__":
    main()
