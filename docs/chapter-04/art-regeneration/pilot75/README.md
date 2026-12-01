# Pilot 75 — NPC scale corrected against room perspective

**Review-only six-scene conditional batch. No canonical integration, new final-art approval, PR merge, or story change.**

Nate flagged that the working Pilot 74 people were far too small compared
with the architecture and props. This pass keeps the same reference-guided
Pilot 71 character designs, medium-detail/no-dither pixel vocabulary, current
Pilot 63/64 quiet rooms, and the existing P70 prop silhouettes, but rebuilds
the people at scale chosen for their actual depth in each shot.

## Open these images

- [`pilot75_six_npc_perspective_scale_1x_comparison.png`](pilot75_six_npc_perspective_scale_1x_comparison.png) — **all six complete scenes**, previous Pilot 74 at left, adjusted Pilot 75 at right. Best first review; the native 314×206 full-room framing makes perspective readable.
- [`pilot75_six_npc_perspective_exact4x_detail.png`](pilot75_six_npc_perspective_exact4x_detail.png) — native actor details enlarged exactly 4× by nearest-neighbor, not new detailed/pixelated figure generation.
- `*_perspective_scale_v09_1x.png` — each standalone full-room frame.
- `*_perspective_scale_v09_exact4x.png` — each standalone exact 1256×824 nearest-neighbor frame.
- `*_perspective_scale_v09_rgba.png` — binary-alpha conditional people/prop overlay (not a quiet-room replacement).

## Scale and staging decisions

| Scene | Previous P72/P74 figure heights, native pixels | P75 figure heights | Perspective and contact rationale |
| --- | --- | --- | --- |
| Service Alley / sofa procession | 64, 65, 56 | **80, 81, 74** | Two foreground carriers read against hotel staff door and full sofa; trolley worker similarly steps forward. The carried sofa remains *off the ground intentionally*, with both bearers, hand overlaps, sole contacts and a shared cast shadow. |
| Service Alley / reversing delivery | 19, 66 | **19, 81** | Driver remains cropped/seated at truck window; walking florist is substantially taller in the foreground and planted on the paving. |
| Loading Lane / staircase crew | 56, 56 | **77, 77** | Movers now register against truck and exterior hotel arch; hands address the stair dolly and soles track the sloped street. |
| Loading Dock / cake trolley | 55, 52 | **75, 73** | Two foreground workers read against dock doors and loaded cake, with one reaching the trolley and wheel-level floor contact. |
| Ballroom / organizer and florist | 63, 63 | **85, 85** | Guests are visibly adult-size within the grand arch; bouquet overlaps and feet remain on the rug, not hovering over it. |
| Upper Salvage / clipboard clerk | 54 | **62** | Smaller increase because the clerk is further away, *behind* the mezzanine railing and in front of the storage-stall wall. |

This is deliberately **not one universal enlargement percentage**. People
near the viewing plane grow most. Tiny vehicle-window occupants and distant
mezzanine figures remain proportionally smaller. The P71 source sprite crops
are re-rendered at the new native sizes rather than resizing completed P72
action plates, so figure detail stays controlled and palette-locked.

## Verification

Run from the repository root:

```sh
python docs/chapter-04/art-regeneration/pilot75/build_perspective_scaled_npcs.py
```

The build pins each Pilot 71 actor source and each previous Pilot 74 action
by SHA-256, uses SHA-locked current P63/P64 room plates, and writes
`pilot75_perspective_scale_receipt.json` with per-scene inputs and outputs.
Every output is **314×206 RGB** on the quiet plate's actual palette (40
colors, Ballroom 64), with **binary 0/255 alpha**, shoe-contact pixel checks,
an exact composed-against-quiet-room check, and **lossless strict nearest 4×**.
No source image, quiet room, selected-game asset, art registry or script is
rewritten by the build.

The six scenes remain **alternative conditional action states**, not one
permanent background with NPCs baked into it. Only the Pilot 59 Boiler Room
pair has explicit final Chapter 4 environment acceptance (2/16); this batch
is an owner-review candidate on draft PR #60 and still needs Nate's eyes.
