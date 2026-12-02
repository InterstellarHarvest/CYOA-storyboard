#!/usr/bin/env python3
"""Ch4 Restroom v08: native-grid Eddie identity and single-character flood staging.

No source-derived art becomes approved production art through this script.
The accepted muted architectural plate and selected references remain immutable.
"""

from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ART = HERE.parent
ROOT = HERE.parents[3]
P6, P7, P8, P9 = (ART / f"pilot{i:02d}" for i in (6, 7, 8, 9))
SIZE = (314, 206)
BG = (14, 31, 37)
WHITE, GOLD, MINT = (233, 230, 219), (224, 187, 127), (164, 205, 194)


def read(path, mode="RGB"):
    with Image.open(path) as image:
        return image.convert(mode)


def c(rgb):
    return (*rgb, 255)


def caption(draw, at, words, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(at, words, font=font, fill=color)


def isolate_plumber():
    """Keep source-derived kneeling mustached plumber; remove duplicate helper."""
    layer = read(P7 / "restroom_workers_registered_overlay_v05_1x.png", "RGBA")
    pixels = layer.load()
    for y in range(115, 180):
        for x in range(98, 140):
            pixels[x, y] = (0, 0, 0, 0)
    # A few exposed edge pixels around the old assistant's left-reaching hand.
    for y in range(122, 155):
        for x in range(95, 98):
            if y < 140:
                pixels[x, y] = (0, 0, 0, 0)
    layer.save(HERE / "restroom_plumber_isolated_v08_1x.png")
    return layer


def draw_eddie():
    """Retained manual silhouette trial; superseded by registered portrait match.

    Dark tousled hair, soft blue-gray work shirt, cap, slim upright silhouette;
    intentionally unlike the older kneeling mustached plumber in tan/overalls.
    """
    layer = Image.new("RGBA", SIZE)
    d = ImageDraw.Draw(layer)
    ink = c((18, 39, 37))
    hair = c((49, 47, 41))
    skin, light_skin, shade = c((212, 197, 176)), c((227, 209, 183)), c((209, 159, 116))
    shirt, shirt_light, shirt_dark = c((53, 83, 79)), c((95, 125, 114)), c((42, 73, 69))
    pants, boot, brass = c((75, 89, 84)), c((70, 64, 57)), c((159, 110, 38))

    # Two planted but unequal legs: Eddie is upright and startled, not kneeling.
    d.polygon([(113, 154), (120, 154), (120, 160), (118, 170), (116, 172),
               (110, 171), (112, 162)], fill=pants)
    d.line([(113, 154), (111, 166), (110, 172)], fill=ink, width=1)
    d.polygon([(121, 154), (128, 153), (130, 160), (132, 169), (129, 173),
               (124, 173), (120, 162)], fill=pants)
    d.line([(125, 158), (129, 171)], fill=shirt_dark)
    d.polygon([(109, 170), (117, 170), (119, 174), (107, 175)], fill=boot)
    d.polygon([(126, 170), (133, 169), (137, 173), (137, 175), (126, 175)], fill=boot)
    d.line([(107, 175), (119, 175)], fill=ink)
    d.line([(125, 175), (137, 175)], fill=ink)

    # Shirt/shoulders, tapered waist, rolled sleeves and contrasting stitching.
    d.polygon([(111, 134), (121, 134), (128, 139), (130, 151),
               (126, 156), (112, 156), (108, 146)], fill=shirt, outline=ink)
    d.polygon([(112, 136), (121, 137), (125, 147), (123, 153), (114, 151)], fill=shirt_light)
    d.line([(119, 137), (121, 154)], fill=shirt_dark)
    d.line([(113, 143), (117, 144)], fill=shirt_dark)
    d.line([(122, 143), (126, 144)], fill=shirt_dark)
    d.point((116, 145), fill=brass)
    d.point((125, 145), fill=brass)
    d.line([(112, 155), (129, 155)], fill=ink, width=2)
    d.rectangle((121, 155, 123, 156), fill=brass)

    # Left arm holds a defensive bent position; right arm reaches to the pipe.
    d.polygon([(111, 138), (106, 141), (102, 148), (106, 150),
               (112, 146), (115, 141)], fill=shirt, outline=ink)
    d.polygon([(101, 145), (105, 145), (108, 149), (105, 153), (100, 150)], fill=skin, outline=shade)
    d.polygon([(126, 138), (131, 137), (134, 141), (133, 147),
               (128, 147), (125, 143)], fill=shirt, outline=ink)
    d.line([(132, 139), (133, 142)], fill=shirt_light)
    d.polygon([(132, 139), (133, 135), (136, 134), (139, 138),
               (137, 143), (134, 144)], fill=skin, outline=shade)
    d.point((136, 135), fill=light_skin)

    # Neck, youthful angular face, ear, dark curls and peaked cap.
    d.rectangle((117, 132, 121, 137), fill=shade)
    d.polygon([(112, 123), (121, 121), (127, 125), (127, 131),
               (123, 136), (116, 135), (112, 131)], fill=skin, outline=ink)
    d.polygon([(114, 126), (121, 125), (123, 130), (120, 133), (115, 131)], fill=light_skin)
    d.point((113, 129), fill=shade)
    d.point((125, 130), fill=ink)
    d.line([(122, 133), (124, 134)], fill=shirt_dark)
    d.point((122, 127), fill=ink)  # anxious eye
    d.point((126, 129), fill=shade)  # nose
    d.polygon([(111, 122), (113, 118), (121, 116), (126, 118),
               (129, 121), (126, 124), (112, 125)], fill=hair)
    d.line([(114, 118), (122, 117), (128, 119)], fill=shirt_light, width=2)
    d.polygon([(122, 122), (131, 121), (132, 123), (124, 125)], fill=shirt_dark)
    d.line([(125, 124), (132, 124)], fill=ink)
    d.point((113, 125), fill=hair)
    d.point((115, 124), fill=hair)

    assert set(layer.getchannel("A").get_flattened_data()) <= {0, 255}
    layer.save(HERE / "restroom_eddie_young_native_sprite_v08_1x.png")
    return layer


def register_portrait_matched_eddie(palette):
    """Convert an identity-guided *source proxy* to one hard-edge native-sized sprite.

    This is nearest-sampled registration, NOT independent native-pixel craft.
    The source is preserved byte-for-byte for later redrawing and provenance.
    """
    source = HERE / "restroom_eddie_action_transparent_imagegen_source_v08.png"
    raw = read(source, "RGBA")
    alpha = raw.getchannel("A").point(lambda a: 255 if a >= 128 else 0)
    bbox = alpha.getbbox()
    assert bbox and raw.width > 900 and raw.height > 1400
    sprite = raw.crop(bbox)
    sprite.putalpha(alpha.crop(bbox))
    sprite = sprite.resize((35, 54), Image.Resampling.NEAREST)
    mask = sprite.getchannel("A").point(lambda a: 255 if a >= 128 else 0)
    sample = sprite.convert("RGB")
    mapped = Image.new("RGB", sample.size)
    src, dest = sample.load(), mapped.load()
    lookup = {}
    for y in range(sample.height):
        for x in range(sample.width):
            rgb = src[x, y]
            if rgb not in lookup:
                lookup[rgb] = min(palette, key=lambda p: sum((p[k] - rgb[k]) ** 2 for k in range(3)))
            dest[x, y] = lookup[rgb]
    sprite = mapped.convert("RGBA")
    sprite.putalpha(mask)
    layer = Image.new("RGBA", SIZE)
    layer.paste(sprite, (107, 115))
    full_mask = Image.new("L", SIZE)
    full_mask.paste(mask, (107, 115))
    layer.putalpha(full_mask)
    assert set(layer.getchannel("A").get_flattened_data()) <= {0, 255}
    layer.save(HERE / "restroom_eddie_portrait_matched_registered_v08_1x.png")
    return layer


def rig_with_hatch():
    rig = read(P9 / "restroom_crane_stall_hand_rigged_overlay_v07_1x.png", "RGBA")
    d = ImageDraw.Draw(rig)
    ink, steel, light = c((18, 39, 37)), c((79, 113, 107)), c((160, 165, 153))
    # State-specific opening through the upper-right ceiling, not a permanent
    # alteration to the accepted empty room or its fluorescent light.
    d.polygon([(284, 0), (308, 0), (305, 8), (287, 8)], fill=ink)
    d.line([(285, 1), (288, 9), (304, 9), (307, 1)], fill=steel)
    d.line([(289, 8), (303, 8)], fill=light)
    rig.save(HERE / "restroom_crane_with_ceiling_hatch_v08_1x.png")
    return rig


def composite(base, overlays, stem, allowed):
    out = base.convert("RGBA")
    coverage = Image.new("L", SIZE)
    for layer in overlays:
        assert set(layer.getchannel("A").get_flattened_data()) <= {0, 255}
        out = Image.alpha_composite(out, layer)
        coverage = ImageChops.lighter(coverage, layer.getchannel("A"))
    rgb = out.convert("RGB")
    bp, rp, mask = base.load(), rgb.load(), coverage.load()
    for y in range(206):
        for x in range(314):
            if mask[x, y] == 0:
                assert bp[x, y] == rp[x, y]
    assert set(rgb.get_flattened_data()) <= allowed
    assert len(rgb.getcolors(65536)) <= 64
    rgb.save(HERE / f"{stem}_1x.png")
    zoom = rgb.resize((1256, 824), Image.Resampling.NEAREST)
    zoom.save(HERE / f"{stem}_exact4x.png")
    print(f"{stem}: {len(rgb.getcolors(65536))} colors")
    return rgb


def overview():
    canvas = Image.new("RGB", (1430, 825), BG)
    d = ImageDraw.Draw(canvas)
    caption(d, (27, 20), "CHAPTER 4 / RESTROOM v08 / EDDIE IDENTITY + STORY STAGING", 24)
    caption(d, (27, 59), "Portrait-matched young Eddie; no duplicate Eddie in the flood scene", 16, MINT)
    xs = [28, 378, 728, 1078]
    rows = [
        [("EMPTY / LOCKED", P6 / "restroom_empty_approved_layout_muted_v04_1x.png"),
         ("CONTAINED / NEW", HERE / "restroom_contained_v08_1x.png"),
         ("ACTIVE / NEW", HERE / "restroom_active_v08_1x.png"),
         ("FLOOD / ONE EDDIE", HERE / "restroom_flood_v08_1x.png")],
        [("CRANE / HATCH", HERE / "restroom_crane_v08_1x.png"),
         ("CH2 / SELECTED", ROOT / "assets/selected/art/scenes/biology_park/conveniences_bureau.png"),
         ("CH5 B10 / APPROVED", ART / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"),
         ("ORIGINAL B2-18 FLOOD", ROOT / "tools/prologue-art-lab/assets/approved/conditional-production-references/chapter-04/b2-18/restroom-flood-onset-main.png")],
    ]
    for ri, row in enumerate(rows):
        y = 144 + ri * 313
        for x, (title, path) in zip(xs, row):
            caption(d, (x, y - 30), title, 14, GOLD)
            im = read(path)
            assert im.size == SIZE
            canvas.paste(im, (x, y))
    caption(d, (28, 733), "Architectural base, Ch2 and Ch5 references remain unchanged. All new scenes UNSELECTED.", 16, GOLD)
    caption(d, (28, 766), "Figures and stall body remain source-derived proxies needing native-pixel final craft.", 16)
    canvas.save(HERE / "restroom_v08_four_state_1x_overview.png")


def detail(stem, title, old):
    board = Image.new("RGB", (1650, 1060), BG)
    d = ImageDraw.Draw(board)
    caption(d, (26, 20), f"CH4 RESTROOM / {title} / EXACT 4x", 25)
    caption(d, (26, 60), "Portrait-matched Eddie source proxy; one-character flood staging, UNSELECTED", 16, GOLD)
    board.paste(read(HERE / f"{stem}_exact4x.png"), (28, 116))
    caption(d, (1320, 117), "New v08 at 1x", 18, MINT)
    board.paste(read(HERE / f"{stem}_1x.png"), (1320, 151))
    caption(d, (1320, 386), "Previous 1x", 18, MINT)
    board.paste(read(old), (1320, 420))
    caption(d, (28, 982), "Exact 314x206 RGB source; 1256x824 4x nearest inspection with no smoothing", 16, GOLD)
    caption(d, (28, 1013), "No selected art, story, registry, merge or publication changed.", 16)
    board.save(HERE / f"{stem}_1x_4x_review.png")


def main():
    base = read(P6 / "restroom_empty_approved_layout_muted_v04_1x.png")
    allowed = set(read(P7 / "restroom_active_leak_v05_1x.png").get_flattened_data())
    # Four quiet blue/slate shades distinguish Eddie from the older plumber;
    # remain below 64 colors per composed scene, without dithering.
    allowed.update({(62, 85, 94), (100, 123, 128), (77, 77, 86), (138, 152, 148)})
    draw_eddie()  # Preserve the deliberately rejected too-chunky grid-only trial.
    plumber, eddie = isolate_plumber(), register_portrait_matched_eddie(sorted(allowed))
    jet = read(P9 / "restroom_native_wall_jet_overlay_v07_1x.png", "RGBA")
    flood = read(P8 / "restroom_flood_floor_registered_overlay_v06_1x.png", "RGBA")
    basket = read(P8 / "restroom_eddie_basket_registered_overlay_v06_1x.png", "RGBA")
    wake = read(P9 / "restroom_native_basket_wake_overlay_v07_1x.png", "RGBA")
    rig = rig_with_hatch()
    composite(base, [plumber, eddie], "restroom_contained_v08", allowed)
    composite(base, [jet, plumber, eddie], "restroom_active_v08", allowed)
    # CRITICAL: no stationary young Eddie as well as an Eddie on the basket.
    composite(base, [jet, plumber, flood, basket, wake], "restroom_flood_v08", allowed)
    composite(base, [plumber, eddie, rig], "restroom_crane_v08", allowed)
    overview()
    for stem, title, old in [
        ("restroom_active_v08", "DISTINCT APPRENTICE", P9 / "restroom_active_leak_native_jet_v07_1x.png"),
        ("restroom_flood_v08", "ONE EDDIE ON BASKET", P9 / "restroom_flood_eddie_native_detail_v07_1x.png"),
        ("restroom_crane_v08", "VISIBLE CEILING HATCH", P9 / "restroom_crane_stall_native_rig_v07_1x.png"),
    ]:
        detail(stem, title, old)
    print("Background pixels unchanged outside independent temporary action masks.")


if __name__ == "__main__":
    main()
