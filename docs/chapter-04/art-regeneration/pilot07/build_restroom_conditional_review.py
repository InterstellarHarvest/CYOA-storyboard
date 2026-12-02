#!/usr/bin/env python3
"""Mechanically register ImageGen cutouts to accepted Restroom v04.

The image-generation sources are not independently authored native-grid art.
This script only crops/masks, registers, palette-limits and QA-checks them.
"""

from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
P5 = HERE.parent / "pilot05"
P6 = HERE.parent / "pilot06"
REFS = ROOT / "tools/prologue-art-lab/assets/approved/conditional-production-references/chapter-04/b2-18"
BASE_PATH = P6 / "restroom_empty_approved_layout_muted_v04_1x.png"
WORKER_SOURCE = HERE / "restroom_workers_transparent_imagegen_source_v05.png"
LEAK_SOURCE = HERE / "restroom_leak_stronger_transparent_imagegen_source_v05b.png"
SIZE = (314, 206)
SCALE = 4
PANEL_BG = (14, 31, 37)
WHITE = (233, 230, 219)
MINT = (164, 205, 194)
GOLD = (224, 187, 127)


def rgb(path):
    with Image.open(path) as im:
        return im.convert("RGB")


def text(draw, pos, s, size=17, color=WHITE):
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(pos, s, font=f, fill=color)


def registered_cutout(path, box, colors, name, min_brightness=None):
    """Threshold alpha to 1-bit, crop model output and place on explicit grid."""
    x, y, w, h = box
    with Image.open(path) as raw:
        assert raw.mode == "RGBA", (name, raw.mode)
        mask = raw.getchannel("A").point(lambda a: 255 if a >= 128 else 0)
        if min_brightness is not None:
            # The generated burst includes a dark semitransparent visual haze.
            # Exclude it mechanically so only high-contrast water clusters remain.
            color_gate = raw.convert("RGB").convert("L").point(
                lambda v: 255 if v >= min_brightness else 0
            )
            mask = ImageChops.darker(mask, color_gate)
        source_bbox = mask.getbbox()
        assert source_bbox is not None, name
        cutout = raw.crop(source_bbox)
        cutout.putalpha(mask.crop(source_bbox))
        assert cutout.size[0] > 100 and cutout.size[1] > 100
    cutout = cutout.resize((w, h), Image.Resampling.NEAREST)
    alpha = cutout.getchannel("A").point(lambda a: 255 if a >= 128 else 0)
    foreground = cutout.convert("RGB").quantize(
        colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE
    ).convert("RGBA")
    foreground.putalpha(alpha)
    overlay = Image.new("RGBA", SIZE, (0, 0, 0, 0))
    overlay.paste(foreground, (x, y), foreground)
    # Paste with its own alpha can double-multiply pixels; restore binary alpha.
    positioned = Image.new("L", SIZE, 0)
    positioned.paste(alpha, (x, y))
    overlay.putalpha(positioned)
    assert set(overlay.getchannel("A").get_flattened_data()) <= {0, 255}
    bounds = overlay.getchannel("A").getbbox()
    assert bounds and x <= bounds[0] <= x + 4 and bounds[2] <= x + w, (name, bounds)
    assert bounds[1] == y and bounds[3] <= y + h, (name, bounds)
    overlay.save(HERE / f"restroom_{name}_registered_overlay_v05_1x.png")
    return overlay, source_bbox


def composite(base, *overlays):
    result = base.convert("RGBA")
    all_alpha = Image.new("L", SIZE, 0)
    for overlay in overlays:
        result = Image.alpha_composite(result, overlay)
        all_alpha = ImageChops.lighter(all_alpha, overlay.getchannel("A"))
    result = result.convert("RGB")
    # No mutation of the approved v04 room anywhere outside action pixels.
    assert ImageChops.difference(base, result).getbbox() is not None
    for py in range(SIZE[1]):
        for px in range(SIZE[0]):
            if all_alpha.getpixel((px, py)) == 0:
                assert result.getpixel((px, py)) == base.getpixel((px, py))
    assert len(result.getcolors(65536)) <= 64, len(result.getcolors(65536))
    return result, all_alpha


