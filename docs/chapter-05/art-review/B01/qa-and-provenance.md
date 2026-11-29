# CH05 B01 — Park Edge + Secluded Shrubs art review

**UNSELECTED, review-only art.** Nate approved the composition and visual
direction, subject to native-grid production. The v02 concept files remain
unchanged. v03 adds a reproducible, palette-constrained pixel-detail pass
over source-derived working layers; it is **not** evidence of independent
from-scratch pixel-by-pixel scene reconstruction or selected game art.

## v06 — native-resolution material paintover, final-art review candidates

Nate authorized production of final art from the v05 design masters. The
first separate native-grid candidate pass is now available:

1. [v05 approved design versus v06 painted candidate: **native 1× and exact 4×**](b01_v06_1x_4x_production_review_sheet.png)
2. [v06 at **equal 4×** beside selected Chapter 2 art](b01_v06_chapter2_native_quality_compare_4x.png)

The reproducible script [`native_material_rebuild_v06.py`](native_material_rebuild_v06.py)
performs scene-specific native-grid editing: reconstructs connected leaf
clusters, small bark grooves, stone marks and flower centers through
separate botanical/bark/pavement/blossom material masks, cleans isolated
pixels, and reinforces the two squirrel silhouettes. No geometry or story
props were intentionally added. Both remain exactly **314×206 opaque RGB**,
**64 colors**, with **1256×824** pixel-exact nearest-neighbor previews.

| Candidate | SHA-256 native | Edited pixels from v05 | Exact 4× |
| --- | --- | ---: | --- |
| Park Edge v06 | `284b0f5d561034467bf3e29fbfa4e61d1c0ff8a61db6a0a8306dc9db23aef207` | 5,778 (8.93%) | PASS |
| Secluded Shrubs v06 | `cb66f44d1d7d920b189d553539a6f0bad2727050cb15c94be2a6b9f04c242399` | 6,584 (10.18%) | PASS |

**Truthful authorship boundary:** This is material-aware, pixel-by-pixel
native-resolution paintover of the **source-derived v05 base**. It is not an
independent whole-scene redraw; percent-changed pixels are documentary,
not a proxy for artistic quality. The native-production craft/selection gate
remains open pending side-by-side owner review and, if needed, more extensive
structural native rebuilding. **Do not silently select or register these.**

## Owner ruling — v05 design APPROVED

Nate's ruling on the Chapter 2-only v05 comparison: **"Much better for
design let’s go with it."** The **composition, color direction and level of
botanical detail shown by both v05 concepts are approved design masters** for
the next production pass. Retain the exact v05 PNGs and their SHA-256 values;
do not regenerate the creative layout or revert to the simpler v03/v04 look.

This is **design approval, not asset selection**. v05 remains a source-derived
314×206 concept and requires genuinely authored native-grid construction,
pixel-cluster cleanup and a final 1×/4× side-by-side comparison with selected
Chapter 2 art. Neither image may be registered, added to `assets/selected`,
integrated or merged on the strength of design approval alone. See
[`NATIVE_RECONSTRUCTION_BRIEF.md`](NATIVE_RECONSTRUCTION_BRIEF.md).

## v05 detail concept — Chapter 2 is the only style benchmark

After Nate's further art-direction feedback, earlier v03/v04 foliage and
material detail were still insufficient. Chapter 4 was specifically
**removed** from visual style comparison because its scene art is not a
trusted style reference. Current review sheets:

1. [**v05 vs approved Chapter 2 at exact equal 4×**](b01_v05_chapter2_only_style_compare_4x.png):
   Park Edge versus Spore Garden, Secluded Shrubs versus Moving Forest,
   and two more approved Chapter 2 master scenes.
2. [**v04 versus v05: native 1× and exact 4×**](b01_v05_1x_4x_comparison_review_sheet.png).

v05 uses high-resolution *image-edited* detail source concepts whose
composition is based on previously approved B01 layouts and whose visual
style references are only selected Chapter 2 Spore Garden and Moving
Forest. The detailed new sources retain no people, signs or structures,
and keep the B-only wire and two squirrels. Each 1548×1016 source was
resampled once to 314×206 with Lanczos and constrained to 64 colors
**solely to evaluate whether finer source detail survives at the game
resolution**. The 1256×824 previews are exact nearest-neighbor enlargements
of those 314×206 concepts. The source-derived downscale is **not** native
authoring, and these must not be registered as selected assets.

