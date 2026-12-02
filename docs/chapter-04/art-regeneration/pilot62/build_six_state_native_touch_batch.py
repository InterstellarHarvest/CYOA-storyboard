#!/usr/bin/env python3
"""Pilot 62: six tightly scoped native-grid Chapter 4 art touch candidates.

Review-only, source-hash-locked. No canonical/selected files are written.
New markmaking is authored at the 314x206 native grid, no resampling for art.
"""

from hashlib import sha256
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ART = HERE.parent
ROOT = HERE.parents[3]
SIZE, FOUR = (314, 206), (1256, 824)
BG = (14, 31, 37)
PALE = (233, 230, 219)
GOLD = (224, 187, 127)
MINT = (164, 205, 194)
CH2 = ROOT / "assets/selected/art/scenes/biology_park/conveniences_bureau.png"
CH5 = ART / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
ACTOR = ART / "pilot25/porter_chair_approved_scale_native_detail_v02_rgba.png"
ACTOR_SHA = "e2a79d1ed3c403a66b7521a66496f6fcb6880e7fdf548ea4f0c19a1376d284db"
SOURCES = {
    "restroom_active": (ART / "pilot10/restroom_active_v08_1x.png", "62526b2a1d3048bc26d37feaf6aaea44124cfe4e44485ee6c4e85ffb025d5cf2"),
    "restroom_flood": (ART / "pilot10/restroom_flood_v08_1x.png", "c0baa74a7639c31715d6ed4f85fb844f05c99313faa0c0e20d94da456ae3bc6b"),
    "corridor_dry": (ART / "pilot51/public_corridor_sign_color_v04_dry_40c_1x.png", "4fe64e78abb3a41f209740319fbaf12e45a0a78118c03ad6a8966c43ce6e1d14"),
    "corridor_flood": (ART / "pilot51/public_corridor_sign_color_v04_flood_40c_1x.png", "b1372ada2c540e23407d1312f5836e6bc65341854e96d1868214c55442921866"),
    "passage_empty": (ART / "pilot54/service_passage_quiet_v02_bg48c_empty_1x.png", "435545a76082c904c2af7dccd34c6b5814545da2f48c127727f2109f3125891e"),
    "passage_action": (ART / "pilot54/service_passage_quiet_v02_bg48c_action_1x.png", "8e88ea6e6d2bc6ec0fd8e6323a024b094842a8317c5e6f8a175edf805d3b1d8a"),
}
STEM = "native_touch_v01"

FONT3 = {
    "S": ("111", "100", "111", "001", "111"),
    "T": ("111", "010", "010", "010", "010"),
    "A": ("010", "101", "111", "101", "101"),
    "F": ("111", "100", "110", "100", "100"),
}


def read(path):
    with Image.open(path) as im:
        assert im.size == SIZE and im.mode == "RGB", path
        return im.copy()


