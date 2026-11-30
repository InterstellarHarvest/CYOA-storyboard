#!/usr/bin/env python3
"""Non-destructive Chapter 5 selected-native visual audit and Chapter 2 comparisons.

Makes diagnostic contact sheets; the approved 1x artwork is never modified.
The native panels use exact pixels, 4x panels use nearest-neighbor only.
"""
from __future__ import annotations

import hashlib
import json
import math
from collections import Counter
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
P = json.loads((ROOT / 'story/artwork-preview.json').read_text())['images']
A = json.loads((ROOT / 'story/artwork.draft.json').read_text())
N = json.loads((ROOT / 'story/chapters/chapter-05.draft.json').read_text())['nodes']
NAVY, PANEL, WHITE, MINT, GOLD = '#0f1d27', '#172a35', '#f3e7d4', '#a5dcc5', '#e7b75d'
FONT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 10)


def load(key: str) -> Image.Image:
    rec = P[key]
    blob = (ROOT / rec['file']).read_bytes()
    assert hashlib.sha256(blob).hexdigest() == rec['sha256'], key
    im = Image.open(ROOT / rec['file'])
    assert list(im.size) == rec['size'], key
    return im.convert('RGBA')


def stat(im: Image.Image) -> dict:
    rgb = im.convert('RGBA')
    px = rgb.load()
    palette = Counter()
    active = isolated = 0
    saturation = []
    for y in range(rgb.height):
        for x in range(rgb.width):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            active += 1
            palette[(r, g, b, a)] += 1
            maximum, minimum = max(r, g, b), min(r, g, b)
            if maximum > 0:
                saturation.append((maximum - minimum) / maximum)
            if 0 < x < rgb.width - 1 and 0 < y < rgb.height - 1:
                if all(px[xx, yy] != (r, g, b, a) for xx, yy in ((x-1,y),(x+1,y),(x,y-1),(x,y+1))):
                    isolated += 1
    return {
        'colors': len(palette),
        'activePixels': active,
        'isolatedPixels': isolated,
        'isolatedFraction': round(isolated / max(1, active), 5),
        'meanSaturation': round(sum(saturation) / max(1, len(saturation)), 4),
        'largestColorFraction': round(max(palette.values()) / max(1, active), 4),
    }


def label(draw: ImageDraw.ImageDraw, at, text, color=WHITE):
    draw.text(at, text, fill=color, font=FONT)


