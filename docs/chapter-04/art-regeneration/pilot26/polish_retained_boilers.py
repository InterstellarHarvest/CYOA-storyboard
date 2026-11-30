#!/usr/bin/env python3
"""Minimal 314x206 pixel polish of two *already selected* Ch4 boiler scenes.

No generation, global color processing, changed camera or source overwrite.
Every pixel edit uses an exact color from its selected master's palette.
"""

import hashlib
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
S = ROOT / "assets/selected/art/scenes/grand_bellevue"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/lower_irrigation.png"
CH5 = HERE.parent / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
SIZE, ZOOM = (314, 206), (1256, 824)
BG = (16, 34, 42)
WHITE, GOLD, MINT = (238, 231, 219), (218, 179, 122), (155, 202, 190)
EXPECTED = {
    "boiler_access": "c7e5eb215898ee1f6128cf321d1f295f3c6896e4764131bd0995c5ce36c2c93f",
    "boiler_room": "c4441ea36243bf1b6161359b4d5d3956b70e612a293bd144f7fef107e29e121c",
}


def original(key):
    path = S / f"{key}.png"
    assert hashlib.sha256(path.read_bytes()).hexdigest() == EXPECTED[key], "Selected art changed: " + key
    with Image.open(path) as file:
        im = file.convert("RGB")
    assert im.size == SIZE
    return im


def nearest(palette, desired):
    return min(palette, key=lambda p: sum((p[i] - desired[i]) ** 2 for i in range(3)))


def exact(im, path):
    upscale = im.resize(ZOOM, Image.Resampling.NEAREST)
    upscale.save(path)
    with Image.open(path) as check:
        assert check.convert("RGB").resize(SIZE, Image.Resampling.NEAREST).tobytes() == im.tobytes()


