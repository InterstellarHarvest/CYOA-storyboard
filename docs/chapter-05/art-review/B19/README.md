# Out of Order / Chapter 5 / B19 — below the test yard and the cordon lawn

**Status: Nate visually approved B19 intrusion underside V01 and cordon lawn V04 on 2026-11-29.**
B18 walkway V02 and intrusion-yard V01 were visually approved on 2026-11-29
and remain on their own unmerged draft PR. This branch is independent.

## Native-grid review

1. [B19 current V04 scenes vs approved B18 yard, B18 walkway, B09 return and B03 pond, all true native 314×206](b19_v04_vs_approved_ch5_true_native.png).
2. [Test-platform underside V01 — native 1× and exact 4×](intrusion_underside_v01_native_and_4x_review.png).
3. [Automated cordon lawn V04 — native 1× and exact 4×](cordon_lawn_v04_native_and_4x_review.png).
4. [Reel-only comparison: V03 flat spool vs V04 restored winding and hub, native pixels at 8×](b19_reel_detail_v03_vs_v04_8x.png).
5. [Cordon lawn V01 → rejected V02 → revised V03, next to approved Ch5 foliage](b19_lawn_texture_correction_true_native.png).

## Story and visual content

| Active native candidate | Story scene key | What it shows |
| --- | --- | --- |
| [`intrusion_underside_design_v01_314x206.png`](intrusion_underside_design_v01_314x206.png) | `security_park/intrusion_underside` | Low crouched view beneath the same test yard from B18: heavy timber board gaps above, wooden test mannequin feet moving on its small platform overhead, steel cross-beams, a **low hatch ringed with white security foam**, and a distinct **open service gap** toward an outdoor path. The sealed hatch and open gap are two different navigable choices. |
| [`cordon_lawn_design_v04_314x206.png`](cordon_lawn_design_v04_314x206.png) | `security_park/cordon_lawn` | An ordinary small hedged municipal lawn with stone statue, plinth, drinking fountain, gravel path, three security floodlights and a squat **yellow four-wheeled automated tape cart**. Its reel has visible dark winding grooves, contrasting side flange, central hub and mounting brackets; it lays a loose yellow/black caution loop around an empty patch of grass. A red beacon and push handle remain readable. The statue, cart and tape afford the story's three approaches. |

The two new scenes are deliberately unlike the two B18 scenes in viewpoint,
geometry and activity. The underside is a dark below-deck maintenance view;
the cordon is a small bright open lawn with conspicuous moving equipment.
Neither background depicts the protagonist or an invented NPC.

## Pixel-grid, palette and correction history

- Opaque RGB, **314×206 native** and **exact 1256×824 nearest-neighbor 4×**.
- **24 distinct approved Chapter 5 RGB colors** in underside V01; **25** in
  cordon V04. Reference swatches are sampled from approved B03/B07/B09. The
  cart beacon retains approved B10 red swatches so it is not desaturated by
  the primarily green palette. No computational spatial dithering.
- Source-derived design candidates from larger ImageGen compositions, with
  conservative native-grid near-tone cleanup. **Not independently
  hand-authored native-grid masters.**
- Cordon **V01** had excessive gravel speckling. **V02** made the ground
  cleaner but flattened the leaf silhouettes too much; it is rejected. The
  **V03** preserved the approved natural branching/irregular leaves while
  simplifying the grass-circle and foreground pavement texture. Nate liked
  the rest of B19 but noted that the caution reel lost mechanical definition.
  The active **V04** restores strong dark winding lines, the spindle hub and
  mounting details **without restoring ground speckling or changing the
  established foliage**. V01–V03 remain available for audit, not as active
  candidates.
- `prepare_review.py` is a reproducible, non-overwriting proof builder.
  It needs the existing approved B03/B07/B09/B10 reference directories plus
  the B18 design-review directory supplied with its arguments.

## Integration boundary

Standing approval covers uploading **art-review branches** only. B19 has
visual design approval but no integration authorization. Do not merge this PR,
select or register in
`story/artwork.draft.json`, publish, or modify the private game. Fatality
screens remain independent aftermath vignettes at their native presentation
size, not 4× art; portrait conversation backdrops remain more detailed
**564×278** assets. All previous approved art remains untouched.
