> **Current review: [v02 lighter detail](v02/README.md)**, following owner feedback about pixelated detail. Original v01 package below is preserved. Neither family has visual approval.

# Chapter 7 — D03 rear-passenger taxi cabin

**Five candidates pending Nate's visual approval; one additional composition-QA frame.** Single fixed rear-bench camera,314×206 native and exactNN4×. [Key states at1×](D03_key_states_review_1x.png) · [Key states at2×](D03_key_states_review_2x.png) · [All six at1×](D03_all_states_review_1x.png) · [Receipt](CH7_D03_REAR_CABIN_RECEIPT.json)

| State | Role | Native | Exact4× | Delta vs master |
|---|---|---|---|---:|
| A — road, head forward | Candidate master | [314×206](D03a_taxi_head_forward_v01_314x206.png) | [4×](D03a_taxi_head_forward_v01_4x.png) |0|
| B — road, head faces passenger | Candidate | [314×206](D03b_taxi_head_rearward_v01_314x206.png) | [4×](D03b_taxi_head_rearward_v01_4x.png) |3517|
| C — repeating landmarks, head forward | Candidate | [314×206](D03c_loop_landmarks_forward_v01_314x206.png) | [4×](D03c_loop_landmarks_forward_v01_4x.png) |5329|
| D — landmarks and head faces passenger | **QA only** | [314×206](D03d_loop_landmarks_rearward_QA_v01_314x206.png) | [4×](D03d_loop_landmarks_rearward_QA_v01_4x.png) |8846|
| E — stopped, rear door open, head forward | Candidate | [314×206](D03e_arrival_door_open_forward_v01_314x206.png) | [4×](D03e_arrival_door_open_forward_v01_4x.png) |11388|
| F — stopped, rear door open, head faces passenger | Candidate | [314×206](D03f_arrival_door_open_rearward_v01_314x206.png) | [4×](D03f_arrival_door_open_rearward_v01_4x.png) |14905|

## Continuity

D02/P05 Model C and yellow/cream taxi govern identity and materials. Ordinary two front seats, conventional wheel, mechanical meter and street-directory drum, no other occupant or toilet. Head turns mechanically on short chrome neck while torso and both hands stay toward road. One fixed molded smile; no visible chest badge from this camera. Rear head plate remains engraved line clusters at main-scene scale.

Four explicit masks are pairwise disjoint: head, central windshield exterior, meter lever and extreme rear-right door. Their composition order is proven equivalent. All pixels outside the applicable masks remain identical to the master. Both hand silhouettes, front-seat backs, mirror, meter housing/directory drum and the closed **front-right** door remain fixed. Rear door opens at far-right, with cream inner panel, yellow/chrome outside edge and visible pavement aperture. The initial raw arrival draft had a teal inner rear-door face; corrected cream source is sampled only for the rear-door region, so raw changes to other door panels never propagate.

One fountain/flower-bed/DRIVE SAFELY window frame is reused for repeated passes, not a new randomly regenerated scene on each circuit. Courtesy-sign lettering is explicit native3×5. Gold/cream flowers, water, streets and building shapes use the96-color master palette. No new variant colors; foliage retains the master’s green material ramps. Low-contrast speckle on broad native interior materials is cleaned once before deriving every state; seams, controls and figure are protected. No dithering or interpolated export.

## Timing and limits

Departure speech uses rear-facing head then turns forward within the same node. Actual line-cue mapping remains future binding work; no new flags introduced. C is the repeating-landmark view after departure; D proves mask composition only and is not a new narrative state or selected asset. E/F are stopped arrival only: meter lever lowered and rear-right door open. Never persist an open door into underway states.

The arrival façade/curb is deliberately unlabelled and generic. Later binding must reconcile Exchange versus local pedestrian-stop context and portrait-background resolution; no home or named destination is asserted here. No narrative, canonical selection, runtime, activation, main merge or deployment changes. Prior approved art and all selected records are preserved.

[Build and QA](build_review.py) · [Full prompts](PROMPTS.md) · [Continuation checkpoint](CONTINUATION_CHECKPOINT.md)
