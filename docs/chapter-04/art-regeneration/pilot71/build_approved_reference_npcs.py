#!/usr/bin/env python3
"""Regenerate CH4 conditional NPCs against approved in-game character examples.

Approved NPC references: Chapter 3 human-verification stage presenter; Chapter 4
service-passage porter, flooded-corridor attendant and restroom plumber; hotel
porter and wedding-organizer selected portraits for clothing/identity. New NPC
source sheets were generated with these reference images, not reused as pixels.

Pilot 69 contains excessive NPC texture; Pilot 70 flattened them too far.
This pass permits up to 20 non-dithered actor colors, then remaps to the exact
approved room palette. Environments and retained large props stay unchanged.
"""

from importlib.machinery import SourceFileLoader
from pathlib import Path
import sys

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ART = HERE.parent
ROOT = ART.parent.parent.parent
sys.dont_write_bytecode = True
prior = SourceFileLoader("p70_shared_native_constraints", str(ART / "pilot70/build_low_detail_npcs.py")).load_module()

SIZE, FOUR = (314, 206), (1256, 824)
SOURCE = {
    "sofa": "sofa_refguided_quarter.png",
    "delivery": "delivery_refguided_quarter.png",
    "stair": "stair_refguided_quarter.png",
    "cake": "cake_refguided_quarter.png",
    "ballroom": "ballroom_refguided_quarter.png",
    "clerk": "clerk_refguided_quarter.png",
}

# Source crops measured on newly generated quarter-size sprite sheets.
# Destinations are deliberate native-grid placements to match existing props.
# Each is x,y,w,h on the 314x206 approved plate.
CUTS = [
    [
        ("sofa", (7, 4, 100, 181), (157, 130, 35, 64)),
        ("sofa", (260, 2, 350, 181), (252, 128, 39, 65)),
        ("sofa", (353, 4, 473, 181), (80, 140, 42, 56)),
    ],
    [
        ("delivery", (43, 44, 127, 120), (149, 131, 17, 19)),
        ("delivery", (190, 7, 366, 250), (190, 125, 45, 66)),
    ],
    [
        ("stair", (29, 6, 187, 220), (77, 136, 40, 56)),
        ("stair", (240, 5, 422, 221), (184, 136, 43, 56)),
    ],
    [
        ("cake", (20, 5, 187, 221), (102, 119, 39, 55)),
        ("cake", (173, 31, 330, 221), (128, 125, 41, 52)),
    ],
    [
        ("ballroom", (71, 8, 161, 253), (109, 136, 37, 63)),
        ("ballroom", (205, 7, 336, 253), (168, 136, 48, 63)),
    ],
    [
        ("clerk", (125, 2, 250, 255), (196, 131, 31, 54)),
    ],
]

STEMS = [
    "service_alley_sofa_approvedrefs_v06",
    "service_alley_delivery_approvedrefs_v06",
    "loading_lane_stair_crew_approvedrefs_v06",
    "loading_dock_cake_trolley_approvedrefs_v06",
    "ballroom_organizer_florist_approvedrefs_v06",
    "upper_salvage_clerk_approvedrefs_v06",
]


def font(size):
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", size)


def medium_actor(source, crop, size):
    sprite = source.crop(crop)
    alpha = sprite.getchannel("A").point(lambda a: 255 if a >= 210 else 0)
    sprite.putalpha(alpha)
    sprite = sprite.resize(size, Image.Resampling.NEAREST)
    alpha = sprite.getchannel("A")
    # Keep actual anatomy and 2-3 deliberate folds/volume bands per garment.
    # Twenty is a MAXIMUM, not the nine-color iconization of Pilot 70.
    rgb = sprite.convert("RGB").quantize(
        colors=20, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE
    ).convert("RGBA")
    rgb.putalpha(alpha)
    colors = {color for color, opacity in zip(rgb.convert("RGB").get_flattened_data(), alpha.get_flattened_data()) if opacity}
    assert len(colors) <= 20, len(colors)
    return rgb


def render_reference_strip():
    samples = [
        ("CH3 / stage presenter", ROOT / "assets/selected/art/scenes/pavilion_reboot/human_verification_stage.png"),
        ("CH4 / passage porter", ART / "pilot65/passage_porter_contact_v01_1x.png"),
        ("CH4 / flood attendant", ART / "pilot35/public_corridor_flood_attendant_v03_48c_1x.png"),
        ("CH4 / restroom worker", ART / "pilot10/restroom_plumber_isolated_v08_1x.png"),
    ]
    page = Image.new("RGB", (1302, 260), (15, 29, 35))
    d = ImageDraw.Draw(page)
    for i, (name, path) in enumerate(samples):
        with Image.open(path) as im:
            assert im.size == SIZE
            if im.mode == "RGBA":
                plate = Image.new("RGB", SIZE, (95, 110, 116))
                plate.paste(im.convert("RGB"), (0, 0), im.getchannel("A"))
            else:
                plate = im.convert("RGB")
        x = 8 + 326*i
        d.text((x, 7), name, font=font(12), fill=(242,227,193))
        page.paste(plate, (x, 27))
        d.text((x, 239), "APPROVED NPC REFERENCE", font=font(10), fill=(194,212,207))
    page.save(HERE / "pilot71_approved_npc_reference_strip.png", optimize=True)


