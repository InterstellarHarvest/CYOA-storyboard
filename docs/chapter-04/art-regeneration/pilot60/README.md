# Chapter 4 / Pilot 60 — Boiler pair native-finish acceptance gate

> **Post-review owner decision:** Nate subsequently answered **“Yes”** to
> accepting the exact two P59 images as *final visual production artwork*.
> This supersedes the open signoff question recorded below. See
> [`../BOILER_PAIR_FINAL_ART_SIGNOFF_20261130.md`](../BOILER_PAIR_FINAL_ART_SIGNOFF_20261130.md).
> Canonical integration is still **not** authorized.

**No new image regeneration or pixel painting in Pilot 60.** The purpose of
this checkpoint is to inspect the *approved working bases* after Pilots 58–59,
validate them against the actual Chapter 4 story/state contract, and establish
whether more automatic edits would improve them before requesting the owner's
eyes. No selected or game asset is changed.

## Confirmed story reuse contract

The Chapter 4 narrative in `story/chapters/chapter-04.wip.json` has **120
nodes**, including exactly **two Boiler Access** and **five Boiler Room** nodes:

| Main scene | Story nodes | Why the current baked-in subject is appropriate |
| --- | --- | --- |
| Boiler Access (`grand_bellevue/boiler_access`) | `hotel_collection_slip_unnoticed`, `hotel_collection_slip_spotted` | Both beats stage the two porters and tagged Lot 31 chair in the service doorway; one is narrative, one is porter dialogue. Neither requires an empty doorway or an additional actor swap. |
| Boiler Room (`grand_bellevue/boiler_room`) | `hotel_boiler_pressure_intro`, `hotel_boiler_pressure_relieved`, `hotel_boiler_dispute_hold`, `hotel_boiler_staff_access`, `fatal_boiler_pressed_and_steamed` | Four nodes have the engineer speaking, and the fatal text says the engineer inspects the result. His small stationary presence is consistent across all five. Fatal imagery uses separate `grand_bellevue/pressed_and_steamed` ending art, not a replacement main-scene state. |

Therefore **no conditional base-image variant is needed for these seven
nodes**. This conclusion does not apply to Service Passage's porter/chair
conditional state or other Chapter 4 locations with changing characters and
water/prop states.

## Native-grid and visual review

- **Pilot 59 Access:** 314×206 opaque RGB, 48 colors. The porters' hands meet
  the chair's lower rail; the chair remains in the left doorway, the `31` tag
  is readable at native 1×, and the wood feet/porter boots remain grounded.
- **Pilot 59 Room:** 314×206 opaque RGB, 48 colors. The barred grille stays
  quiet; chain links connect to both door anchors and center padlock; the lone
  right-side engineer's boots remain planted. The left pressure gauge retains
  its red sector, wheel, green boilers, railing and floor trench.
- **Compared against:** owner-accepted Pilot 30/31 directions, selected
  Chapter 2 `lower_irrigation`, and approved Chapter 5 B10.
- **Exact 4×:** Both Pilot 59 review images match their nearest-neighbor
  1256×824 companions pixel-for-pixel. Selected Boiler master SHA-256 values
  and registry references still point at the *old* canonical selected art.
- **Plaque limitation:** the engine-room narrative explicitly identifies the
  secured door as **ENGINEERS' LAVATORY**. That complete wording cannot be
  legibly printed at the tiny main-scene plaque scale. Keep it a narratively
  identified sign; do **not** cram microtext, add invented signage, or change
  a story scene to compensate without a separate brief.

### Acceptance board

`boiler_pair_native_finish_readiness_1x_detail_board.png` displays both
working bases at **true native 1×**, Chapter 2/5 references, and native-pixel
nearest-enlarged crops of the porter grip, chair feet, chain/lock and engineer.
The crop zooms are explicitly labeled 4×/5×/7×; the independent full-frame
exact-4× proof files remain in `pilot59/`.

The close-ups show no obvious disconnected hand, boot, chain anchor or chair
leg requiring a risky automatic silhouette repair. Consequently, this audit
does **not** introduce another unapproved source regeneration or arbitrary
pixel paintover. Further visual changes should be deliberate *manual* pixel
art decisions after looking at the board, not an automatic color-smoothing
pass.

## Reproducibility

```sh
python docs/chapter-04/art-regeneration/pilot60/audit_boiler_pair_native_gate.py
```

The script validates the exact two/five-node reuse sets, relevant dialogue
and fatal-art linkage, 120-node story count, registry paths/status, SHA-256
locks of original selected Boiler images, Pilot 59's opaque 48c native PNGs,
and exact nearest 4×. It creates a machine-readable
`boiler_pair_native_gate_receipt.json` and the visual board, but **no art**.

## Signoff boundary

Pilot 57/58 Room and Pilot 56/58 Access remain the *approved working
directions*, extended by 120 color-cluster corrections in Pilot 59. Those
technical improvements do **not** establish independent full-image native-grid
authorship or final production acceptance.

The next meaningful gate is Nate's **eyes on the native 1×/4× candidates**:
either explicitly accept a source-derived, selectively native-touched final
master as visually production-ready, or request specific anatomical/material
repainting before final art signoff. This requires an explicit per-scene
decision; no silent selection, canonical replacement, story/registry changes,
private-game work, PR merge or publication is authorized by this checkpoint.