def label(d, position, words, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    d.text(position, words, font=font, fill=color)


def delta(a, b):
    return sum(x != y for x, y in zip(a.get_flattened_data(), b.get_flattened_data()))


def access():
    base = original("boiler_access")
    palette = set(base.get_flattened_data())
    assert len(palette) == 95
    out = base.copy()
    d = ImageDraw.Draw(out)
    ink = nearest(palette, (43, 37, 34))
    jacket = nearest(palette, (92, 87, 76))
    cloth_hl = nearest(palette, (143, 127, 108))
    skin = nearest(palette, (196, 145, 101))
    dark_brass = nearest(palette, (94, 67, 36))
    brass = nearest(palette, (193, 149, 62))
    maroon = nearest(palette, (124, 59, 47))

    # Two porter figures remain fully present in the crowded Lot 31
    # collection doorway, with their original approved scale and pose.
    # These are tiny cuff, elbow and heel clusters, NOT a new anatomy.
    d.line((29, 104, 35, 108), fill=cloth_hl, width=1)
    d.line((35, 110, 38, 114), fill=jacket, width=2)
    d.line((37, 121, 39, 127), fill=ink, width=1)
    d.line((39, 130, 42, 133), fill=skin, width=2)
    d.line((26, 143, 31, 155), fill=jacket, width=2)
    d.line((27, 159, 32, 165), fill=ink, width=2)
    d.line((29, 168, 39, 168), fill=ink, width=2)

    d.line((79, 113, 82, 117), fill=cloth_hl, width=1)
    d.line((75, 122, 78, 130), fill=jacket, width=2)
    d.line((73, 132, 78, 139), fill=ink, width=1)
    d.line((74, 139, 76, 145), fill=skin, width=2)
    # Chair's approved upholstery is only tightened at the front support.
    d.line((49, 142, 62, 143), fill=maroon, width=1)
    d.line((53, 151, 75, 151), fill=dark_brass, width=1)
    d.line((59, 156, 71, 156), fill=brass, width=1)
    d.line((78, 153, 81, 161), fill=ink, width=1)

    changes = delta(base, out)
    assert 25 < changes < 500
    assert set(out.get_flattened_data()) <= palette
    out.save(HERE / "boiler_access_selected_native_polish_v01_1x.png")
    exact(out, HERE / "boiler_access_selected_native_polish_v01_exact4x.png")
    print("Boiler Access local pixels:", changes)
    return base, out


def room():
    base = original("boiler_room")
    palette = set(base.get_flattened_data())
    assert len(palette) == 137
    out = base.copy()
    d = ImageDraw.Draw(out)
    ink = nearest(palette, (30, 38, 43))
    navy = nearest(palette, (61, 72, 82))
    suit = nearest(palette, (84, 90, 94))
    cool_hl = nearest(palette, (125, 128, 127))
    skin = nearest(palette, (209, 159, 112))
    shoe = nearest(palette, (82, 53, 40))
    brass = nearest(palette, (180, 130, 51))

    # The engineer is already selected in the environment. Local connected
    # 1x clusters sharpen cuff, extended palm, trouser/sole separation.
    d.line((260, 104, 265, 106), fill=skin, width=1)
    d.line((267, 106, 269, 107), fill=skin, width=1)
    d.line((269, 108, 272, 108), fill=navy, width=2)
    d.line((274, 111, 277, 113), fill=cool_hl, width=1)
    d.line((286, 104, 290, 106), fill=suit, width=1)
    d.line((283, 130, 284, 153), fill=navy, width=1)
    d.line((289, 133, 290, 158), fill=ink, width=1)
    d.line((269, 174, 280, 174), fill=shoe, width=2)
    d.line((270, 175, 278, 175), fill=ink, width=1)
    d.line((287, 174, 299, 174), fill=shoe, width=2)
    d.line((289, 175, 299, 175), fill=ink, width=1)

    # Controlled micro-highlights at the existing hardware, not on wall
    # signage or the large pressure gauge (their content is kept exact).
    d.line((40, 126, 47, 127), fill=brass, width=1)
    d.line((52, 146, 57, 148), fill=navy, width=1)

    changes = delta(base, out)
    assert 25 < changes < 500
    assert set(out.get_flattened_data()) <= palette
    out.save(HERE / "boiler_room_selected_native_polish_v01_1x.png")
    exact(out, HERE / "boiler_room_selected_native_polish_v01_exact4x.png")
    print("Boiler Room local pixels:", changes)
    return base, out


def sheets(ab, ap, rb, rp):
    ch2 = original_ref(CH2)
    ch5 = original_ref(CH5)
    board = Image.new("RGB", (1430, 826), BG)
    d = ImageDraw.Draw(board)
    label(d, (25, 18), "CH4 / SELECTED BOILER SCENES / NATIVE MICRO-POLISH", 25)
    label(d, (25, 56), "Exact owner-approved source bytes retained; only bounded 1x clusters tested", 16, MINT)
    rows = [
        [("ACCESS / SELECTED", ab), ("ACCESS / POLISH", ap), ("ROOM / SELECTED", rb), ("ROOM / POLISH", rp)],
        [("CH2 / PIPE BENCHMARK", ch2), ("CH5 / APPROVED B10", ch5), ("ACCESS / POLISH", ap), ("ROOM / POLISH", rp)],
    ]
    for ri, row in enumerate(rows):
        for j, (name, image) in enumerate(row):
            x = 26 + j * 350
            y = 151 + ri * 309
            label(d, (x, y - 34), name, 14, GOLD)
            board.paste(image, (x, y))
    label(d, (26, 756), "NO GLOBAL PALETTE CHANGE, no concept regeneration, no permanent selected-art replacement", 16, MINT)
    label(d, (26, 791), "UNSELECTED polishing candidates; source owners and story remain unchanged", 16, GOLD)
    board.save(HERE / "boiler_pair_selected_v01_polish_ch2_ch5_1x.png")

    for name, old, new in (("boiler_access", ab, ap), ("boiler_room", rb, rp)):
        sheet = Image.new("RGB", (1650, 1030), BG)
        z = ImageDraw.Draw(sheet)
        label(z, (25, 17), name.upper().replace("_", " ") + " / SELECTED-COMPOSITION PIXEL POLISH", 24)
        label(z, (25, 55), "Native 314x206 / exact nearest 4x / no scene reconstruction", 16, MINT)
        sheet.paste(new.resize(ZOOM, Image.Resampling.NEAREST), (25, 103))
        label(z, (1300, 107), "POLISH / 1x", 17, MINT)
        sheet.paste(new, (1300, 146))
        label(z, (1300, 415), "SELECTED / 1x", 17, GOLD)
        sheet.paste(old, (1300, 454))
        label(z, (25, 967), "A candidate for review, not a change to existing selected artwork.", 16, GOLD)
        sheet.save(HERE / f"{name}_selected_native_polish_v01_1x_exact4x_review.png")


def original_ref(path):
    with Image.open(path) as im:
        out = im.convert("RGB")
    assert out.size == SIZE
    return out


if __name__ == "__main__":
    before_access, polished_access = access()
    before_room, polished_room = room()
    sheets(before_access, polished_access, before_room, polished_room)
