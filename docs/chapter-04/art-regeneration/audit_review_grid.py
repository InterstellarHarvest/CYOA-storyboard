#!/usr/bin/env python3
"""Read-only native-size/nearest-4x audit of Chapter 4 review studies.

This tests file geometry and conditional-mask invariants, *not* art signoff.
"""

from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageChops


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SIZE = (314, 206)
ZOOM = (1256, 824)

# One named candidate per environment, plus every current conditional state.
# Review direction status belongs in REVIEW_GATE_AUDIT_20261130.md.
STUDIES = {
    "Lobby": [(25, "lobby_approved_layout_native_detail_v02")],
    "Restroom (empty approved layout)": [(6, "restroom_empty_approved_layout_muted_v04")],
    "Service Passage": [(54, "service_passage_quiet_v02_bg48c_empty"),
                        (54, "service_passage_quiet_v02_bg48c_action")],
    "Ballroom": [(38, "ballroom_depth_v05_64c")],
    "Loading Dock": [(39, "loading_dock_quiet_v03_40c")],
    "Loading Lane": [(41, "loading_lane_ch5_quiet_v04_40c_signs")],
    "Service Alley": [(44, "service_alley_pneumatic_v05_40c_sign")],
    "Staff Lavatory": [(45, "staff_lavatory_quiet_v06_storage_40c"),
                       (45, "staff_lavatory_quiet_v06_sold_40c"),
                       (45, "staff_lavatory_quiet_v06_permit_40c")],
    "Bridal Lavatory": [(46, "bridal_lavatory_quiet_v04_40c")],
    "Upper Salvage": [(47, "upper_salvage_quiet_v03_40c")],
    "Bridal Dressing Room": [(48, "bridal_dressing_quiet_v02_40c")],
    "Maintenance": [(49, "maintenance_quiet_brass_v03b_40c")],
    "Public Corridor": [(51, "public_corridor_sign_color_v04_dry_40c"),
                        (51, "public_corridor_sign_color_v04_flood_40c")],
    "Service Stairs": [(53, "service_stairs_material_v04_48c")],
    "Boiler Access (unselected)": [(31, "boiler_access_rebuild_v01_48c")],
    "Boiler Room (liked direction)": [(30, "boiler_room_rebuild_v02_48c")],
    "Boiler Room (optional v03 diagnostic)": [(55, "boiler_room_detail_v03_48c")],
}


def im(path):
    with Image.open(path) as opened:
        return opened.copy()


def assert_pair(pilot, stem):
    folder = HERE / f"pilot{pilot:02}"
    small = im(folder / f"{stem}_1x.png")
    large = im(folder / f"{stem}_exact4x.png")
    assert small.mode == "RGB" and small.size == SIZE, stem
    assert large.mode == "RGB" and large.size == ZOOM, stem
    assert ImageChops.difference(large, small.resize(ZOOM, Image.Resampling.NEAREST)).getbbox() is None, stem
    return len(small.getcolors(65536))


def check_porter_isolation():
    folder = HERE / "pilot54"
    empty = im(folder / "service_passage_quiet_v02_bg48c_empty_1x.png")
    action = im(folder / "service_passage_quiet_v02_bg48c_action_1x.png")
    actor_path = HERE / "pilot25/porter_chair_approved_scale_native_detail_v02_rgba.png"
    assert sha256(actor_path.read_bytes()).hexdigest() == "e2a79d1ed3c403a66b7521a66496f6fcb6880e7fdf548ea4f0c19a1376d284db"
    rgba = im(actor_path)
    assert rgba.mode == "RGBA" and rgba.size == SIZE
    alpha = rgba.getchannel("A")
    assert set(alpha.tobytes()) == {0, 255}
    assert alpha.getbbox() == (54, 84, 131, 160)
    # Pixels outside the exact registered foreground mask never change.
    diff = ImageChops.difference(empty, action)
    for y in range(SIZE[1]):
        for x in range(SIZE[0]):
            if alpha.getpixel((x, y)) == 0:
                assert diff.getpixel((x, y)) == (0, 0, 0), (x, y)
            else:
                assert action.getpixel((x, y)) == rgba.getpixel((x, y))[:3], (x, y)
    print("PASS  Porter/chair: binary alpha, locked bbox, byte-identical outside mask")


def check_staff_states():
    folder = HERE / "pilot45"
    states = [im(folder / f"staff_lavatory_quiet_v06_{state}_40c_1x.png")
              for state in ("storage", "sold", "permit")]
    # Documented state mask: architecture outside the center stage is invariant.
    for y in range(SIZE[1]):
        for x in range(SIZE[0]):
            if y < 75 or x < 118 or x > 202:
                pixels = {state.getpixel((x, y)) for state in states}
                assert len(pixels) == 1, (x, y, pixels)
    print("PASS  Staff Lavatory: 3 states preserve exterior/background region")


def check_selected_boiler_bytes():
    checks = {
        "boiler_access": "c7e5eb215898ee1f6128cf321d1f295f3c6896e4764131bd0995c5ce36c2c93f",
        "boiler_room": "c4441ea36243bf1b6161359b4d5d3956b70e612a293bd144f7fef107e29e121c",
    }
    for stem, digest in checks.items():
        path = ROOT / "assets/selected/art/scenes/grand_bellevue" / f"{stem}.png"
        assert sha256(path.read_bytes()).hexdigest() == digest, path
    print("PASS  Selected Boiler Access/Room masters retain source SHA-256")


if __name__ == "__main__":
    total = 0
    for name, studies in STUDIES.items():
        for pilot, stem in studies:
            colors = assert_pair(pilot, stem)
            print(f"PASS  {name:37} pilot{pilot:02} {colors:3d} RGB colors; exact 4x")
            total += 1
    assert len(STUDIES) == 17  # 16 environments plus optional Boiler Room v03.
    check_porter_isolation()
    check_staff_states()
    check_selected_boiler_bytes()
    print(f"ALL PASS: {total} native 1x / exact 4x pairs across 16 environments + 1 diagnostic")