| Concept | 314×206 RGB SHA-256 | Colors | Saturation | Pixel transitions |
| --- | --- | ---: | ---: | ---: |
| Park Edge v05 | `9fa2120b184ebf367359ff71dba73e777e34bdeecc461ac134163ce97b32efba` | 64 | .405 | .683 |
| Secluded Shrubs v05 | `57bd6b19119ec3d1e1a3c9b7fd477266cce74c564a21be5350bae8bf7599cbb6` | 64 | .454 | .764 |
| Spore Garden (approved Ch2) | selected reference unchanged | 64 | .328 | .614 |
| Moving Forest (approved Ch2) | selected reference unchanged | 64 | .322 | .608 |

The differences partly reflect open sky versus greenhouse enclosure. The
larger v05 transition density is not automatically better: some fine edge
activity still comes from source resampling and needs deliberate cluster
cleanup. This is **visual-direction progress only**, not a passed craft gate.

High-resolution design-source identities (created by built-in image
editing in this work session; originals are not added to the PR):

- Park Edge source `generated_images/exec-e3adb776-81a5-43bf-8046-7685625b1db1.png`
  (1548×1016; SHA-256 `7394dff39d09b840283ec24df60f5df752c7ee8f1a0db8fac77376ec32ef06ce`).
- Secluded Shrubs source `generated_images/exec-4a6e5a96-4fed-4a41-865e-b2be8254a116.png`
  (1548×1016; SHA-256 `faa11c07f3887dab6ca214099cb18d4fe297d71f6e9d3a77fdbfb15327f54dc9`).

**Next:** native-grid reconstruction from the v05 composition/detail guide,
specifically hand-rebuilt leaves, small branches, bark contours, pavement
materials, and plot-critical B cable/squirrel silhouettes. Preserve earlier
source concepts, do not erase provenance, and seek Nate's visual selection
before registration.

## v04 style correction trial — cross-chapter quality gate OPEN

Nate correctly flagged that v03 is too brightly colored and chunky relative
to the previously selected Chapter 2–4 scenes. Review **both** sheets before
selecting artwork:

1. [v03 vs v04, exact 1× and 4× candidate views](b01_v04_1x_4x_comparison_review_sheet.png)
2. [**Equal-scale 4× comparison with approved Chapter 2, 3 and 4 scenes**](b01_v04_cross_chapter_style_compare_4x.png)

v04 applies a restrained desaturation to sky/botanical color ramps and
reintroduces fine native-resolution texture **only** inside vegetation/bark.
The pavement, sky, clouds and pale wall deliberately avoid diffusion noise.
See [`style_tune_native_review_v04.py`](style_tune_native_review_v04.py),
the preserved `*_floyd_working_v04_314x206.png` working files and the untouched
v03 reference files. This is a reproducible style experiment on
**source-derived imagery**, not independent authored production art.

| Scene | v03 saturation | v04 saturation | v03 pixel transitions | v04 pixel transitions | Native v04 SHA-256 |
| --- | ---: | ---: | ---: | ---: | --- |
| Park Edge | .458 | .412 | .403 | .501 | `55b2bdbac9e905b70c6233d4a433c0805979f66cef9e50a56d7fd76fec4a98ff` |
| Secluded Shrubs | .531 | .482 | .440 | .532 | `0823f288a642244482886efb65edfcc0183ca7963827602c0e2583ed9191ec56` |
| Ch2 Spore Garden (approved benchmark) | .328 | — | .614 | — | selected asset unchanged |
| Ch2 Moving Forest (approved benchmark) | .322 | — | .608 | — | selected asset unchanged |

Saturation is mean RGB HSV-style channel spread divided by peak channel;
transition density is the mean fraction of differing adjacent RGB pixels,
horizontally and vertically. These are diagnostic guides, **not** minimum
numeric style targets: source scene composition (e.g. blue sky versus glass
ceiling) differs. All v04 natives are **314×206 RGB**, with 1256×824
pixel-exact nearest-neighbor 4× previews. v04 uses 72 colors on Park Edge
and 71 on Secluded Shrubs; neither changes story staging or reuse mapping.

**Ruling:** v04 is directionally closer and merits owner visual comparison,
but the Chapter 2 craft gate **still has not passed**. Dithering itself is not
native-shape authorship. Future production must improve deliberate leaf shape,
contours, masonry and depth with independently rendered pixel clusters rather
than optimizing for a transition statistic. Do not select/register either
v03 or v04 merely on this numerical comparison.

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
