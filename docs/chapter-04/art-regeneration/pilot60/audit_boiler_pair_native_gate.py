#!/usr/bin/env python3
"""Read-only Chapter 4 Boiler pair scene-contract / native-art QA receipt.

No painting or selected-art integration. All output is review documentation.
"""

from hashlib import sha256
import json
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
ART = HERE.parent
STORY = ROOT / "story/chapters/chapter-04.wip.json"
REGISTRY = ROOT / "story/artwork.draft.json"
ROOM = ART / "pilot59/boiler_room_material_clusters_v06_48c_1x.png"
ACCESS = ART / "pilot59/boiler_access_material_clusters_v04_48c_1x.png"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/lower_irrigation.png"
CH5 = ART / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
P30 = ART / "pilot30/boiler_room_rebuild_v02_48c_1x.png"
P31 = ART / "pilot31/boiler_access_rebuild_v01_48c_1x.png"
SELECTED = {
    "grand_bellevue/boiler_access": (
        ROOT / "assets/selected/art/scenes/grand_bellevue/boiler_access.png",
        "c7e5eb215898ee1f6128cf321d1f295f3c6896e4764131bd0995c5ce36c2c93f"),
    "grand_bellevue/boiler_room": (
        ROOT / "assets/selected/art/scenes/grand_bellevue/boiler_room.png",
        "c4441ea36243bf1b6161359b4d5d3956b70e612a293bd144f7fef107e29e121c"),
}
ACCESS_NODES = {"hotel_collection_slip_unnoticed", "hotel_collection_slip_spotted"}
ROOM_NODES = {
    "hotel_boiler_pressure_intro", "hotel_boiler_pressure_relieved",
    "fatal_boiler_pressed_and_steamed", "hotel_boiler_dispute_hold",
    "hotel_boiler_staff_access",
}
SIZE = (314, 206)
ZOOM = (1256, 824)
BG, WHITE, GOLD, MINT = (16, 29, 35), (235, 237, 231), (210, 180, 119), (147, 204, 181)


def rgb(path):
    with Image.open(path) as im:
        assert im.size == SIZE and im.mode == "RGB", path
        return im.copy()


def label(draw, at, text, size=14, color=WHITE):
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(at, text, font=f, fill=color)


def audit():
    story = json.loads(STORY.read_text())
    registry = json.loads(REGISTRY.read_text())
    nodes = story["nodes"]
    assert len(nodes) == 120, "unexpected Chapter 4 node count"
    observed_access = {key for key, val in nodes.items()
                       if val.get("scene") == "grand_bellevue/boiler_access"}
    observed_room = {key for key, val in nodes.items()
                     if val.get("scene") == "grand_bellevue/boiler_room"}
    assert observed_access == ACCESS_NODES, (observed_access, ACCESS_NODES)
    assert observed_room == ROOM_NODES, (observed_room, ROOM_NODES)
    assert nodes["hotel_collection_slip_unnoticed"]["mode"] == "narrative"
    assert nodes["hotel_collection_slip_spotted"]["speaker"] == "hotel_porter"
    for key in ROOM_NODES - {"fatal_boiler_pressed_and_steamed"}:
        assert nodes[key]["speaker"] == "hotel_boiler_engineer", key
    death = nodes["fatal_boiler_pressed_and_steamed"]
    assert death["mode"] == "narrative" and death["end"] is True
    assert death["endingArt"] == "grand_bellevue/pressed_and_steamed"
    assert death["deathPopup"]["artRef"] == death["endingArt"]
    assert "ENGINEERS' LAVATORY" in json.dumps(nodes["hotel_boiler_pressure_intro"])
    assert "chair" in json.dumps(nodes["hotel_collection_slip_unnoticed"]).lower()

    for key, (path, digest) in SELECTED.items():
        assert sha256(path.read_bytes()).hexdigest() == digest, key
        meta = registry["scenes"][key]
        assert meta["assetPath"] == f"art/scenes/{key}.png"
        assert meta["status"] == "integrated", (key, meta["status"])

    counts = {}
    for label_name, path in (("Access P59", ACCESS), ("Room P59", ROOM)):
        small = rgb(path)
        colors = len(small.getcolors(65536))
        assert colors == 48
        zoom_path = path.with_name(path.name.replace("_1x.png", "_exact4x.png"))
        with Image.open(zoom_path) as large:
            assert large.mode == "RGB" and large.size == ZOOM
            assert ImageChops.difference(
                large, small.resize(ZOOM, Image.Resampling.NEAREST)
            ).getbbox() is None
        counts[label_name] = {"size": [314, 206], "mode": "RGB",
                              "colors": colors, "exact_4x": True,
                              "sha256": sha256(path.read_bytes()).hexdigest()}
    return {
        "source_chapter_nodes": len(nodes),
        "access_nodes": sorted(ACCESS_NODES),
        "room_nodes": sorted(ROOM_NODES),
        "room_speaker_in_all_four_dialogue_nodes": True,
        "fatality_uses_separate_ending_art": True,
        "review_art": counts,
        "canonical_hashes_unchanged": True,
        "registry_points_to_existing_selected_art": True,
        "final_native_production_signoff": False,
        "integration_authorized": False,
    }


