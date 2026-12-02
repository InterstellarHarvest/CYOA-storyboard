#!/usr/bin/env python3
"""Service Passage quiet matte-floor v02 with strict empty/action state pairing."""

from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
ART = HERE.parent
SOURCE = HERE / "service_passage_mat_floors_source_v02.png"
OLD = ART / "pilot32/service_passage_rebuild_v01_bg48c_empty_1x.png"
OLD_ACTION = ART / "pilot32/service_passage_rebuild_v01_bg48c_action_1x.png"
ACTOR = ART / "pilot25/porter_chair_approved_scale_native_detail_v02_rgba.png"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/lower_irrigation.png"
CH5 = ART / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
STAIRS = ART / "pilot53/service_stairs_material_v04_48c_1x.png"
ACTOR_SHA = "e2a79d1ed3c403a66b7521a66496f6fcb6880e7fdf548ea4f0c19a1376d284db"
SIZE, FOUR = (314, 206), (1256, 824)
BG, WHITE, MINT, GOLD = (14, 31, 37), (233, 230, 219), (164, 205, 194), (224, 187, 127)


def rgb(path):
    with Image.open(path) as frame:
        return frame.convert("RGB")


def label(draw, point, value, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(point, value, font=font, fill=color)


def render():
    assert sha256(ACTOR.read_bytes()).hexdigest() == ACTOR_SHA
    with Image.open(ACTOR) as opened:
        actor = opened.convert("RGBA")
    assert actor.size == SIZE
    alpha = actor.getchannel("A")
    assert set(alpha.get_flattened_data()) <= {0, 255}
    assert alpha.getbbox() == (54, 84, 131, 160)
    source = rgb(SOURCE)
    assert source.width >= 1000 and source.height >= 700
    assert abs(source.width / source.height - SIZE[0] / SIZE[1]) < 0.01
    for palette in (40, 48):
        empty = source.resize(SIZE, Image.Resampling.NEAREST).quantize(
            colors=palette, method=Image.Quantize.MEDIANCUT,
            dither=Image.Dither.NONE,
        ).convert("RGB")
        action = Image.alpha_composite(empty.convert("RGBA"), actor).convert("RGB")
        assert empty.size == action.size == SIZE
        assert empty.mode == action.mode == "RGB"
        assert len(empty.getcolors(65536)) <= palette
        # The porter must never be baked into any of the 15 empty scene uses.
        mask = alpha.get_flattened_data()
        for m, e, a in zip(mask, empty.get_flattened_data(), action.get_flattened_data()):
            if m == 0:
                assert e == a
        for state, frame in (("empty", empty), ("action", action)):
            stem = f"service_passage_quiet_v02_bg{palette}c_{state}"
            frame.save(HERE / f"{stem}_1x.png")
            exact4 = frame.resize(FOUR, Image.Resampling.NEAREST)
            exact4.save(HERE / f"{stem}_exact4x.png")
            assert ImageChops.difference(
                exact4, frame.resize(FOUR, Image.Resampling.NEAREST)
            ).getbbox() is None
        print(f"Service Passage v02 BG {palette}c: empty={len(empty.getcolors(65536))}, "
              f"action={len(action.getcolors(65536))}, actor bounds={alpha.getbbox()}, exact 4x")


def comparison():
    canvas = Image.new("RGB", (1430, 820), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (27, 17), "CH4 / SERVICE PASSAGE / QUIET MATTE v02 / CONDITIONAL ACTOR", 22)
    label(d, (27, 55), "Same layout and byte-identical registered porter/chair; 40/48c background alternatives", 16, MINT)
    rows = [
        [
            ("PRIOR v01 / EMPTY", OLD),
            ("NEW v02 / 40C EMPTY", HERE / "service_passage_quiet_v02_bg40c_empty_1x.png"),
            ("NEW v02 / 40C ACTION", HERE / "service_passage_quiet_v02_bg40c_action_1x.png"),
            ("NEW v02 / 48C ACTION", HERE / "service_passage_quiet_v02_bg48c_action_1x.png"),
        ],
        [
            ("CH2 / LOWER IRRIGATION", CH2),
            ("CH5 B10 / APPROVED", CH5),
            ("SERVICE STAIRS / APPROVED", STAIRS),
            ("PRIOR v01 / ACTION", OLD_ACTION),
        ],
    ]
    for row_index, row in enumerate(rows):
        y = 145 + 304 * row_index
        for x, (name, path) in zip((27, 377, 727, 1077), row):
            label(d, (x, y - 28), name, 13, GOLD)
            frame = rgb(path)
            assert frame.size == SIZE, path
            canvas.paste(frame, (x, y))
    label(d, (27, 734), "Do not merge the porter into the 15-node reusable empty room; actor pixels preserved exactly", 15, MINT)
    label(d, (27, 767), "UNSELECTED study; canonical art and story unaffected", 15, GOLD)
    canvas.save(HERE / "service_passage_quiet_v02_1x_ch2_ch5_comparison.png")


def zoom(palette, state):
    stem = f"service_passage_quiet_v02_bg{palette}c_{state}"
    canvas = Image.new("RGB", (1660, 1100), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (27, 17), f"CH4 / SERVICE PASSAGE / BG {palette}C / {state.upper()} / EXACT NEAREST 4x", 22)
    label(d, (27, 58), "Check BOILER/STAFF labels, distant doors, stair, perspective, and the isolated actor", 16, GOLD)
    canvas.paste(rgb(HERE / f"{stem}_exact4x.png"), (27, 105))
    label(d, (1318, 110), f"NEW {state.upper()} / 1x", 17, MINT)
    canvas.paste(rgb(HERE / f"{stem}_1x.png"), (1318, 145))
    label(d, (1318, 392), "PRIOR v01 / 1x", 17, MINT)
    canvas.paste(rgb(OLD if state == "empty" else OLD_ACTION), (1318, 430))
    label(d, (27, 981), "314x206 opaque RGB / undithered 40 or 48 BG colors / exact 1256x824 nearest", 16, GOLD)
    label(d, (27, 1021), "Conditional porter/chair binary alpha unchanged; UNSELECTED", 16)
    canvas.save(HERE / f"{stem}_1x_exact4x_review.png")


if __name__ == "__main__":
    render()
    comparison()
    zoom(40, "empty")
    zoom(40, "action")
    zoom(48, "action")
