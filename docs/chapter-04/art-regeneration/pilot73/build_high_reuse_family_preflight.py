#!/usr/bin/env python3
"""Assemble native 1x high-reuse CH4 family QA and exact-base action layers.

No source pixels are repainted.  This production-preflight packet freezes the
latest owner-accepted working directions for Lobby, Restroom and Service
Passage; it tests their shared backgrounds and conditional art state deltas.
All resulting RGBA are REVIEW masks against exact SHA-locked plates, not
canonical story/registry links or future-proof semantic actor segmentations.
"""

from hashlib import sha256
import json
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ART = HERE.parent
ROOT = HERE.parents[3]
SIZE = (314, 206)
FOUR = (1256, 824)

LOCKS = {
    "lobby": ("pilot64/lobby_podium_contact_v01_1x.png", "c30f9b549dc0ae3756291a1ce2c6f67c83398cb1514426cbf6997a3bb456323d"),
    "restroom_empty": ("pilot06/restroom_empty_approved_layout_muted_v04_1x.png", "ed8508459669e3101fd1be0170a9acc875b3eb4a154a1825cf4acfc1fff6c66b"),
    "restroom_contained": ("pilot65/restroom_contained_actor_contact_v01_1x.png", "8797b09ea804cba5911812ae3a3728fddfd86e8823c1d7ee5730ba21d2373150"),
    "restroom_active": ("pilot65/restroom_active_actor_contact_v01_1x.png", "b446ff9ff368c3962a14f40aa7d352e54617b97b5d55480898bfa3d14ea7354f"),
    "restroom_flood": ("pilot66/restroom_flood_eddie_basket_scale_v02_1x.png", "cf8c55fb0b6e90c41b4f1b62c7df63cc96d856d8b4807dfcd3c0ff25e5d2ea76"),
    "restroom_crane": ("pilot65/restroom_crane_anchor_contact_v01_1x.png", "1649655c6b5a94984861831f398113c8b0551332d4c1f55b850496c05ca6b4f7"),
    "passage_empty": ("pilot62/passage_empty_native_touch_v01_1x.png", "39691a57e5d12dc4b2e5980c06b55754e77bc25232280593d7a7706e72350b8b"),
    "passage_action": ("pilot65/passage_porter_contact_v01_1x.png", "4f5e6494108bf018bc096c2ad865d4d79436f19c4f64a1f655998bc13b445b6f"),
    "porter_mask": ("pilot25/porter_chair_approved_scale_native_detail_v02_rgba.png", "e2a79d1ed3c403a66b7521a66496f6fcb6880e7fdf548ea4f0c19a1376d284db"),
}

# Deliberately a proposed beat map: it is not applied to Chapter 4 story JSON.
RESTROOM_NODE_BEATS = {
    "hotel_restroom_entry": "contained",
    "hotel_restroom_plumber": "contained->active [within node]",
    "hotel_valve_braced": "contained",
    "hotel_valve_flood": "flood",
    "hotel_stall_lot_claimed": "contained->crane [within node]",
    "hotel_wheel_buyer_lead": "active",
    "hotel_lot_receipt_study": "active beneath Focus A",
    "hotel_wheel_return": "active->contained [within node; leak persistence unresolved]",
    "hotel_key_master_cabinet": "active->contained [within node; isolation unresolved]",
    "hotel_stall_porter_protest": "crane",
    "hotel_stall_crane_success": "crane [player not depicted]",
    "fatal_stall_final_occupancy": "separate fatal art, not a main-scene state",
}


def load_image(key):
    rel, expected_hash = LOCKS[key]
    path = ART / rel
    assert sha256(path.read_bytes()).hexdigest() == expected_hash, path
    with Image.open(path) as file:
        result = file.copy()
    assert result.size == SIZE
    assert result.mode == ("RGBA" if key == "porter_mask" else "RGB"), key
    return result


def font(size, bold=False):
    path = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
    return ImageFont.truetype(path, size)


def exact_4x(source):
    enlarged = source.resize(FOUR, Image.Resampling.NEAREST)
    assert enlarged.resize(SIZE, Image.Resampling.NEAREST).tobytes() == source.tobytes()
    return enlarged


def diff_layer(base, state):
    """Exact-base delta only; never claim stable semantics if base changes."""
    rgb_diff = ImageChops.difference(base, state)
    alpha = Image.new("L", SIZE)
    alpha.putdata([255 if any(rgb) else 0 for rgb in rgb_diff.get_flattened_data()])
    out = Image.new("RGBA", SIZE)
    out.putdata([
        (*rgb, 255) if a else (0, 0, 0, 0)
        for rgb,a in zip(state.get_flattened_data(),alpha.get_flattened_data())
    ])
    assert set(alpha.get_flattened_data()) <= {0, 255}
    recreated = Image.alpha_composite(base.convert("RGBA"), out).convert("RGB")
    assert recreated.tobytes() == state.tobytes()
    return out


