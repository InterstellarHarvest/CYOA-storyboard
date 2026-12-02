#!/usr/bin/env python3
"""Rebase six grounded CH4 action states on the latest accepted quiet plates.

The actors, props, perspective and grounding pixels are exactly the binary
P72 action layers. The quiet plates incorporate P63/P64 native working
touch-ups that P72's earlier approved room bases did not yet contain.
No independent image-generation, quantization or figure redrawing occurs.
"""

from hashlib import sha256
import json
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE=Path(__file__).resolve().parent
ART=HERE.parent
ROOT=HERE.parents[3]
SIZE,FOUR=(314,206),(1256,824)

# Each candidate has one immutable P72 foreground and one more recently
# accepted-working quiet environment. These selected working sources are
# SHA locked independently; only the NEW combined review art is written.
STUDIES=[
    {
        "name":"Service Alley / sofa procession", "stem":"service_alley_sofa_reconciled_v08",
        "old":"pilot44/service_alley_pneumatic_v05_40c_sign_1x.png", "old_sha":"4cd66c4aae198d836998e8df49b4def5135675d2e53991226abf4b820a45bfb3",
        "new":"pilot64/service_alley_tube_contact_v01_1x.png", "new_sha":"fb012436877aaa2ed9b8aa20c1ede7a1d57911e432d9d42384e92ecba25ae68e",
        "action":"pilot72/service_alley_sofa_grounded_v07_rgba.png", "action_sha":"a1ecad362130ffb6049564e18179e476d0a87e088f3ba736b4fc6c271d3275f5",
        "prior":"pilot72/service_alley_sofa_grounded_v07_1x.png", "prior_sha":"4d474c8e65bd0810093afcf174c21dcef544874b04d6d7e99024ac5d73fb18b7",
        "touch":38,"occluded":0,"crop":(116,98,181,101),
    },
    {
        "name":"Service Alley / reversing delivery", "stem":"service_alley_delivery_reconciled_v08",
        "old":"pilot44/service_alley_pneumatic_v05_40c_sign_1x.png", "old_sha":"4cd66c4aae198d836998e8df49b4def5135675d2e53991226abf4b820a45bfb3",
        "new":"pilot64/service_alley_tube_contact_v01_1x.png", "new_sha":"fb012436877aaa2ed9b8aa20c1ede7a1d57911e432d9d42384e92ecba25ae68e",
        "action":"pilot72/service_alley_delivery_grounded_v07_rgba.png", "action_sha":"198e8c8dac0dea3a4a6146c6ec62a092c274765a4c09116fcb8736556c39543a",
        "prior":"pilot72/service_alley_delivery_grounded_v07_1x.png", "prior_sha":"3719d49681a550325f0b86340e3ff5a0fdd4bdfc2d6b7a5fdf0be8d27d10da8b",
        "touch":38,"occluded":0,"crop":(136,92,156,106),
    },
    {
        "name":"Loading Lane / staircase crew", "stem":"loading_lane_stair_crew_reconciled_v08",
        "old":"pilot41/loading_lane_ch5_quiet_v04_40c_signs_1x.png", "old_sha":"9995df5ada264e0859711faa2b0b28366f81887f071e891de875015346c79ee1",
        "new":"pilot63/loading_lane_prop_touch_v01_1x.png", "new_sha":"1c56bf51a0dd5662823f3bd666368f1919462583da643c67eadacdc0ee2ca57e",
        "action":"pilot72/loading_lane_stair_crew_grounded_v07_rgba.png", "action_sha":"712cea9363732bb615a703073db608f8794e382cd5b15f8da23524b7344e6f32",
        "prior":"pilot72/loading_lane_stair_crew_grounded_v07_1x.png", "prior_sha":"22ab996157c8fffe7a66788c43348850d4509d114aeaac2f18d837baa5a16085",
        "touch":10,"occluded":3,"crop":(68,96,179,108),
    },
    {
        "name":"Loading Dock / wedding cake trolley", "stem":"loading_dock_cake_trolley_reconciled_v08",
        "old":"pilot39/loading_dock_quiet_v03_40c_1x.png", "old_sha":"f2bad1d21df6c57dbf5811e20225e5b3574e2567fc0a12f663b0a8d3a8e019cc",
        "new":"pilot63/loading_dock_prop_touch_v01_1x.png", "new_sha":"95800360f4678afe74b77326c9e5a1d4e80c4cfcbbc7c0c25b5c27d67591905a",
        "action":"pilot72/loading_dock_cake_trolley_grounded_v07_rgba.png", "action_sha":"8e80bcccec74cbf6f80a1ea887c8f7800d8a86aa5b488c8637610c26d10510bd",
        "prior":"pilot72/loading_dock_cake_trolley_grounded_v07_1x.png", "prior_sha":"e43272a4f4d209b7ea4dc0010df83a114c9863a4b7cf9571ff7fa84cab7b3553",
        "touch":147,"occluded":0,"crop":(80,101,129,95),
    },
    {
        "name":"Ballroom / organizer and florist", "stem":"ballroom_organizer_florist_reconciled_v08",
        "old":"pilot38/ballroom_depth_v05_64c_1x.png", "old_sha":"d51d79df8befb68a0a1a4827f961debeb265239c7a6a6596d3ce0ddbba82702e",
        "new":"pilot64/ballroom_piano_contact_v01_1x.png", "new_sha":"8a9319c2d4509a2839f57d04e2e706ccddfce9f49aaae515b26d0a7beb5effb6",
        "action":"pilot72/ballroom_organizer_florist_grounded_v07_rgba.png", "action_sha":"6ba0c68d6aaae3eeeafa60410cb2027db154f5b56f178f5f4f2ebb7bb7aecaf8",
        "prior":"pilot72/ballroom_organizer_florist_grounded_v07_1x.png", "prior_sha":"1c0f864431acb65ad3e90cd30405a477f3cfe5458c4903ea2df619662e32ab98",
        "touch":83,"occluded":0,"crop":(103,85,158,116),
    },
    {
        "name":"Upper Salvage / clipboard clerk", "stem":"upper_salvage_clerk_reconciled_v08",
        "old":"pilot47/upper_salvage_quiet_v03_40c_1x.png", "old_sha":"f68a1dbdd4d47d7cd456abfd19d40153256e0880ddbfac0666e2fc4494f5d9fa",
        "new":"pilot64/upper_salvage_stall_contact_v01_1x.png", "new_sha":"8014af6a3cfe8fc916d716c11e65f2b20127f448ec9e5335e13cef5116e63830",
        "action":"pilot72/upper_salvage_clerk_grounded_v07_rgba.png", "action_sha":"82ee65d16a74ddf2dade023d95aee3a9d5428bf996b5e3d430467a37afa4a3e4",
        "prior":"pilot72/upper_salvage_clerk_grounded_v07_1x.png", "prior_sha":"87f6aa4298ef95e9fbab036a5633caabd93618b478939a143a5c6c9c9919e557",
        "touch":20,"occluded":0,"crop":(165,65,117,111),
    },
]


