#!/usr/bin/env python3
"""Deterministic 1× and exact nearest-neighbor 4× contact sheets; source PNGs unchanged.

Uses seven already-reviewed B07/B14/B17/B19/B21 blobs beside B27's planned
carried scene PNGs. The sheets are review evidence, NOT gameplay selections.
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
PAIRS = [
    ('boathouse_restroom_aftermath', 'boathouse_restroom', 'Toilet collapse: intact view versus requested aftermath'),
    ('keeper_hut', 'brick_restroom_rear', 'Keeper dialogue: hut view versus rear-restroom carry'),
    ('runoff_channel_path', 'later_park_paths', 'Keeper route: channel path versus generic park-path carry'),
    ('service_gate', 'service_depot', 'First ending: gate versus depot carry'),
    ('dispatch_gate', 'dispatch_yard', 'Second ending: gate versus yard carry'),
    ('intrusion_underside', 'intrusion_yard', 'Under-platform sequence: hatch/gap versus yard carry'),
    ('canal_towpath', 'boundary_walk', 'Canal ending: towpath versus boundary-walk carry'),
]
BG = '#0e2029'
CREAM = '#f5e7d4'
MINT = '#9acbb8'
MUTED = '#bed0d3'


def git(*args: str) -> bytes:
    return subprocess.check_output(['git', *args], cwd=ROOT)


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    p = ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold
         else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
    return ImageFont.truetype(p, size=size)


def load(review_slug: str, carry_slug: str) -> tuple[Image.Image, Image.Image, dict]:
    batch, filename = SPEC['heldSceneExceptions'][review_slug]
    ref_lines = git('for-each-ref', '--format=%(refname:short)', 'refs/remotes/origin/ch5art*').decode().splitlines()
    matches = [r for r in ref_lines if r.startswith(f'origin/ch5art{batch}-')]
    if len(matches) != 1:
        raise RuntimeError(f'{review_slug}: expected one B{batch} source ref, got {matches}')
    ref = matches[0]
    commit = git('rev-parse', ref).decode().strip()
    source_path = f'docs/chapter-05/art-review/B{batch}/{filename}'
    raw = git('show', f'{commit}:{source_path}')
    held = Image.open(io.BytesIO(raw)).convert('RGB')
    carry_path = ROOT / 'assets/selected/pending-integration/scenes/security_park' / f'{carry_slug}.png'
    carry_raw = carry_path.read_bytes()
    carry = Image.open(io.BytesIO(carry_raw)).convert('RGB')
    if carry.size != (314, 206) or held.size != (314, 206):
        raise RuntimeError(f'{review_slug}: native size mismatch {carry.size}, {held.size}')
    return carry, held, {
        'reviewSlug': review_slug, 'carrySlug': carry_slug,
        'heldSource': {'ref': ref, 'commit': commit, 'path': source_path,
                       'sha256': hashlib.sha256(raw).hexdigest()},
        'currentlySelectedSha256': hashlib.sha256(carry_raw).hexdigest(),
        'nativeSize': [314, 206],
        'review4x': 'nearest-neighbor, no alteration of source pixels',
    }


def render(rows: list[tuple[str, str, str, Image.Image, Image.Image]],
           filename: str, scale: int) -> None:
    margin = 24 if scale == 1 else 36
    panel_w, panel_h = 314 * scale, 206 * scale
    gap = 20 if scale == 1 else 40
    header_h = 78 if scale == 1 else 115
    row_top = 38 if scale == 1 else 60
    label_h = 32 if scale == 1 else 65
    note_h = 36 if scale == 1 else 65
    row_h = row_top + label_h + panel_h + note_h + margin
    w = margin * 2 + panel_w * 2 + gap
    h = header_h + row_h * len(rows) + margin
    canvas = Image.new('RGB', (w, h), BG)
    d = ImageDraw.Draw(canvas)
    title_font = font(22 if scale == 1 else 36, True)
    label_font = font(12 if scale == 1 else 26, True)
    note_font = font(11 if scale == 1 else 22)
    d.text((margin, 15 if scale == 1 else 25), 'CH5 B28 / HELD SCENE ANGLES / 1× NATIVE' if scale == 1
           else 'CH5 B28 / HELD SCENE ANGLES / EXACT 4×', fill=CREAM, font=title_font)
    d.text((margin, 48 if scale == 1 else 77),
           'Left: B27 planned reuse    |    Right: separately approved review image',
           fill=MINT, font=note_font)
    for i, (slug, carry_slug, note, carry, held) in enumerate(rows):
        y = header_h + i * row_h
        d.text((margin, y), f'{i + 1:02d}  {slug.upper().replace("_", " ")}', fill=CREAM, font=label_font)
        ly = y + row_top
        d.text((margin, ly), f'CURRENT REUSE: {carry_slug}', fill=MINT, font=label_font)
        d.text((margin + panel_w + gap, ly), f'HELD DISTINCT: {slug}', fill=MINT, font=label_font)
        py = ly + label_h
        left = carry.resize((panel_w, panel_h), Image.Resampling.NEAREST)
        right = held.resize((panel_w, panel_h), Image.Resampling.NEAREST)
        canvas.paste(left, (margin, py))
        canvas.paste(right, (margin + panel_w + gap, py))
        d.text((margin, py + panel_h + (7 if scale == 1 else 15)), note, fill=MUTED, font=note_font)
    canvas.save(HERE / filename, optimize=True)


def main() -> None:
    records = []
    rows = []
    for slug, carry, note in PAIRS:
        a, b, record = load(slug, carry)
        rows.append((slug, carry, note, a, b))
        records.append(record)
    render(rows, 'b28_seven_scenes_1x_overview.png', 1)
    render(rows[:4], 'b28_scenes_01_to_04_exact4x.png', 4)
    render(rows[4:], 'b28_scenes_05_to_07_exact4x.png', 4)
    (HERE / 'source-comparison-index.json').write_text(json.dumps(records, indent=2) + '\n')
    print('PASS: seven exact 314×206 pairs; 1× overview and 4× pages; source provenance pinned')


if __name__ == '__main__':
    main()
