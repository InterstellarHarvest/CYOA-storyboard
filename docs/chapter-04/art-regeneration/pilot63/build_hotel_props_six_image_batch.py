#!/usr/bin/env python3
"""Pilot 63: six object-isolated, native-grid Chapter 4 finishing studies.

Works only on approved review composites. No selected/canonical art writes.
Draws deterministic 1x pixels; 4x companion files are exact nearest-neighbor.
"""

from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ART = HERE.parent
ROOT = HERE.parents[3]
SIZE, FOUR = (314, 206), (1256, 824)
INK, PALE, GOLD, MINT = (17, 32, 39), (238, 232, 222), (224, 180, 112), (158, 207, 190)
STEM = "prop_touch_v01"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/conveniences_bureau.png"
CH5 = ART / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
SOURCES = {
    "staff_storage": (ART / "pilot45/staff_lavatory_quiet_v06_storage_40c_1x.png", "0d385ce3c09af3e6380e83705277c5942c6d168f012b2e47270d221f034a89af"),
    "staff_sold": (ART / "pilot45/staff_lavatory_quiet_v06_sold_40c_1x.png", "5841f4b8bd98e6f15322e7fd4618bb2c62e49e75d85c584c435ddea6a50f439b"),
    "staff_permit": (ART / "pilot45/staff_lavatory_quiet_v06_permit_40c_1x.png", "6ca19e4fdc45ddb5e2c763bad4658b05ccd384cc51b42a8289220384ca63a569"),
    "loading_dock": (ART / "pilot39/loading_dock_quiet_v03_40c_1x.png", "f2bad1d21df6c57dbf5811e20225e5b3574e2567fc0a12f663b0a8d3a8e019cc"),
    "loading_lane": (ART / "pilot41/loading_lane_ch5_quiet_v04_40c_signs_1x.png", "9995df5ada264e0859711faa2b0b28366f81887f071e891de875015346c79ee1"),
    "bridal_lavatory": (ART / "pilot46/bridal_lavatory_quiet_v04_40c_1x.png", "818f8af6baec1dc0a515d2286830defcec566ffa67642a7817a2b980cee03819"),
}


def read(path):
    with Image.open(path) as im:
        assert im.size == SIZE and im.mode == "RGB", path
        return im.copy()


def nearest(im, target):
    return min(set(im.get_flattened_data()), key=lambda c: sum((c[i] - target[i]) ** 2 for i in range(3)))


