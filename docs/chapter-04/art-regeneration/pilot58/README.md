# Chapter 4 / Pilot 58 — Boiler pair bounded 1× pixel-detail test

**Review-only, unselected, not a final native-grid production master.** This
pilot continues the accepted creative *directions*, while preserving the
earlier source-derived review frames exactly as input baselines:

- **Boiler Room:** Pilot 30 v02 / 48c is Nate's liked overall style direction;
  Pilot 57 v04 offers a promising but **unselected** calmer door grille.
- **Boiler Access:** Pilot 31 v01 / 48c established the approved review
  composition; Pilot 56 v02 offers **unselected** stronger hand/chair contact.
  The owner's “ok continue” was direction to keep reviewing, not final
  native-master selection.

## This pass's actual, bounded changes

Starting from the **314×206, opaque RGB, 48-color** Pilot 56 Access and Pilot
57 Room review PNGs, the script paints **four individual native-grid pixels**
at the porters' finger/wood-rail junctions, and tones down **fourteen individual
native-grid pixels** in the Boiler Room chain's brightest specular flecks.
All 18 replacements use colors already in the respective input image. A
chair-upholstery isolation check was run but did not meet its strict
neighborhood threshold, so **it changed zero upholstery pixels**. No new
object, person, sign or narrative event is added, and the overall staging is
unmodified.

This is a *small, reproducible pixel-craft probe*, not a substitute for the
larger manual silhouette, material and anatomical pass still outstanding. In
particular, do not describe a 4px/14px correction as a finished 314×206
hand-authored master.

## Reproducible proofs

```bash
python docs/chapter-04/art-regeneration/pilot58/build_boiler_pair_native_detail_review.py
```

The script checks the SHA-256 of **both canonical selected Boiler originals**
and the two Pilot 56/57 input review frames; verifies every resulting RGB
color belongs to the input's palette (at most 48 colors); asserts all altered
pixels are inside explicit **hand/chair or chain-only boxes**; and checks
lossless 314×206 → 1256×824 → 314×206 nearest-neighbor roundtrip.

| File | What to inspect |
| --- | --- |
| `boiler_pair_native_detail_v01_ch2_ch5_1x_comparison.png` | Both pairs at exact 1× beside approved Chapter 2, Chapter 5 B10 and Pilot 30 |
| `boiler_pair_native_detail_v01_8x_before_after_crops.png` | Local 8× before/after, no interpolation |
| `boiler_access_native_detail_v03_48c_1x_exact4x_review.png` | Access native 1× and exact 4× with P56 inset |
| `boiler_room_native_detail_v05_48c_1x_exact4x_review.png` | Room native 1× and exact 4× with P57 inset |
| `*_1x.png` and `*_exact4x.png` | Pure review PNGs, not selected-art replacements |

## Outstanding approvals and integration gate

1. Decide whether Pilot 57's quiet grille and Pilot 56's hand/contact concept
   should be carried forward relative to the *accepted* P30/P31 directions.
2. Finish native-grid outlines, material clusters, chain/lock continuity,
   engineer anatomy, chair/porters, floor/trench edges, and mechanical joins
   across both entire scene frames; these 18 touched pixels are only a test.
3. Inspect final masters against selected Chapter 2 and approved Chapter 5
   B10 at actual game scale, including conditional actors/states elsewhere.
4. Obtain **explicit final native-master signoff** per scene and conditional
   state. Only then, and with **separate** integration authorization, consider
   selected-art or registry/story changes.

No selected images, story files, registries, private game, PR merge or
publication are changed. Draft PR #60 remains an art-review evidence branch.
