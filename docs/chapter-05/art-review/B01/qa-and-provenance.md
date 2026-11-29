# CH05 B01 — Park Edge + Secluded Shrubs art review

**UNSELECTED, review-only art.** Nate approved the composition and visual
direction, subject to native-grid production. The v02 concept files remain
unchanged. v03 adds a reproducible, palette-constrained pixel-detail pass
over source-derived working layers; it is **not** evidence of independent
from-scratch pixel-by-pixel scene reconstruction or selected game art.

## New v03 candidate review — still unselected

**Quick visual approval sheet:**
[B01 native 1× / pixel-exact 4× / v02 comparison / Chapter 2 reference](b01_1x_4x_comparison_review_sheet.png).
The sheet is rendered by [`render_b01_review_sheet.py`](render_b01_review_sheet.py)
without resizing either the original 1× sprites or the exact 4× images.
The sheet is presentation evidence only, not a game asset.

| Scene | Native 314×206 candidate | Exact 4× pixel view |
| --- | --- | --- |
| Park Edge | ![Park Edge v03](park_edge_native_grid_review_v03_314x206.png) | [Inspect 4×](park_edge_native_grid_review_v03_4x.png) |
| Secluded Shrubs | ![Secluded Shrubs v03](secluded_shrubs_native_grid_review_v03_314x206.png) | [Inspect 4×](secluded_shrubs_native_grid_review_v03_4x.png) |

Both v03 candidates have an opaque RGB output of exactly **314×206** and
exact **1256×824** nearest-neighbor 4× reviews (pixel equality checked by
the script). Both have **70 unique colors**, constrained to one shared color
system. The source-derived high-frequency softness was simplified at the
native grid; deliberate short cluster strokes were then authored for leaf
material, bark and paving. Secluded Shrubs additionally has one-pixel
squirrel face/paw accents and subtle singed-ground flecks. Script:
[`refine_native_grid_v03.py`](refine_native_grid_v03.py). Its exact working
inputs, also retained here, are
`park_edge_shared_palette_working_v03_314x206.png` and
`secluded_shrubs_shared_palette_working_v03_314x206.png`.

| v03 native file | SHA-256 | Colors |
| --- | --- | --- |
| `park_edge_native_grid_review_v03_314x206.png` | `f32eb82139a90c080c58a17ed121e1576def7474f09589432f5ffabf72c99956` | 70 |
| `secluded_shrubs_native_grid_review_v03_314x206.png` | `c48dbc88fb22ef1af5383a94a955821b8f381beaee87c40192c7f2bf75cf8ce4` | 70 |

**Craftsmanship status:** native pixel details, controlled palette and exact
size/scale check pass. Approved v02 composition and required narrative cues
remain intact. Because both v03 working layers still originate in resized
AI concepts, the **independent Chapter 2 native-authoring gate remains open**.
In particular, a palette-limited source image plus targeted material drawing
is an intermediate craft candidate, not a substitute for tracing/rebuilding
all scene structure at native pixel resolution. A further authoring pass is
required before final art selection or game registration.

## Original v02 concept — retained provenance

| Park Edge | Secluded Shrubs |
| --- | --- |
| ![Park Edge 314×206](park_edge_concept_v02_314x206.png) | ![Secluded Shrubs 314×206](secluded_shrubs_concept_v02_314x206.png) |
| [4× nearest-neighbor review](park_edge_concept_v02_4x.png) | [4× nearest-neighbor review](secluded_shrubs_concept_v02_4x.png) |

- `scenes:security_park/park_edge` at `ch5_park_edge`: the ordinary empty
  service-edge walkway, bending path, dense screening shrubs, quiet grass.
  No cable, squirrel, sign, sponsor, person or exposed threat.
- `scenes:security_park/secluded_shrubs` at `ch5_open_shrub_discovery`,
  `ch5_open_squirrels` and before `ch5_open_fatal_well_grounded`: the same
  location closer to the bush, with thick cable exposed on the grass and
  two motionless squirrels, one on its back. No sparks, human or sign.
- Reuse **one unchanged image** per key across its several story situations.
  Do not generate a separate pre-death generic background.

## Dimensions and provenance

| File | Contract | RGB | SHA-256 | Colors (diagnostic) |
| --- | --- | --- | --- | --- |
| `park_edge_concept_v02_314x206.png` | 314×206 | yes | `4067b46d9e866834651c65a96aa1e2ae5dfef84c7e088d5c9066bf4755040527` | 23,812 |
| `secluded_shrubs_concept_v02_314x206.png` | 314×206 | yes | `ebd5ad97678f6f211bdd088b8dafda5a24d52106dd504f8f23404c1767a2deef` | 27,282 |

Each included 4× preview is exactly 1256×824 and **byte-equal** to the
nearest-neighbor enlargement of the corresponding 314×206 concept. The native
concept images originated as resized high-resolution AI-generated art, and
still show softened pixel boundaries/too many near-duplicate colors.
**Technical dimensions and 4× readability are passed, but the Chapter 2
craftsmanship gate is not yet passed.**

## Canonical style comparisons

Compare each native concept and enlarged preview directly with these previously
selected, intentionally authored main scenes:

- [Chapter 2 Moving Forest](../../../../assets/selected/art/scenes/biology_park/moving_forest.png)
- [Chapter 2 Formal Entrance](../../../../assets/selected/art/scenes/biology_park/formal_entrance.png)
- [Chapter 2 Public Conveniences Bureau](../../../../assets/selected/art/scenes/biology_park/conveniences_bureau.png)

The selected Chapter 2 benchmarks have deliberate small pixel clusters,
cooler/teal architectural materials, hard silhouettes and controlled shading.
B01's native production must reconstruct comparable cluster/detail density
and material ramps without changing its approved geography, no-people staging,
or the exposed cable/squirrel cues.

## Next production and safety boundary

Finish independent native-form reconstruction of each v03 candidate after
the targeted native material-detail pass; compare with actual selected
Chapter 2 images at both 1× and 4×, and only then seek creative selection.
Do not treat palette reduction or a downscale as final authorship. Keep the
v02 source concepts as history, not replacements. Do not change story JSON,
`artwork.draft.json`, `assets/selected`, register art, merge, mark integrated,
change asset paths or touch the private game before further approval.

Planning context: Chapter 5 source draft PR #48; reuse-plan draft PR #49
proposes 33 static scene masters and leaves both B01 keys unchanged.
