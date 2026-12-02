#!/usr/bin/env python3
"""Pilot 61: pixel-authored four-cable Restroom crane overlay, review only.

Uses the existing unselected P10 contained composite unchanged and paints
ONLY the crane's upper-right native-grid action layer. No canonical writes.
"""

from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
ART = HERE.parent
P10 = ART / "pilot10"
CONTAINED = P10 / "restroom_contained_v08_1x.png"
OLD = P10 / "restroom_crane_v08_1x.png"
EMPTY = ART / "pilot06/restroom_empty_approved_layout_muted_v04_1x.png"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/conveniences_bureau.png"
CH5 = ART / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
SOURCE_CHECKS = {
    CONTAINED: "f4b586d438b11c07f30dc4f7121a7c8a1285727f816fa81b6923aaf74d9662a8",
    OLD: "71dd2b5243961be005c2d0ab838c98f6d662a78eb6212da76158a5c2c1d7257e",
    EMPTY: "ed8508459669e3101fd1be0170a9acc875b3eb4a154a1825cf4acfc1fff6c66b",
}
SIZE = (314, 206)
ZOOM = (1256, 824)
BG, GOLD, MINT, WHITE = (14, 31, 37), (224, 187, 127), (164, 205, 194), (233, 230, 219)
INK, SHADOW, PANEL = (18, 39, 37), (29, 45, 42), (42, 73, 69)
MID, EDGE, STEEL = (53, 83, 79), (79, 113, 107), (160, 165, 153)
CREAM, BRASS = (215, 199, 180), (163, 145, 95)
STEM = "restroom_crane_four_cable_v09"
ALLOWED_BOUNDS = (260, 0, 313, 97)


def read(path):
    with Image.open(path) as im:
        assert im.mode == "RGB" and im.size == SIZE, path
        return im.copy()


