# Out of Order / Chapter 5 / B12 — Park Representative layered portrait kit

**Status: Nate approved the B12 portrait design in conversation on 2026-11-29
by saying to continue to the next batch.** Chapter 5 narrative source is
`story/ch5-later-section-assembly-20261127` (`c8c4e0f`). This is a draft
review branch only: no canonical art selection, registration, merge, public
deployment or game integration. Approval covers the visual design only; the
two portrait layers remain review assets rather than selected production art.

## Review first

1. [Background by itself / transparent representative on checkerboard /
   properly composited dialogue view, all at **true 564×278**](b12_portrait_separate_layers_native.png).
2. [True native **564×278** layered composite plus exact 2× detail](b12_portrait_native_and_2x_review.png).
3. [B12 portrait against selected Chapter 3 Presenter portrait and earlier
   Chapter 5 B02 pavilion-lawn main scene, **true native**](b12_portrait_vs_selected_ch3_b02_native.png).

## Narrative-to-art mapping

| Native PNG candidate | Art key | Scope and camera |
| --- | --- | --- |
| `park_representative_portrait_background_v01_564x278.png` | `scenes:security_park/pavilion_stand#portraitBackground` | Opaque closer eye-level view under the park exposition's existing green-and-cream canvas stand, booth counter, indicator pictograms, wired packing cases, short rope, landscaped path and hedged white footprints. **No humans baked into background.** |
| `park_representative_portrait_foreground_v01_564x278.png` | `portraits:park_representative:default` | Separate transparent human speaker layer: friendly, self-satisfied park security representative in dark green 1960s blazer, cream shirt, gold tie, blank nameplate. Gesture across the display, not toward a cooperative shutdown. |

The single default pose is reused without recolor or variation across
`ch5_pav_rep_footprints`, `ch5_pav_rep_hub`, `ch5_pav_rep_refusal`, and
`ch5_pav_rep_badge`. It introduces **no second identity, pose, NPC, item or
mechanical solution**. The protagonist's face is never shown.

## Portrait-specific rules and continuity

- This is **not another 314×206 main scene**. The B02 pavilion-lawn master is
  already the stable wide-establishing view and remains unchanged; the
  background here uses a **separate tight 564×278 camera** expressly for
  dialogue. The representative is composited as a separate 564×278 layer.
- The scene's cream/green expo canopy and open trusses, orderly park, cable,
  footprint path, hedge, brick restroom and daytime sky follow the B02/B05
  Chapter 5 style/geography. The close booth's indicator lights and pictograms
  are atmospheric, not a readable new mechanism or player UI.
- The selected Chapter 3 human-presenter dialogue kit is the portrait-scale
  detail and figure-proportion comparison. The B02 main-scene reference is
  shown solely to verify that the portrait **adds detail and camera proximity**.
- `park_representative_portrait_background_v01_564x278.png` is opaque RGB, 128
  undithered colors. The separately quantized human foreground is RGBA with
  binary **0/255 alpha**, and at most 129 RGB values including transparent
  black. Both are native **564×278**; every `_4x.png` is **2256×1112 exact
  nearest-neighbor**, verified byte-for-byte by `prepare_review.py`.
- Built-in ImageGen produced the two larger, separately preserved source
  compositions. `prepare_review.py` point-samples and creates native design
  reductions without dithering; these are **source-derived review candidates,
  not independently hand-authored pixel masters**.

## What's not changed

No existing selected portraits, B02 pavilion-lawn scene, Chapters 0–4, B08–B11
art, story/narrative, item records, artwork registry or private-game files have
been changed. Main-scene previews remain 314×206 and, separately, fatalities
show their 314×206 native still lifes at **2× (628×412)** in the game. This
portrait kit does not change that death convention.

**Next after review:** Keep this default pose stable and proceed to the park
keeper's own 564×278 conversation kit, using its hut/pond scene context.
