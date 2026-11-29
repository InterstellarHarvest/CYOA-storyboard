#!/usr/bin/env python3
"""Localized B06 ImageGen edit reductions, keeping all unedited pixels intact.

These are source-derived design candidates.  The edited image regions are
sampled at the target grid without dithering and mapped to each preceding
40-color candidate's palette.  This is not independent native-grid artwork.
"""

from io import BytesIO
from pathlib import Path
import subprocess

from PIL import Image, ImageDraw


HERE = Path(__file__).resolve().parent
REVISIONS = (
    (
        "boat_onboard_design_v02_314x206.png",
        "boat_onboard_bird_source_v03.png",
        "boat_onboard_design_v03_314x206.png",
        # Repaint the old small bird and its immediate background with the
        # stronger, slightly larger bow-deck bird from the source edit.
        ((146, 96, 183, 125),),
    ),
    (
        "boathouse_far_bank_design_v01_314x206.png",
        "boathouse_signs_source_v02.png",
        "boathouse_far_bank_design_v02_314x206.png",
        # Only the cream STAFF AMENITIES plaque and blue WC pictogram.
        ((147, 49, 211, 64), (199, 68, 231, 101)),
    ),
)


def tidy_wc_icon(image: Image.Image) -> None:
    """A few deliberate native-grid pixels make the small pictogram unambiguous."""
    draw = ImageDraw.Draw(image)
    blue, white = (7, 117, 143), (240, 233, 221)
    assert blue in image.getdata() and white in image.getdata()
    # Preserve the generated sign surround and double light border.
    draw.rectangle((204, 73, 227, 95), fill=blue)

    # Male: square head, straight torso, narrow separated legs and arms.
    draw.rectangle((207, 74, 210, 77), fill=white)
    draw.rectangle((207, 79, 211, 88), fill=white)
    draw.rectangle((205, 80, 206, 87), fill=white)
    draw.rectangle((212, 80, 213, 87), fill=white)
    draw.rectangle((207, 89, 208, 94), fill=white)
    draw.rectangle((210, 89, 211, 94), fill=white)

    # Female: square head, solid A-line skirt, two separate legs.
    draw.rectangle((220, 74, 223, 77), fill=white)
    draw.rectangle((220, 79, 223, 83), fill=white)
    draw.rectangle((218, 81, 219, 86), fill=white)
    draw.rectangle((224, 81, 225, 86), fill=white)
    draw.polygon(((220, 81), (223, 81), (227, 89), (216, 89)), fill=white)
    draw.rectangle((219, 90, 220, 94), fill=white)
    draw.rectangle((223, 90, 224, 94), fill=white)


def source_reduction(path: Path) -> Image.Image:
    result = subprocess.run(
        ["convert", str(path), "-filter", "point", "-resize", "314x206!",
         "-dither", "None", "-colors", "40", "-type", "TrueColor",
         "-depth", "8", "-define", "png:color-type=2", "png:-"],
        check=True, capture_output=True,
    )
    return Image.open(BytesIO(result.stdout)).convert("RGB")


def make() -> None:
    for base_name, source_name, result_name, regions in REVISIONS:
        result_path = HERE / result_name
        if result_path.exists():
            continue  # Never silently replace a review candidate.
        base = Image.open(HERE / base_name).convert("RGB")
        assert base.size == (314, 206)
        edited = source_reduction(HERE / source_name)

        # Keep the existing scene's exact 40-color palette and all pixels
        # outside the edit. Avoid accidental palette drift in skies/water.
        base_palette = base.convert("P", palette=Image.Palette.ADAPTIVE, colors=40)
        assert base_palette.convert("RGB").tobytes() == base.tobytes()
        matched = edited.quantize(palette=base_palette, dither=Image.Dither.NONE).convert("RGB")
        mask = Image.new("L", base.size, 0)
        draw = ImageDraw.Draw(mask)
        for region in regions:
            draw.rectangle(region, fill=255)
        cleaned = Image.composite(matched, base, mask)
        if result_name.startswith("boathouse"):
            tidy_wc_icon(cleaned)
        assert cleaned.mode == "RGB" and len(cleaned.getcolors(100000) or []) <= 40
        unchanged = Image.composite(base, cleaned, mask)
        assert unchanged.tobytes() == base.tobytes()
        cleaned.save(result_path, optimize=True)


if __name__ == "__main__":
    make()
