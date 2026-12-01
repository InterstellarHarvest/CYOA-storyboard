#!/usr/bin/env python3
"""Pilot 58: bounded native-grid craft pass on UNSELECTED Boiler review PNGs.

The inputs remain authoritative. This makes small, explicitly bounded 1-pixel
changes without regenerating or changing any selected scene asset.
"""

from collections import Counter
from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
ART = HERE.parent
ACCESS = ART / "pilot56/boiler_access_grip_v02_48c_1x.png"
ROOM = ART / "pilot57/boiler_room_grille_v04_48c_1x.png"
P30 = ART / "pilot30/boiler_room_rebuild_v02_48c_1x.png"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/lower_irrigation.png"
CH5 = ART / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
SELECTED_ACCESS = ROOT / "assets/selected/art/scenes/grand_bellevue/boiler_access.png"
SELECTED_ROOM = ROOT / "assets/selected/art/scenes/grand_bellevue/boiler_room.png"
SELECTED_HASHES = {
    SELECTED_ACCESS: "c7e5eb215898ee1f6128cf321d1f295f3c6896e4764131bd0995c5ce36c2c93f",
    SELECTED_ROOM: "c4441ea36243bf1b6161359b4d5d3956b70e612a293bd144f7fef107e29e121c",
}
REVIEW_SOURCE_HASHES = {
    ACCESS: "a299b2b39011886b7c312745aa21f769f898af4eb1fd0b535ffabc8752915923",
    ROOM: "ea55490b5d809e055eb829ec08c9a64556efef0e6d12350ccf8e7059c19715ba",
}
SIZE = (314, 206)
OUT_ACCESS = "boiler_access_native_detail_v03_48c"
OUT_ROOM = "boiler_room_native_detail_v05_48c"
WHITE = (235, 237, 231)
BG = (16, 29, 35)
MINT = (147, 204, 181)
GOLD = (210, 180, 119)


def rgb(path):
    with Image.open(path) as opened:
        assert opened.mode == "RGB" and opened.size == SIZE, path
        return opened.copy()


def font(size):
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)


def label(draw, at, words, size=14, color=WHITE):
    draw.text(at, words, font=font(size), fill=color)


def paint_access(source):
    """Native pixel decisions only around the porters' fingers / upholstery."""
    result = source.copy()
    p = result.load()
    # Two 1x hand-to-rail junctions: a previously isolated bright finger and
    # a broken right-hand thumb-to-chair silhouette. These colors already exist.
    skin = (219, 158, 86)
    p[46, 148] = skin
    p[46, 149] = (204, 143, 101)
    p[79, 149] = skin
    p[78, 149] = (178, 113, 79)

    # Remove isolated single-pixel burgundy quantization flecks inside the
    # chair back; never change a silhouette, highlight, furniture edge or tag.
    burgundy = {(107, 50, 50), (125, 78, 68), (136, 93, 87)}
    for y in range(126, 143):
        for x in range(53, 77):
            center = source.getpixel((x, y))
            if center not in burgundy:
                continue
            neighborhood = Counter(
                source.getpixel((nx, ny))
                for ny in range(y - 1, y + 2)
                for nx in range(x - 1, x + 2)
                if (nx, ny) != (x, y)
            )
            common, count = neighborhood.most_common(1)[0]
            if common in burgundy and count >= 6 and neighborhood[center] <= 1:
                p[x, y] = common
    return result


def paint_room(source):
    """Quiet the brightest 1px chain flecks without changing link geometry."""
    result = source.copy()
    p = result.load()
    bright = (236, 217, 185)
    steel = (175, 162, 151)
    for y in range(108, 120):
        for x in range(114, 150):
            if source.getpixel((x, y)) != bright:
                continue
            # Keep representative white glints at link intervals and chain
            # anchor points. Tone down the rest to existing steel midtone.
            if x in (115, 116, 148, 149) or (x + 2 * y) % 4 == 0:
                continue
            p[x, y] = steel
    return result


def verify_one(source, result, allowed_boxes, name):
    assert source.mode == result.mode == "RGB"
    assert source.size == result.size == SIZE
    original_colors = {color for count, color in source.getcolors(65536)}
    result_colors = {color for count, color in result.getcolors(65536)}
    assert result_colors <= original_colors, f"new palette entry in {name}"
    assert len(result.getcolors(65536)) <= 48
    changed = []
    for y in range(SIZE[1]):
        for x in range(SIZE[0]):
            if source.getpixel((x, y)) == result.getpixel((x, y)):
                continue
            assert any(x1 <= x <= x2 and y1 <= y <= y2
                       for x1, y1, x2, y2 in allowed_boxes), (name, x, y)
            changed.append((x, y))
    assert 3 <= len(changed) <= 100, (name, len(changed))
    print(f"{name}: {len(changed)} native pixels altered; bounds "
          f"{min(x for x, y in changed)},{min(y for x, y in changed)}–"
          f"{max(x for x, y in changed)},{max(y for x, y in changed)}; "
          f"{len(result.getcolors(65536))} existing RGB colors")
    return changed