def locked(path, digest, mode):
    p=ART/path
    assert sha256(p.read_bytes()).hexdigest()==digest, p
    with Image.open(p) as src:
        assert src.mode==mode and src.size==SIZE, p
        return src.copy()


def font(sz,bold=False):
    face="/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
    return ImageFont.truetype(face,sz)


def near4(rgb):
    enlarged=rgb.resize(FOUR,Image.Resampling.NEAREST)
    assert enlarged.resize(SIZE,Image.Resampling.NEAREST).tobytes()==rgb.tobytes()
    return enlarged


def compose(base, action):
    alpha=action.getchannel("A")
    assert set(alpha.get_flattened_data()) <= {0,255}
    result=Image.composite(action.convert("RGB"),base,alpha)
    assert all(a or p==b for a,p,b in zip(alpha.get_flattened_data(),result.get_flattened_data(),base.get_flattened_data()))
    return result


def board(rows):
    review=Image.new("RGB",(1315,1000),(17,30,36))
    d=ImageDraw.Draw(review)
    d.text((12,8),"CH4 / SIX GROUNDED ACTIONS ON CURRENT QUIET ROOM MASTERS",font=font(19,True),fill=(240,226,194))
    d.text((12,33),"Current working room pixels at LEFT / carried P72 grounded actors at RIGHT / native 314x206",font=font(12),fill=(183,213,204))
    for i,(spec,base,after,old) in enumerate(rows):
        x=10+(i%2)*651
        y=72+(i//2)*305
        d.text((x,y),f"{i+1}. {spec['name']}",font=font(13,True),fill=(234,208,160))
        review.paste(base,(x,y+26))
        review.paste(after,(x+319,y+26))
        d.text((x,y+238),"LATEST QUIET BACKPLATE",font=font(11),fill=(189,215,208))
        d.text((x+319,y+238),"GROUNDED CONDITIONAL",font=font(11),fill=(240,211,160))
        d.text((x,y+260),f"Plate touch {spec['touch']}px; {spec['occluded']}px naturally covered by actor",font=font(10),fill=(175,205,198))
    review.save(HERE/"pilot74_six_actions_current_backplates_1x_review.png",optimize=True)

    # Actual native pixels enlarged exactly x4, with subject framing. No
    # smoothing or additional scene pixels.
    details=Image.new("RGB",(1590,1620),(17,30,36))
    dd=ImageDraw.Draw(details)
    dd.text((10,8),"SIX ACTIONS / REAL 1x SUBJECT CROPS / EXACT 4x",font=font(18,True),fill=(240,226,194))
    for i,(spec,base,after,old) in enumerate(rows):
        x=10+(i%2)*790
        y=45+(i//2)*510
        dd.text((x,y),spec['name'],font=font(13,True),fill=(239,212,160))
        cx,cy,cw,ch=spec['crop']
        cut=after.crop((cx,cy,cx+cw,cy+ch))
        zoom=cut.resize((cw*4,ch*4),Image.Resampling.NEAREST)
        assert zoom.resize((cw,ch),Image.Resampling.NEAREST).tobytes()==cut.tobytes()
        details.paste(zoom,(x,y+27))
        dd.text((x,y+495),"P72 ACTOR + P63/P64 BACKPLATE / NO ACTOR CHANGE",font=font(11),fill=(181,207,199))
    details.save(HERE/"pilot74_six_actions_exact4x_detail_review.png",optimize=True)


def main():
    rows=[]
    audit=[]
    for i,spec in enumerate(STUDIES):
        prior_plate=locked(spec["old"],spec["old_sha"],"RGB")
        latest_plate=locked(spec["new"],spec["new_sha"],"RGB")
        actor=locked(spec["action"],spec["action_sha"],"RGBA")
        previous=locked(spec["prior"],spec["prior_sha"],"RGB")
        assert compose(prior_plate,actor).tobytes()==previous.tobytes(),spec['name']
        output=compose(latest_plate,actor)
        old_vs_new=ImageChops.difference(prior_plate,latest_plate)
        changed=[(x,y) for y in range(SIZE[1]) for x in range(SIZE[0]) if any(old_vs_new.getpixel((x,y)))]
        alpha=actor.getchannel("A")
        covered=[(x,y) for x,y in changed if alpha.getpixel((x,y))]
        visible=[(x,y) for x,y in changed if not alpha.getpixel((x,y))]
        assert len(changed)==spec["touch"]
        assert len(covered)==spec["occluded"]
        outdiff=ImageChops.difference(previous,output)
        assert sum(bool(any(p)) for p in outdiff.get_flattened_data())==len(visible)
        assert all(output.getpixel((x,y))==latest_plate.getpixel((x,y)) for x,y in visible)
        # The 3 overlaid wheel accents in Loading Lane are meant to sit
        # behind the mover's actual touching hand. No rectangular erasure.
        if i==2:
            assert covered==[(189,157),(190,157),(191,157)],covered
        assert output.mode=="RGB" and output.size==SIZE
        assert set(output.get_flattened_data()) <= set(latest_plate.get_flattened_data()),spec['name']
        limit=64 if i==4 else 40
        assert len(output.getcolors(65536)) <= limit
        output_file=HERE/(spec["stem"]+"_1x.png")
        output.save(output_file,optimize=True)
        near4(output).save(HERE/(spec["stem"]+"_exact4x.png"),optimize=True)
        audit.append({
            "scene":spec["name"],
            "quiet_base_path":spec["new"],"quiet_base_sha256":spec["new_sha"],
            "grounded_action_path":spec["action"],"grounded_action_sha256":spec["action_sha"],
            "previous_action_path":spec["prior"],"previous_action_sha256":spec["prior_sha"],
            "result_path":str(output_file.relative_to(ROOT)),"result_sha256":sha256(output_file.read_bytes()).hexdigest(),
            "quiet_touch_pixels":len(changed),"quiet_touch_behind_actor":len(covered),
            "quiet_touch_visible_in_result":len(visible),"result_palette_count":len(output.getcolors(65536)),
            "alpha":"P72 binary unchanged",
        })
        rows.append((spec,latest_plate,output,previous))
        print(f"{spec['name']}: {len(visible)} visible latest-base touches, {len(covered)} physically occluded; actor alpha locked, exact4x")
    board(rows)
    receipt={
        "status":"review-only, no final native art signoff or canonical integration",
        "method":"latest quiet base + binary SHA-locked P72 grounded conditional action layer",
        "number_of_environments":5,
        "number_of_action_states":6,
        "source_scene_replacements":0,
        "total_quiet_touch_pixels_visible_across_six":sum(x['quiet_touch_visible_in_result'] for x in audit),
        "total_naturally_occluded_quiet_touches":sum(x['quiet_touch_behind_actor'] for x in audit),
        "scenes":audit,
    }
    (HERE/"pilot74_action_backplate_reconciliation_receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
    print("PASS: all six P72 figures/props/contacts identical; latest five quiet plates inherited; no source changes")


if __name__=="__main__":
    main()
