# Out of Order / Chapter 5 / B12 — Park Representative layered portrait kit

**Status: V02 corrected portrait design approved by Nate on 2026-11-29 ("better. continue"). V01 preserved for comparison, not current preference.** Chapter 5 narrative source is
`story/ch5-later-section-assembly-20261127` (`c8c4e0f`). This is a draft
review branch only: no canonical art selection, registration, merge, public
deployment or game integration. Approval covers the visual design only; the
two portrait layers remain review assets rather than selected production art.
The V02 pose correction is now visually approved; this does not select or register artwork.

## Review first

1. **New:** [V01 arm-out pose vs V02 hands-behind-back pose vs selected Chapter 3
   presenter, all **true native 564×278**](b12_v01_vs_v02_and_ch3_native.png).
2. **New:** [V02 opaque background, separate checkerboard-alpha figure, assembled
   view, true native](b12_portrait_separate_layers_native_v02.png).
3. **New:** [V02 composite native and exact nearest-neighbor 2×](b12_portrait_native_and_2x_review_v02.png).
4. [Preserved V01 approved-design review sheet](b12_portrait_separate_layers_native.png).

## Narrative-to-art mapping

| Native PNG candidate | Art key | Scope and camera |
| --- | --- | --- |
| `park_representative_portrait_background_v01_564x278.png` | `scenes:security_park/pavilion_stand#portraitBackground` | Opaque closer eye-level view under the park exposition's existing green-and-cream canvas stand, booth counter, indicator pictograms, wired packing cases, short rope, landscaped path and hedged white footprints. **No humans baked into background.** |
| `park_representative_portrait_foreground_v02_564x278.png` | `portraits:park_representative:default` (candidate replacement) | Same distinct young representative identity, dark green 1960s blazer, cream shirt, gold tie, blank nameplate, but now back-straight with **both hands behind his back**, a controlled smug expression and no presentation gesture. |

Only one eventual approved default pose is reused without variation across
`ch5_pav_rep_footprints`, `ch5_pav_rep_hub`, `ch5_pav_rep_refusal`, and
`ch5_pav_rep_badge`. V02 introduces **no second identity, NPC, item or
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
- V02 is a **pose correction**, leaving the opaque `background_v01` unchanged
  and the V01 foreground/composite intact for provenance. The revised man's
  arms are both out of view behind him, not the open-palm/hand-on-hip pose
  resembling the selected Chapter 3 presenter or the rejected keeper V01.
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

**Character distinctiveness:** B12's manner is polished and withholding,
whereas the B13 keeper is stooped, broad, unsmiling and leaning on a spade.
Face, build, age, hairstyle, clothing, stance, gesture and demeanor are to be
reviewed together against existing NPCs before accepting future portraits.
