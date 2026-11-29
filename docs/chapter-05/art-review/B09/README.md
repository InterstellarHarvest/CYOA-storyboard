# Out of Order / Chapter 5 / B09 — return cabinet, park junction, gate death

**Status: Nate approved all three B09 v02 visual designs on 2026-11-29**
("all good. lets continue"), following the targeted pavement/foliage and
clothing-color revisions. These are source-derived design approvals, not a
native-grid hand-authoring or canonical-selection sign-off. They were prepared
against the Chapter 5 narrative branch
`story/ch5-later-section-assembly-20261127` (`c8c4e0f`). They have not been
selected in the canonical art registry, merged, published, or integrated into
the game. Do not interpret the approved status of B08 as approval of B09.

## Review first

1. [B09 v01 → v02, three pairs at true native 1×](b09_v01_v02_before_after_native.png).
2. [Both revised main scenes beside **approved B05 Park Map/Lake Landing**, approved B08, and selected Chapter 2](b09_v02_native_vs_approved_ch5_ch2.png).
3. [Revised gate aftermath beside approved B08 and selected Chapter 4 fatalities](b09_v02_death_vs_approved.png).
4. [Property Return station v02 / native 1× and exact 4×](property_return_v02_1x_4x_review.png).
5. [Three-way park junction v02 / native 1× and exact 4×](later_park_paths_v02_1x_4x_review.png).
6. [Closed to the Public vignette v02 / native 1× and exact 4×](closed_to_public_vignette_v02_1x_4x_review.png).

Original v01 sources, candidates and sheets are retained as the revision record.

## Scene-to-narrative mapping

| Active native file | Canonical key | Scene requirements |
| --- | --- | --- |
| `property_return_design_v02_314x206.png` | `scenes:security_park/property_return_station` | `ch5_property_station`: unattended property return cabinet, broad pneumatic delivery pipe carried by concrete supports, small ticket feed, screen and closed large delivery hatch. Neutral to the player's item state, with no loose returned property or person visible. |
| `later_park_paths_design_v02_314x206.png` | `scenes:security_park/later_park_paths` | `later_park_arrival`: a readable three-way path junction. Left: building with two doors and a drinking fountain. Center: lawn, refreshment kiosk and small secondary building. Right: utility-cable verge and low service depot. Calm before hazards; no active foam or rising barrier. |
| `closed_to_public_vignette_design_v02_314x206.png` | `deathScreens:security_park/closed_to_the_public` | `ch5_gate_fatal_closed_to_the_public`: one compact aftermath vignette for the internal-gate failure, showing the gate invitingly reopened with green status lights and abandoned clothing at the post. No visible person, injury or gore; not a second wide gate landscape. |

## Art direction and comparison notes

Nate's v01 feedback: Property Return paving/plants and the junction looked **too
blurry and indistinct**; gate-clothing shadows had an odd green cast. The v02
sources were individually edited with approved **B05 Park Map and Lake Landing**
as the controlling paving/foliage references. This introduces sharply defined
gray slab seams and broad shadow clusters, distinct bright/dark foliage groups,
readable tree trunks and crisp object outlines. No scene geometry or narrative
state was intentionally changed. The death vignette's shirt is warm neutral
ivory, trousers slate/navy, coat ochre; the green gate remains green. The death
still-life is cross-checked against B08 and selected Chapter 4 fatalities.

## Technical/provenance gate

- All three active v02 game-size candidates are **314×206, opaque RGB, 40 colors**.
- Each exact 4× preview is **1256×824** and is byte-for-byte 4× nearest-neighbor.
- ImageGen created the original and edited v02 compositions; `prepare_review_v02.py`
  point-sampled and quantized each to the native grid without added dithering. This is
  source-derived artwork and not independent hand-drawn native-pixel craft.
- Source PNGs, native reductions, exact 4× upscales, and comparison sheets are
  retained for evaluation. No selected Chapter 0–4 or approved B08 bytes changed.

## Preserve asset-type separation

These three **314×206** canvases are main-scene or death-vignette art, not a
template for all images. **Portrait dialogue backgrounds** instead use
**564×278 opaque RGB** and need a more detailed, closer visual treatment.
Separate foreground portraits use **564×278 RGBA with 0/255 alpha**;
Focus A is **565×451**. Deaths stay aftermath **vignettes**, not full-room
duplicates. Compare each future type to its own selected/approved precedents.

**Next action:** preserve the approved v02 design bytes and proceed to B10.
Do not canonically select, merge, or integrate these assets on the strength of
this approval alone.
