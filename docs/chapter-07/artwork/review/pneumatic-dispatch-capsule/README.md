# Chapter 7 — F02–F04 Pneumatic Express review batch

Seven new main-scene frames, all pending owner visual review. Includes prior F01 exterior in combined contact sheet for convenience, without changing it or inferring approval.

[Combined review sheet, native 2×](CH7_F01_F04_REVIEW_2x.png) · [Source and QA receipt](CH7_F02_F04_RECEIPT.json)

| Frame | Actual 4× game-scale PNG | Narrative purpose |
|---|---|---|
| F02a | [Dispatch counter](F02a_dispatch_v01_4x.png) | 07.152/156/157: scale, four classification controls, clerk, capsule cradle. |
| F03a | [Capsule inspection](F03a_capsule_inspection_v01_4x.png) | 07.153: aluminum shell, two seals, hinged upper half, padded raised restraint and six vents. |
| F03b | [Loaded capsule](F03b_capsule_loaded_POV_v01_4x.png) | 07.158: player first-person with lowered restraint; only clothing and shoes visible. |
| F02b | [Returned to sender](F02b_returned_POV_v01_4x.png) | 07.165: same first-person loaded camera, same clerk leans over rim. |
| F04a | [Awaiting delivery](F04a_demo_awaiting_delivery_v01_4x.png) | 07.154 pre-bell status proof, not a new camera or physical arrival animation. |
| F04b | [Delivered, capsule closed](F04b_demo_delivered_closed_v01_4x.png) | 07.154 closed state after status changes. |
| F04c | [Opened demonstration capsule](F04c_demo_capsule_open_v01_4x.png) | 07.154 collection button; mannequin in business suit, clearly artificial detachable head beside feet, not a real body. |

## Continuity and typography

- F02/F03/F04 share one capsule model: rounded horizontal aluminum cylinder, two dark rubber rings near its ends, hinged upper half, teal/cream upholstery, padded cradle, six vent holes, amber acknowledgement button. Wide F02 and F03 close inspection are intentional camera changes; loading and return use first-person to avoid depicting protagonist's face.
- F02b return is a localized attendant patch on F03b, 6,315 changed native pixels, all other pixels exact. F04 closed pre-/post-bell differs only in status plaque (239 pixels). F04 opened capsule uses same receiving camera: capsule/lid region changes 17,920 native pixels, 46,764 pixels unchanged. Outside the explicit masks, backgrounds are identical. Open lid physically obscures status plaque; count, button, tube, upper title unchanged.
- Each final native is RGB 314×206, all seven previews exact nearest-neighbor 1256×824; 98–110 final colors. Shared family palettes avoid compounded source ramps. Small saturated button clusters preserved with a few controlled colors.
- Bold headers use a consistently thick display treatment; small labels use regular 3×5 or 5×7 fonts with single-pixel I/T stems, no pseudo-text. All readable words inspected. Display counter shows exact 00847. At wide scales the capsule plate shows CAPSULE rather than squeezing the full title into the tiny field. The small NOTICE plate stands for the full narrative instructions; long handling/collection notices remain in narrative. No text or gameplay changes.
- F04a awaiting is an optional pre-bell *status proof* with the same closed-capsule camera; no claim that actual arrival motion is implemented or that it needs a new scene. F04b is the delivered-closed master candidate; F04c is open state. Timing/restore behavior requires authorized integration later.
- P07 layered attendant portrait remains pending production; this batch is main-scene art only. Next batch starts P07 and F05 map, then F06 capsule interior states. No extra bespoke images for choice-card variants.

No approvals inferred. Historical artwork and register selected values unchanged; no narrative, runtime, canonical paths, merge or deployment.
