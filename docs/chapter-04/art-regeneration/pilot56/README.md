# Chapter 4 / Pilot 56 — Boiler Access porter/chair grip review

**UNSELECTED workmanship study; approved prior composition only.** After Nate
said “ok continue” to the direct Pilot 31 / 48-color Boiler Access review
question, this pilot builds on its calmer layout. That reply permits continuing
the review direction, not final native-grid art selection or integration.

## Scene and staging locks

- Original selected image: `assets/selected/art/scenes/grand_bellevue/boiler_access.png`,
  SHA-256 `c7e5eb215898ee1f6128cf321d1f295f3c6896e4764131bd0995c5ce36c2c93f`.
- Two porters and the burgundy Lot 31 chair remain in the left doorway; both
  workers and chair retain human scale relative to the door. The tag still
  visibly reads **31** at native 1×.
- Preserve warm storage background/plant, hanging white cloth, open doors,
  wall lantern, vents, canisters, yellow floor route, diagonal drain, right
  steel boiler, pressure gauge/valve and all pipe/corridor staging.
- No new people, props, signs, dialogue, or action state.

## What the targeted source edit tested

The two porters' hands now visibly support the chair's front lower rail;
forearms, elbows, boots and chair leg contact have more deliberate physical
connections. Upholstery uses broad muted burgundy clusters. The previous
Pilot 31 treatment left the workers' hands hanging away from the load, so the
chair felt unsupported. The v02 source is a **new ImageGen edit**, not a
native-grid drawing. Its small background changes are incidental and must
be checked against locked geometry before anyone chooses a final master.

From the preserved 1548×1016 source, the build script performs nearest-neighbor
sampling to **314×206**, undithered 48- and 64-color reductions, and precisely
nearest **1256×824** 4× inspection sheets. The 48-color version is the first
craft-density candidate; **neither version has been selected by Nate**.

## Review and reproduction

- `boiler_access_grip_v02_ch2_ch5_1x_comparison.png` — selected original,
  approved-layout Pilot 31 v01, v02 48/64c, Chapter 2 selected, Chapter 5 B10
  approved, and Boiler Room Pilot 30.
- `boiler_access_grip_v02_48c_1x_exact4x_review.png` — preferred variant at
  true 1× and exact 4× with v01 inset.
- `boiler_access_grip_v02_64c_1x_exact4x_review.png` — alternate color study.

```bash
python docs/chapter-04/art-regeneration/pilot56/build_boiler_access_grip_review.py
```

**Next craft gates:** deliberate 1× hand-pixel refinement of chair/porter
outlines, exact area-bounded actor improvement to avoid unintended background
drift, and explicit final image selection. Pilot 31 v01 remains the accepted
composition and color-direction baseline; v02 is a proposal only.

All outputs remain in `docs/chapter-04/art-regeneration/pilot56/` on the draft
review branch. No selected images, story data, registries, game, merge or
publication change is authorized or performed.
