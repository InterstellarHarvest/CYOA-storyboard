#!/usr/bin/env python3
"""Service Passage visual rebuild with exact reusable empty/conditional actor pairing.

Unselected mockups. The approved-scale porter/chair RGBA is never modified.
"""

from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SOURCE = HERE / "service_passage_rebuild_source_v01.png"
OLD = HERE.parent / "pilot28/service_passage_empty_material_restraint_v03_1x.png"
OLD_ACTION = HERE.parent / "pilot28/service_passage_action_material_restraint_v03_1x.png"
ACTOR = HERE.parent / "pilot25/porter_chair_approved_scale_native_detail_v02_rgba.png"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/lower_irrigation.png"
CH5 = HERE.parent / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
BOILER_ROOM = HERE.parent / "pilot30/boiler_room_rebuild_v02_48c_1x.png"
OLD_SHA = "1da059af588de499a410f7fb7cb4cbb51018b86cdf546bfbb10878efc1ba1899"
ACTOR_SHA = "e2a79d1ed3c403a66b7521a66496f6fcb6880e7fdf548ea4f0c19a1376d284db"
SIZE, ZOOM = (314, 206), (1256, 824)
BG, WHITE, GOLD, MINT = (16, 29, 35), (235, 237, 231), (210, 180, 119), (147, 204, 181)


def rgb(path):
    with Image.open(path) as opened:
        return opened.convert("RGB")


def label(draw, xy, caption, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(xy, caption, font=font, fill=color)


def verify_inputs():
    assert sha256(OLD.read_bytes()).hexdigest() == OLD_SHA
    assert sha256(ACTOR.read_bytes()).hexdigest() == ACTOR_SHA
    for p in (OLD, OLD_ACTION, CH2, CH5, BOILER_ROOM):
        assert rgb(p).size == SIZE, p
    with Image.open(ACTOR) as opened:
        actor = opened.convert("RGBA")
    alpha = actor.getchannel("A")
    assert actor.size == SIZE and set(alpha.get_flattened_data()) <= {0, 255}
    assert alpha.getbbox() == (54, 84, 131, 160)
    high = rgb(SOURCE)
    assert high.width >= 1000 and high.height >= 700
    return high, actor, alpha


def create_pairs(high, actor, alpha):
    native = high.resize(SIZE, Image.Resampling.NEAREST)
    for limit in (48, 64):
        empty = native.quantize(colors=limit, method=Image.Quantize.MEDIANCUT,
                                dither=Image.Dither.NONE).convert("RGB")
        assert len(empty.getcolors(65536)) <= limit
        action = Image.alpha_composite(empty.convert("RGBA"), actor).convert("RGB")
        assert empty.size == action.size == SIZE
        # The fifteen empty uses must never contain the registered conditional porter/chair.
        for e, a, m in zip(empty.get_flattened_data(), action.get_flattened_data(),
                           alpha.get_flattened_data()):
            if m == 0:
                assert e == a
        stem = f"service_passage_rebuild_v01_bg{limit}c"
        for kind, im in (("empty", empty), ("action", action)):
            im.save(HERE / f"{stem}_{kind}_1x.png")
            im.resize(ZOOM, Image.Resampling.NEAREST).save(HERE / f"{stem}_{kind}_exact4x.png")
        print(stem, "empty colors", len(empty.getcolors(65536)),
              "action colors", len(action.getcolors(65536)),
              "conditional actor bounds", alpha.getbbox())


def comparison():
    canvas = Image.new("RGB", (1406, 680), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (20, 18), "CH4 SERVICE PASSAGE / REBUILD / ACTOR IS CONDITIONAL", 22)
    label(d, (20, 57), "Accepted layout only / same porter/chair binary-alpha mask / unselected art treatment", 15, MINT)
    rows = [
        [("OLD ACCEPTED / EMPTY", OLD),
         ("NEW / 48C EMPTY", HERE / "service_passage_rebuild_v01_bg48c_empty_1x.png"),
         ("NEW / 48C ACTION", HERE / "service_passage_rebuild_v01_bg48c_action_1x.png"),
         ("CH2 / SELECTED CRAFT", CH2)],
        [("CH5 B10 / APPROVED", CH5),
         ("BOILER ROOM / DIRECTION", BOILER_ROOM),
         ("OLD ACCEPTED / ACTION", OLD_ACTION),
         ("NEW / 64C ACTION", HERE / "service_passage_rebuild_v01_bg64c_action_1x.png")],
    ]
    for j, row in enumerate(rows):
        for i, (caption, path) in enumerate(row):
            x, y = 24 + 346 * i, 141 + 272 * j
            label(d, (x, y - 28), caption, 13, GOLD)
            canvas.paste(rgb(path), (x, y))
    label(d, (24, 644), "314x206, 4x nearest / no person baked into empty state / no canonical integration", 15, MINT)
    canvas.save(HERE / "service_passage_rebuild_v01_ch2_ch5_1x_comparison.png")


def detail(limit, kind):
    stem = f"service_passage_rebuild_v01_bg{limit}c_{kind}"
    canvas = Image.new("RGB", (1620, 1040), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (20, 18), f"CH4 SERVICE PASSAGE / BG {limit}C / {kind.upper()} / UNSELECTED EXACT 4x", 22)
    canvas.paste(rgb(HERE / f"{stem}_exact4x.png"), (20, 76))
    label(d, (1305, 82), "New at true 1x", 16, MINT)
    canvas.paste(rgb(HERE / f"{stem}_1x.png"), (1305, 112))
    label(d, (1305, 359), "Previous at true 1x", 16, GOLD)
    canvas.paste(rgb(OLD_ACTION if kind == "action" else OLD), (1305, 388))
    label(d, (20, 942), "Source-derived architecture / registered source actor is original, unchanged binary-alpha RGBA", 15)
    label(d, (20, 976), "Pending native-grid finish and owner selection; geometry and actor alignment require close review.", 15, GOLD)
    canvas.save(HERE / f"{stem}_1x_exact4x_review.png")


if __name__ == "__main__":
    create_pairs(*verify_inputs())
    comparison()
    detail(48, "empty")
    detail(48, "action")
    detail(64, "action")