def caption(d, pos, words, size=15, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    d.text(pos, words, font=font, fill=color)


def pixel_native_crane():
    """Draw four independent cable runs and one suspended stall enclosure.

    Every vertex is a 1x game-grid coordinate. This is not an ImageGen
    re-interpretation, a non-integer resample, or an added room fixture.
    """
    layer = Image.new("RGBA", SIZE)
    d = ImageDraw.Draw(layer)
    a = lambda rgb: (*rgb, 255)

    # Temporary ceiling service opening, not a permanent architecture edit.
    d.polygon([(281, 5), (310, 5), (306, 17), (286, 17)], fill=a(INK))
    d.line([(280, 5), (310, 5), (306, 18), (286, 18), (280, 5)], fill=a(STEEL), width=1)
    d.line([(284, 7), (307, 7)], fill=a(EDGE), width=2)
    d.line([(287, 16), (305, 16)], fill=a(SHADOW), width=1)

    # FOUR separated hoist cables, splayed toward distinct points on the
    # top corners and sides of the lifted enclosure. At native 1x there is
    # at least a 4px gap between neighboring ropes across their lower runs.
    cable_paths = [
        [(288, 17), (267, 43)],
        [(293, 17), (279, 43)],
        [(299, 17), (294, 43)],
        [(305, 17), (305, 43)],
    ]
    for start, end in cable_paths:
        d.line([start, end], fill=a(INK), width=2)
        d.line([(start[0]+1, start[1]), (end[0]+1, end[1])], fill=a(STEEL), width=1)

    # Lifted EMPTY cubicle only; it remains separated from the fixed toilet
    # below and does not alter the two existing rear stall doors.
    d.polygon([(265, 44), (298, 44), (306, 49), (275, 49)], fill=a(SHADOW))
    d.line([(266, 44), (298, 44)], fill=a(STEEL), width=2)
    d.line([(274, 49), (305, 49)], fill=a(EDGE), width=2)

    # Narrow left side plane gives the enclosure three-dimensional depth.
    d.polygon([(266, 49), (276, 51), (276, 88), (266, 86)], fill=a(PANEL))
    d.line([(266, 49), (266, 86), (276, 88)], fill=a(INK), width=2)
    d.line([(270, 52), (270, 83)], fill=a(EDGE), width=1)
    d.line([(274, 52), (274, 86)], fill=a(SHADOW), width=1)

    # Front door and its recessed border: broad matte color blocks, no
    # dithering, tiny false text, additional worker, or fixture inside.
    d.rectangle((276, 50, 305, 87), fill=a(SHADOW), outline=a(INK), width=2)
    d.rectangle((279, 53, 302, 84), fill=a(PANEL), outline=a(EDGE), width=2)
    d.rectangle((283, 57, 299, 80), fill=a(MID), outline=a(SHADOW), width=2)
    d.line([(285, 59), (285, 78)], fill=a(EDGE), width=1)
    d.line([(287, 59), (296, 59)], fill=a(EDGE), width=1)
    d.line([(297, 60), (297, 77)], fill=a(PANEL), width=1)
    d.rectangle((296, 67, 300, 69), fill=a(BRASS), outline=a(SHADOW))
    d.point((297, 68), fill=a(CREAM))
    d.line([(276, 88), (306, 88)], fill=a(INK), width=2)

    # Four visually distinct shackles terminate on roof, not in mid-air.
    for x in (267, 279, 294, 305):
        d.rectangle((x-1, 42, x+1, 45), fill=a(SHADOW), outline=a(INK))
        d.point((x, 43), fill=a(STEEL))
    assert set(layer.getchannel("A").get_flattened_data()) <= {0, 255}
    return layer


def build():
    for path, expected in SOURCE_CHECKS.items():
        assert sha256(path.read_bytes()).hexdigest() == expected, path
    base = read(CONTAINED)
    old = read(OLD)
    overlay = pixel_native_crane()
    combined = Image.alpha_composite(base.convert("RGBA"), overlay).convert("RGB")
    src, dst = base.load(), combined.load()
    changed = []
    x1, y1, x2, y2 = ALLOWED_BOUNDS
    for y in range(SIZE[1]):
        for x in range(SIZE[0]):
            if src[x, y] == dst[x, y]:
                continue
            assert x1 <= x <= x2 and y1 <= y <= y2, (x, y)
            changed.append((x, y))
    assert 1400 <= len(changed) <= 4200, len(changed)
    original_palette = {rgb for count, rgb in old.getcolors(65536)}
    assert set(combined.get_flattened_data()) <= original_palette
    assert len(combined.getcolors(65536)) <= 64

    overlay.save(HERE / f"{STEM}_overlay_rgba.png")
    combined.save(HERE / f"{STEM}_1x.png")
    four = combined.resize(ZOOM, Image.Resampling.NEAREST)
    assert four.resize(SIZE, Image.Resampling.NEAREST).tobytes() == combined.tobytes()
    four.save(HERE / f"{STEM}_exact4x.png")
    print(f"Pilot 61: changed {len(changed)} pixels only in {ALLOWED_BOUNDS}, "
          f"{len(combined.getcolors(65536))} original RGB colors")
    detail(old, combined, four)
    compare(base, old, combined)


def detail(old, new, large):
    panel = Image.new("RGB", (1640, 1030), BG)
    d = ImageDraw.Draw(panel)
    caption(d, (20, 17), "CH4 RESTROOM / FOUR-CABLE LIFT / PILOT 61 / UNSELECTED", 21)
    caption(d, (20, 51), "Native-painted 1x hoist overlay / exact nearest 4x / rest unchanged", 15, MINT)
    panel.paste(large, (20, 79))
    caption(d, (1300, 80), "v08 / 1x", 15, GOLD)
    panel.paste(old, (1300, 110))
    caption(d, (1300, 340), "v09 / 1x", 15, MINT)
    panel.paste(new, (1300, 370))
    caption(d, (20, 952), "Check cable count, hatch, suspended panel depth and clearance from fixed toilet.", 15)
    caption(d, (20, 984), "UNSELECTED review option. No selected image, story or registry replacement.", 15, GOLD)
    panel.save(HERE / f"{STEM}_1x_exact4x_review.png")


def compare(base, old, new):
    panel = Image.new("RGB", (1785, 835), BG)
    d = ImageDraw.Draw(panel)
    caption(d, (21, 14), "CH4 RESTROOM / CRANE v08 -> v09 / FOUR CLEAR CABLES", 21)
    caption(d, (21, 45), "Only the upper-right conditional lift is revised; contained / active / flood remain P10 v08", 15, MINT)
    frames = [
        ("CONTAINED / WORKING", base), ("CRANE v08 / PRIOR", old),
        ("CRANE v09 / CANDIDATE", new), ("CH2 / SELECTED", read(CH2)),
        ("CH5 B10 / APPROVED", read(CH5)),
    ]
    for i, (title, image) in enumerate(frames):
        x, y = 22 + i*352, 135
        caption(d, (x, y-26), title, 13, GOLD)
        panel.paste(image, (x, y))
    for title, scene, left in (
        ("PRIOR v08 / EXACT 4x CROP", old, 22),
        ("v09 / EXACT 4x CROP", new, 260),
    ):
        caption(d, (left, 380), title, 14, GOLD if scene is old else MINT)
        crop = scene.crop((260, 0, 314, 100)).resize((216, 400), Image.Resampling.NEAREST)
        panel.paste(crop, (left, 410))
    caption(d, (522, 417), "Entire 100-row hoist, not merely the hatch.", 17, MINT)
    caption(d, (522, 459), "Count four hoist cables and check the roof anchor points.", 15)
    caption(d, (522, 499), "Lifted stall clears fixed toilet and frame at native resolution.", 15)
    caption(d, (522, 539), "Retained: muted 40c empty base, plumber and single Eddie.", 15)
    caption(d, (522, 579), "No selected asset, story, registry or private-game edits.", 15)
    caption(d, (522, 640), "UNSELECTED review direction; no final production-art signoff.", 17, GOLD)
    panel.save(HERE / f"{STEM}_ch2_1x_comparison.png")


if __name__ == "__main__":
    build()
