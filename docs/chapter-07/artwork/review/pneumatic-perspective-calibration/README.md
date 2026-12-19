# Pneumatic Express — sign-plane alignment review

Owner pointed out that signs angled in perspective should not have horizontal text pasted over them. Audited all eight F01–F04 review frames. Five pending frames revised; three F04 frames are essentially front-facing and unchanged. Prior v01 assets/receipts, all historical approvals, narrative and runtime remain untouched.

- [Updated full eight-frame review sheet at 2×](CH7_F01_F04_REVIEW_ALIGNED_2x.png)
- [Before / after sign crops at exact 4×](CH7_PNEUMATIC_PLAQUE_ALIGNMENT_COMPARISON_4x.png)
- [Verification receipt](CH7_PLAQUE_ALIGNMENT_RECEIPT.json)

| Frame | Corrected 4× preview | Alignment |
|---|---|---|
| F01 | [Pneumatic Express](F01_pneumatic_exterior_v02_plaque_alignment_4x.png) | Marquee title and two-line slogan follow the shallow slope of the sign. |
| F02a | [Dispatch](F02a_dispatch_v02_plaque_alignment_4x.png) | Counter classification plaque and angled capsule casing plaque. Main overhead title was level. |
| F03a | [Capsule inspection](F03a_capsule_inspection_v02_plaque_alignment_4x.png) | Outer two-line plaque and lid NOTICE follow their own edges. |
| F03b | [Loaded capsule](F03b_capsule_loaded_POV_v02_plaque_alignment_4x.png) | Strongly angled NOTICE baseline. |
| F02b | [Returned to sender](F02b_returned_POV_v02_plaque_alignment_4x.png) | Same exact NOTICE correction as loaded POV. |
| F04a/b/c | Unchanged | Title, status, counter and capsule plaques are essentially frontal at native scale; no material correction necessary. |

Use manual native-pixel glyph placement along the physical baseline measured from plaque edges. Stepping intact glyphs prevents broken letter strokes, excessive weight and blurry interpolation; at five-pixel glyph sizes, full geometric rotation harms readability. The tiny tilted plaques are a pixel-art approximation, with upright intact glyphs on the angled baseline rather than an antialiased continuous transform. Check both native and exact 4× preview; labels must stay inside the physical sign and respect bolts, margins and occlusion. Do not over-rotate a nearly frontal sign. For larger curved or perspective signs, hand-hint the glyph shapes as appropriate.

All original ink pixel counts preserved. Changes limited to source/new lettering positions; no moved border, background, screw or palette change outside lettering. Exact 4× exports verified. Return/loaded state difference remains exactly 6,315 native pixels and equal to prior delta mask. No owner approval inferred; review branch only.

Next: P07 layered portrait, F05 route map, F06 journey states. Continue coherent larger batches.
