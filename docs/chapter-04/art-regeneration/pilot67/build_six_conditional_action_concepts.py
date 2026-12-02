#!/usr/bin/env python3
"""Six source-derived conditional-action *concepts*, not registered masters.

Each source is retained, 314×206 nearest-sampled, limited-palette and then
exact-nearest ×4; existing accepted empty backgrounds remain untouched.
"""

from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageChops


HERE = Path(__file__).resolve().parent
ART = HERE.parent
SIZE, FOUR = (314, 206), (1256, 824)
STUDIES = [
    ("Service Alley / sofa procession", "pilot44/service_alley_pneumatic_v05_40c_sign_1x.png", "4cd66c4aae198d836998e8df49b4def5135675d2e53991226abf4b820a45bfb3", "service_alley_sofa_generated_source_v01.png", "69ea7732851ae4ccb943bcb2cb2a5d4189cdc0e7877e24d81b1db96a536d4c55", "service_alley_sofa_action_v01", 40, (116, 98, 181, 101)),
    ("Service Alley / reversing delivery", "pilot44/service_alley_pneumatic_v05_40c_sign_1x.png", "4cd66c4aae198d836998e8df49b4def5135675d2e53991226abf4b820a45bfb3", "service_alley_truck_generated_source_v02.png", "9878347c613e2070aeefadb53e9b381f96b57635a9a55d3a79db60408fd8dae1", "service_alley_truck_action_v01", 40, (50, 73, 239, 118)),
    ("Loading Lane / staircase crew", "pilot41/loading_lane_ch5_quiet_v04_40c_signs_1x.png", "9995df5ada264e0859711faa2b0b28366f81887f071e891de875015346c79ee1", "loading_lane_workmen_generated_source_v01.png", "77d48a781e20e789f5a9730d99336d06501da589c88d66e9ff2eba175c61edff", "loading_lane_stair_crew_v01", 40, (68, 86, 179, 102)),
    ("Loading Dock / wedding cake trolley", "pilot39/loading_dock_quiet_v03_40c_1x.png", "f2bad1d21df6c57dbf5811e20225e5b3574e2567fc0a12f663b0a8d3a8e019cc", "loading_dock_cake_generated_source_v01.png", "1b8d0a85ea051139e341e6f061216d465cb56336e32cbfcb1b6628ef571c48a5", "loading_dock_cake_trolley_v01", 48, (68, 67, 132, 84)),
    ("Ballroom / organizer and florist", "pilot38/ballroom_depth_v05_64c_1x.png", "d51d79df8befb68a0a1a4827f961debeb265239c7a6a6596d3ce0ddbba82702e", "ballroom_organizer_generated_source_v01.png", "480a8b3a686623765b86e31d977f5f4e900723083f778873b03544b37bc5b047", "ballroom_organizer_florist_v01", 64, (103, 85, 158, 116)),
    ("Upper Salvage / clipboard clerk", "pilot47/upper_salvage_quiet_v03_40c_1x.png", "f68a1dbdd4d47d7cd456abfd19d40153256e0880ddbfac0666e2fc4494f5d9fa", "upper_salvage_clerk_generated_source_v01.png", "4b696bc158b3025ec9b8b399b4fb4c38acf76bf47b699b3268b6f253a95a525d", "upper_salvage_clerk_action_v01", 40, (165, 65, 117, 111)),
]


def load(path: Path, digest: str, expected=None) -> Image.Image:
    assert sha256(path.read_bytes()).hexdigest() == digest, path
    with Image.open(path) as im:
        assert im.mode == "RGB", path
        if expected:
            assert im.size == expected, path
        return im.copy()


def font(sz):
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", sz)


def contact(rows, crops=False):
    if not crops:
        tw, th = 648, 249
        page = Image.new("RGB", (tw*3+18, th*2+20), (18, 27, 34))
        d = ImageDraw.Draw(page)
        for i, (name, original, candidate) in enumerate(rows):
            x,y=12+(i%3)*tw,12+(i//3)*th
            d.text((x,y),f"{i+1}. {name}",font=font(13),fill=(238,232,220))
            page.paste(original,(x,y+24))
            page.paste(candidate,(x+320,y+24))
            d.text((x,y+231),"APPROVED EMPTY 1x",font=font(10),fill=(207,209,193))
            d.text((x+320,y+231),"ACTION CONCEPT 1x",font=font(10),fill=(220,214,175))
        return page
    tw,th=1130,520
    page=Image.new("RGB",(tw*2+15,th*3+8),(18,27,34))
    d=ImageDraw.Draw(page)
    for i,(name,original,candidate) in enumerate(rows):
        x,y=10+(i%2)*tw,8+(i//2)*th
        d.text((x,y),f"{i+1}. {name} / exact 4x",font=font(17),fill=(238,232,220))
        a,b,w,h=STUDIES[i][7]
        rect=(a,b,a+w,b+h)
        crop1=original.crop(rect).resize((w*4,h*4),Image.Resampling.NEAREST)
        crop2=candidate.crop(rect).resize((w*4,h*4),Image.Resampling.NEAREST)
        page.paste(crop1,(x,y+31));page.paste(crop2,(x+570,y+31))
        d.text((x,y+488),"APPROVED EMPTY SOURCE",font=font(13),fill=(207,209,193))
        d.text((x+570,y+488),"NEW ACTION STATE PROPOSAL",font=font(13),fill=(220,214,175))
    return page


def main():
    rows=[]
    for name, original_rel, original_hash, gen_name, gen_hash, stem, colors, crop in STUDIES:
        original=load(ART/original_rel,original_hash,SIZE)
        generated=load(HERE/gen_name,gen_hash)
        assert generated.size in {(1547,1016),(1548,1016)}
        native=generated.resize(SIZE,Image.Resampling.NEAREST)
        candidate=native.quantize(colors=colors,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert("RGB")
        assert candidate.size==SIZE and candidate.mode=="RGB"
        actual_colors=len(candidate.getcolors(65536))
        assert actual_colors<=colors,(name,actual_colors)
        candidate.save(HERE/f"{stem}_1x.png",optimize=True)
        four=candidate.resize(FOUR,Image.Resampling.NEAREST)
        four.save(HERE/f"{stem}_exact4x.png",optimize=True)
        assert four.resize(SIZE,Image.Resampling.NEAREST).tobytes()==candidate.tobytes()
        delta=ImageChops.difference(original,candidate)
        print(f"{stem}: {actual_colors} colors, source {generated.size}, diff bbox {delta.getbbox()}, exact4x")
        rows.append((name,original,candidate))
    contact(rows).save(HERE/"pilot67_six_action_1x_empty_vs_conditional_review.png")
    contact(rows,crops=True).save(HERE/"pilot67_six_action_exact4x_subject_detail_review.png")


if __name__=="__main__":
    main()
