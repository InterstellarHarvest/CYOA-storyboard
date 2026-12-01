# Pilot 63 — hotel-prop six-image native-grid review batch

**OWNER-ACCEPTED WORKING REVIEW DIRECTIONS, NOT FINAL ART (2026-11-30).**
Nate answered the six-image Pilot 63 packet with **“good keep going”**. This
accepts all six targeted touches for continued review on the draft branch,
without independently approving native-grid production masters or canonical
selection. Pilot 62's six prior directions likewise received **“Ok”**. All
six Pilot 63 images edit only owner-approved 40-color source compositions.

## Visual review

- [All six old/new at true 314×206 1×](pilot63_six_image_1x_source_vs_native_review.png)
- [Complete exact-nearest 4× object detail comparison](pilot63_six_image_exact4x_prop_detail_review.png)
- Every candidate also has a separate `*_prop_touch_v01_exact4x.png`
  lossless 1256×824 nearest-neighbor companion.

| Scene (new 1× file) | Source / locked state | Native-grid scope / changed pixel count |
| --- | --- | --- |
| `staff_storage_prop_touch_v01_1x.png` | P45 v06 40c storage | **99 px**, bbox `(147,99,177,155)`: FAVORS carton tape and stamp framing; stamp letters and three-dimensional carton retained. |
| `staff_sold_prop_touch_v01_1x.png` | P45 v06 40c SOLD | **41 px**, bbox `(169,119,185,148)`: ribbon knot, string and paper edge for still-visible **58** tag; toilet remains exposed with SOLD ribbon. |
| `staff_permit_prop_touch_v01_1x.png` | P45 v06 40c permit | **64 px**, bbox `(141,118,172,149)`: small binder clip and paper/rim contact; permit rests on open toilet, not a new plumbing fixture. |
| `loading_dock_prop_touch_v01_1x.png` | P39 v03 40c | **147 px**, bbox `(46,39,51,71)`: native-width interconnected hoist chain cluster. Chandelier/crate, piano/trolley, doors, paths and perspective remain. |
| `loading_lane_prop_touch_v01_1x.png` | P41 v04 40c with approved centered sign | **10 px**, bbox `(146,157,192,164)`: tiny hubs at existing detached-stair dolly wheels. `GRAND BELLEVUE` and `RESTROOMS` signage exactly retained. |
| `bridal_lavatory_prop_touch_v01_1x.png` | P46 v04 40c | **51 px**, bbox `(96,126,224,128)`: muted shelf-contact shadows beneath exactly three distinct seashells, **no toilet, sink, drain or other fixture**. |

All six files are **314×206 opaque RGB**, **40 colors or fewer**, use **only
colors already present in their own approved sources**, and retain every
pixel outside the strictly asserted object-level region. The three Staff
Lavatory states additionally remain pixel-identical in shared architecture
outside the accepted central prop mask. Their differences are conditional,
never baked into one reusable default.

`build_hotel_props_six_image_batch.py` locks every source SHA-256, authors
the limited marks at true native coordinates and generates exact nearest 4×
companions. Rebuild from repository root:

```bash
python docs/chapter-04/art-regeneration/pilot63/build_hotel_props_six_image_batch.py
```

This is incremental craft/legibility QA on **ImageGen-source-derived frames**,
not independent full-image native-grid reauthoring. Owner approval of a
direction would **not** establish final production-art signoff. Selection,
integration, story/registry edits, private game changes, publication and PR
merge are all excluded. Boiler pair remains **2/16 final visual-art signoffs;
0/16 new environments integrated**.