def make_native_sheet(entries, name):
    cols, rows = 2, math.ceil(len(entries) / 2)
    cell_w, cell_h = 350, 252
    out = Image.new('RGB', (cols * cell_w + 16, rows * cell_h + 20), NAVY)
    d = ImageDraw.Draw(out)
    for i, (key, title, bench) in enumerate(entries):
        x, y = (i % cols) * cell_w + 12, (i // cols) * cell_h + 12
        d.rounded_rectangle([x-5,y-4,x+327,y+232], radius=4, fill=PANEL)
        label(d, (x,y), ('CH2 REFERENCE — ' if bench else 'CH5 APPROVED — ') + title, MINT if bench else WHITE)
        im = load(key).convert('RGB')
        assert im.size == (314,206)
        out.paste(im,(x,y+21))
        label(d, (x,y+229), f'{stat(load(key))["colors"]} colors · exact native 314×206', GOLD)
    out.save(OUT/name, optimize=True)


def make_zoom_pair(key, ref, slug):
    cw, ch = 1256, 824
    out = Image.new('RGB', (cw*2+32, ch+78), NAVY)
    d = ImageDraw.Draw(out)
    for i, (k, title) in enumerate([(ref,'APPROVED CH2 BENCHMARK'), (key,'APPROVED CH5 — ' + slug)]):
        x = 8 + i*(cw+16)
        label(d, (x,9), title, MINT if i==0 else WHITE)
        im = load(k).convert('RGB')
        assert im.size == (314,206)
        out.paste(im.resize((cw,ch),Image.Resampling.NEAREST),(x,34))
        label(d, (x,ch+40), '1256×824 EXACT 4× NEAREST-NEIGHBOR — no smoothing or new pixels',GOLD)
    out.save(OUT/(slug+'.png'), optimize=True)


def make_death_sheet():
    death_keys = []
    for node in N.values():
        if node.get('endingArt'):
            k = 'deathScreens:' + node['endingArt']
            if k not in death_keys:
                death_keys.append(k)
    assert len(death_keys) == 12
    refs = ['deathScreens:biology_park/classified_as_compost',
            'deathScreens:biology_park/personal_growth']
    allkeys = refs + death_keys
    cols, cellw, cellh = 3, 345, 249
    rows = math.ceil(len(allkeys)/cols)
    out = Image.new('RGB',(cols*cellw+16,rows*cellh+16),NAVY)
    d = ImageDraw.Draw(out)
    for i,k in enumerate(allkeys):
        x,y=(i%cols)*cellw+12,(i//cols)*cellh+10
        d.rounded_rectangle([x-5,y-4,x+327,y+232],radius=4,fill=PANEL)
        name=k.rsplit('/',1)[-1]
        label(d,(x,y),('CH2 — ' if i<2 else 'CH5 — ')+name,MINT if i<2 else WHITE)
        im=load(k).convert('RGB')
        assert im.size==(314,206)
        out.paste(im,(x,y+20))
        label(d,(x,y+229),'314×206 native · gameplay popup exact 2×',GOLD)
    out.save(OUT/'fatalities-native.png',optimize=True)
    # Four 2x examples in an exact UI-scale comparison, with original text outside art.
    for j,(k,ref) in enumerate([(death_keys[0],refs[0]),(death_keys[3],refs[1]),
                                (death_keys[7],refs[0]),(death_keys[11],refs[1])],1):
        out = Image.new('RGB',(2*628+24,412+60),NAVY)
        draw=ImageDraw.Draw(out)
        for col,(name,key) in enumerate([('CH2 VIGNETTE',ref),('CH5 VIGNETTE',k)]):
            x=8+col*636
            label(draw,(x,6),name+' — '+key.rsplit('/',1)[-1],MINT if col==0 else WHITE)
            out.paste(load(key).convert('RGB').resize((628,412),Image.Resampling.NEAREST),(x,28))
        out.save(OUT/f'fatality-gameplay-2x-{j:02d}.png',optimize=True)


def make_portrait_sheet():
    entries=[
        ('CH2 GROUNDSKEEPER','scenes:biology_park/groundskeeper#portraitBackground','portraits:groundskeeper:idle'),
        ('CH5 REPRESENTATIVE','scenes:security_park/pavilion_stand#portraitBackground','portraits:park_representative:default'),
        ('CH5 KEEPER','scenes:security_park/keeper_hut#portraitBackground','portraits:park_keeper:default'),
    ]
    out=Image.new('RGB',(3*584+16,330),NAVY)
    d=ImageDraw.Draw(out)
    for i,(title,bg,fg) in enumerate(entries):
        x=10+i*584
        label(d,(x,8),title,MINT if i==0 else WHITE)
        a,b=load(bg),load(fg)
        assert a.size == b.size == (564,278)
        out.paste(Image.alpha_composite(a,b).convert('RGB'),(x,28))
        label(d,(x,308),'Native 564×278 opaque BG + separate transparent figure',GOLD)
    out.save(OUT/'portraits-composite-native.png',optimize=True)


def make_item_sheets():
    item_names=['park_teaspoon','park_boathook','park_maintenance_cloth','ch5_foam_release_cartridge','broken_property_bits']
    inspect_keys=['items:certified_seed_canister#inspect']+[f'items:{n}#inspect' for n in item_names]
    slot_keys=['items:certified_seed_canister#slot']+[f'items:{n}#slot' for n in item_names]
    cols,rows=3,2
    inspect=Image.new('RGB',(cols*585+16,rows*495+20),NAVY)
    d=ImageDraw.Draw(inspect)
    for i,k in enumerate(inspect_keys):
        x,y=(i%cols)*585+9,(i//cols)*495+12
        label(d,(x,y),('CH2 — ' if i==0 else 'CH5 — ')+k.split(':',1)[-1],MINT if i==0 else WHITE)
        im=load(k).convert('RGB')
        assert im.size==(565,451)
        inspect.paste(im,(x,y+20))
    inspect.save(OUT/'inventory-inspections-native.png',optimize=True)
    slots=Image.new('RGB',(cols*515+16,rows*442+16),NAVY)
    d=ImageDraw.Draw(slots)
    for i,k in enumerate(slot_keys):
        x,y=(i%cols)*515+12,(i//cols)*442+12
        label(d,(x,y),('CH2 — ' if i==0 else 'CH5 — ')+k.split(':',1)[-1],MINT if i==0 else WHITE)
        im=load(k)
        assert im.size==(96,96)
        nativebg=Image.new('RGBA',(96,96),PANEL)
        nativebg.alpha_composite(im)
        slots.paste(nativebg.convert('RGB'),(x,y+30))
        label(d,(x,y+139),'TRUE 96×96',GOLD)
        zoom=nativebg.resize((384,384),Image.Resampling.NEAREST).convert('RGB')
        slots.paste(zoom,(x+110,y+30))
        label(d,(x+113,y+417),'EXACT 4× DIAGNOSTIC',GOLD)
    slots.save(OUT/'inventory-slots-native-and-4x.png',optimize=True)


def first_order_scene_keys():
    order = []
    for n in N.values():
        k = 'scenes:'+n['scene']
        if k not in order:
            order.append(k)
    order.append('scenes:security_park/boathouse_restroom#states:collapse_aftermath')
    # Prefer an approved anchor over a byte-identical reused alias.
    def is_reuse(k):
        scene = k.removeprefix('scenes:')
        if '#states:' in scene:
            return False
        return A['scenes'][scene]['status'] == 'reused'
    chosen = {}
    for k in order:
        h = P[k]['sha256']
        if h not in chosen or (is_reuse(chosen[h]) and not is_reuse(k)):
            chosen[h] = k
    return [chosen[h] for h in dict.fromkeys(P[k]['sha256'] for k in order)]


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    scenes = first_order_scene_keys()
    assert len(scenes) == 40, len(scenes)
    benches = [
        ('scenes:biology_park/conveniences_bureau','CONVENIENCES BUREAU',True),
        ('scenes:biology_park/control_tower','CONTROL TOWER',True),
        ('scenes:biology_park/spore_garden','SPORE GARDEN',True),
        ('scenes:biology_park/moving_forest','MOVING FOREST',True),
    ]
    for page, start in enumerate(range(0,len(scenes),6),1):
        subset = scenes[start:start+6]
        intro = [benches[((page-1)*2)%4], benches[((page-1)*2+1)%4]]
        entries = intro + [(k,k.removeprefix('scenes:security_park/'),False) for k in subset]
        make_native_sheet(entries,f'scenes-native-{page:02d}.png')
    # Four deliberate 4x comparisons spanning interior, exterior, structure and aftermath.
    zooms = [
        ('scenes:security_park/boathouse_restroom','scenes:biology_park/conveniences_bureau','boathouse-intact-4x'),
        ('scenes:security_park/boathouse_restroom#states:collapse_aftermath','scenes:biology_park/conveniences_bureau','boathouse-aftermath-4x'),
        ('scenes:security_park/cordon_lawn','scenes:biology_park/spore_garden','cordon-lawn-4x'),
        ('scenes:security_park/canal_towpath','scenes:biology_park/moving_forest','canal-towpath-4x'),
        ('scenes:security_park/dispatch_gate','scenes:biology_park/control_tower','dispatch-gate-4x'),
        ('scenes:security_park/park_paths','scenes:biology_park/spore_garden','park-paths-4x'),
        ('scenes:security_park/secluded_shrubs','scenes:biology_park/spore_garden','secluded-shrubs-4x'),
        ('scenes:security_park/park_edge','scenes:biology_park/spore_garden','park-edge-4x'),
        ('scenes:security_park/fence_mechanism','scenes:biology_park/moving_forest','fence-mechanism-4x'),
    ]
    for key, ref, name in zooms:
        if key in P:
            make_zoom_pair(key,ref,name)
    make_death_sheet()
    make_portrait_sheet()
    make_item_sheets()
    # Metadata for every distinct selected asset, including portrait, item, death sizes.
    chapter_keys = [k for k in P if k.startswith('scenes:security_park/')
                    or k.startswith('deathScreens:security_park/')
                    or k.startswith('portraits:park_')
                    or k.startswith('items:park_')
                    or k.startswith('items:ch5_')
                    or k.startswith('items:broken_property_bits')]
    assert len(chapter_keys) == 83
    unique = {}
    for key in chapter_keys:
        rec = P[key]
        h = rec['sha256']
        if h not in unique:
            unique[h] = {
                'key':key,'sha256':h,'size':rec['size'],'file':rec['file'],
                'source':rec['source'],'metrics':stat(load(key)), 'aliases':[],
            }
        unique[h]['aliases'].append(key)
    assert len(unique) == 66
    refs = {k:{'sha256':P[k]['sha256'],'metrics':stat(load(k))} for k,_,_ in benches}
    report = {
        'scope':'non-destructive visual quality diagnostics; neither source-derived provenance nor native-authorship is inferred from metrics',
        'selectedRecords':83,'uniqueNativeFiles':66,'uniqueScenes':40,'staticSceneIds':56,
        'sourceDerivedCraftException':'owner visual approval and separate production-method disclosure; do not claim independent native-grid authorship',
        'benchmarks':refs,'files':list(unique.values())
    }
    (OUT/'metrics.json').write_text(json.dumps(report,indent=2)+'\n')
    print('PASS: 83 exact selected records, 66 unique source PNGs, 40 unique scene/state images; native scenes, portraits, inventory, fatalities and scale comparisons + metrics. No originals changed.')


if __name__ == '__main__':
    main()
