# Out of Order / Chapter 5 / B13 — Park Keeper layered portrait kit

**Status: new portrait-layer designs awaiting Nate's visual approval.** Made
against the Chapter 5 narrative branch `story/ch5-later-section-assembly-20261127`
(`c8c4e0f`). The preceding B12 park representative portrait was approved in
conversation when Nate said to continue. This is a **draft art-review branch**;
it does not select/register artwork, modify narrative/game assets, merge any PR,
or publish the private game.

## Review sheets

1. [Opaque hut background, separate checkerboard-alpha keeper, and composited
   dialogue view at true native **564×278**](b13_portrait_separate_layers_native.png).
2. [Native **564×278** composite beside **exact 2× nearest-neighbor** detail](b13_portrait_native_and_2x_review.png).
3. [B13 keeper versus B12 approved representative and the selected Chapter 3
   presenter — all compared at **true 1× portrait size**](b13_portrait_vs_b12_ch3_native.png).

## Art mapping

| File | Narrative art key | Description |
| --- | --- | --- |
| `park_keeper_portrait_background_v01_564x278.png` | `scenes:security_park/keeper_hut#portraitBackground` | Close eye-level hut camera; ochre timber, green doorway, tool bench, real hook-mounted yellow cloth, shallow runoff channel crossed by a single plank, partial brick restroom, pond reeds and garden foliage. No human baked in. |
| `park_keeper_portrait_foreground_v01_564x278.png` | `portraits:park_keeper:default` | Separate right-side speaker; ordinary weathered park worker, slate-blue rolled-sleeve shirt and muddy sandy-tan canvas overalls; a small point toward runoff, no cloth held and no false technical solution. |

Reuse the same default portrait across `ch5_keep_conversation`,
`ch5_keep_return`, `ch5_keep_hatch_answer`, and `ch5_keep_way_out` (plus the
first encounter's keeper dialogue `ch5_keep_rear_meeting`). His rear-service
and pond arrivals converge on **one** conversation; neither location grants
the cloth until the explicit `TAKE THE CLOTH` action.

## Format, craft and continuity

- Both layer masters are **564×278**, intentionally a different camera/detail
  specification from **314×206** main scenes and death-vignette masters.
  Death-popups use their native 314×206 vignettes at **2×**, not at 4×.
- The background is RGB/opaque, **128 non-dithered palette colors**. The
  independently reduced keeper is true RGBA with alpha **0 or 255**, and at
  most **129 RGB colors** including the transparent-black pixel value.
- `*_4x.png` are exactly **2256×1112 nearest-neighbor**, byte-checked by the
  preparation script. The assembly and comparison previews include real
  **native 1×** views, not scaled-up artwork presented as native.
- The bright yellow cloth remains visible on the *hut's hook*, not in the
  foreground figure's hands. The tan clothing and blue-gray work shirt retain
  distinct color families; no overall green cast. The canal, plank, restroom
  drainpipe, reeds and tool area anchor the keeper's approved Chapter 5
  dialogue and routes without suggesting a new exit, item or mechanism.
- The figure is deliberately older, more reserved and less polished than the
  smiling B12 park representative. These are independent characters and
  separate image layers, not alternate poses of the same NPC.
- Both source images are generated separately and preserved as
  `park_keeper_*_source_v01.png`. `prepare_review.py` point-samples and reduces
  each source without dithering; the native review files are **source-derived
  design candidates**, not a claim of hand-placed pixel masters.

To reproduce in a checkout with the B12 review assets available:

```bash
python docs/chapter-05/art-review/B13/prepare_review.py \
  --b12-dir /path/to/B12
```

## Boundaries

No existing B02/B08–B12 visual master, selected art file, Chapter 5 narrative,
artwork registry, item records, Chapters 0–4, or private production-game file
was modified. **Nate's visual approval remains the gate before any art
selection/registration.** Upload of this review branch is authorized; merges
are not.
