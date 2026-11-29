#!/usr/bin/env python3
"""Create B15 native scene proofs with exact approved Chapter 5 RGB swatches.

Reference swatches are extracted from approved B03, B07, B09 images (not
invented by a generic desaturation filter). The 4x proofs are strict nearest
neighbor enlargements. No spatial dithering or interpolation is introduced.
"""

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
SIZE = (314, 206)
ZOOM = (1256, 824)
BG = "#101d27"
INK = "#f4e7d2"
MINT = "#a1ddc0"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_TEXT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SCENES = (
    ("fence_side_building", "FENCE-SIDE RESTROOM", "fence_building_approach"),
    ("control_hut", "CONTROL HUT", "control_hut"),
)


def save_new(im: Image.Image, path: Path) -> None:
    if path.exists():
        previous = Image.open(path)
        assert (im.mode, im.size, im.tobytes()) == (
            previous.mode, previous.size, previous.tobytes()
        ), f"Non-identical existing asset: {path}"
    else:
        im.save(path, optimize=True)


def load_native(path: Path) -> Image.Image:
    im = Image.open(path).convert("RGB")
    assert im.size == SIZE, f"Expected true native 314x206, got {im.size}: {path}"
    return im


def palette_from_approved(*sources: Image.Image) -> tuple[Image.Image, set[tuple[int, int, int]]]:
    """Exactly 40 approved real RGB swatches, same process as approved B14."""
    assert len(sources) == 3
    approved: set[tuple[int, int, int]] = set()
    for im in sources:
        approved.update(rgb for _, rgb in im.getcolors(1000000) or [])

    sample = Image.new("RGB", (SIZE[0] * 2, SIZE[1] * 2))
    for point, im in zip(((0, 0), (314, 0), (0, 206), (314, 206)),
                         (sources[0], sources[1], sources[2], sources[0])):
        sample.paste(im, point)
    centers_im = sample.quantize(colors=36, method=Image.Quantize.MEDIANCUT,
                                  dither=Image.Dither.NONE)
    centers = [tuple(centers_im.getpalette()[3*i:3*i+3]) for i in range(36)]

    def nearest(c: tuple[int, int, int], candidates: set[tuple[int, int, int]]) -> tuple[int, int, int]:
        return min(candidates, key=lambda x: sum((a-b)**2 for a, b in zip(c, x)))

    anchors = ((215, 177, 32), (54, 161, 222), (30, 128, 165), (32, 78, 57))
    colors: list[tuple[int, int, int]] = []
    for desired in (*anchors, *centers):
        colors.append(nearest(desired, approved - set(colors)))
    assert len(colors) == 40 and len(set(colors)) == 40
    flattened = [channel for rgb in colors for channel in rgb]
    palette = Image.new("P", (1, 1))
    palette.putpalette(flattened + list(colors[0]) * (256 - len(colors)))
    return palette, set(colors)