def board():
    panel = Image.new("RGB", (1430, 865), BG)
    d = ImageDraw.Draw(panel)
    label(d, (21, 14), "CH4 BOILER PAIR / NATIVE-FINISH READINESS / PILOT 60", 22)
    label(d, (21, 50), "Working review bases; no selected/registry changes or final native master approval", 15, MINT)
    frames = [
        ("BOILER ACCESS / P59 1x", rgb(ACCESS)),
        ("BOILER ROOM / P59 1x", rgb(ROOM)),
        ("CH2 / SELECTED REFERENCE", rgb(CH2)),
        ("CH5 B10 / APPROVED REFERENCE", rgb(CH5)),
    ]
    for i, (caption, frame) in enumerate(frames):
        x, y = 25 + i * 353, 131
        label(d, (x, y-27), caption, 12, GOLD)
        panel.paste(frame, (x, y))

    # Actual 1x crops enlarged by whole-number nearest factors for inspection;
    # production 4x proofs remain the separate, full-frame P59 review sheets.
    crops = [
        ("ACCESS / PORTER GRIP", rgb(ACCESS), (25, 111, 95, 176), 4),
        ("ACCESS / CHAIR FEET", rgb(ACCESS), (28, 146, 92, 190), 5),
        ("ROOM / CHAIN + LOCK", rgb(ROOM), (109, 100, 154, 140), 7),
        ("ROOM / ENGINEER", rgb(ROOM), (253, 85, 314, 180), 4),
    ]
    for i, (caption, frame, bbox, magnification) in enumerate(crops):
        x, y = 25 + i * 353, 417
        label(d, (x, y-25), caption, 13, GOLD)
        clipped = frame.crop(bbox)
        panel.paste(clipped.resize(
            (clipped.width*magnification, clipped.height*magnification),
            Image.Resampling.NEAREST), (x, y))
        label(d, (x, 808), f"Native-pixel crop / nearest {magnification}x", 12, MINT)
    label(d, (21, 838), "2 Access nodes + 5 Room nodes reuse these bases; fatal art is separate. QA, not final signoff.", 14)
    panel.save(HERE / "boiler_pair_native_finish_readiness_1x_detail_board.png")


def main():
    receipt = audit()
    board()
    (HERE / "boiler_pair_native_gate_receipt.json").write_text(
        json.dumps(receipt, indent=2) + "\n")
    print("PASS Chapter 4: 120 total nodes, 2 Access / 5 Room reuse contracts")
    print("PASS Engineer present across Room dialogue; fatal has separate ending art")
    print("PASS Registry/selected assets unchanged; P59 48c RGB native/exact4x")
    print("GATE Final native production selection: NOT SIGNED OFF / integration NOT AUTHORIZED")


if __name__ == "__main__":
    main()