def label(draw, where, value, size=15, color=PALE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(where, value, fill=color, font=font)


def letters(d, word, x, y, color, spacing=1, slope=0):
    """Small native-grid glyphs, one solid pixel per authored matrix cell."""
    for i, char in enumerate(word):
        pattern = FONT3[char]
        sx, sy = x + i * (3 + spacing), y + i * slope // 4
        for yy, row in enumerate(pattern):
            for xx, bit in enumerate(row):
                if bit == "1":
                    d.point((sx + xx, sy + yy), fill=color)


def restroom_jet(im):
    d = ImageDraw.Draw(im)
    # One connected, tapering stream with a clear highlight; stays between
    # Eddie's broken pipe at right and the sink splash at left. Four broad
    # color clusters, not noise/dither or a newly invented pipe fixture.
    mid, bright, edge = (145, 174, 170), (197, 207, 184), (79, 113, 107)
    d.line([(111, 130), (106, 132), (100, 135), (95, 137), (91, 139)], fill=mid, width=2)
    d.line([(111, 130), (106, 131), (101, 134), (96, 136), (93, 138)], fill=bright, width=1)
    d.line([(92, 140), (92, 147), (90, 151)], fill=edge, width=1)
    d.line([(91, 141), (91, 148)], fill=bright, width=1)
    d.line([(89, 150), (94, 151)], fill=mid, width=1)
    d.point((95, 153), fill=bright)
    return (86, 125, 132, 159)


def restroom_basket(im):
    d = ImageDraw.Draw(im)
    # Keep Eddie's exact original figure, feet, and light towel bundles.
    # Re-cluster the mottled wicker body into intentional long reed bands.
    wicker, shadow, glint = (113, 111, 83), (79, 65, 55), (163, 145, 95)
    d.polygon([(192, 183), (227, 182), (233, 188), (198, 191)], fill=wicker)
    d.line([(191, 183), (198, 187), (231, 188)], fill=shadow, width=1)
    d.line([(196, 185), (226, 185)], fill=glint, width=1)
    d.line([(199, 189), (230, 189)], fill=shadow, width=1)
    for x in (194, 201, 208, 215, 222, 229):
        d.line([(x, 184), (x+2, 188)], fill=shadow, width=1)
        d.line([(x+3, 186), (x+4, 187)], fill=glint, width=1)
    # Only two controlled contact ripples; the original flood depth stays.
    d.line([(179, 189), (184, 190), (191, 190)], fill=(197, 207, 184), width=1)
    d.line([(232, 192), (239, 193), (245, 193)], fill=(197, 207, 184), width=1)
    return (178, 181, 246, 194)


def corridor_staff(im, flooded=False):
    d = ImageDraw.Draw(im)
    gold = (218, 159, 89) if flooded else (220, 170, 106)
    ink = (35, 44, 59) if flooded else (40, 32, 25)
    rim = (119, 77, 49) if flooded else (115, 75, 48)
    # Repaint the whole *existing* slanted plaque interior so source glyph
    # fragments cannot ghost underneath the deliberate 3x5 STAFF lettering.
    # The sign stays on the same perspective plane and door.
    d.polygon([(25, 60), (54, 66), (54, 81), (25, 75)], fill=rim)
    d.polygon([(26, 61), (53, 67), (53, 79), (26, 74)], fill=gold)
    letters(d, "STAFF", 29, 67, ink, spacing=1, slope=1)
    if flooded:
        # A legible floating placard stays in the foreground, with just two
        # connected highlight strokes at its water contact, not foam dither.
        d.line([(180, 191), (187, 192), (192, 192)], fill=(195, 211, 202), width=1)
        d.line([(233, 191), (240, 192), (245, 191)], fill=(149, 168, 137), width=1)
        return (25, 60, 246, 193)
    return (25, 60, 55, 82)


def passage_staff(im):
    d = ImageDraw.Draw(im)
    # Original ~15px plaque blurred A/F together. Enlarge just the plaque
    # *within* the existing STAFF door to a readable 19px 3x5 label.
    brass, border, ink = (228, 192, 138), (56, 66, 54), (38, 44, 42)
    d.rectangle((147, 87, 169, 102), fill=border)
    d.rectangle((148, 88, 168, 100), fill=brass)
    letters(d, "STAFF", 149, 91, ink)
    d.line([(150, 99), (166, 99)], fill=(98, 53, 51), width=1)
    return (147, 87, 170, 103)


def diff_scope(src, out, box):
    x0, y0, x1, y1 = box
    changed = [(x, y) for y in range(206) for x in range(314)
               if src.getpixel((x, y)) != out.getpixel((x, y))]
    assert changed
    assert all(x0 <= x < x1 and y0 <= y < y1 for x, y in changed), (box, changed[:8])
    return len(changed), ImageChops.difference(src, out).getbbox()


def build():
    assert sha256(ACTOR.read_bytes()).hexdigest() == ACTOR_SHA
    with Image.open(ACTOR) as actor_open:
        actor = actor_open.convert("RGBA")
    alpha = actor.getchannel("A")
    assert alpha.getbbox() == (54, 84, 131, 160)
    assert set(alpha.get_flattened_data()) <= {0, 255}
    source, output, scopes = {}, {}, {}
    for key, (path, sha) in SOURCES.items():
        assert sha256(path.read_bytes()).hexdigest() == sha, path
        source[key] = read(path)
    for key in SOURCES:
        out = source[key].copy()
        if key == "restroom_active":
            scope = restroom_jet(out)
        elif key == "restroom_flood":
            scope = restroom_basket(out)
        elif key.startswith("corridor"):
            scope = corridor_staff(out, flooded=key.endswith("flood"))
        elif key == "passage_empty":
            scope = passage_staff(out)
        else:
            # Compose the exact original actor onto the *same* retouched
            # reusable background; no second, independently altered chair.
            out = Image.alpha_composite(output["passage_empty"].convert("RGBA"), actor).convert("RGB")
            scope = (147, 87, 170, 103)
        assert out.size == SIZE and out.mode == "RGB"
        original_colors = set(source[key].get_flattened_data())
        assert set(out.get_flattened_data()) <= original_colors, key
        assert len(out.getcolors(65536)) <= len(source[key].getcolors(65536)), key
        n, bbox = diff_scope(source[key], out, scope)
        scopes[key] = (n, bbox)
        output[key] = out
        out.save(HERE / f"{key}_{STEM}_1x.png")
        four = out.resize(FOUR, Image.Resampling.NEAREST)
        four.save(HERE / f"{key}_{STEM}_exact4x.png")
        assert four.resize(SIZE, Image.Resampling.NEAREST).tobytes() == out.tobytes()
        print(f"{key}: changed={n} bbox={bbox}, colors={len(out.getcolors(65536))}, exact4x")

    # Conditional porter/chair has exactly the same binary-alpha pixels;
    # all action/empty differences must equal the stored actor mask.
    empty, action = output["passage_empty"], output["passage_action"]
    old_action = source["passage_action"]
    for a, e, old, m in zip(action.get_flattened_data(), empty.get_flattened_data(),
                             old_action.get_flattened_data(), alpha.get_flattened_data()):
        if m == 0:
            assert a == e
        else:
            assert a == old
    native_overview(source, output)
    exact_crops(source, output)


def native_overview(source, output):
    panel = Image.new("RGB", (1434, 881), BG)
    d = ImageDraw.Draw(panel)
    label(d, (24, 14), "CH4 / SIX-IMAGE NATIVE-PIXEL FINISHING BATCH / PILOT 62", 22)
    label(d, (24, 47), "Review-only candidates. Three state families, old / touched pairs at true game 1x.", 15, MINT)
    rows = [
        ("RESTROOM", ["restroom_active", "restroom_flood"]),
        ("PUBLIC CORRIDOR", ["corridor_dry", "corridor_flood"]),
        ("SERVICE PASSAGE", ["passage_empty", "passage_action"]),
    ]
    for i, (name, pair) in enumerate(rows):
        y = 126 + i*246
        label(d, (24, y-31), name, 16, GOLD)
        for j, key in enumerate(pair):
            for k, im in enumerate((source[key], output[key])):
                x = 24 + (j*2+k)*347
                label(d, (x, y-17), f"{key.upper()} / {'PRIOR' if k==0 else 'v01 NATIVE TOUCH'}", 12, MINT if k else GOLD)
                panel.paste(im, (x, y))
    label(d, (24, 861), "All images 314x206 RGB. Selected assets unchanged. v01 is a direction study, NOT final-art signoff.", 14, GOLD)
    panel.save(HERE / "pilot62_six_image_native_1x_batch_contact_sheet.png")


def exact_crops(source, output):
    # Before/after true nearest-4x localized material craft checks.
    panel = Image.new("RGB", (1260, 990), BG)
    d = ImageDraw.Draw(panel)
    label(d, (24, 16), "CH4 / PILOT 62 / EXACT NEAREST 4x DETAIL INSPECTION", 22)
    label(d, (24, 49), "In each pair, left is prior; right is the native-grid touched candidate.", 15, MINT)
    crops = [
        ("RESTROOM / PIPE JET", "restroom_active", (82, 122, 136, 161)),
        ("RESTROOM / EDDIE & BASKET", "restroom_flood", (177, 158, 247, 200)),
        ("PUBLIC CORRIDOR / STAFF", "corridor_dry", (19, 54, 57, 82)),
        ("PUBLIC CORRIDOR / FLOOD CONTACT", "corridor_flood", (180, 164, 250, 198)),
        ("SERVICE PASSAGE / STAFF", "passage_empty", (142, 82, 174, 110)),
        ("SERVICE PASSAGE / CONDITIONAL", "passage_action", (142, 82, 174, 110)),
    ]
    for i, (name, key, bounds) in enumerate(crops):
        row, col = divmod(i, 2)
        x, y = 22 + col*625, 110 + row*290
        label(d, (x, y-24), name, 15, GOLD)
        for j, frame in enumerate((source[key], output[key])):
            crop = frame.crop(bounds).resize(((bounds[2]-bounds[0])*4, (bounds[3]-bounds[1])*4), Image.Resampling.NEAREST)
            panel.paste(crop, (x+j*310, y))
    label(d, (24, 972), "No intermediate-scale smoothing; no source scene or actor substitution. UNSELECTED review variants.", 14, GOLD)
    panel.save(HERE / "pilot62_six_image_exact4x_detail_sheet.png")


if __name__ == "__main__":
    build()