def detail(source, result, stem, heading, note):
    target = HERE / f"{stem}_1x.png"
    result.save(target)
    large = result.resize((1256, 824), Image.Resampling.NEAREST)
    assert large.resize(SIZE, Image.Resampling.NEAREST).tobytes() == result.tobytes()
    large.save(HERE / f"{stem}_exact4x.png")

    panel = Image.new("RGB", (1630, 1030), BG)
    d = ImageDraw.Draw(panel)
    label(d, (20, 17), heading, 21)
    label(d, (20, 48), "Native 314x206 / exact nearest 4x / UNSELECTED workmanship study", 15, MINT)
    panel.paste(large, (20, 77))
    label(d, (1290, 80), "Before / true 1x", 16, GOLD)
    panel.paste(source, (1290, 110))
    label(d, (1290, 343), "After / true 1x", 16, MINT)
    panel.paste(result, (1290, 373))
    label(d, (20, 935), note, 15)
    label(d, (20, 970), "Does not constitute final master approval; selected, game and story unchanged.", 14, GOLD)
    panel.save(HERE / f"{stem}_1x_exact4x_review.png")


def comparison(access_src, access, room_src, room):
    panel = Image.new("RGB", (1080, 850), BG)
    d = ImageDraw.Draw(panel)
    label(d, (20, 17), "CH4 BOILER PAIR / PILOT 58 / BOUNDED NATIVE-PIXEL FINISH", 20)
    label(d, (20, 50), "Nate-accepted layouts; these new detail edits are review-only", 15, MINT)
    rows = [
        [("ACCESS / P56 BASE", access_src), ("ACCESS / P58 TOUCHUP", access), ("CH2 / APPROVED", rgb(CH2))],
        [("ROOM / P57 GRILLE", room_src), ("ROOM / P58 CHAIN", room), ("CH5 B10 / APPROVED", rgb(CH5))],
        [("ROOM / P30 LIKED", rgb(P30)), ("ACCESS / P58", access), ("ROOM / P58", room)],
    ]
    for row_idx, row in enumerate(rows):
        for col_idx, (title, frame) in enumerate(row):
            x, y = 24 + col_idx * 347, 124 + row_idx * 244
            label(d, (x, y - 24), title, 13, GOLD)
            panel.paste(frame, (x, y))
    label(d, (23, 835), "True 1x. Only 1-pixel detail touches; no production integration.", 12, MINT)
    panel.save(HERE / "boiler_pair_native_detail_v01_ch2_ch5_1x_comparison.png")


def crops(access_src, access, room_src, room):
    panel = Image.new("RGB", (1250, 720), BG)
    d = ImageDraw.Draw(panel)
    label(d, (16, 12), "PILOT 58 / BEFORE-AFTER PIXEL CLUSTERS / EXACT NEAREST 8x", 18)
    entries = [
        ("ACCESS / BEFORE", access_src, (35, 124, 91, 164), 20, 70),
        ("ACCESS / AFTER", access, (35, 124, 91, 164), 525, 70),
        ("CHAIN / BEFORE", room_src, (112, 105, 153, 129), 20, 460),
        ("CHAIN / AFTER", room, (112, 105, 153, 129), 525, 460),
    ]
    for caption, img, box, x, y in entries:
        label(d, (x, y - 23), caption, 13, GOLD)
        piece = img.crop(box)
        z = 8
        panel.paste(piece.resize((piece.width * z, piece.height * z), Image.Resampling.NEAREST), (x, y))
    panel.save(HERE / "boiler_pair_native_detail_v01_8x_before_after_crops.png")


def main():
    for path, expected in (SELECTED_HASHES | REVIEW_SOURCE_HASHES).items():
        assert sha256(path.read_bytes()).hexdigest() == expected, path
    access_src, room_src = rgb(ACCESS), rgb(ROOM)
    access, room = paint_access(access_src), paint_room(room_src)
    verify_one(access_src, access, [(46, 148, 46, 149), (78, 149, 79, 149),
                                    (53, 126, 76, 142)], "Boiler Access")
    verify_one(room_src, room, [(114, 108, 149, 119)], "Boiler Room")
    assert ImageChops.difference(access_src, access).getbbox() is not None
    assert ImageChops.difference(room_src, room).getbbox() is not None
    detail(access_src, access, OUT_ACCESS, "BOILER ACCESS / GRIP + UPHOLSTERY / PILOT 58",
           "Finger contact and isolated upholstery pixels touched at 1x; P31 staging unchanged.")
    detail(room_src, room, OUT_ROOM, "BOILER ROOM / CHAIN HIGHLIGHTS / PILOT 58",
           "Only over-bright steel-link glints toned; P30 layout and P57 grille kept.")
    comparison(access_src, access, room_src, room)
    crops(access_src, access, room_src, room)


if __name__ == "__main__":
    main()
