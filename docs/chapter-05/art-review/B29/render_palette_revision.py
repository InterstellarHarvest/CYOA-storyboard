#!/usr/bin/env python3
"""Exact native-grid color-only B29 variants of three already-approved Ch5 scenes.

ImageGen color edits serve as art-direction studies only: they changed geometry and
cannot be native masters. This renderer applies a restrained, explicitly audited
shared 24-swatch mapping to the original source PNGs without moving any pixel.
"""
from __future__ import annotations

import hashlib
import io
import json
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SPEC = json.loads((ROOT / 'docs/chapter-05/art-selection/B27/selection-spec.json').read_text())
SLUGS = ('dispatch_gate', 'intrusion_underside', 'canal_towpath')

# Exactly 24 native swatches recur in all three original RGB files. Small
# targeted lifts: teal shadow chroma, sky/water blue, leaf greens, warm sunlit
# cream/stone. Most components move <= 12/255; NO spatial dithering or resize.
PALETTE = {
    (177, 138, 109): (185, 142, 105),
    (175, 163, 149): (181, 165, 146),
    (95, 112, 102): (93, 119, 107),
    (39, 74, 58): (38, 83, 60),
    (29, 49, 51): (29, 53, 54),
    (148, 121, 100): (153, 120, 94),
    (83, 94, 92): (87, 100, 97),
    (206, 182, 151): (214, 187, 150),
    (246, 230, 205): (246, 230, 205),
    (82, 167, 204): (74, 174, 216),
    (48, 74, 74): (48, 80, 78),
    (217, 195, 172): (222, 198, 168),
    (74, 77, 72): (75, 79, 75),
    (171, 171, 142): (176, 177, 139),
    (22, 41, 42): (22, 44, 44),
    (215, 174, 39): (224, 181, 34),
    (148, 186, 67): (151, 197, 63),
    (49, 111, 85): (44, 120, 79),
    (13, 69, 68): (11, 77, 78),
    (58, 130, 88): (53, 140, 85),
    (49, 132, 152): (38, 141, 166),
    (13, 82, 78): (12, 88, 86),
    (19, 99, 88): (18, 109, 95),
    (59, 174, 244): (50, 180, 246),
}


def git(*args: str) -> bytes:
    return subprocess.check_output(('git', *args), cwd=ROOT)


def text_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    name = 'DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf'
    return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/' + name, size)


def source(slug: str) -> tuple[Image.Image, dict]:
    batch, filename = SPEC['heldSceneExceptions'][slug]
    refs = git('for-each-ref', '--format=%(refname:short)', 'refs/remotes/origin/ch5art*').decode().splitlines()
    matches = [r for r in refs if r.startswith('origin/ch5art' + batch + '-')]
    if len(matches) != 1:
        raise ValueError(f'{slug}: expected one B{batch} ref; got {matches}')
    commit = git('rev-parse', matches[0]).decode().strip()
    source_path = f'docs/chapter-05/art-review/B{batch}/{filename}'
    data = git('show', f'{commit}:{source_path}')
    img = Image.open(io.BytesIO(data))
    if img.size != (314, 206) or img.mode != 'RGB':
        raise ValueError(f'{slug}: expected native opaque RGB 314x206; got {img.size} {img.mode}')
    return img, {'ref': matches[0], 'commit': commit, 'path': source_path,
                 'sha256': hashlib.sha256(data).hexdigest()}


def color_only(img: Image.Image) -> Image.Image:
    original = list(img.get_flattened_data())
    if not set(original).issubset(PALETTE):
        raise ValueError(f'Unexpected native swatches: {set(original) - set(PALETTE)}')
    revised = Image.new('RGB', img.size)
    revised.putdata([PALETTE[p] for p in original])
    if set(revised.get_flattened_data()) != {PALETTE[p] for p in set(original)}:
        raise AssertionError('Color mapping lost or introduced a swatch')
    return revised


def sheet(images: list[tuple[str, Image.Image, Image.Image]], scale: int, filename: str) -> None:
    margin, gap = (24, 20) if scale == 1 else (36, 40)
    pw, ph = 314 * scale, 206 * scale
    header = 72 if scale == 1 else 110
    heading = 55 if scale == 1 else 100
    foot = 34 if scale == 1 else 60
    row_h = heading + ph + foot
    w = 2 * margin + 2 * pw + gap
    h = header + len(images) * row_h + margin
    canvas = Image.new('RGB', (w, h), '#0d202a')
    d = ImageDraw.Draw(canvas)
    d.text((margin, 18 if scale == 1 else 27),
           'B29 / THREE HELD SCENE COLORS / ' + ('TRUE 1×' if scale == 1 else 'EXACT 4×'),
           fill='#f2e7d7', font=text_font(20 if scale == 1 else 36, True))
    for i, (slug, original, revised) in enumerate(images):
        y = header + i * row_h
        label_font = text_font(12 if scale == 1 else 27, True)
        d.text((margin, y), slug.upper().replace('_', ' '), fill='#f2e7d7', font=label_font)
        d.text((margin, y + (23 if scale == 1 else 49)), 'APPROVED ORIGINAL', fill='#9dd0bc', font=label_font)
        d.text((margin + pw + gap, y + (23 if scale == 1 else 49)),
               'B29 V01 / RESTRAINED COLOR LIFT', fill='#9dd0bc', font=label_font)
        py = y + heading
        canvas.paste(original.resize((pw, ph), Image.Resampling.NEAREST), (margin, py))
        canvas.paste(revised.resize((pw, ph), Image.Resampling.NEAREST), (margin + pw + gap, py))
    canvas.save(HERE / filename, optimize=True)


def main() -> None:
    if len(PALETTE) != 24 or len(set(PALETTE.values())) != 24:
        raise AssertionError('Palette must preserve 24 distinct colors')
    max_delta = max(abs(a-b) for old, new in PALETTE.items() for a, b in zip(old, new))
    if max_delta > 14:
        raise AssertionError('Palette is too aggressive')
    images = []
    report = {'about': 'Exact pixel-position-preserving RGB palette-only revision; never a replacement for separate owner approval.',
              'maxChannelDelta': max_delta,
              'sourcePaletteColors': 24, 'revisedPaletteColors': 24,
              'paletteRgb': [{'from': a, 'to': b} for a, b in PALETTE.items()], 'images': {}}
    for slug in SLUGS:
        original, provenance = source(slug)
        revised = color_only(original)
        name = slug + '_b29_color_v01_314x206.png'
        dest = HERE / name
        revised.save(dest, optimize=True)
        reread = Image.open(dest)
        if reread.mode != 'RGB' or reread.size != (314, 206) or len(reread.getcolors(1000000)) > 24:
            raise AssertionError(f'Native RGB/size/palette verification failed: {slug}')
        if list(reread.get_flattened_data()) != list(revised.get_flattened_data()):
            raise AssertionError(f'PNG roundtrip changed pixel bytes: {slug}')
        images.append((slug, original, revised))
        report['images'][slug] = {'source': provenance, 'revision': name,
                                  'revisedSha256': hashlib.sha256(dest.read_bytes()).hexdigest()}
    sheet(images, 1, 'b29_three_scene_colors_native_1x.png')
    sheet(images, 4, 'b29_three_scene_colors_exact_4x.png')
    (HERE / 'palette-provenance.json').write_text(json.dumps(report, indent=2) + '\n')
    print(f'PASS: three 314x206 opaque RGB images, 24 mapped swatches, max channel delta {max_delta}; exact 1x/4x proofs')


if __name__ == '__main__':
    main()