def label(draw: ImageDraw.ImageDraw, caption: str, x: int, y: int, font: ImageFont.FreeTypeFont) -> None:
    draw.text((x, y), caption, font=font, fill=MINT)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--b03-dir", type=Path, required=True)
    parser.add_argument("--b07-dir", type=Path, required=True)
    parser.add_argument("--b09-dir", type=Path, required=True)
    parser.add_argument("--b14-dir", type=Path, required=True)
    parser.add_argument("--b11-dir", type=Path, required=True)
    args = parser.parse_args()

    b03 = load_native(args.b03_dir / "keeper_pond_clean_v02_314x206.png")
    b07 = load_native(args.b07_dir / "boathouse_storage_design_v03_314x206.png")
    b09 = load_native(args.b09_dir / "property_return_design_v02_314x206.png")
    b14 = load_native(args.b14_dir / "keeper_hut_design_v04_314x206.png")
    b11 = load_native(args.b11_dir / "perimeter_complete_design_v03_314x206.png")
    palette, approved = palette_from_approved(b03, b07, b09)
    title = ImageFont.truetype(FONT_BOLD, 25)
    small = ImageFont.truetype(FONT_TEXT, 15)

    proposed: list[tuple[str, Image.Image]] = []
    fence_v02: Image.Image | None = None
    for key, title_text, _node in SCENES:
        source = Image.open(HERE / f"{key}_source_v01.png").convert("RGB")
        native = source.resize(SIZE, Image.Resampling.NEAREST)
        native = native.quantize(palette=palette, dither=Image.Dither.NONE).convert("RGB")
        used = set(rgb for _, rgb in native.getcolors(1000000) or [])
        assert native.mode == "RGB" and native.size == SIZE and 1 <= len(used) <= 40
        assert used <= approved, f"Colors outside Ch5 reference swatches: {key}"
        save_new(native, HERE / f"{key}_design_v01_314x206.png")
        scaled = native.resize(ZOOM, Image.Resampling.NEAREST)
        save_new(scaled, HERE / f"{key}_design_v01_4x.png")
        assert Image.open(HERE / f"{key}_design_v01_4x.png").tobytes() == scaled.tobytes()

        sheet = Image.new("RGB", (1712, 994), BG)
        d = ImageDraw.Draw(sheet)
        d.text((30, 20), f"B15 / {title_text} / CH5 EXACT PALETTE / NATIVE + 4X", font=title, fill=INK)
        label(d, "TRUE 314x206 / <=40 APPROVED CH5 SWATCHES", 30, 94, small)
        label(d, "1256x824 / NEAREST-NEIGHBOR", 405, 94, small)
        sheet.paste(native, (30, 134))
        sheet.paste(scaled, (405, 134))
        save_new(sheet, HERE / f"{key}_v01_native_and_4x_review.png")
        proposed.append((key, native))
        print(f"PASS B15 {key}: true native RGB 314x206, {len(used)} approved Ch5 colors, exact nearest 4x")

        if key == "fence_side_building":
            # ImageGen V02: make exactly 'VACANT' thicker on the existing
            # status plaque, without inventing signage elsewhere.
            refined = Image.open(HERE / "fence_side_building_source_v02.png").convert("RGB")
            fence_v02 = refined.resize(SIZE, Image.Resampling.NEAREST)
            fence_v02 = fence_v02.quantize(palette=palette, dither=Image.Dither.NONE).convert("RGB")
            words_colors = set(rgb for _, rgb in fence_v02.getcolors(1000000) or [])
            assert len(words_colors) <= 40 and words_colors <= approved
            save_new(fence_v02, HERE / "fence_side_building_design_v02_314x206.png")
            bigger = fence_v02.resize(ZOOM, Image.Resampling.NEAREST)
            save_new(bigger, HERE / "fence_side_building_design_v02_4x.png")
            proof = Image.new("RGB", (1712, 994), BG)
            pd = ImageDraw.Draw(proof)
            pd.text((30, 20), "B15 / FENCE RESTROOM / CH5 PALETTE / NATIVE + EXACT 4X", font=title, fill=INK)
            label(pd, "TRUE 314x206 / MAX 40 CH5 COLORS", 30, 94, small)
            label(pd, "1256x824 / NEAREST-NEIGHBOR", 405, 94, small)
            proof.paste(fence_v02, (30, 134))
            proof.paste(bigger, (405, 134))
            save_new(proof, HERE / "fence_side_building_v02_native_and_4x_review.png")
            print(f"PASS B15 fence_side_building V02: {len(words_colors)} Ch5 swatches, exact nearest 4x")

    comparison = Image.new("RGB", (2060, 340), BG)
    d = ImageDraw.Draw(comparison)
    d.text((26, 20), "B15 / NEW SCENES VS APPROVED CH5 / TRUE NATIVE 314x206", font=title, fill=INK)
    cards = [
        ("B15 / FENCE RESTROOM", proposed[0][1]),
        ("B15 / CONTROL HUT", proposed[1][1]),
        ("B14 / KEEPER HUT", b14),
        ("B03 / POND", b03),
        ("B07 / BOATHOUSE", b07),
        ("B09 / RETURN", b09),
    ]
    for n, (caption, img) in enumerate(cards):
        x = 26 + 340*n
        label(d, caption, x, 77, small)
        comparison.paste(img, (x, 108))
    save_new(comparison, HERE / "b15_v01_vs_approved_ch5_true_native.png")

    # The control hut's conspicuous emergency switch is RED in the approved
    # story. The outdoor-only B03/B07/B09 reference palette contains no red;
    # preserve its look while swapping ONE unused/least-used color for a muted
    # signal red sampled from the approved B11 fatality vignette. This remains
    # a 40-color palette of actual approved Chapter 5 RGB swatches.
    signal_red = (150, 78, 48)
    assert signal_red in {rgb for _, rgb in b11.getcolors(1000000) or []}
    hut_v01 = proposed[1][1]
    frequencies = {rgb: count for count, rgb in hut_v01.getcolors(1000000) or []}
    removed = min(approved, key=lambda rgb: (frequencies.get(rgb, 0), rgb))
    revised = sorted(approved - {removed}) + [signal_red]
    assert len(set(revised)) == 40
    channels = [value for rgb in revised for value in rgb]
    red_palette = Image.new("P", (1, 1))
    red_palette.putpalette(channels + list(revised[0]) * (256 - 40))
    hut_source = Image.open(HERE / "control_hut_source_v01.png").convert("RGB")
    hut_v02 = hut_source.resize(SIZE, Image.Resampling.NEAREST)
    hut_v02 = hut_v02.quantize(palette=red_palette, dither=Image.Dither.NONE).convert("RGB")
    hut_v02_colors = set(rgb for _, rgb in hut_v02.getcolors(1000000) or [])
    assert hut_v02_colors <= set(revised) and signal_red in hut_v02_colors
    save_new(hut_v02, HERE / "control_hut_design_v02_314x206.png")
    hut_big = hut_v02.resize(ZOOM, Image.Resampling.NEAREST)
    save_new(hut_big, HERE / "control_hut_design_v02_4x.png")
    signal_sheet = Image.new("RGB", (1712, 994), BG)
    d = ImageDraw.Draw(signal_sheet)
    d.text((30, 20), "B15 / CONTROL HUT / CH5 SIGNAL-RED ACCENT / 1X + 4X", font=title, fill=INK)
    label(d, "TRUE 314x206 / MAX 40 CH5 COLORS", 30, 94, small)
    label(d, "1256x824 / NEAREST-NEIGHBOR", 405, 94, small)
    signal_sheet.paste(hut_v02, (30, 134))
    signal_sheet.paste(hut_big, (405, 134))
    save_new(signal_sheet, HERE / "control_hut_v02_native_and_4x_review.png")
    print(f"PASS B15 control_hut V02: {len(hut_v02_colors)} approved Ch5 colors including B11 signal red; dropped {removed}")

    # Preferred V03: retain EVERY pixel of the B03/B07/B09-based V01 outside
    # the small red switch. The whole-frame V02 palette pilot introduced
    # unwanted rusty-red wooden furniture; scope the single approved B11
    # signal accent to the original source's unmistakably red switch pixels.
    hut_v03 = hut_v01.copy()
    source_native = hut_source.resize(SIZE, Image.Resampling.NEAREST)
    changed = 0
    for y in range(79, 106):
        for x in range(184, 209):
            r, g, b = source_native.getpixel((x, y))
            if r > 90 and r > 1.45*g and r > 1.5*b:
                hut_v03.putpixel((x, y), signal_red)
                changed += 1
    final_colors = set(rgb for _, rgb in hut_v03.getcolors(1000000) or [])
    assert 80 <= changed <= 220 and len(final_colors) <= 40
    assert final_colors <= (approved | {signal_red}) and signal_red in final_colors
    save_new(hut_v03, HERE / "control_hut_design_v03_314x206.png")
    hut_v03_zoom = hut_v03.resize(ZOOM, Image.Resampling.NEAREST)
    save_new(hut_v03_zoom, HERE / "control_hut_design_v03_4x.png")
    final_sheet = Image.new("RGB", (1712, 994), BG)
    d = ImageDraw.Draw(final_sheet)
    d.text((30, 20), "B15 / CONTROL HUT / APPROVED CH5 PALETTE / NATIVE + 4X", font=title, fill=INK)
    label(d, "TRUE 314x206 / MAX 40 CH5 COLORS", 30, 94, small)
    label(d, "1256x824 / NEAREST-NEIGHBOR", 405, 94, small)
    final_sheet.paste(hut_v03, (30, 134))
    final_sheet.paste(hut_v03_zoom, (405, 134))
    save_new(final_sheet, HERE / "control_hut_v03_native_and_4x_review.png")

    final_compare = Image.new("RGB", (2060, 340), BG)
    d = ImageDraw.Draw(final_compare)
    d.text((26, 20), "B15 / PROPOSED SCENES VS APPROVED CH5 / TRUE NATIVE 1X", font=title, fill=INK)
    assert fence_v02 is not None
    final_cards = [
        ("B15 / FENCE RESTROOM V02", fence_v02),
        ("B15 / CONTROL HUT V03", hut_v03),
        ("B14 / KEEPER HUT", b14),
        ("B03 / POND", b03),
        ("B07 / BOATHOUSE", b07),
        ("B09 / RETURN", b09),
    ]
    for n, (caption, img) in enumerate(final_cards):
        x = 26 + 340*n
        label(d, caption, x, 77, small)
        final_compare.paste(img, (x, 108))
    save_new(final_compare, HERE / "b15_v02_final_vs_approved_ch5_true_native.png")
    print(f"PASS B15 control_hut V03: {len(final_colors)} Ch5 swatches, {changed} original red-switch pixels restored; all else byte-identical to V01")

    swatches = Image.new("RGB", (760, 154), BG)
    d = ImageDraw.Draw(swatches)
    d.text((24, 13), "B15 / 40 REAL RGB COLORS FROM B03 + B07 + B09", font=title, fill=INK)
    for i, rgb in enumerate(sorted(approved)):
        d.rectangle((24 + i%20*36, 58 + i//20*38,
                     55 + i%20*36, 88 + i//20*38), fill=rgb)
    save_new(swatches, HERE / "b15_exact_approved_ch5_palette.png")


if __name__ == "__main__":
    main()
