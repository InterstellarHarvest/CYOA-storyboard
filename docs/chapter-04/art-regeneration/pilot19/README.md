# Chapter 4 / Pilot 19: Bridal Dressing Room controlled redraw test

**Status: UNSELECTED source-derived composition study. No canonical or game changes.**

This is the first of the four `TEST/REDRAW` scenes from the Chapter 4 main-scene
workmanship audit (after the first ten `REBUILD` scenes received review concepts).
The selected `grand_bellevue/bridal_dressing_room` background remains unchanged.

## Narrative requirements and reuse

All **14** mapped Chapter 4 story nodes reuse the same 314×206 dressing room.
The essential scene logic, kept from the original, is:

- An unattended **white wedding gown** hangs from a wheeled rack; the waist is
  absurdly narrow and the AutoFit mechanism is discoverable on closer inspection.
- A separate **locked green smart bathroom door**, with **no ordinary handle or
  keyhole**, has a brass camera/screen authorization panel to its right.
- The room remains empty of people, so false bridal claims, camera reactions,
  gown try-on, death/survival and other temporary actions are handled in story,
  dialogue or separate Focus A/death assets. None is baked into this master.
- The gown and door remain simultaneously readable at 1×. The camera height,
  wall panel geometry, window, dressing table and maroon carpet remain spatially
  continuous with the old selected composition.

Focus A close-ups, fatality art and portraits are outside this review's scope.

## What was tested

The selected original already has useful blocking: keep rather than reinvent
it. The audit specifically identified gown folds softened/quantized and broad
room surfaces. The new v01 ImageGen edit was guided by the selected original,
the selected Chapter 2 `authorization_archive` pixel craftsmanship, and the
accepted muted Staff Lavatory v05 hotel treatment.

The proposed v01 preserves the room geography while improving:

1. Larger connected tonal shapes defining the gown's bodice, deliberately narrow
   waist, layered skirt and train rather than unrelated fabric speckles.
2. More readable wall-panel construction and perspective cues behind the gown.
3. Muted green/putty/maroon materials and a clearer brass lock console,
   avoiding overly saturated, ornate or dither-heavy detailing.

It also changes the gown's folds, dress-stand shape and cabinet edges from the
selected image. Treat those changes as **proposals**, not approval or a bytewise
matching final repaint. The tiny brass-panel symbols still need native-grid
cleanup for consistent signage if this direction is chosen.

## Review files

- `bridal_dressing_room_v01_1x_ch2_ch5_comparison.png`: selected old, v01 48/64
  colors, selected Chapter 2 interiors, approved Chapter 5 B10, Staff v05, all
  at actual 314×206.
- `bridal_dressing_room_v01_64c_1x_4x_review.png`: recommended composition
  at true 1× and exact nearest-neighbor 4×, with the old image at 1×.
- `bridal_dressing_room_v01_48c_1x.png` and `...64c_1x.png`: alternative
  48/64-color samples, with separately saved exact-4× enlargements.
- `bridal_dressing_room_imagegen_source_v01.png`: generated high-resolution
  composition edit, retained for provenance.
- `build_bridal_dressing_review.py`: reproducible 314×206 nearest reduction,
  median-cut **without dithering**, review layout and exact 4× validation.

Rebuild from repository root:

```bash
python docs/chapter-04/art-regeneration/pilot19/build_bridal_dressing_review.py
```

## Unfinished production gates

The 48/64-color images are **sampled and quantized ImageGen-derived proxies**.
They are not independently hand-authored native-grid pixel art. Neither color
count nor nearest scaling proves Chapter 2-level native-pixel craftsmanship.

Before approval for replacement: hand-finish the 314×206 gown folds and local
fabric palette, tidy door camera symbols and wall-cluster edges, inspect actual
1× read and 4× pixel construction against Chapter 2, verify the shared scene
across 14 nodes and Focus A/fatality continuity, record bytewise hashes, then
seek explicit final-art selection. Do not overwrite canonical art or register,
merge, publish, or modify the private game from this concept study.

**Recommended direction:** keep the selected camera and environmental blocking;
carry v01's stronger gown-fabric structure into native-grid finishing, subject
to Nate's visual judgment.