def main():
    sources = {}
    for key, name in SOURCE.items():
        with Image.open(HERE / "sources" / name) as im:
            sources[key] = im.convert("RGBA")
    rows = []
    for i, (name, plate_path, plate_hash, _, _, old_stem, _, crop) in enumerate(prior.concepts.STUDIES):
        base = prior.concepts.load(ART / plate_path, plate_hash, SIZE)
        people = Image.new("RGBA", SIZE)
        for src, rect, (x, y, w, h) in CUTS[i]:
            assert 0 <= x and 0 <= y and x+w <= SIZE[0] and y+h <= SIZE[1]
            people.alpha_composite(medium_actor(sources[src], rect, (w, h)), (x, y))
        people = prior.match_plate_palette(people, base)
        action = prior.carry_forward_props(i)
        action.alpha_composite(people)
        action = prior.add_contacts(action, base, prior.CONTACTS[i])
        alpha = action.getchannel("A")
        assert set(alpha.get_flattened_data()) <= {0,255}
        output = Image.composite(action.convert("RGB"), base, alpha)
        if i == 5:
            output, alpha = prior.restore_salvage_rails(base, output, alpha)
            action.putalpha(alpha)
        assert Image.composite(action.convert("RGB"), base, alpha).tobytes() == output.tobytes()
        assert all(p==q for p,q,a in zip(output.get_flattened_data(),base.get_flattened_data(),alpha.get_flattened_data()) if not a)
        assert set(output.get_flattened_data()) <= set(base.get_flattened_data())
        assert len(output.getcolors(65536)) <= (64 if i==4 else 40)
        stem = STEMS[i]
        action.save(HERE / (stem + "_rgba.png"), optimize=True)
        output.save(HERE / (stem + "_1x.png"), optimize=True)
        output.resize(FOUR, Image.Resampling.NEAREST).save(HERE / (stem + "_exact4x.png"), optimize=True)
        assert output.resize(FOUR,Image.Resampling.NEAREST).resize(SIZE,Image.Resampling.NEAREST).tobytes()==output.tobytes()
        with Image.open(ART / "pilot69" / (old_stem + "_native_contacts_v04_1x.png")) as old:
            old = old.convert("RGB")
        with Image.open(ART / "pilot70" / (prior.NAMES[i] + "_1x.png")) as coarse:
            coarse = coarse.convert("RGB")
        rows.append((name, old, coarse, output, base, crop))
        print(f"{name}: {sum(1 for a in alpha.get_flattened_data() if a)} opaque actor/prop pixels, {len(output.getcolors(65536))} palette colors, exact4x")

    render_reference_strip()
    review = Image.new("RGB", (1934, 744), (15, 29, 35))
    d = ImageDraw.Draw(review)
    for i, (name, too_much, too_little, midpoint, base, _) in enumerate(rows):
        x, y = 7+(i%2)*961, 7+(i//2)*245
        d.text((x, y), f"{i+1}. {name}", font=font(12), fill=(242,226,198))
        for j, image in enumerate((too_much, too_little, midpoint)):
            review.paste(image, (x+j*318, y+21))
        for j, caption in enumerate(("P69 TOO DETAILED", "P70 TOO SIMPLE", "P71 REF-GUIDED")):
            d.text((x+j*318,y+230),caption,font=font(11),fill=(233,207,151) if j==2 else (197,207,204))
    review.save(HERE / "pilot71_six_npc_density_comparison_1x.png", optimize=True)

    detail = Image.new("RGB", (2280, 1600), (15,29,35))
    dd = ImageDraw.Draw(detail)
    for i, (name, old, coarse, midpoint, base, (cx,cy,cw,ch)) in enumerate(rows):
        x,y=7+(i%2)*1138,7+(i//2)*530
        dd.text((x,y),f"{i+1}. {name} / exact 4x",font=font(16),fill=(242,226,198))
        a=coarse.crop((cx,cy,cx+cw,cy+ch)).resize((cw*4,ch*4),Image.Resampling.NEAREST)
        b=midpoint.crop((cx,cy,cx+cw,cy+ch)).resize((cw*4,ch*4),Image.Resampling.NEAREST)
        detail.paste(a,(x,y+27));detail.paste(b,(x+570,y+27))
        dd.text((x,y+490),"P70 TOO SIMPLE",font=font(12),fill=(197,207,204))
        dd.text((x+570,y+490),"P71 REF-GUIDED",font=font(12),fill=(233,207,151))
    detail.save(HERE / "pilot71_six_npc_exact4x_comparison.png", optimize=True)


if __name__ == "__main__":
    main()
