# E10 — Motion simulator chamber

One wide view from the maintenance walkway: the empty silver, cream and teal monorail rests on a hydraulic platform inside the industrial simulation room. No wheels or tracks. Cabinet cables and a fixed exit arrow/staircase connect the room to the next destination.

| State | Native | Game-scale |
|---|---|---|
| Leaning / active | [314×206](E10b_chamber_leaning_v01_314x206.png) | [4×](E10b_chamber_leaning_v01_4x.png) |
| Level / stopped | [314×206](E10a_chamber_level_v01_314x206.png) | [4×](E10a_chamber_level_v01_4x.png) |

[Comparison](E10_chamber_review_1x.png) · [QA receipt](CH7_E10_CHAMBER_RECEIPT.json)

The original level and leaning source images had been generated and saved before the previous chat stalled. Both originals are preserved verbatim. The native build uses a shared 90-color palette, two-stage resampling without dithering, and a localized mask covering the vehicle and moving linkages. 39,219 pixels outside this mask are identical, including fixed stair and room details. The binary-alpha state overlay reconstructs the leaning frame exactly. Both 4× previews are exact nearest-neighbor expansions.

Use **level** only when `ch7_mono_motion_stopped` is true; otherwise **leaning**, matching the compact chamber text. The platform inspection, pressure-damage details and exit choice do not require more camera views. The small blank base plaque is not meant to reproduce the folded inspection text at main-scene scale. Viewpoint, lever positions and cabinet grouping are artistic interpretations. No runtime binding, narrative change, or selection; pending owner review.
