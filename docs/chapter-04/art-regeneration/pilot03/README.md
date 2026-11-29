# Chapter 4 paired pilot v03 — Service Passage porter scale correction

**UNSELECTED CONCEPT REVIEW. NOT AN INDEPENDENTLY AUTHORED PIXEL MASTER.**

Nate identified the size of the non-player character as wrong relative to the
Service Passage doorway. The v02 porter stood nearer to the viewer than the
`STAFF` doorway but was still very short beside it. The corrective edit enlarges
the porter while retaining the chair/dolly's approximate original dimensions,
position, and useful aisle placement.

## Review first

- [Identical-area, exact-4× doorway and porter comparison: v02 → v03](porter_doorway_scale_exact4x_details.png)
- [Whole-scene 1× comparisons and corrected 4× review](porter_scale_v02_vs_v03_review.png)
- [Corrected conditional action, 314×206 at 1×](service_passage_action_scale_corrected_v03_1x.png)
- [Corrected conditional action, exact 4× nearest](service_passage_action_scale_corrected_v03_exact4x.png)

## Perspective and action checks

| Element | v02 issue | v03 response / remaining gate |
| --- | --- | --- |
| Porter | The character was much too short beside the nearby `STAFF` door for a person standing closer to camera. | Hat is raised; legs, torso, and arms are proportionally taller, with boots retained on the same aisle plane. The figure reads at roughly four-fifths of the door height in this concept. Confirm in native-grid polish. |
| Upholstered chair / dolly | Chair was already fairly believable relative to the architecture. | Chair/dolly position and comparable size are retained. It is a full-size transport prop, not miniature. |
| `STAFF` door and perspective | Door gives a useful fixed scale anchor. | Rechecked the edit at 1× and exactly 4× using identical-area side-by-side crops. |
| Architectural registration | Image-generation editing can introduce subtle environmental differences. | **Not production-registered.** The conditional porter/chair layer must be independently aligned to the reusable empty master at 314×206. |

## What these files are

An image-generated 1548×1016 source was edited for human scale. For diagnostic
review, it was nearest-sampled down to 314×206, with a nondithered 64-color
limit. Its 1256×824 review is an exact 4× nearest-neighbor enlargement. All
review images are opaque RGB. The process is deliberately repeatable via
`python3 build_scale_review.py` (requires Pillow and ImageMagick).

This processing can improve visible crispness; it **cannot substitute for
independent native 314×206 pixel authorship** or guarantee that differences
outside the porter are pixel-perfect. No image in this folder is selected,
registered, or incorporated into the game. The approved Chapter 4 masters,
story files, state registry and game are unchanged.

The source `service_passage_action_scale_corrected_source_v03.png` has SHA-256:
`9c5cd4859ed6cd69968ce697359c1a3ec6fb6307dfadfc88af1b648bcafe89ea`.

This folder builds on [pilot02](../pilot02/README.md). Chapter 2 selected pixel
art is the craft reference, while approved and continually evolving Chapter 5
art is an equal design reference. The sheet displays the last pinned Chapter 5
B08 reference; newer concurrent Chapter 5 work should be checked before any
future Chapter 4 selection.

## Next gate

Ask Nate whether the porter finally reads at the proper size next to the door.
If approved, carry the corrected size into a deliberately drawn native-grid
conditional layer, pixel-register it against the reusable empty Service
Passage, and do not promote either action or base artwork without signoff.
