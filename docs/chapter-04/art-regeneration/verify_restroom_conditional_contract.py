#!/usr/bin/env python3
"""Read-only 4-state Restroom review QA; does NOT select Pilot 10 artwork."""

from hashlib import sha256
import json
from pathlib import Path

from PIL import Image, ImageChops


ART = Path(__file__).resolve().parent
ROOT = ART.parents[2]
EMPTY = ART / "pilot06/restroom_empty_approved_layout_muted_v04_1x.png"
STATE_DIR = ART / "pilot10"
STATES = ("contained", "active", "flood", "crane")
SHA_SELECTED = "83cf1f0df4d130f24c53c931cae83fd92abef8fdc7e8f80359c5657ce051ce06"
SHA_EMPTY = "ed8508459669e3101fd1be0170a9acc875b3eb4a154a1825cf4acfc1fff6c66b"
SCENE = "grand_bellevue/restroom"
EXPECTED_NODES = {
    "hotel_restroom_entry", "hotel_restroom_plumber", "hotel_valve_braced",
    "hotel_valve_flood", "hotel_stall_lot_claimed", "hotel_wheel_buyer_lead",
    "hotel_lot_receipt_study", "hotel_wheel_return",
    "hotel_key_master_cabinet", "hotel_stall_porter_protest",
    "hotel_stall_crane_success", "fatal_stall_final_occupancy",
}


def rgb(path):
    with Image.open(path) as img:
        assert img.mode == "RGB" and img.size == (314, 206), path
        return img.copy()


def changed(a, b):
    diff = ImageChops.difference(a, b)
    bbox = diff.getbbox()
    count = sum(any(a.getpixel((x, y))[i] != b.getpixel((x, y))[i]
                    for i in range(3))
                for y in range(206) for x in range(314))
    return bbox, count


def main():
    assert sha256((ROOT / "assets/selected/art/scenes/grand_bellevue/restroom.png").read_bytes()).hexdigest() == SHA_SELECTED
    assert sha256(EMPTY.read_bytes()).hexdigest() == SHA_EMPTY
    story = json.loads((ROOT / "story/chapters/chapter-04.wip.json").read_text())
    nodes = {n for n, v in story["nodes"].items() if v.get("scene") == SCENE}
    assert len(story["nodes"]) == 120 and nodes == EXPECTED_NODES
    assert story["nodes"]["hotel_lot_receipt_study"]["mode"] == "focus"
    assert story["nodes"]["hotel_key_master_cabinet"]["mode"] == "focus"
    assert story["nodes"]["fatal_stall_final_occupancy"]["endingArt"] == "grand_bellevue/final_occupancy"
    registry = json.loads((ROOT / "story/artwork.draft.json").read_text())
    assert registry["scenes"][SCENE]["assetPath"] == f"art/scenes/{SCENE}.png"

    images = {"empty": rgb(EMPTY)}
    assert len(images["empty"].getcolors(65536)) == 40
    for state in STATES:
        path = STATE_DIR / f"restroom_{state}_v08_1x.png"
        one = rgb(path)
        assert len(one.getcolors(65536)) == 57, state
        four = Image.open(STATE_DIR / f"restroom_{state}_v08_exact4x.png")
        assert four.mode == "RGB" and four.size == (1256, 824)
        assert ImageChops.difference(
            four, one.resize((1256, 824), Image.Resampling.NEAREST)
        ).getbbox() is None, state
        four.close()
        images[state] = one
        print(f"PASS Restroom {state}: 314x206 opaque RGB, 57 colors, exact 4x")

    contracts = {
        ("empty", "contained"): ((55, 115, 142, 177), 1907),
        ("contained", "active"): ((86, 125, 132, 159), 118),
        ("contained", "crane"): ((260, 0, 314, 94), 2872),
        ("active", "flood"): ((0, 115, 314, 206), 13752),
    }
    for (left, right), expected in contracts.items():
        bbox, pixel_count = changed(images[left], images[right])
        assert (bbox, pixel_count) == expected, (left, right, bbox, pixel_count)
        print(f"PASS {left} -> {right}: changes confined to {bbox}, {pixel_count} pixels")

    print("PASS 12 Restroom story nodes, 2 Focus nodes, separate fatal art, selected asset locked")
    print("GATE P06 empty review direction accepted; all P10 v08 conditional scenes UNSELECTED")


if __name__ == "__main__":
    main()
