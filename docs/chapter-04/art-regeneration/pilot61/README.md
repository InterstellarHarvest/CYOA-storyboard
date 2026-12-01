# Pilot 61 — Restroom four-cable crane (unselected native-grid review)

2026-11-30. **Later owner decision: “All good. Keep going” approves v09 as the
working review direction, not final native-grid artwork.** This corrects
**only** the hoisted-stall study at the upper-right of the conditional
Restroom frame. Nate accepted the Pilot 06 muted empty layout and the Pilot
10 v08 contained/active/single-Eddie flood *working directions*, and agreed
that the Pilot 10 crane needed a clearer four-cable read. **None of the five
Restroom images has final native-grid art signoff.**

## Review artifacts

| Artifact | Purpose |
| --- | --- |
| `restroom_crane_four_cable_v09_1x.png` | 314×206 RGB candidate full frame, view at game size. |
| `restroom_crane_four_cable_v09_exact4x.png` | 1256×824 exact nearest-neighbor magnification. |
| `restroom_crane_four_cable_v09_ch2_1x_comparison.png` | P10 contained, prior crane, revised crane, selected Ch2 and approved Ch5 B10 at true 1×, plus complete prior/revised hoist crops at nearest 4×. |
| `restroom_crane_four_cable_v09_1x_exact4x_review.png` | Large 4× full-frame inspection with true 1× panels. |
| `restroom_crane_four_cable_v09_overlay_rgba.png` | Removable binary-alpha, native-grid crane layer; architecture and actors outside mask unchanged. |
| `build_restroom_four_cable_crane.py` | Repeatable source-hash-locked builder and pixel/color assertions. |

## Image construction and contract

- Kept the *existing unselected* P10 v08 **contained** frame as the base. Its
  plumbers, single Eddie, and all room architecture are retained. The revised
  rig, hatch, four separate cable runs, and lifted stall planes were painted
  directly at 1× coordinates as an alpha overlay, not resampled from a
  generated image. **The whole image is still a source-derived composite, not
  a claim of full manual native-grid rework or final production polish.**
- Changes vs P10 contained: **2,357 pixels**, actual half-open difference
  bounding box `(265,5,311,90)`, strictly inside the asserted action region
  `(260,0,313,97)` with inclusive maxima. The other **62,327** pixels
  retain the exact contained-frame RGB bytes.
- The four lines terminate at distinct attachment points `x=267,279,294,305`
  on a single cubicle. The rightmost enclosure edge stops at `x=306`, leaving
  clear wall/frame margin; its lower edge ends at `y=89`, above the fixed
  visible toilet. The service opening is temporary to this action state.
- Full-frame PNG is **opaque RGB**, **314×206**, with **57 colors**, all from
  P10 v08's already established palette. The 4× version is a lossless exact
  nearest-neighbor expansion. Overlay alpha contains only `0` or `255`.
- Rebuild: `python docs/chapter-04/art-regeneration/pilot61/build_restroom_four_cable_crane.py`

Candidate 1× SHA-256: `28292765913f2d3f8fbf7cf4a74e1ecffbc1bb55a74074819d579779286418e7`.
Overlay SHA-256: `d87d2925a187445155c8a4b0039fc2bdf8fbfb83e60f39bc22c2a8aaad6a0d28`.

## Decision needed / limitations

**Working direction accepted:** owner approved the v09 crane study for
continued review. No final native-grid production signoff was given. The
three other P10 conditional directions remain provisional, and actor
anatomy, flood contact and water-jet cleanup need more native-pixel
finishing. Pilot 62 begins a six-image, single-review batch.

No `assets/selected`, story JSON, registry, private game, or other canonical
artwork was edited. Do not integrate until each required state has separate
final-art approval and an explicit node/beat state-switch contract.
