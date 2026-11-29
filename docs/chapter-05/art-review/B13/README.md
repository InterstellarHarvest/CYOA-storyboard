# Out of Order / Chapter 5 / B13 — Park Keeper layered portrait kit

**Status: V02 distinctive keeper portrait design approved by Nate on 2026-11-29 ("better. continue"). V01 rejected and preserved for comparison.** Made
against the Chapter 5 narrative branch `story/ch5-later-section-assembly-20261127`
(`c8c4e0f`). The preceding B12 park representative V01 was earlier approved,
but is also undergoing an unapproved pose correction. This is a **draft art-review branch**;
it does not select/register artwork, modify narrative/game assets, merge any PR,
or publish the private game.

## Review sheets

1. **New:** [Rejected keeper V01 vs new V02 spade-resting keeper vs revised B12
   representative V02, all **true 1×**](b13_v01_vs_v02_and_b12_v02_native.png).
2. **New:** [V02 opaque hut background, transparent figure, and composited dialogue
   view at true native **564×278**](b13_portrait_separate_layers_native_v02.png).
3. **New:** [V02 native **564×278** and **exact 2× nearest-neighbor** detail](b13_portrait_native_and_2x_review_v02.png).
4. **New:** [V02 keeper vs B12 V02 vs selected Chapter 3 presenter, all at
   **true 1× portrait size**](b13_portrait_vs_b12_ch3_native_v02.png).
5. [Preserved V01 review sheet for revision traceability](b13_portrait_separate_layers_native.png).

## Art mapping

| File | Narrative art key | Description |
| --- | --- | --- |
| `park_keeper_portrait_background_v01_564x278.png` | `scenes:security_park/keeper_hut#portraitBackground` | Close eye-level hut camera; ochre timber, green doorway, tool bench, real hook-mounted yellow cloth, shallow runoff channel crossed by a single plank, partial brick restroom, pond reeds and garden foliage. No human baked in. |
| `park_keeper_portrait_foreground_v02_564x278.png` | `portraits:park_keeper:default` (candidate replacement) | Distinct stooped, stocky 60s park worker with bald crown and heavy silver mustache; slate-blue rolled-sleeve shirt and muddy sandy-tan canvas overalls; both hands resting on a plain working spade, no pointing/hand on hip, no cloth held and no false technical solution. |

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
- The V01 keeper's extended pointing arm + hand on hip echoed B12 V01's sales
  gesture; **V01 is retained for audit only and is not a viable current option**.
  V02 has a uniquely bulky sloped silhouette, aged mustached face, low elbows,
  hands stacked over a shovel, eyes looking sideways and an unsmiling worker's
  demeanor. The revised B12 V02 holds both hands *behind* his back, remains
  thin/upright, and smiles while the selected Ch3 host extends her palm.
  Compare these differences at native size, not just their costume colors.
- Source images are separately preserved as
  `park_keeper_background_source_v01.png` and `park_keeper_foreground_source_v01/v02.png`.
  `prepare_review.py` point-samples and reduces
  each source without dithering; the native review files are **source-derived
  design candidates**, not a claim of hand-placed pixel masters.

To reproduce in a checkout with the B12 review assets available:

```bash
python docs/chapter-05/art-review/B13/prepare_review.py \
  --b12-dir /path/to/B12 --version v02
```

## Character distinctiveness check for future portraits

Before generating or approving each NPC, compare them **side by side with all
relevant existing portrait figures at true native resolution**, checking:

1. **Identity:** distinct age, face proportions, jaw/nose/eyes, hairstyle and
   expression — avoid one template face with recolored clothing.
2. **Silhouette:** distinct height/build/shoulder shape and forward/backward
   lean; ensure blacked-out silhouettes are still distinguishable.
3. **Manner:** each character has a specific resting pose, habitual gesture,
   gaze direction, emotional temperature and rhythm. Do not repeat the same
   palm-out introduction, pointing finger or hand-on-hip posture.
4. **Role/world:** wardrobe wear, colors, props and posture should express
   occupation and the writing's actual personality. Props cannot promise new
   inventory, story gates, dialogue solutions or character actions.
5. **Asset type:** 564×278 layered portrait art remains denser than 314×206
   scenes. Transparent RGBA cutouts, restrained palette and exact nearest
   previews are mandatory regardless of the character's individual style.

Nate approved the B12/B13 V02 pair visually; these remain unselected draft-review assets.

## Boundaries

No existing B02/B08–B12 visual master, selected art file, Chapter 5 narrative,
artwork registry, item records, Chapters 0–4, or private production-game file
was modified. **Nate's visual approval remains the gate before any art
selection/registration.** Upload of this review branch is authorized; merges
are not.
