# Chapter 05 / B03 — rear service area + keeper pond

**Status:** Nate approved both B03 **compositions** (“excellent”), then asked
for cleaner, less-dithered Chapter 5 rendering. B03 still has **no
native-grid-authored final art**, selection, registration or integration.
Draft PR review only.

## V02 low-dither alternatives following B04 style approval

Nate said the low-speckle, 40-color B04 refresh was **“way better.”** The
same cleaner art direction has been applied without changing the two B03
scene anchors or their story-critical fixed features:

- `restroom_rear_clean_v02_314x206.png` / `_4x.png` — regular low-noise brick
  courses, still-sealed low hatch, two vents, pipe, fixed drainage channel,
  separate closed keeper tool shed, **stacked** planks.
- `keeper_pond_clean_v02_314x206.png` / `_4x.png` — smaller ornamental pond,
  readable stationary closed-beak duck display, quiet reflections and reeds,
  same keeper shed and distant bench.
- `b03_clean_v02_compact_native_comparison.png` — original B03, clean version,
  selected Chapter 2, at true native 314×206 for both scenes.

New alternative previews are RGB 314×206, **40 colors** without dithering,
exact 1256×824 4× nearest-neighbor. Two lossless WebP source edits are
retained (`restroom_rear_clean_v02_lossless_source.webp`,
`keeper_pond_clean_v02_lossless_source.webp`). These came from built-in
image editing with approved B04/B02 clean style references and point-sample
reduction; they are **not independently crafted 314×206 pixel masters**.
Final exact-byte approval/selection still required. No game mappings changed.

## Why these two backgrounds

| Static 314×206 anchor | Exact unchanged reuse / story situations | Deliberately static details |
| --- | --- | --- |
| `security_park/brick_restroom_rear` | `restroom_service_passage` text-led narrow passage, `keeper_hut` keeper conversation, rear hatch examination and drainage-channel meeting | Rear wall of the same two-door red-brick restroom, low sealed service hatch, pipe and narrow concrete runoff channel, wooden tool shed across the channel, planks **stacked**, no person, no bridge deployed, no hatch open |
| `security_park/keeper_pond` | timing and distraction failure into shallow water; keeper's rescue with a plank narrated offscreen; later pond-bank description | A **small ornamental pond**, distinct from the later navigable lake; stationary closed-beak duck display, reeds, mud, keeper hut on firm far bank, no water jet or staged rescue |

These are anchors **#5 and #6** in draft scene-reuse plan PR #49
(`CH5_STATIC_SCENE_REUSE_PLAN_73.md`). No separate image is needed for the
service passage or the hut; portrait background remains a separate asset.
The same B03 rear hut is architecturally reused in the pond view.

## Quick review

- [B03 native 1× and exact 4×, B02 context/continuity beside each](b03_v01_1x_4x_b02_continuity_review.png)
- [B03 at equal 4× against selected Chapter 2](b03_v01_equal_4x_ch2_craft_compare.png)
- [Restroom rear native](restroom_rear_crisp_design_v01_314x206.png) / [4×](restroom_rear_crisp_design_v01_4x.png) / [high-resolution design source](restroom_rear_source_v01.webp)
- [Keeper pond native](keeper_pond_crisp_design_v01_314x206.png) / [4×](keeper_pond_crisp_design_v01_4x.png) / [high-resolution design source](keeper_pond_source_v01.webp)

## Native-size checks and provenance

Both images began as detailed AI-generated references guided by the approved
B02 v02 color/pixel sharpness and selected Chapter 2 craftsmanship. Those
source pictures are bundled as high-res WebP for reproducibility.
`prepare_b03_review.py` point-samples each onto **314×206**, applies a
64-color median-cut palette without dithering, and creates exact
**1256×824 nearest-neighbor** previews and both sheets.

| Design PNG | Dimensions / mode | SHA-256 |
| --- | --- | --- |
| `restroom_rear_crisp_design_v01_314x206.png` | 314×206 RGB, 64 colors | `4f643c6a15df74b8125f9fc5254f5d295fc5038b1040fc3b921609559480b48e` |
| `keeper_pond_crisp_design_v01_314x206.png` | 314×206 RGB, 64 colors | `760eec13fae8e6c94f15fbe87bc6a8be397c25e6fe7c0e60d74f7b9e3f750d0f` |

The script asserts sizes, 64 RGB colors and exact byte equality of each 4×
nearest view. At 1×, hatch, runoff channel, hut, pond, reeds and duck
silhouette are all identifiable. The side-by-side review confirms recurring
brick, roof and hut materials, though lighting is somewhat more vivid than
Chapter 2 and should be tuned at the native-pixel production gate.

**Important:** Source-editing and point resampling do not prove independently
hand-authored native pixel clusters. These are story-accurate crisp design
references, not yet final game art. Do not select or register exact bytes
until the owner approves both composition and final craft.

**Final QA note for later:** The rear pipe must remain visually state-neutral
when washing stops; the pond's duck must never depict an active jet or moving
beak. No additional temporal art variants should be created for those events.
