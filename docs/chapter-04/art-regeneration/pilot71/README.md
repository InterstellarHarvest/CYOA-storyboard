# Pilot 71 — Chapter 4 NPC rework based on selected in-game characters

**Status:** six new **review-only** conditional-action states. Not selected,
integrated, canonical, or approved as final native-pixel masters. Keep draft
PR #60 open; do not merge or modify the game/story registry.

## Why this pass

- Pilot 68/69 source figures were rejected for **excess detail and scattered
  pixels**.
- Pilot 70 was rejected because it went **too far into no detail**: large
  blocks, flattened faces, generic porters and less interesting clothes.
- Pilot 71 is an intermediate, reference-guided re-generation. Its people
  have different poses and clothing, readable faces, deliberate major shadow
  patches, and a limited palette without procedural dithering.

The NEW source sprites were generated using these specific **approved
in-game people** as visual references, rather than generating without any
actual accepted human character examples:

1. `assets/selected/art/scenes/pavilion_reboot/human_verification_stage.png`
   — approved Ch3 stage presenter (scale, legibility and restrained shading).
2. `docs/chapter-04/art-regeneration/pilot65/passage_porter_contact_v01_1x.png`
   — approved Ch4 porter (gestures, body proportions and grounded feet).
3. `docs/chapter-04/art-regeneration/pilot35/public_corridor_flood_attendant_v03_48c_1x.png`
   — Ch4 attendant (real facial features, jacket shading and scale).
4. `docs/chapter-04/art-regeneration/pilot10/restroom_plumber_isolated_v08_1x.png`
   — Ch4 human-worker silhouette and pose.

Selected Ch4 porter and wedding-organizer portraits were secondary **costume
and identity** references, not pixel-density references. Ch2 scene work remains
the main environment/palette benchmark. The approved Ch3/Ch4 on-scene humans
provide the most directly comparable character scale and shading. Original
reference pixels are **not** copied into new human cutouts.

## Constraints and contents

- Native 314×206 RGB, exact ×4 nearest-neighbor 1256×824.
- New character/group cutouts limited to at most **20 colors each**, no
  dithering. The composite retains only room-plate palette colors (40 except
  Ballroom 64) and exact binary 0/255 alpha.
- SHA-checked, byte-unchanged approved empty backplates; no scene pixels
  modified outside the registered action alpha.
- Existing large props from P69 are retained in sofa procession, vintage
  delivery with cake crate, and cake trolley; Loading Lane's staircase/truck,
  the upper salvage suspended stall, and other environment props are already
  part of their approved quiet plates. The original rail passes in front of
  the salvage clerk.
- P71 is NOT automatic approval of its character style. In particular,
  compare the workers at both native 1× and exact 4× against the reference
  strip; don't select merely based on color count.

Files:

- `pilot71_approved_npc_reference_strip.png`: four concrete approved NPCs.
- `pilot71_six_npc_density_comparison_1x.png`: six scene triptychs,
  **P69 (too dense) / P70 (too simple) / P71 (reference-guided)**.
- `pilot71_six_npc_exact4x_comparison.png`: native pixel-crop comparisons.
- `sources/*.png`: six fresh transparent source groups, one-quarter-sized
  nearest samples of their original generated sources.
- `*_rgba.png`: registered conditional foreground action layers.
- `*_1x.png`, `*_exact4x.png`: full conditional scene renders.
- `build_approved_reference_npcs.py`: deterministic compositor with exact
  plate-palette, alpha, source registration and ×4 assertions. Depends only
  on Pillow and the earlier pilot's shared immutability routines.

Run with:

`python docs/chapter-04/art-regeneration/pilot71/build_approved_reference_npcs.py`
