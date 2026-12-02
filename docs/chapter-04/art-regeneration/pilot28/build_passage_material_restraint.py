#!/usr/bin/env python3
"""Approved-layout Passage material-restraint trial, no new composition.

The exact established empty master and approved-scale conditional actor are
inputs. Revisions affect only ambient floor/wall/steel material pixels on
the existing native 314x206 grid. Alpha/actor bytes are unchanged.
"""

from collections import Counter
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ART = HERE.parent
PREV = ART / "pilot24"
ACTOR = ART / "pilot25/porter_chair_approved_scale_native_detail_v02_rgba.png"
CH2 = HERE.parents[3] / "assets/selected/art/scenes/biology_park/lower_irrigation.png"
CH5 = ART / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
SIZE, ZOOM = (314, 206), (1256, 824)
BG, WHITE, GOLD, MINT = (16, 34, 42), (238, 231, 219), (218, 179, 122), (155, 202, 190)


def im_rgb(path):
    with Image.open(path) as file:
        return file.convert("RGB")


def pick(palette, target):
    return min(palette, key=lambda p: sum((p[i] - target[i]) ** 2 for i in range(3)))


def label(d, position, words, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    d.text(position, words, font=font, fill=color)


def exact4(im, path):
    im.resize(ZOOM, Image.Resampling.NEAREST).save(path)
    with Image.open(path) as check:
        assert check.convert("RGB").resize(SIZE, Image.Resampling.NEAREST).tobytes() == im.tobytes()


def simplify_empty():
    old = im_rgb(PREV / "service_passage_native_empty_v01_1x.png")
    assert old.size == SIZE and len(old.getcolors(65536)) == 49
    pal = set(old.get_flattened_data())
    floor = [pick(pal, c) for c in ((81, 86, 85), (93, 96, 93), (111, 103, 91), (129, 113, 100))]
    out = old.copy()
    src, dst = old.load(), out.load()
    material_count = Counter()

    # 1) A few narrow copper/gold glints are a hotel-material cue; dozens
    # of fragmented warm reflections on the gray pipe-corridor floor make it
    # much busier than Ch2. Replace warm *floor* flecks only with the closest
    # already-present gray floor stone. Preserve left yellow guide line and
    # actor area via same geometry/registration, not by moving either.
    for y in range(154, 206):
        for x in range(83, 240):
            r, g, b = src[x, y]
            if r > 122 and r - b > 27 and r - g > 8:
                chosen = min(floor, key=lambda p: sum((p[i] - src[x, y][i])**2 for i in range(3)))
                if chosen != src[x, y]:
                    dst[x, y] = chosen
                    material_count["warm floor fragments"] += 1

    # 2) Compress *isolated* rust flecks on the plain right plaster into
    # their existing surrounding wall paint. Keep broad wear marks, lamps,
    # doorway edges, BOILER/STAFF signs and their approved lettering intact.
    for y in range(30, 150):
        for x in range(182, 231):
            r, g, b = src[x, y]
            rust = 145 <= r <= 225 and r - g > 27 and g - b > 13
            if not rust:
                continue
            neighbors = [src[x + dx, y + dy] for dx, dy in ((-1,0),(1,0),(0,-1),(0,1),(-1,-1),(1,-1),(-1,1),(1,1))]
            wall = [c for c in neighbors if c[0] >= 185 and c[1] >= 157 and c[2] >= 117 and c[0] - c[1] <= 40]
            if len(wall) >= 6:
                chosen = Counter(wall).most_common(1)[0][0]
                if chosen != src[x, y]:
                    dst[x, y] = chosen
                    material_count["isolated plaster flecks"] += 1

    # 3) Gentle connected-pixel consolidation within established steel
    # pipe areas only; not on brass joints, contour outlines or lighting.
    for y in range(5, 85):
        for x in range(84, 210):
            v = src[x, y]
            r, g, b = v
            steel = 28 <= r <= 105 and g >= r + 5 and abs(b - g) <= 20
            if not steel:
                continue
            candidates = [src[x + dx, y + dy] for dx, dy in ((-1,0),(1,0),(0,-1),(0,1),(-1,-1),(1,-1),(-1,1),(1,1))]
            eligible = [c for c in candidates if 28 <= c[0] <= 105 and c[1] >= c[0] + 5 and abs(c[2] - c[1]) <= 20]
            if len(eligible) < 6:
                continue
            common, freq = Counter(eligible).most_common(1)[0]
            if freq >= 4 and sum((v[i]-common[i])**2 for i in range(3)) < 1200 and v != common:
                dst[x, y] = common
                material_count["pipe near-tone specks"] += 1

    n = sum(a != b for a, b in zip(old.get_flattened_data(), out.get_flattened_data()))
    assert 100 <= n <= 2000, (n, material_count)
    assert set(out.get_flattened_data()) <= pal
    assert len(out.getcolors(65536)) <= 49
    out.save(HERE / "service_passage_empty_material_restraint_v03_1x.png")
    exact4(out, HERE / "service_passage_empty_material_restraint_v03_exact4x.png")
    print("Passage material pixels", n, dict(material_count))
    return old, out


def paired_state(empty_before, empty_after):
    with Image.open(ACTOR) as file:
        actor = file.convert("RGBA")
    alpha = actor.getchannel("A")
    assert set(alpha.get_flattened_data()) <= {0, 255}
    assert alpha.getbbox() == (54, 84, 131, 160)
    old_action = Image.alpha_composite(empty_before.convert("RGBA"), actor).convert("RGB")
    action = Image.alpha_composite(empty_after.convert("RGBA"), actor).convert("RGB")
    for bg, rendered, mask in zip(empty_after.get_flattened_data(), action.get_flattened_data(), alpha.get_flattened_data()):
        if not mask:
            assert bg == rendered
    assert len(action.getcolors(65536)) <= 64
    action.save(HERE / "service_passage_action_material_restraint_v03_1x.png")
    exact4(action, HERE / "service_passage_action_material_restraint_v03_exact4x.png")
    return old_action, action


def review(empty_old, empty_new, action_old, action_new):
    ch2, ch5 = im_rgb(CH2), im_rgb(CH5)
    board = Image.new("RGB", (1430, 815), BG)
    d = ImageDraw.Draw(board)
    label(d, (24, 16), "CH4 / SERVICE PASSAGE / MATERIAL DENSITY RESTRAINT", 25)
    label(d, (24, 55), "Native-grid floor/wall/pipe noise reduction; approved camera and actor scale unchanged", 16, MINT)
    rows = [
        [("PASSAGE / EMPTY BEFORE", empty_old), ("PASSAGE / EMPTY v03", empty_new),
         ("PASSAGE / ACTION BEFORE", action_old), ("PASSAGE / ACTION v03", action_new)],
        [("CH2 / SELECTED", ch2), ("CH5 B10 / APPROVED", ch5),
         ("PASSAGE / EMPTY v03", empty_new), ("PASSAGE / ACTION v03", action_new)],
    ]
    for ri, row in enumerate(rows):
        y = 155 + ri * 309
        for j, (name, im) in enumerate(row):
            x = 26 + j * 350
            label(d, (x, y-34), name, 14, GOLD)
            board.paste(im, (x, y))
    label(d, (26, 752), "One stable empty backdrop; actor's binary alpha and every position are unchanged.", 16, MINT)
    label(d, (26, 787), "UNSELECTED visual candidate. No approved source, story, or runtime registration changed.", 16, GOLD)
    board.save(HERE / "service_passage_material_restraint_v03_ch2_ch5_1x_comparison.png")

    zoom = Image.new("RGB", (1650, 1030), BG)
    z = ImageDraw.Draw(zoom)
    label(z, (24, 17), "CH4 / SERVICE PASSAGE / MATERIAL RESTRAINT v03", 24)
    label(z, (24, 56), "True 314x206 + exact nearest 4x / no pixel interpolation", 16, MINT)
    zoom.paste(action_new.resize(ZOOM, Image.Resampling.NEAREST), (24, 103))
    label(z, (1300, 106), "v03 / 1x", 18, MINT)
    zoom.paste(action_new, (1300, 145))
    label(z, (1300, 414), "BEFORE / 1x", 17, GOLD)
    zoom.paste(action_old, (1300, 453))
    label(z, (24, 967), "Only material-texture suppression; no redesign, actor resize or image generation.", 16, GOLD)
    zoom.save(HERE / "service_passage_material_restraint_v03_1x_exact4x_review.png")


if __name__ == "__main__":
    empty_before, empty_after = simplify_empty()
    action_before, action_after = paired_state(empty_before, empty_after)
    review(empty_before, empty_after, action_before, action_after)
