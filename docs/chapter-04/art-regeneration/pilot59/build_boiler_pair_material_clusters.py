#!/usr/bin/env python3
"""Pilot 59: in-place 1x material-cluster QA, never canonical integration.

The only altered pixels are internal isolated tone flecks in four named
material zones. Nearest-neighbor review is a proof, not final signoff.
"""

from collections import Counter
from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
ART = HERE.parent
ACCESS_SRC = ART / "pilot58/boiler_access_native_detail_v03_48c_1x.png"
ROOM_SRC = ART / "pilot58/boiler_room_native_detail_v05_48c_1x.png"
SELECTED = {
    ROOT / "assets/selected/art/scenes/grand_bellevue/boiler_access.png":
        "c7e5eb215898ee1f6128cf321d1f295f3c6896e4764131bd0995c5ce36c2c93f",
    ROOT / "assets/selected/art/scenes/grand_bellevue/boiler_room.png":
        "c4441ea36243bf1b6161359b4d5d3956b70e612a293bd144f7fef107e29e121c",
}
REVIEW_INPUT_HASHES = {
    ACCESS_SRC: "a1087b2763473a51e6419f8aa28d48f09fcc5606ad5ced916ff24e5ab429eaab",
    ROOM_SRC: "db587785d0c2925bf0e028c0d75fc38716a3153bfdd3cf99c1ca4f4cb32c0b33",
}
CH2 = ROOT / "assets/selected/art/scenes/biology_park/lower_irrigation.png"
CH5 = ART / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
SIZE = (314, 206)
BG, GOLD, MINT, WHITE = (16, 29, 35), (210, 180, 119), (147, 204, 181), (235, 237, 231)


ZONES = {
    "access": [
        ("chair burgundy internal islands", (46, 109, 84, 151),
         {(107, 50, 50), (125, 78, 68), (136, 93, 87)}, 85),
        ("left porter coat grey internal islands", (21, 114, 45, 151),
         {(134, 111, 99), (73, 69, 72), (99, 94, 96), (52, 49, 49)}, 105),
        ("right porter coat grey internal islands", (78, 109, 99, 144),
         {(134, 111, 99), (73, 69, 72), (99, 94, 96), (52, 49, 49)}, 105),
    ],
    "room": [
        ("door slate internal islands", (119, 80, 158, 160),
         {(79, 93, 108), (81, 94, 110), (77, 84, 99), (81, 91, 105)}, 40),
    ],
}


def rgb(path):
    with Image.open(path) as im:
        assert im.mode == "RGB" and im.size == SIZE, path
        return im.copy()


def draw_text(draw, at, message, size=14, color=WHITE):
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(at, message, font=f, fill=color)


def clean_island(source, result, region, colors, max_distance):
    """Only 1-pixel minority tones fully surrounded by same material family.

    Four cardinal neighbors must all be in the permitted tone family, and
    three or more must be the *exact* same other color. This prevents edge
    antialiasing, any new palette color, or changes to singleton signs/bolts.
    Read from unmodified source to prevent recursive region drift.
    """
    xmin, ymin, xmax, ymax = region
    pixels = []
    for y in range(ymin + 1, ymax - 1):
        for x in range(xmin + 1, xmax - 1):
            center = source.getpixel((x, y))
            if center not in colors:
                continue
            neighbors = [source.getpixel((x + dx, y + dy))
                         for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0))]
            if not all(color in colors for color in neighbors):
                continue
            most_common, count = Counter(neighbors).most_common(1)[0]
            if count < 3 or center == most_common:
                continue
            distance = sum(abs(a - b) for a, b in zip(center, most_common))
            if distance > max_distance:
                continue
            result.putpixel((x, y), most_common)
            pixels.append((x, y))
    return pixels


def finish(source, kind):
    result = source.copy()
    changes = {}
    for name, box, palette, threshold in ZONES[kind]:
        coords = clean_island(source, result, box, palette, threshold)
        assert coords, (kind, name, "zero changed pixels; check input")
        changes[name] = coords
    changed_positions = {pos for positions in changes.values() for pos in positions}
    assert len(changed_positions) == sum(map(len, changes.values())), "overlapping edit zones"
    assert {color for count, color in result.getcolors(65536)} <= {
        color for count, color in source.getcolors(65536)}
    assert result.mode == source.mode == "RGB" and result.size == source.size == SIZE
    assert len(result.getcolors(65536)) <= 48
    for y in range(SIZE[1]):
        for x in range(SIZE[0]):
            different = source.getpixel((x, y)) != result.getpixel((x, y))
            assert different == ((x, y) in changed_positions), (kind, x, y)
    assert 10 < len(changed_positions) < 150
    for name, positions in changes.items():
        print(f"{kind}: {name}: {len(positions)} deliberate 1x pixel changes")
    print(f"{kind}: TOTAL {len(changed_positions)} / {SIZE[0]*SIZE[1]} pixels")
    return result, changes


