# CH05 B01 — Park Edge + Secluded Shrubs concept review

**UNSELECTED, review-only art.** Nate approved the composition and visual
direction, subject to native-grid production. The files here are downscaled
concept QA images, not selected pixel-art assets. They are **not** a claim
that high-resolution source imagery has been independently redrawn at 1×.

## Exact 1× and 4× views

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

Create separate, deliberately composed/refined native-grid versions of both
images under this review folder with exact 4× views, source/provenance and a
side-by-side quality comparison against the selected Chapter 2 examples.
Do not treat palette reduction or a downscale as final authorship. Keep these
source concepts as history, not replacements. Do not change story JSON,
`artwork.draft.json`, `assets/selected`, register art, merge, mark integrated,
change asset paths or touch the private game before further approval.

Planning context: Chapter 5 source draft PR #48; reuse-plan draft PR #49
proposes 33 static scene masters and leaves both B01 keys unchanged.
