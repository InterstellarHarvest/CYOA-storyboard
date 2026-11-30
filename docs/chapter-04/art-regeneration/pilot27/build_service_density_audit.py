#!/usr/bin/env python3
"""Read-only service-area density comparison against approved references.

This creates ONLY diagnostic sheets from existing approved/selected images and
existing UNSELECTED composition studies. No source artwork is transformed.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
ART = HERE.parent
SIZE, ZOOM = (314, 206), (1256, 824)
BG, WHITE, GOLD, MINT = (16, 34, 42), (238, 231, 219), (218, 179, 122), (155, 202, 190)

ITEMS = [
    ("CH2 / IRRIGATION / SELECTED", ROOT / "assets/selected/art/scenes/biology_park/lower_irrigation.png"),
    ("CH5 / DEPOT B10 / APPROVED", ART / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"),
    ("PASSAGE / EMPTY / LAYOUT OK", ART / "pilot24/service_passage_native_empty_v01_1x.png"),
    ("PASSAGE / ACTOR / LAYOUT OK", ART / "pilot25/service_passage_approved_layout_native_action_v02_1x.png"),
    ("MAINTENANCE / CONCEPT", ART / "pilot20/maintenance_v01_64c_1x.png"),
    ("SERVICE STAIRS / CONCEPT", ART / "pilot22/service_stairs_v01_64c_1x.png"),
    ("LOADING DOCK / CONCEPT", ART / "pilot12/loading_dock_v01_64c_1x.png"),
    ("PASSAGE / ORIGINAL SELECTED", ROOT / "assets/selected/art/scenes/grand_bellevue/service_passage.png"),
    ("MAINTENANCE / ORIGINAL SELECTED", ROOT / "assets/selected/art/scenes/grand_bellevue/maintenance.png"),
    ("SERVICE STAIRS / ORIGINAL SELECTED", ROOT / "assets/selected/art/scenes/grand_bellevue/service_stairs.png"),
]


def rgb(path):
    with Image.open(path) as file:
        im = file.convert("RGB")
    assert im.size == SIZE, (path, im.size)
    return im


def label(d, position, words, size=15, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    d.text(position, words, font=font, fill=color)


def build():
    sheet = Image.new("RGB", (1790, 840), BG)
    d = ImageDraw.Draw(sheet)
    label(d, (24, 17), "CH4 / SERVICE-AREA DENSITY AUDIT / EXISTING ART ONLY", 25)
    label(d, (24, 58), "True 314x206: compare material cluster size, glints, grilles and readable silhouettes", 16, MINT)

    for i, (title, path) in enumerate(ITEMS):
        row, col = divmod(i, 5)
        x = 25 + col * 351
        y = 156 + row * 302
        source = rgb(path)
        label(d, (x, y - 32), title, 12, GOLD)
        sheet.paste(source, (x, y))
        label(d, (x, y + 210), f"{len(source.getcolors(65536))}c / exact 1x", 12, MINT)

    label(d, (25, 743), "PRIORITY: Passage (reduce pipe/wall/floor noise) + Maintenance (dials and floor glints).", 16, MINT)
    label(d, (25, 774), "CHECK: Service Stairs rail/wall noise. Loading Dock concept already uses broader shapes.", 16, MINT)
    label(d, (25, 807), "Concept tiles are UNSELECTED; this comparison is neither art approval nor regeneration.", 16, GOLD)
    sheet.save(HERE / "service_density_ch2_ch5_all_main_1x_review.png")

    # Full-scene unaltered nearest-4x proof for the first approved-layout
    # service target, and a Chapter 2 selected reference alongside at 1x.
    action = rgb(ART / "pilot25/service_passage_approved_layout_native_action_v02_1x.png")
    ch2 = rgb(ROOT / "assets/selected/art/scenes/biology_park/lower_irrigation.png")
    zoom = Image.new("RGB", (1650, 1030), BG)
    z = ImageDraw.Draw(zoom)
    label(z, (24, 17), "CH4 / SERVICE PASSAGE / DETAIL-DENSITY HOLD", 25)
    label(z, (24, 56), "Existing approved-scale composition at exact nearest 4x: no filtering applied", 16, MINT)
    zoom.paste(action.resize(ZOOM, Image.Resampling.NEAREST), (24, 103))
    label(z, (1300, 108), "PASSAGE / 1x", 17, GOLD)
    zoom.paste(action, (1300, 146))
    label(z, (1300, 415), "CH2 / 1x", 17, MINT)
    zoom.paste(ch2, (1300, 453))
    label(z, (24, 969), "Target for manual cluster simplification: lamps, pipe joints, wall marks, floor glints.", 16, GOLD)
    zoom.save(HERE / "service_passage_density_hold_1x_exact4x.png")


if __name__ == "__main__":
    build()