def output(source, result, kind, name):
    stem = f"boiler_{kind}_material_clusters_{name}_48c"
    result.save(HERE / f"{stem}_1x.png")
    large = result.resize((1256, 824), Image.Resampling.NEAREST)
    assert large.resize(SIZE, Image.Resampling.NEAREST).tobytes() == result.tobytes()
    large.save(HERE / f"{stem}_exact4x.png")
    board = Image.new("RGB", (1630, 1020), BG)
    d = ImageDraw.Draw(board)
    draw_text(d, (20, 14), f"CH4 BOILER {kind.upper()} / NATIVE MATERIAL CLUSTERS / PILOT 59", 19)
    draw_text(d, (20, 47), "314x206 1x / exact 1256x824 nearest 4x / UNSELECTED", 15, MINT)
    board.paste(large, (20, 77))
    draw_text(d, (1290, 79), "Before / 1x", 15, GOLD)
    board.paste(source, (1290, 112))
    draw_text(d, (1290, 346), "After / 1x", 15, MINT)
    board.paste(result, (1290, 380))
    draw_text(d, (20, 937), "Only isolated material-tone flecks; geometry, characters and story staging locked.", 14)
    draw_text(d, (20, 971), "Review direction, not a final independently hand-authored master.", 14, GOLD)
    board.save(HERE / f"{stem}_1x_exact4x_review.png")


def compare(access_before, access_after, room_before, room_after):
    board = Image.new("RGB", (1080, 590), BG)
    d = ImageDraw.Draw(board)
    draw_text(d, (19, 16), "PILOT 59 / BOILER PAIR / INTERNAL PALETTE-CLUSTER WORK", 19)
    draw_text(d, (19, 47), "Native 1x: same composition, only isolated material tones merged", 14, MINT)
    rows = [
        [("ACCESS / P58", access_before), ("ACCESS / P59", access_after), ("CH2 / APPROVED", rgb(CH2))],
        [("ROOM / P58", room_before), ("ROOM / P59", room_after), ("CH5 B10 / APPROVED", rgb(CH5))],
    ]
    for row_idx, row in enumerate(rows):
        for col_idx, (caption, frame) in enumerate(row):
            x, y = 23 + 348 * col_idx, 116 + 251 * row_idx
            draw_text(d, (x, y-24), caption, 13, GOLD)
            board.paste(frame, (x, y))
    draw_text(d, (19, 568), "Unselected, no integration or final 1x master approval.", 13, MINT)
    board.save(HERE / "boiler_pair_material_clusters_1x_ch2_ch5_comparison.png")


def crop_proof(access_before, access_after, room_before, room_after):
    """Optical proof with explicit pixels touched; overlay is NOT game artwork."""
    board = Image.new("RGB", (1200, 1100), BG)
    d = ImageDraw.Draw(board)
    draw_text(d, (20, 16), "PILOT 59 / INTERNAL CLUSTERS / BEFORE, AFTER, CHANGE MASK", 19)
    draw_text(d, (20, 48), "All crops nearest 6x; rose pixels identify every actual changed 1x cell", 14, MINT)
    entries = [
        ("ACCESS: CHAIR / GRIP", access_before, access_after, (44, 114, 88, 155), 87),
        ("ACCESS: LEFT PORTER COAT", access_before, access_after, (20, 112, 46, 152), 375),
        ("ROOM: SECURED DOOR", room_before, room_after, (118, 93, 159, 158), 665),
    ]
    for title, source, improved, box, top in entries:
        draw_text(d, (20, top-22), title, 15, GOLD)
        crops = [source.crop(box), improved.crop(box)]
        touched = source.crop(box)
        marker = touched.copy()
        for y in range(touched.height):
            for x in range(touched.width):
                if touched.getpixel((x, y)) != crops[1].getpixel((x, y)):
                    marker.putpixel((x, y), (241, 80, 148))
        crops.append(marker)
        for col, (label, fragment) in enumerate(zip(("BEFORE", "AFTER", "PIXEL MASK"), crops)):
            x = 20 + 385 * col
            draw_text(d, (x, top-4), label, 12, MINT)
            scaled = fragment.resize((fragment.width*6, fragment.height*6), Image.Resampling.NEAREST)
            board.paste(scaled, (x, top+18))
    board.save(HERE / "boiler_pair_material_clusters_6x_change_mask_inspection.png")


def main():
    for p, checksum in (SELECTED | REVIEW_INPUT_HASHES).items():
        assert sha256(p.read_bytes()).hexdigest() == checksum, p
    a0, r0 = rgb(ACCESS_SRC), rgb(ROOM_SRC)
    a1, a_changes = finish(a0, "access")
    r1, r_changes = finish(r0, "room")
    assert ImageChops.difference(a0, a1).getbbox()
    assert ImageChops.difference(r0, r1).getbbox()
    output(a0, a1, "access", "v04")
    output(r0, r1, "room", "v06")
    compare(a0, a1, r0, r1)
    crop_proof(a0, a1, r0, r1)


if __name__ == "__main__":
    main()
