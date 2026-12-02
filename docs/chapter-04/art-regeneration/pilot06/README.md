# Chapter 4 Restroom v04 — muted-palette response

**REVIEW CONCEPT ONLY. RESTROOM LAYOUT ACCEPTED; FINAL NATIVE-PIXEL ART NOT SELECTED.**

Nate's feedback on the [Restroom empty-master v03](../pilot05/README.md):
"colors a little too saturated, but otherwise good." The room geometry is
therefore locked for subsequent conditional-state work: left three-sink bank,
long mirror, overhead ducting, two stall doors, exposed right toilet, floor
grid, sign and service fittings.

## Review first

- [v03/v04 at 1× beside selected Chapter 2 and approved Chapter 5 B10, plus full exact-4× v04](restroom_v03_vs_muted_v04_ch2_ch5_1x_4x.png)
- [v04 muted 314×206 main-scene preview](restroom_empty_approved_layout_muted_v04_1x.png)
- [v04 exact 1256×824 nearest-neighbor preview](restroom_empty_approved_layout_muted_v04_exact4x.png)

## What changed

After a color-only ImageGen exploration, the review output was produced with a
**deterministic 85% saturation grade** of the accepted v03 40-color image using
ImageMagick's color-only `-modulate 100,85,100`. This method was chosen because
the generative color study, while visually plausible, introduced minor fixture
edge shifts. The final v04 avoids those changes entirely.

- Teal/green stall and cabinet paint is slightly grayer; the bright gold is now
  more muted antique brass, with subdued burgundy and oxidized orange accents.
- No fixtures, walls, floors, cracks, silhouettes, signs, text or narrative
  states were moved, removed, redrawn or inserted.
- Every v03 palette RGB triplet is consistently mapped to exactly one v04 RGB
  triplet: **all positions remain identical**, with no spatial resampling.
- Main scene remains **314×206 opaque RGB with at most 40 colors**. The 4×
  sheet is exact 1256×824 nearest-neighbor. No dithering, blur or alpha.
- It remains a **source-derived pixel-color proxy**. The technically crisp
  display is not evidence of independent native-grid art authorship.

Regenerate with `python3 build_restroom_palette_review.py`. The build verifies
the one-to-one palette mapping and exact 4× replication.

## Next production task

The empty room's **layout and color direction** are now the working reference
for separate water-leak, containment, flooding and crane/stall-lifting states.
Those existing approved B2-18 images have not been touched; any new versions
must be aligned to this exact empty scene, with characters/effects in conditional
layers where practicable. The plumber and other figures must not be permanently
baked into the reusable base. Independent native-grid pixel craftsmanship and
an explicit final selection decision are still required before any canonical
asset replacement or game integration.

Reference policy continues to use selected Chapter 2 pixel craftsmanship and
the latest owner-approved Chapter 5 design (pinned B10 in pilot05). Chapter 5
art development proceeds concurrently and should be refreshed at each new
batch. The Storyboard draft PR is review-only; selected Chapter 4 images,
story, registry, private game, merge and publication are all unchanged.
