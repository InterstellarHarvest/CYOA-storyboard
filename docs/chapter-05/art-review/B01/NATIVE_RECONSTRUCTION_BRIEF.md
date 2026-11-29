# CH05 B01 — approved v05 design → native-pixel production

**Owner decision:** both v05 compositions are **approved as design direction**.
They are not approved production PNGs. Work forward from the exact v05 files
without changing their art direction or adding props.

| Scene master | Approved design reference | Locked story use |
| --- | --- | --- |
| `scenes:security_park/park_edge` | `park_edge_detail_concept_v05_314x206.png` | ordinary approach / arrival at `ch5_park_edge` |
| `scenes:security_park/secluded_shrubs` | `secluded_shrubs_detail_concept_v05_314x206.png` | shared unchanged by discovery, squirrel inspection and pre-fatality narration |

## Hard requirements

- **314×206 opaque RGB** for each scene; exact **1256×824** nearest-neighbor
  review for each, with zero filtering at presentation time.
- Treat the v05 files as **design targets** for independently drawn native-grid
  forms; they originated in high-resolution image editing and are not
  themselves hand-authored native art. Palette-only remapping, downsampling,
  dithering, or isolated retouching cannot pass the production gate.
- Match approved Chapter 2 artwork, especially
  `assets/selected/art/scenes/biology_park/spore_garden.png` and
  `assets/selected/art/scenes/biology_park/moving_forest.png`, for controlled
  olive/teal ramps, precise silhouettes, detailed leaf/wood/stone material,
  native 1-pixel cluster logic and layered depth. Do **not** use Chapter 4 as
  a style authority.
- Reconstruct foliage with individually legible leaf families and branch
  rhythms, rather than broad cartoon blobs or random dithering. Rebuild bark
  cracks and sunlit edges, paving seams, stone curb, grass clumps, and flower
  clusters with material-specific hand-placed pixels. Remove stray noise.
- **Park Edge:** retain the empty, pleasant curved walkway, trees and screening
  shrubs. No cable, squirrels, people, signage, sparks, exposed machinery,
  pavilion or restroom.
- **Secluded Shrubs:** preserve the visible black wire snaking into the hedge,
  exactly two motionless squirrels (one on its back, one curled under the
  bush), and a tiny localized singed patch. No sparks, people, warning sign,
  gore, machinery or new structures.
- Preserve scene geography and camera relationship between the two views.
  Do not create new variants for narration-only differences.

## Deliverable / review gate

1. New separately named native-grid candidates, not overwrites of the exact
   approved v05 concept sources. Include reproducible work layers/scripts or
   documented native-pixel authorship evidence.
2. A compact 1×/4× contact sheet showing each new candidate next to its v05
   design reference, plus an **equal-scale 4×** comparison with the two
   selected Chapter 2 benchmarks.
3. Per-file QA for dimensions, RGB/alpha, exact 4× pixel equality, palette
   and material cluster inspection, key narrative silhouettes, and SHA-256.
4. **Pause at that creative selection checkpoint**; owner selection of the
   native-rendered candidates is distinct from this v05 design approval.
   Only selected exact bytes may later be registered or integrated.

Keep the B01 review PR in draft and isolated from game/story JSON. The
previously approved B00 fatality image lives in separate PR #51 and is
unchanged by this work.
