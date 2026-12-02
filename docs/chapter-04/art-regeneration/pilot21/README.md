# Chapter 4 / Pilot 21: Public Corridor dry-base detail test

**UNSELECTED source-derived composition proxy.** The selected main scene,
story JSON, registries and private game remain untouched.

## Two story states, one location

The scene `grand_bellevue/public_corridor` appears in two Chapter 4 nodes:

1. `hotel_stall_public_corridor_walk`: the player walks from the vanishing
   restroom stall past wedding guests toward the **STAFF door**, stairs to the
   collection area, and the side passage outside.
2. `hotel_flooded_public_corridor`: water rushes along the carpet, an attendant
   struggles with a WET FLOOR sign, and the staff route remains visible.

The new v01 study is intentionally the **dry, empty master**. There are no
people, standing water or sign permanently baked into it; flood water and the
temporary attendant/sign should be separately authored conditional stages or
handled in existing dialogue. Any flooded-state layer must match the new
carpet edges, door frames and stair perspective, not the old selected pixels.

## Audit response and design

The selected corridor has good functional spatial hierarchy but lacks enough
purposeful material detail. v01 keeps its original main routes: STAFF at left,
green collection stairs straight ahead, sunlit outside passage on the right.

- Redraws the stair treads and rails as coherent perspective-consistent units.
- Adds restraint to the existing putty-plaster / muted-green wall-panel
  construction, lamp brackets and overhead ducts.
- Preserves a walkable maroon carpet plane for future flood reflections; adds
  subtle border/tile/material pattern so the foreground is not a featureless
  gradient, without introducing high-frequency dithering.
- Keeps actors and the player's body/face completely absent.

The original's compact camera and layout are broadly preserved, although
the centered staircase reads closer/wider in v01; confirm node and adjacent
route continuity before any final production selection.

## Review / reproducibility

- `public_corridor_v01_1x_ch2_ch5_comparison.png`: old selected, 48/64c v01,
  selected Chapter 2 main scenes, approved Chapter 5 B10, Staff Lavatory v05.
- `public_corridor_v01_64c_1x_4x_review.png`: recommended 1× and actual
  nearest 4×, old 1× alongside.
- `public_corridor_v01_48c_1x.png` / `...64c_1x.png`, plus their exact-4×
  versions, are palette studies (not independently native pixel authored).
- `public_corridor_imagegen_source_v01.png` retains the full generated edit.
- `build_public_corridor_review.py` reproduces nearest 314×206 resampling,
  no-dither median-cut to 48/64 colors, and comparison sheets.

Rebuild from repository root:

```bash
python docs/chapter-04/art-regeneration/pilot21/build_public_corridor_review.py
```

## Remaining gates

The high-resolution generated source was sampled and quantized to create the
concept. **It is not hand-painted native-grid final art**, even if 1×/exact 4×
looks clean. If selected as direction, paint purposeful 314×206 material
clusters on the native grid, verify the tiny STAFF sign, test door/stair scale
against adjacent scenes, and rebuild the flooded-state water/sign art to match
the new geometry. Record final pixel hashes and seek owner approval before
replacing the canonical image, registration or merging.
