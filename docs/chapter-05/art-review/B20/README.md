# Out of Order / Chapter 5 / B20 — incident reception and Quiet Garden

**Status: B20 V01 incident reception and Quiet Garden designs approved by Nate
on 2026-11-29.** Approval covers the two pictured designs, not registration,
merge or publication.
The B19 intrusion underside V01 and cordon lawn V04 designs were approved on
2026-11-29. That review remains on its own unmerged draft PR; B20 is independent.

## Native-grid review

1. [B20 scenes beside approved B19 cordon, B18 yard, B09 return and B03 pond, all true native 314×206](b20_v01_vs_approved_ch5_true_native.png).
2. [Incident receiving bay V01 — native 1× and exact 4×](incident_reception_v01_native_and_4x_review.png).
3. [Quiet acoustic garden V01 — native 1× and exact 4×](quiet_garden_v01_native_and_4x_review.png).

## Story and visual content

| Active native candidate | Story scene keys | What it shows |
| --- | --- | --- |
| [`incident_reception_design_v01_314x206.png`](incident_reception_design_v01_314x206.png) | `security_park/incident_reception`, with adjacent `ch5_grounds_gravel_path` | A curved, readable gravel approach to an outdoor incident receiving bay: a receding row of hinged green containment hoods with metal support arms, clamp points, a horn speaker and amber signal, alongside a conspicuous **empty yellow-marked receiving rectangle**. The tape-laying cart is **not** permanently in this background, since the story also visits the bay without it. |
| [`quiet_garden_design_v01_314x206.png`](quiet_garden_design_v01_314x206.png) | `security_park/quiet_garden`, `garden_cross`, `garden_redirect`, `hedge_path` | Three distinct raised green-and-cream **listening horns**, each with its own **separate smaller speaker underneath**; one has an accessible adjustment handle. Crossing gravel paths, clipped lawn, a hedge-side route, flower beds and an old sign reading **QUIET GARDEN / ACOUSTIC SECURITY DEMONSTRATION** establish the navigational choices. |

These are empty setting backgrounds. They do not bake in the protagonist, a
tape cart, or extra NPCs. B20 uses a more mechanical oblique receiving-bay
composition and a calmer, symmetrical garden scene so their silhouettes and
readable interactions do not repeat B18–B19.

## Visual and technical guardrails

- True **314×206 opaque RGB** native pixels; review enlargement is exactly
  **1256×824** using nearest-neighbor, with no invented upscale detail.
- **24 colors from approved Chapter 5 B03/B07/B09 references**, exact palettes
  for both scenes; no computational spatial dithering.
- Natural tree limbs supporting irregular leaf groups, controlled lawn/stone
  texture, distinguishable gravel path edges and hard-silhouette machinery.
  The native comparison is the intended density/color checkpoint, especially
  against B03's pond, B09's return tiles/foliage and B19's cordon lawn.
- Source-derived candidates from larger ImageGen compositions, downsampled,
  palette-matched and conservatively cleaned. **These are not independently
  hand-authored native-grid masters.** Original source images are retained
  here for audit and corrections.
- `prepare_review.py` deterministically recreates the native, exact 4× and
  proof images without overwriting already-created files. It reads separately
  supplied B03/B07/B09/B18/B19 reference directories.

## Integration boundary

Nate's standing upload approval covers **review branches** and the B20 V01
designs have received visual approval. Keep the PR **draft and unmerged**; do not select
or register new art in `story/artwork.draft.json`, publish it, or change the
private game. All approved Chapter 5 scenes stay untouched. Fatality scenes
remain distinct aftermath vignettes at their normal/native display size;
more-detailed portrait conversation backgrounds are separately **564×278**.