def write_image(stem, im):
    path = HERE / f"{stem}_1x.png"
    im.save(path)
    zoom = im.resize((SIZE[0] * SCALE, SIZE[1] * SCALE), Image.Resampling.NEAREST)
    zpath = HERE / f"{stem}_exact4x.png"
    zoom.save(zpath)
    assert ImageChops.difference(zoom, im.resize(zoom.size, Image.Resampling.NEAREST)).getbbox() is None
    return path, zpath


def comparison(base, contained, active):
    canvas = Image.new("RGB", (1430, 1060), PANEL_BG)
    d = ImageDraw.Draw(canvas)
    text(d, (28, 20), "CHAPTER 4  /  RESTROOM CONDITIONAL STATES v05  /  1x REVIEW", 26)
    text(d, (28, 61), "Same muted v04 backdrop; workers and leak are separate registered layers", 17, MINT)
    xs = [28, 378, 728, 1078]
    rows = [
        ("EMPTY / ACCEPTED BACKDROP", [BASE_PATH, BASE_PATH, BASE_PATH, BASE_PATH]),
        ("SOURCE / ORIGINAL APPROVED B2-18", [REFS / "restroom-contained-main.png", REFS / "restroom-active-leak-main.png", REFS / "restroom-flood-onset-main.png", REFS / "restroom-stall-lifting-main.png"]),
        ("NEW / ALIGNED CONDITIONAL", [BASE_PATH, HERE / "restroom_contained_workers_v05_1x.png", HERE / "restroom_active_leak_v05_1x.png", BASE_PATH]),
    ]
    headings = ["EMPTY", "CONTAINED", "ACTIVE LEAK", "FLOOD / LIFT NEXT"]
    for x, heading in zip(xs, headings):
        text(d, (x, 115), heading, 17, GOLD)
    for label, paths, y in [(r[0], r[1], y) for r, y in zip(rows, (165, 447, 729))]:
        text(d, (28, y - 25), label, 15, MINT)
        for x, path in zip(xs, paths):
            canvas.paste(rgb(path), (x, y))
    text(d, (28, 962), "Geometry and muted color remain fixed. No worker or water is baked into the empty room.", 17, GOLD)
    text(d, (28, 992), "UNSELECTED PROXIES: resized source cutouts; visible at native 1x, exact 4x on separate sheets.", 16)
    text(d, (28, 1022), "Needs independent native-pixel cluster cleanup, narrative sign-off and final state selection.", 16)
    canvas.save(HERE / "restroom_v05_conditional_1x_comparison.png")


def four_x_review(stem, caption, comparison_image):
    canvas = Image.new("RGB", (1640, 1090), PANEL_BG)
    d = ImageDraw.Draw(canvas)
    text(d, (26, 18), f"RESTROOM {caption}  /  v05 REVIEW / EXACT NEAREST 4x", 26)
    text(d, (26, 59), "UNSELECTED SOURCE-DERIVED CONCEPT PROXY, NOT NATIVE-PIXEL PRODUCTION ART", 17, GOLD)
    canvas.paste(rgb(HERE / f"{stem}_exact4x.png"), (28, 112))
    text(d, (1320, 112), "1x final look", 18, MINT)
    canvas.paste(rgb(HERE / f"{stem}_1x.png"), (1320, 150))
    text(d, (1320, 383), "Selected B2-18", 18, MINT)
    canvas.paste(rgb(comparison_image), (1320, 419))
    for i, line in enumerate([
        "Backdrop locked to v04.",
        "64 colors or fewer.",
        "Hard binary alpha.",
        "Actors sized to doors.",
        "Native cluster polish pending.",
    ]):
        text(d, (1320, 685 + i * 27), line, 14)
    text(d, (28, 971), "Every unmasked backdrop pixel equals accepted muted Restroom v04; no resampling of the room.", 16, GOLD)
    text(d, (28, 1004), "Pixelation at exact 4x is a QA display property; image-generated actors still require handcraft.", 16)
    canvas.save(HERE / f"{stem}_1x_4x_review.png")


