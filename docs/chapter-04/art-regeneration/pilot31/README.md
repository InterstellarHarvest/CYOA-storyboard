# Chapter 4 / Pilot 31: Boiler Access full craft rebuild

**UNSELECTED review candidate; composition only is owner-approved.** Following
Nate's "way better, continue like this" on Pilot 30's Boiler Room treatment,
this pilot applies the same quiet, hand-clustered *direction* to the companion
Boiler Access service scene. The original selected background is untouched.

## Content authority

- Only scene-content source: selected `grand_bellevue/boiler_access.png`,
  SHA-256 `c7e5eb215898ee1f6128cf321d1f295f3c6896e4764131bd0995c5ce36c2c93f`.
- Preserve Lot 31 chair with its `31` tag, two porters at the source scale,
  doorway into a warmer auction/storage space, central utility corridor,
  small wall apparatus, vents and canisters, drainage line, yellow floor
  route and enormous steel boiler at right.
- Craft comparison: selected Ch2 Lower Irrigation, approved Ch5 B10 depot,
  and Pilot 30 Boiler Room's liked **direction** (not an approved final master).

## What is different

- Redraws broad slate/green/brass material groups instead of fragmented
  pipes, bright wall flecks and floor checkerboard highlights.
- Makes the foreground steel boiler a solid readable mass with fewer fastener
  dots; the reddish Lot 31 upholstery retains shape and purpose but uses broad
  color patches. Both porters remain distinct people and the tag still says
  `31` at true 1×.
- Renders 48c and 64c non-dithered 314×206 RGB alternatives, and exact
  nearest-neighbor 1256×824 views. Prefer the 48-color direction for visual
  density review.

## Craft and approval limits

This is source-derived image generation sampled to the game grid, **not** an
independently drawn finished native-grid master. Inspect the 4× doorframe,
porter hands, upholstery edges and distant piping for final pixel grouping.
Owner liked the *Boiler Room approach*, not this new Boiler Access version.
Its exact treatment is not selected until reviewed.

Review:

1. `boiler_access_rebuild_v01_ch2_ch5_1x_comparison.png`
2. `boiler_access_rebuild_v01_48c_1x_exact4x_review.png`
3. `boiler_access_rebuild_v01_64c_1x_exact4x_review.png`

Rebuild:

```bash
python docs/chapter-04/art-regeneration/pilot31/build_boiler_access_review.py
```

No game assets, scene registrations, narrative, conditional actors, merges or
publication changed.
