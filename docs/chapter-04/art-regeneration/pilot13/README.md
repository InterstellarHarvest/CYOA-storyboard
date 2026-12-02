# Chapter 4 / Pilot 13: Loading Lane review

Status: **unselected source-derived concept study**, after Dock v01 draft.

## Story beat

`entry_locomotion_fail` is the only scene node using
`grand_bellevue/loading_lane`. From the Pavilion's mechanical collection
exit, the player sees workmen unloading an enormous **freestanding ornamental
staircase** from a truck outside the Grand Bellevue Hotel. Beyond it the hotel
service entrance displays a **RESTROOMS** sign. The apparent backwards
transport is the joke; the route to facilities must still read.

Original selected art crowds tiny movers, truck, stairs and pavement into one
hard-to-parse cluster. New v01 stages one removal truck, one ornate wooden
staircase on a low wheeled platform halfway down its ramp, and a broad open
service bay. Empty foreground can hold conditional character overlays.

## Design files / review

- `loading_lane_imagegen_source_v01.png`: generated source image, not native
  pixel art.
- `build_loading_lane_review.py`: reproducible nearest-neighbor 314×206
  reductions (48/64 colors, no dithering), exact 4× zoom, side-by-side with
  selected Ch2 and approved Ch5 reference, selected old, and Dock v01.
- `loading_lane_v01_64c_1x.png`: simplified source-derived proposal.
- `loading_lane_v02_native_signs_64c_1x.png`: v01 64c plus two native-grid
  manually drawn mini inscriptions: **GRAND BELLEVUE HOTEL** on the marquee,
  **RESTROOMS** beyond the open service arch. Lettering reuses the existing
  64-color palette rather than creating anti-aliased text.
- `loading_lane_v02_native_signs_64c_1x_4x_review.png`: exact nearest 4× plus
  old art at native size.
- `loading_lane_v02_1x_ch2_ch5_comparison.png`: 1× comparative board.

Rebuild from repo root with
`python docs/chapter-04/art-regeneration/pilot13/build_loading_lane_review.py`
(Pillow).

## QA / follow-up

- New v02 is 314×206 opaque RGB, ≤64 colors, exact 4× nearest enlargement.
- The staircase is visually a removable freight piece, not a permanent
  architectural staircase. Check the ramp and all dolly wheels in eventual
  hand-authored art; do not increase ramp complexity.
- Narrative workmen are not baked in; a sprite/temporary action layer is
  needed before any full gameplay staging claim.
- Native-pixel sign painting is localized only to the marquee and restroom
  clue. The rest remains **source-derived color-quantized proxy**, not a
  production native-grid redraw.
- This study never modifies `assets/selected`, story, registries, runtime,
  merging or publication.
