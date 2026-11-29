#!/usr/bin/env python3
"""Build reproducible B13 keeper portrait masters and native comparison sheets.

This is a portrait kit, deliberately distinct from 314x206 scene artwork and
from the tight 314x206 fatality vignettes shown at true 2x in the death popup.
"""

from pathlib import Path
import argparse

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SIZE = (564, 278)
ZOOM2 = (1128, 556)
ZOOM4 = (2256, 1112)
COLORS = 128
BG, INK, MINT = "#101d27", "#f4e7d2", "#a1ddc0"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
NORMAL = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def save_new(image: Image.Image, path: Path) -> None:
    """Never silently overwrite an earlier proof or approved design."""
    if path.exists():
        previous = Image.open(path)
        assert previous.mode == image.mode, path
        assert previous.size == image.size, path
        assert previous.tobytes() == image.tobytes(), path
    else:
        image.save(path, optimize=True)


def nearest_4x(native: Image.Image, name: str) -> None:
    zoom = native.resize(ZOOM4, Image.Resampling.NEAREST)
    save_new(zoom, HERE / name)
    actual = Image.open(HERE / name)
    assert actual.mode == zoom.mode and actual.tobytes() == zoom.tobytes()


def checkerboard(size: tuple[int, int]) -> Image.Image:
    preview = Image.new("RGBA", size, (192, 200, 199, 255))
    draw = ImageDraw.Draw(preview)
    for y in range(0, size[1], 24):
        for x in range(0, size[0], 24):
            if (x // 24 + y // 24) % 2:
                draw.rectangle((x, y, x + 23, y + 23), fill=(225, 227, 219, 255))
    return preview


def title_line(draw: ImageDraw.ImageDraw, text: str, y: int = 20) -> None:
    draw.text((26, y), text, font=ImageFont.truetype(BOLD, 24), fill=INK)


def label(draw: ImageDraw.ImageDraw, x: int, y: int, text: str) -> None:
    draw.text((x, y), text, font=ImageFont.truetype(NORMAL, 16), fill=MINT)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--b12-dir", type=Path, required=True)
    parser.add_argument("--version", choices=("v01", "v02"), default="v01",
                        help="v02 uses an older, stooped, spade-resting worker")
    args = parser.parse_args()
    background_source = Image.open(HERE / "park_keeper_background_source_v01.png").convert("RGB")
    assert background_source.width / background_source.height > 2.0
    # The dialogue camera is 564x278, not a reduced 314x206 scene.
    background = background_source.resize(SIZE, Image.Resampling.NEAREST).quantize(
        colors=COLORS, method=Image.Quantize.MEDIANCUT,
        dither=Image.Dither.NONE,
    ).convert("RGB")
    assert background.mode == "RGB" and background.size == SIZE
    assert len(background.getcolors(1000000) or []) <= COLORS
    save_new(background, HERE / "park_keeper_portrait_background_v01_564x278.png")
    nearest_4x(background, "park_keeper_portrait_background_v01_4x.png")

    foreground_source = Image.open(HERE / f"park_keeper_foreground_source_{args.version}.png").convert("RGBA")
    assert foreground_source.width / foreground_source.height > 2.0
    native = foreground_source.resize(SIZE, Image.Resampling.NEAREST)
    rgb = native.convert("RGB").quantize(
        colors=COLORS, method=Image.Quantize.MEDIANCUT,
        dither=Image.Dither.NONE,
    ).convert("RGB")
    alpha = native.getchannel("A").point(lambda value: 255 if value >= 128 else 0)
    colored = rgb.convert("RGBA")
    colored.putalpha(alpha)
    foreground = Image.composite(colored, Image.new("RGBA", SIZE, (0, 0, 0, 0)), alpha)
    assert foreground.mode == "RGBA" and foreground.size == SIZE
    assert set(foreground.getchannel("A").get_flattened_data()).issubset({0, 255})
    assert len(foreground.convert("RGB").getcolors(1000000) or []) <= COLORS + 1
    # The human is anchored on the right, leaving the service hut legible.
    bbox = foreground.getchannel("A").getbbox()
    assert bbox is not None and bbox[0] >= 260 and bbox[2] > 530, bbox
    save_new(foreground, HERE / f"park_keeper_portrait_foreground_{args.version}_564x278.png")
    nearest_4x(foreground, f"park_keeper_portrait_foreground_{args.version}_4x.png")

    composite = Image.alpha_composite(background.convert("RGBA"), foreground).convert("RGB")
    save_new(composite, HERE / f"park_keeper_portrait_composite_{args.version}_564x278.png")
    nearest_4x(composite, f"park_keeper_portrait_composite_{args.version}_4x.png")

    sheet_suffix = "" if args.version == "v01" else f"_{args.version}"

    layers = Image.new("RGB", (1760, 404), BG)
    draw = ImageDraw.Draw(layers)
    title_line(draw, "B13 / 564x278 PORTRAIT / SEPARATE HUT BACKGROUND + KEEPER FIGURE")
    for index, (caption, part) in enumerate((
        ("OPAQUE HUT BACKGROUND / 128 COLORS", background),
        ("TRANSPARENT KEEPER / BINARY ALPHA", Image.alpha_composite(checkerboard(SIZE), foreground).convert("RGB")),
        ("COMPOSITE / GAME DIALOGUE LAYERS", composite),
    )):
        x = 26 + 579 * index
        label(draw, x, 76, caption)
        layers.paste(part, (x, 111))
    save_new(layers, HERE / f"b13_portrait_separate_layers_native{sheet_suffix}.png")

    proof = Image.new("RGB", (1775, 690), BG)
    draw = ImageDraw.Draw(proof)
    title_line(draw, "B13 / PARK KEEPER / NATIVE PORTRAIT 1X + EXACT 2X DETAIL")
    label(draw, 26, 90, "564x278 / DIALOGUE PORTRAIT, NOT 314x206 SCENE")
    label(draw, 620, 90, "1128x556 / NEAREST-NEIGHBOR REVIEW")
    proof.paste(composite, (26, 124))
    proof.paste(composite.resize(ZOOM2, Image.Resampling.NEAREST), (620, 124))
    save_new(proof, HERE / f"b13_portrait_native_and_2x_review{sheet_suffix}.png")

    # B12 review images belong to a separate *draft* PR. The selected portrait
    # and existing story files are always read-only references here.
    b12_composite = Image.open(
        args.b12_dir / f"park_representative_portrait_composite_{args.version}_564x278.png"
    ).convert("RGB")
    selected_bg = Image.open(
        ROOT / "assets/selected/art/portraits/pavilion_reboot/backgrounds/human_verification_stage.png"
    ).convert("RGBA")
    selected_fg = Image.open(
        ROOT / "assets/selected/art/portraits/pavilion_reboot/pavilion_presenter/idle.png"
    ).convert("RGBA")
    selected = Image.alpha_composite(selected_bg, selected_fg).convert("RGB")
    assert selected.size == SIZE and b12_composite.size == SIZE
    comparison = Image.new("RGB", (1760, 420), BG)
    draw = ImageDraw.Draw(comparison)
    title_line(draw, "B13 / PORTRAIT DETAIL VS B12 + SELECTED CH3 / TRUE NATIVE")
    for x, caption, part in (
        (26, "B13 / NEW KEEPER LAYERS", composite),
        (605, "B12 / REPRESENTATIVE LAYERS", b12_composite),
        (1184, "CH3 / SELECTED HUMAN PRESENTER", selected),
    ):
        label(draw, x, 82, caption)
        comparison.paste(part, (x, 117))
    save_new(comparison, HERE / f"b13_portrait_vs_b12_ch3_native{sheet_suffix}.png")

    if args.version == "v02":
        original = Image.open(HERE / "park_keeper_portrait_composite_v01_564x278.png").convert("RGB")
        sheet = Image.new("RGB", (1760, 420), BG)
        draw = ImageDraw.Draw(sheet)
        title_line(draw, "B13 / KEEPER POSE CORRECTION VS B12 / NATIVE 564x278")
        for x, caption, part in (
            (26, "V01 / POINT + HAND ON HIP / RETIRED", original),
            (605, "V02 / SPADE + RESTING HANDS / PROPOSED", composite),
            (1184, "B12 V02 / HANDS BEHIND BACK", b12_composite),
        ):
            label(draw, x, 82, caption.upper())
            sheet.paste(part, (x, 117))
        save_new(sheet, HERE / "b13_v01_vs_v02_and_b12_v02_native.png")

    # Accent checks guard against inadvertent global desaturation.
    assert any(r > 165 and g > 120 and b < 90 for _, (r, g, b) in background.getcolors(1000000) or []), "missing yellow cloth"
    assert any(r > 120 and g > 80 and b < 95 for _, (r, g, b) in foreground.convert("RGB").getcolors(1000000) or []), "missing warm tan workwear"
    assert any(b >= r and b >= g and 55 < b < 190 for _, (r, g, b) in foreground.convert("RGB").getcolors(1000000) or []), "missing blue-gray shirt"
    print("PASS B13 background: opaque RGB 564x278; <=128 colors; yellow-cloth accent")
    print("PASS B13 foreground: transparent RGBA 564x278; binary alpha; <=129 RGB colors")
    print("PASS B13 keeper: right-side portrait with separate tan and blue-gray clothing")
    print("PASS B13 composite: exact nearest-neighbor native, 2x, and 4x proofs")


if __name__ == "__main__":
    main()