def semantic_porter_layer(base, state, registered):
    """The original alpha silhouette survives the P62/P65 native touches."""
    alpha = registered.getchannel("A")
    assert set(alpha.get_flattened_data()) == {0, 255}
    assert alpha.getbbox() == (54, 84, 131, 160)
    difference = ImageChops.difference(base, state)
    for changed, a in zip(difference.get_flattened_data(), alpha.get_flattened_data()):
        assert a or changed == (0, 0, 0), "Action modified empty passage outside original porter silhouette"
    layer = Image.new("RGBA", SIZE)
    layer.putdata([
        (*rgb, 255) if a else (0, 0, 0, 0)
        for rgb,a in zip(state.get_flattened_data(),alpha.get_flattened_data())
    ])
    assert Image.alpha_composite(base.convert("RGBA"), layer).convert("RGB").tobytes() == state.tobytes()
    return layer


def delta_info(a, b):
    difference = ImageChops.difference(a, b)
    return {
        "changed_pixels": sum(bool(any(p)) for p in difference.get_flattened_data()),
        "bbox_exclusive": difference.getbbox(),
    }


def pack_board(images, transition_audit):
    # Eight current review masters at TRUE native game dimensions, plus the
    # two authoritative references. No smoothing, color adjustment or 4x here.
    pairs = [
        ("01 LOBBY", "P64 podium", "lobby"),
        ("02 RESTROOM EMPTY", "P06 accepted muted room", "restroom_empty"),
        ("03 CONTAINED", "P65 two workers", "restroom_contained"),
        ("04 ACTIVE", "P65 water jet", "restroom_active"),
        ("05 FLOOD", "P66 larger single Eddie", "restroom_flood"),
        ("06 CRANE", "P65 four cables", "restroom_crane"),
        ("07 PASSAGE EMPTY", "P62 native sign", "passage_empty"),
        ("08 PASSAGE ACTION", "P65 porter/chair", "passage_action"),
    ]
    page = Image.new("RGB", (1344, 830), (16, 28, 33))
    draw = ImageDraw.Draw(page)
    draw.text((14, 10), "CH4 HIGH-REUSE ART / 8 IMAGE, 3-ROOM WORKING BASELINES", font=font(18, True), fill=(241, 226, 190))
    draw.text((15, 35), "Native 314x206  |  latest unselected WORKING CANDIDATES  |  no final art signoff or integration", font=font(11), fill=(171, 207, 201))
    for index, (heading, note, key) in enumerate(pairs):
        x = 12+(index%4)*333
        y = 66+(index//4)*253
        draw.text((x, y), heading, font=font(13, True), fill=(242, 216, 168))
        page.paste(images[key], (x, y+19))
        draw.text((x, y+228), note, font=font(11), fill=(193, 210, 201))
    references = [
        ("CH2 / LOWER IRRIGATION", ROOT / "assets/selected/art/scenes/biology_park/lower_irrigation.png"),
        ("CH5 / B10 DEPOT", ART / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"),
    ]
    for index,(heading,path) in enumerate(references):
        with Image.open(path) as source:
            ref=source.convert("RGB")
        assert ref.size == SIZE
        x=12+index*333
        y=574
        draw.text((x,y),heading,font=font(13,True),fill=(203,226,209))
        page.paste(ref,(x,y+19))
        draw.text((x,y+227),"VISUAL BENCHMARK / ORIGINAL",font=font(11),fill=(169,206,197))
    draw.text((677, 575), "TECHNICAL GATES PASSED", font=font(14,True), fill=(241,216,170))
    notes=[
        "4 Restroom actions reconstruct exact v04 base",
        f"Contained->Active: {transition_audit['contained_to_active']['changed_pixels']}px jet only",
        f"Contained->Crane: {transition_audit['contained_to_crane']['changed_pixels']}px hoist only",
        "Passage porter stays in original alpha mask",
        "Source PNGs and story JSON remain untouched",
        "Boiler pair: separate final approval; not edited",
        "All scene render files are 1x native RGB",
        "4x detail proof on separate review sheet",
    ]
    for i,note in enumerate(notes):
        draw.text((682,605+i*23),"- "+note,font=font(11),fill=(187,210,204))
    page.save(HERE / "pilot73_eight_state_native_1x_review.png", optimize=True)


def detail_board(images):
    # Crops chosen for anatomy, water physics, hatch connection and prop
    # perspective; each exactly nearest x4, never anti-aliased.
    specs = [
        ("LOBBY / PODIUM JOINERY", "lobby", (0, 98, 112, 193)),
        ("RESTROOM / TWO WORKERS", "restroom_contained", (49, 105, 159, 192)),
        ("RESTROOM / ACTIVE JET", "restroom_active", (80, 114, 184, 194)),
        ("RESTROOM / BASKET AND WAKE", "restroom_flood", (175, 124, 261, 205)),
        ("RESTROOM / FOUR-CABLE CRANE", "restroom_crane", (250, 0, 314, 103)),
        ("PASSAGE / PORTER CHAIR GRIP", "passage_action", (47, 78, 155, 167)),
    ]
    page=Image.new("RGB", (1440, 1050), (16, 28, 33))
    d=ImageDraw.Draw(page)
    d.text((12,8),"CH4 HIGH-REUSE ART / ACTUAL NATIVE PIXELS ENLARGED EXACT 4x",font=font(17,True),fill=(241,226,190))
    for i,(name,key,rect) in enumerate(specs):
        x=12+(i%3)*478
        y=50+(i//3)*495
        d.text((x,y),name,font=font(12,True),fill=(239,214,166))
        cut=images[key].crop(rect)
        zoom=cut.resize((cut.width*4,cut.height*4),Image.Resampling.NEAREST)
        page.paste(zoom,(x,y+23))
        d.text((x,y+465),"314x206 SOURCE / NEAREST 4x CROP",font=font(10),fill=(186,210,201))
    page.save(HERE / "pilot73_native_exact4x_six_detail_crops.png",optimize=True)


def main():
    images = {key: load_image(key) for key in LOCKS}
    root_story=ROOT / "story/chapters/chapter-04.wip.json"
    story=json.loads(root_story.read_text())
    assert len(story["nodes"]) == 120
    scene_nodes={key for key,node in story["nodes"].items() if node.get("scene") == "grand_bellevue/restroom"}
    assert scene_nodes == set(RESTROOM_NODE_BEATS), (sorted(scene_nodes-RESTROOM_NODE_BEATS.keys()), sorted(RESTROOM_NODE_BEATS.keys()-scene_nodes))

    base=images["restroom_empty"]
    assert len(base.getcolors(65536)) == 40
    layers={}
    expected_regions={
        "contained":(55,115,142,177),
        "active":(55,115,142,177),
        "flood":(0,125,314,206),
        "crane":(55,5,311,177),
    }
    for state,bbox in expected_regions.items():
        foreground=images[f"restroom_{state}"]
        assert len(foreground.getcolors(65536)) == 57
        layer=diff_layer(base,foreground)
        assert layer.getchannel("A").getbbox() == bbox
        output=HERE/f"restroom_{state}_exact_base_delta_v01_rgba.png"
        layer.save(output,optimize=True)
        layers[state]={
            "path":str(output.relative_to(ROOT)),
            "base_sha256":LOCKS["restroom_empty"][1],
            "source_sha256":LOCKS[f"restroom_{state}"][1],
            "source_path":str((ART/LOCKS[f"restroom_{state}"][0]).relative_to(ROOT)),
            "overlay_sha256":sha256(output.read_bytes()).hexdigest(),
            "opaque_delta_pixels":sum(bool(a) for a in layer.getchannel("A").get_flattened_data()),
            "alpha_bbox_exclusive":bbox,
            "palette_colors":57,
            "alpha":"binary, exact SHA-locked base delta only",
        }

    # State transition invariants: this catches a pasted replacement room.
    jet=delta_info(images["restroom_contained"],images["restroom_active"])
    crane=delta_info(images["restroom_contained"],images["restroom_crane"])
    assert jet["bbox_exclusive"] == (86,125,132,159), jet
    assert crane["bbox_exclusive"] == (265,5,311,90), crane
    assert jet["changed_pixels"] == 158 and crane["changed_pixels"] == 2360

    passage=semantic_porter_layer(images["passage_empty"],images["passage_action"],images["porter_mask"])
    passage_out=HERE/"passage_porter_semantic_action_v01_rgba.png"
    passage.save(passage_out,optimize=True)

    # All eight current review scenes are byte-preserved by the inspection.
    for key,image in images.items():
        if key == "porter_mask":continue
        assert image.size==SIZE and image.mode=="RGB"
        assert sha256((ART/LOCKS[key][0]).read_bytes()).hexdigest()==LOCKS[key][1]
        enlarged=exact_4x(image)
        assert enlarged.size==FOUR
    receipt={
        "status":"review-only, neither art-final nor engine integration",
        "production_visual_signoff":"Boiler Room and Boiler Access only (2/16 environments)",
        "selected_asset_integration":"0/16 new scene replacements",
        "restroom_base":LOCKS["restroom_empty"][0],
        "restroom_state_deltas":layers,
        "restroom_transitions":{"contained_to_active":jet,"contained_to_crane":crane},
        "passage_semantic_actor":{
            "source":LOCKS["passage_action"][0],
            "empty":LOCKS["passage_empty"][0],
            "original_actor_mask":LOCKS["porter_mask"][0],
            "overlay_path":str(passage_out.relative_to(ROOT)),
            "alpha_bbox_exclusive":passage.getchannel("A").getbbox(),
            "overlay_sha256":sha256(passage_out.read_bytes()).hexdigest(),
        },
        "restroom_proposed_node_beats":RESTROOM_NODE_BEATS,
        "story_sha256":sha256(root_story.read_bytes()).hexdigest(),
    }
    (HERE/"pilot73_high_reuse_state_receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
    pack_board(images,receipt["restroom_transitions"])
    detail_board(images)
    print("PASS: 8 unchanged review sources; 4 exact-base restroom overlays; 1 semantic passage overlay")
    print("PASS: Restroom active jet=158 native pixels; crane=2360 native pixels, localized")
    print("PASS: 120 story nodes; 12 restroom beats mapped for review; all exact-4x roundtrips")
    print("PASS: Boiler pair / selected assets / chapter story / registry remain untouched")


if __name__=="__main__":
    main()