def style_board():
    canvas = Image.new("RGB", (1430, 880), PANEL_BG)
    d = ImageDraw.Draw(canvas)
    text(d, (27, 17), "CH4 RESTROOM v05  /  CH2 SELECTED + CURRENT APPROVED CH5 BENCHMARKS", 24)
    text(d, (27, 61), "All previews shown at native 314x206 1x; B11 deaths are distinct from main-scene design.", 16, MINT)
    xs = [28, 378, 728, 1078]
    items = [
        ("CH4 / CONTAINED", HERE / "restroom_contained_workers_v05_1x.png"),
        ("CH4 / ACTIVE LEAK", HERE / "restroom_active_leak_v05_1x.png"),
        ("CH2 / SELECTED", ROOT / "assets/selected/art/scenes/biology_park/conveniences_bureau.png"),
        ("CH5 B10 / APPROVED", P5 / "reference_ch5_b10_service_depot_approved_1x.png"),
        ("CH4 / EMPTY v04", BASE_PATH),
        ("B2-18 / ORIGINAL LEAK", REFS / "restroom-active-leak-main.png"),
        ("CH5 B11 / FENCE", HERE / "reference_ch5_b11_perimeter_owner_approved_1x.png"),
        ("CH5 B11 / FOAM", HERE / "reference_ch5_b11_foam_owner_approved_1x.png"),
    ]
    for i, (label, path) in enumerate(items):
        row, col = divmod(i, 4)
        y = 148 + row * 322
        text(d, (xs[col], y - 32), label, 16, GOLD)
        im = rgb(path)
        assert im.size == SIZE, (label, im.size)
        canvas.paste(im, (xs[col], y))
    text(d, (28, 797), "CH5 B11 approved on draft PR #62 while this batch was in progress; B12/B13 not yet approved.", 16, MINT)
    text(d, (28, 827), "Comparison benchmarks guide color, scale and cluster clarity; no reference is copied into Ch4.", 16)
    canvas.save(HERE / "restroom_v05_ch2_ch5_b10_b11_native_style_board.png")


def main():
    base = rgb(BASE_PATH)
    assert base.size == SIZE and len(base.getcolors(65536)) == 40
    workers, worker_source_bbox = registered_cutout(WORKER_SOURCE, (55, 121, 74, 56), 17, "workers")
    water, leak_source_bbox = registered_cutout(LEAK_SOURCE, (101, 104, 35, 35), 6, "leak", min_brightness=136)
    contained, contained_mask = composite(base, workers)
    # Stream falls in front of the helper's near arm instead of disappearing
    # entirely behind him. The water source stays on its own binary layer.
    active, active_mask = composite(base, workers, water)
    write_image("restroom_contained_workers_v05", contained)
    write_image("restroom_active_leak_v05", active)
    comparison(base, contained, active)
    style_board()
    four_x_review("restroom_contained_workers_v05", "CONTAINED", REFS / "restroom-contained-main.png")
    four_x_review("restroom_active_leak_v05", "ACTIVE LEAK", REFS / "restroom-active-leak-main.png")
    print(f"Worker source bbox={worker_source_bbox}, water source bbox={leak_source_bbox}")
    print(f"workers pixels={sum(contained_mask.get_flattened_data())//255}; active mask pixels={sum(active_mask.get_flattened_data())//255}")
    print(f"contained unique colors={len(contained.getcolors(65536))}; active={len(active.getcolors(65536))}")
    print("Approval backdrop preserved outside binary-alpha effects; no canonical scene touched.")


if __name__ == "__main__":
    main()
