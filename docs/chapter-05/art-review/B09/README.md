# Out of Order / Chapter 5 / B09 — return cabinet, park junction, gate death

**Status: B09 v01 visual review candidates — NOT YET OWNER APPROVED.** These are
new studies, prepared against the Chapter 5 narrative branch
`story/ch5-later-section-assembly-20261127` (`c8c4e0f`). They have not been
selected in the canonical art registry, merged, published, or integrated into
the game. Do not interpret the approved status of B08 as approval of B09.

## Review first

1. [Both main scenes at native 1× beside approved B08 and selected Chapter 2](b09_native_vs_b08_ch2.png).
2. [Gate aftermath against approved B08 and selected Chapter 4 fatalities](b09_death_vignette_vs_approved.png).
3. [Property Return station / native 1× and exact 4×](property_return_v01_1x_4x_review.png).
4. [Three-way park junction / native 1× and exact 4×](later_park_paths_v01_1x_4x_review.png).
5. [Closed to the Public / death vignette / native 1× and exact 4×](closed_to_public_vignette_v01_1x_4x_review.png).

## Scene-to-narrative mapping

| Active native file | Canonical key | Scene requirements |
| --- | --- | --- |
| `property_return_design_v01_314x206.png` | `scenes:security_park/property_return_station` | `ch5_property_station`: unattended property return cabinet, broad pneumatic delivery pipe carried by concrete supports, small ticket feed, screen and closed large delivery hatch. Neutral to the player's item state, with no loose returned property or person visible. |
| `later_park_paths_design_v01_314x206.png` | `scenes:security_park/later_park_paths` | `later_park_arrival`: a readable three-way path junction. Left: building with two doors and a drinking fountain. Center: lawn, refreshment kiosk and small secondary building. Right: utility-cable verge and low service depot. Calm before hazards; no active foam or rising barrier. |
| `closed_to_public_vignette_design_v01_314x206.png` | `deathScreens:security_park/closed_to_the_public` | `ch5_gate_fatal_closed_to_the_public`: one compact aftermath vignette for the internal-gate failure, showing the gate invitingly reopened with green status lights and abandoned clothing at the post. No visible person, injury or gore; not a second wide gate landscape. |

## Art direction and comparison notes

B09 main scenes continue the 32-color outdoor park palette and medium native-size
detail, with readable silhouettes at 314×206. Compared with the approved B08 and
selected Chapter 2 references, these initial park concepts are somewhat brighter
and foliage-textured; this is a **review question**, not a silently accepted
chapter-wide style change. The death image intentionally uses a close aftermath
still-life composition, cross-checked against selected Chapter 4 `pressed_and_steamed`
and `folded_for_convenience`, and the approved B08 `nothing_to_hide` vignette.

## Technical/provenance gate

- All three active game-size candidates are **314×206, opaque RGB, 32 colors**.
- Each exact 4× preview is **1256×824** and is byte-for-byte 4× nearest-neighbor.
- ImageGen created the source compositions; `prepare_review.py` point-sampled and
  quantized each to the native grid without added dithering. This is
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

**Next action:** Nate's review/approval or requested changes. Do not canonically
select, merge, or integrate these assets on the strength of this sheet.
