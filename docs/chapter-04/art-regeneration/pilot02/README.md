# Chapter 4 paired pilot v02 — sharpness / pixel-cluster response

**UNSELECTED SOURCE-DERIVED STYLE EXPERIMENT. NOT A NATIVE-GRID PRODUCTION MASTER.**

Nate's review of [pilot v01](../pilot01/README.md): the architecture and action
are better, but the images look slightly blurry at exact 4×. This batch isolates
and addresses that complaint for the Lobby, reusable Service Passage and
conditional porter/chair action.

## Start here

- [Three-row native 1× comparison, v01 → v02 → Chapter 2 → approved Chapter 5](pilot02_v01_v02_ch2_ch5_overview.png)
- [Lobby: 1× and full exact-4× sheet](lobby_v02_1x_4x_comparison.png)
- [Service Passage base: 1× and full exact-4× sheet](service_passage_v02_1x_4x_comparison.png)
- [Service Passage chair action: 1× and full exact-4× sheet](service_passage_action_v02_1x_4x_comparison.png)

## Cause and what actually changed

V01's 1548×1016 generated concept art was reduced to 314×206 using **Lanczos**.
Nearest-neighbor enlargement back to 1256×824 was mathematically exact, but
could only magnify the antialiasing already introduced in the 1× preview.

For v02, new image-generation style studies explicitly target larger connected
low-resolution color clusters, simpler surface shading, fewer micro-details
and hard-edged architectural shapes. Composition anchors remain: Lobby's pair
of restroom doors, auction podium, carpet and flowers; Passage's stairs,
staff/boiler doors, pipes and usable transport lane; chair action as a separate
temporary state only.

To diagnose visual clarity at native display size, the 1548×1016 v02 sources
were **nearest-sampled to 314×206, then reduced without dithering to at most
64 colors**. Exact-4× review files were enlarged with nearest-neighbor from
those 1× images. All review previews are opaque RGB.

This gives a noticeably cleaner display than v01 without large blurry areas,
but remains an image-generated, mechanically processed **concept proxy**. The
mere presence of 64 colors or crisp scaling **does not establish native-pixel
authorship**. No candidate passes the production craft gate without a deliberate
314×206 redraw, inspected connected clusters, and explicit owner approval.

## Art-direction notes

| Scene | Better in v02 | Remaining concern |
| --- | --- | --- |
| Lobby | Restroom pictograms, podium, carpet and walls have cleaner outlines | Left hotel plaque has lost lettering; use a legible crest/pictogram or a deliberately authored readable sign. More depth could still be considered. |
| Passage base | Hallway's pipes, grilles, floor and doors read crisply with restrained material detail | Right boiler door continues to dominate; judge against story reuse. |
| Passage chair action | Porter, dolly and regular-sized chair now read as distinct, proportionate forms | The actor state is a full-image concept; matching architecture to the base needs pixel-exact native construction before being used as a variant. |

## References, provenance and non-mutation

- Chapter 4 original scene masters remain **unchanged** at
  `assets/selected/art/scenes/grand_bellevue/`.
- Chapter 2 selected `conveniences_bureau`, `lower_irrigation`, and
  `concourse_crash` remain the pixel-craft reference.
- Chapter 5 **approved B08** at `532aa4d` is an equal visual design reference,
  specifically its lower-noise native-size internal gate and bin designs. It
  is itself source-derived review art, not authenticated native-grid production.
  Refresh Chapter 5 approvals before the next batch; current Chapter 5 work is
  concurrent with this PR.
- Only new `docs/chapter-04/art-regeneration/pilot02/` files have been added.
  There are no narrative, canonical art, state registry, game, merge, or
  publication changes.

### V02 source SHA-256

| Source | SHA-256 |
| --- | --- |
| `lobby_pixel_style_source_v02.png` | `99f57316a28db9f203c956098492d959fce30a209dfed39ca42a54b6246784c1` |
| `service_passage_pixel_style_source_v02.png` | `1b935b6cbd6fb9512a18bf30c1dc4cc030704d1630f364ee7840549c023d3691` |
| `service_passage_action_pixel_style_source_v02.png` | `67ee1c28ed594f9d090863e30aaf5f22a38787132fd53a5efddd8805f27cf680` |

Run `python3 build_v02_review.py` from this folder to regenerate all 1×,
exact-4× and comparison-sheet files with Pillow and ImageMagick installed.

## Next gate

Request Nate's judgment on the **sharpness/style direction**, separately from
composition and final-art approval. If accepted, continue to native 314×206
craftsmanship and clean up signage, material clusters and the conditional
porter/chair integration. **Do not replace approved masters or register these
proxy images.** Restroom is the next pilot scene after this pair.