def label(draw, xy, words, size=15, color=PALE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(xy, words, font=font, fill=color)


def staff_storage(im):
    d = ImageDraw.Draw(im)
    edge, light = nearest(im, (171, 119, 69)), nearest(im, (230, 182, 125))
    # A straight packaging-tape seam follows the center panel perspective.
    # Existing native FAVORS stamp remains untouched.
    d.line([(158, 99), (158, 116), (159, 122)], fill=edge, width=1)
    d.line([(160, 101), (160, 117)], fill=light, width=1)
    d.line([(148, 141), (176, 141)], fill=edge, width=1)
    d.line([(147, 154), (175, 154)], fill=light, width=1)
    return (147, 99, 177, 155)


def staff_sold(im):
    d = ImageDraw.Draw(im)
    deep, gold, pale = (110, 37, 36), nearest(im, (159, 121, 77)), nearest(im, (228, 195, 143))
    # Small ribbon knot and the attachment point for LOT 58's tag.
    d.line([(169, 119), (173, 120), (177, 119)], fill=deep, width=1)
    d.line([(174, 123), (176, 130), (175, 134)], fill=gold, width=1)
    d.point((176, 130), fill=pale)
    # Preserve the already native-painted '58', strengthen buff tag's
    # clipped outer edge to read as hanging paper instead of a loose blob.
    d.line([(184, 137), (184, 143), (182, 147)], fill=gold, width=1)
    d.line([(173, 147), (181, 147)], fill=pale, width=1)
    return (169, 119, 185, 148)


def staff_permit(im):
    d = ImageDraw.Draw(im)
    dark, brass, paper = nearest(im, (84, 69, 55)), nearest(im, (158, 113, 69)), nearest(im, (229, 215, 190))
    # On-seat clipboard receives a single connected metal clip and defined
    # bottom paper edge. No legible text is added and toilet geometry stays.
    d.rectangle((153, 118, 161, 120), fill=brass)
    d.rectangle((155, 118, 158, 119), fill=dark)
    d.line([(141, 146), (158, 148), (171, 139)], fill=dark, width=1)
    d.line([(143, 143), (151, 144)], fill=paper, width=1)
    return (141, 118, 172, 149)


def loading_dock(im):
    d = ImageDraw.Draw(im)
    dark, steel, glow = nearest(im, (36, 39, 31)), nearest(im, (107, 92, 75)), nearest(im, (189, 142, 72))
    # Replace just the high-frequency center hoist chain with six slightly
    # staggered oblong link clusters rather than a regular ladder. The winch,
    # lower hook, split cables,
    # chandelier, shipping crate and piano remain.
    d.rectangle((46, 39, 50, 70), fill=dark)
    for i, y in enumerate((40, 45, 50, 55, 60, 65)):
        x = 46 if i % 2 == 0 else 47
        d.line([(x, y), (x+2, y+1), (x+2, y+3), (x, y+4)], fill=steel, width=1)
        d.point((x+1, y+1), fill=glow)
    return (46, 39, 51, 71)


def loading_lane(im):
    d = ImageDraw.Draw(im)
    dark, metal, light = nearest(im, (55, 53, 51)), nearest(im, (130, 129, 116)), nearest(im, (209, 199, 170))
    # Refine two small staircase dolly wheel hubs / grounded lower axle.
    # The detached stair remains a freight object on the approved ramp.
    for x, y in ((147, 160), (190, 157)):
        # Recolor actual existing hub pixels, not new wheel silhouettes.
        d.line([(x-1, y), (x+1, y)], fill=metal, width=1)
        d.point((x, y), fill=light)
    d.line([(145, 163), (150, 163)], fill=dark, width=1)
    d.line([(188, 160), (192, 160)], fill=dark, width=1)
    return (145, 157, 193, 164)


def bridal_lavatory(im):
    d = ImageDraw.Draw(im)
    warm = nearest(im, (178, 136, 97))
    # Sparse, connected shelf-contact shadows beneath each DIFFERENT shell.
    # Never add a fixture, faucet or fourth seashell.
    d.line([(96, 127), (108, 127)], fill=warm, width=1)
    d.line([(148, 127), (169, 127)], fill=warm, width=1)
    d.line([(208, 126), (223, 126)], fill=warm, width=1)
    return (96, 126, 224, 128)


TOUCH = {
    "staff_storage": staff_storage,
    "staff_sold": staff_sold,
    "staff_permit": staff_permit,
    "loading_dock": loading_dock,
    "loading_lane": loading_lane,
    "bridal_lavatory": bridal_lavatory,
}


def checked_diff(before, after, zone):
    x0, y0, x1, y1 = zone
    changed = [(x, y) for y in range(206) for x in range(314)
               if before.getpixel((x, y)) != after.getpixel((x, y))]
    assert changed
    assert all(x0 <= x < x1 and y0 <= y < y1 for x, y in changed), (zone, changed[:8])
    return len(changed), ImageChops.difference(before, after).getbbox()


def build():
    src, out = {}, {}
    for key, (path, digest) in SOURCES.items():
        assert sha256(path.read_bytes()).hexdigest() == digest, path
        before = read(path)
        image = before.copy()
        zone = TOUCH[key](image)
        assert image.mode == "RGB" and image.size == SIZE
        assert set(image.get_flattened_data()) <= set(before.get_flattened_data()), key
        assert len(image.getcolors(65536)) <= 40, key
        n, bounds = checked_diff(before, image, zone)
        print(f"{key}: {n} changed pixels in {bounds}, {len(image.getcolors(65536))} colors")
        src[key], out[key] = before, image
        image.save(HERE / f"{key}_{STEM}_1x.png")
        four = image.resize(FOUR, Image.Resampling.NEAREST)
        four.save(HERE / f"{key}_{STEM}_exact4x.png")
        assert four.resize(SIZE, Image.Resampling.NEAREST).tobytes() == image.tobytes()

    # Staff's three states all use the same canonical-layout pixel grid
    # outside center action props. The source already had this invariant,
    # so no newly authored pixels may change anything in the shared room.
    for a, b in (("staff_storage", "staff_sold"), ("staff_permit", "staff_sold")):
        for y in range(206):
            for x in range(314):
                if x < 118 or x > 202 or y < 75:
                    assert out[a].getpixel((x, y)) == out[b].getpixel((x, y))
    contact(src, out)
    details(src, out)


def contact(src, out):
    panel = Image.new("RGB", (1435, 886), INK)
    d = ImageDraw.Draw(panel)
    label(d, (21, 13), "CH4 / PILOT 63 / SIX HOTEL-PROP NATIVE TOUCH CANDIDATES", 22)
    label(d, (21, 47), "All source-approved 40-color compositions retained. Prior and new, true 314x206 game size.", 15, MINT)
    keys = ["staff_storage", "staff_sold", "staff_permit", "loading_dock", "loading_lane", "bridal_lavatory"]
    for i, key in enumerate(keys):
        row, col = divmod(i, 2)
        x, y = 23 + 705*col, 125 + 244*row
        label(d, (x, y-25), key.upper().replace("_", " "), 15, GOLD)
        panel.paste(src[key], (x, y))
        panel.paste(out[key], (x+345, y))
        label(d, (x, y+210), "APPROVED SOURCE / 1x", 12, GOLD)
        label(d, (x+345, y+210), "NEW NATIVE TOUCH / UNSELECTED", 12, MINT)
    label(d, (23, 861), "No selected scene, story or registry writes. Six review studies, NOT whole-scene native-master signoff.", 14, GOLD)
    panel.save(HERE / "pilot63_six_image_1x_source_vs_native_review.png")


def details(src, out):
    # Three rows of two prior/new exact-4x crops; no non-integer scaling.
    panel = Image.new("RGB", (1410, 967), INK)
    d = ImageDraw.Draw(panel)
    label(d, (22, 17), "CH4 / PILOT 63 / 4x EXACT NEAREST DETAIL GATES", 22)
    label(d, (22, 49), "Always judge at true 1x first. Existing props and contours retained; native-pixel contacts only.", 15, MINT)
    crops = [
        ("STAFF / FAVORS & TAPE", "staff_storage", (142, 98, 181, 156)),
        ("STAFF / LOT 58 TAG", "staff_sold", (160, 116, 191, 151)),
        ("STAFF / PERMIT CLIPBOARD", "staff_permit", (133, 111, 183, 158)),
        ("LOADING DOCK / HOIST CHAIN", "loading_dock", (36, 30, 60, 76)),
        ("LOADING LANE / DOLLY WHEELS", "loading_lane", (136, 148, 198, 176)),
        ("BRIDAL / SHELL CONTACTS", "bridal_lavatory", (86, 110, 231, 137)),
    ]
    for i, (name, key, box) in enumerate(crops):
        row, col = divmod(i, 2)
        x, y = 22 + col*696, 112 + row*270
        label(d, (x, y-25), name, 14, GOLD)
        width, height = (box[2]-box[0])*4, (box[3]-box[1])*4
        for j, im in enumerate((src[key], out[key])):
            crop = im.crop(box).resize((width, height), Image.Resampling.NEAREST)
            # All three Bridal shells must fit; stack its wide crop rather
            # than letting the second 4x frame clip off the right edge.
            where = (x, y+j*(height+12)) if key == "bridal_lavatory" else (x+j*337, y)
            panel.paste(crop, where)
    label(d, (22, 938), "All new image colors are chosen from their own source palette. Review-only, not canonical.", 14, GOLD)
    panel.save(HERE / "pilot63_six_image_exact4x_prop_detail_review.png")


if __name__ == "__main__":
    build()
