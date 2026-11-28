# Chapter 5 — static-scene reuse plan / 73

**Recorded:** 2026-11-28 (America/New_York). **Status:** owner-approved reuse principle and approximately 33-image production target; this exact key-to-anchor map is a PMO planning interpretation, subject to scene-level visual QA before production. **No art selected, generated, registered, or integrated by this plan.**

**Source:** `InterstellarHarvest/CYOA-storyboard`, Chapter 5 branch `story/ch5-later-section-assembly-20261127` at `c8c4e0f4ecedec71eba3f49c3f60062411a69942`, draft PR #48. Art-dimension and registration rules remain controlled by docs/105 and docs/129. Handoff 71's prior **56 scene IDs → 43 composition groups** is superseded **for future art budgeting** by this document's **56 IDs → 33 proposed unchanged native backgrounds**. This document does *not* change Chapter 5 narrative nodes, the artwork schema or any status field.

## Owner direction and production rule

Reuse one **unchanged** 314×206 opaque RGB scene PNG across as many nodes and scene IDs as a credible stable environment supports. Temporary events, mechanisms moving, people entering/exiting, selected outcomes, routine travel and disposable props should be communicated through existing second-person narration. A main-scene image may remain in place through a text-led transition or death until the separate death art appears. No required cropping, tinting, editing, overlays, state variants, pseudo-new angles or resized images to manufacture a reuse.

Commission a separate image where a genuinely different location/viewpoint is important for orientation, a choice-critical object cannot be understood in prose, a visual reveal would otherwise be spoiled, or a major set piece deserves a payoff. The **protagonist's face remains unseen**. All selected art from prior chapters remains untouched. Chapter 4's existing no-image transitions and reused scene records are precedent.

Static images should be **neutral establishing frames**; avoid placing transient figures/items in a pose that becomes chronologically wrong two nodes later. Use exact same pixels for every reuse. The two portrait-background demands, two portraits, five inventory items (two formats each), and twelve deaths are independent and unchanged.

## Proposed master mapping

Each left-hand key remains an existing canonical scene record. Only 33 master scene images are budgeted; aliases/carried views on the right should use the same exact image or intentionally retain the previous frame. **These are reuse decisions, not instructions to delete scene records.**

| # | Image anchor (scene ID) | Other scene IDs supported | Reuse method / condition |
|---:|---|---|---|
| 1 | `security_park/park_edge` | — | Dedicated static establishing view |
| 2 | `security_park/secluded_shrubs` | — | Dedicated static establishing view |
| 3 | `security_park/pavilion_lawn` | `pavilion_stand`, `control_cabinet` | `pavilion_stand`: share-wide-scene; independent portrait background remains; `control_cabinet`: text-led control inspection |
| 4 | `security_park/brick_restroom_front` | `brick_restroom_interior` | `brick_restroom_interior`: carry front image until death popup |
| 5 | `security_park/brick_restroom_rear` | `restroom_service_passage`, `keeper_hut` | `restroom_service_passage`: text-led service passage; `keeper_hut`: reuse rear/hut-wide image; portrait background remains separate |
| 6 | `security_park/keeper_pond` | — | Dedicated static establishing view |
| 7 | `security_park/behind_the_stands` | `protector_assembly`, `stands_path` | `protector_assembly`: one shared robot/stands view; `stands_path`: text-led route through stands |
| 8 | `security_park/demonstration_yard` | — | Dedicated static establishing view |
| 9 | `security_park/park_map` | — | Dedicated static establishing view |
| 10 | `security_park/lake_landing` | `lake_shore_path` | `lake_shore_path`: carry landing/shore view |
| 11 | `security_park/lake_security_boat` | — | Dedicated static establishing view |
| 12 | `security_park/boathouse_far_bank` | — | Dedicated static establishing view |
| 13 | `security_park/boathouse_storage` | `boathouse_collection_bay`, `boathouse_storage_cage` | `boathouse_collection_bay`: text-led dispatch transit; `boathouse_storage_cage`: describe confinement against visible cradles |
| 14 | `security_park/incinerator_bin` | — | Dedicated static establishing view |
| 15 | `security_park/internal_gate` | — | Dedicated static establishing view |
| 16 | `security_park/later_park_paths` | `runoff_channel_path` | `runoff_channel_path`: text-led maintenance path |
| 17 | `security_park/property_return_station` | — | Dedicated static establishing view |
| 18 | `security_park/rising_fence` | `fence_mechanism`, `planting_bed` | `fence_mechanism`: text-led cover and switch actions; `planting_bed`: text-led climbing action |
| 19 | `security_park/fence_side_building` | `first_service_room`, `drainage_channel` | `first_service_room`: text-led interior controls; `drainage_channel`: text-led channel traversal |
| 20 | `security_park/foam_lawn` | `foam_walkway`, `exhibit_wall` | `foam_walkway`: text-led grate/climb; `exhibit_wall`: text-led foam climbing |
| 21 | `security_park/control_hut` | — | Dedicated static establishing view |
| 22 | `security_park/service_depot` | `service_gate` | `service_gate`: carry depot image through terminal |
| 23 | `security_park/dispatch_yard` | `dispatch_gate` | `dispatch_gate`: carry yard image through terminal |
| 24 | `security_park/quiet_garden` | — | Dedicated static establishing view |
| 25 | `security_park/intrusion_yard` | `intrusion_underside` | `intrusion_underside`: text-led underneath escape |
| 26 | `security_park/cordon_lawn` | — | Dedicated static establishing view |
| 27 | `security_park/incident_reception` | — | Dedicated static establishing view |
| 28 | `security_park/anti_loitering_walkway` | — | Dedicated static establishing view |
| 29 | `security_park/evacuation_apron` | `maintenance_walk`, `landing_mat_gate` | `maintenance_walk`: carry launch-apron image; `landing_mat_gate`: text-led mat gate |
| 30 | `security_park/service_road_landing` | — | Dedicated static establishing view |
| 31 | `security_park/boundary_walk` | `canal_towpath` | `canal_towpath`: carry wall/stairs image through terminal |
| 32 | `security_park/boathouse_restroom` | — | Dedicated static establishing view |
| 33 | `security_park/foam_rear_restroom` | — | Dedicated static establishing view |

**Coverage:** 33 image anchors + 23 reuse/text-led records = all **56** Chapter 5 scene IDs. The currently proposed 43 groups included a shared master for `lake_landing` and `lake_security_boat`; this plan **separates those**, because a boat's mid-lake onboard viewpoint is not the bank-side landing image. Similar impossible-view reuse must be rejected rather than described as a crop.

## Locked visual distinctions to protect

- `park_edge` and `secluded_shrubs` stay separate: do not reveal singed squirrels or cable before the player approaches the bushes.
- `lake_landing` and `lake_security_boat` stay separate; there is one unattended powered boat, and the bird lands on its bow **after departure**. The small keeper pond is not that lake.
- `boathouse_far_bank`, `boathouse_restroom` and `boathouse_storage` are distinct essential views. The toilet collapse involves a stored boat's cradle and bow, ripped bolts/floorboards, falling fixture, and a player safe on the solid main landing.
- Keep the four restroom locations distinct: original automatic-cleaning building, boathouse cubicle, fence-side trapped-worker building, and refreshments-side foam toilet.
- `foam_rear_restroom` remains a distinct image; showing the briefly accessible real toilet and foam intrusion is worth the visual payoff. Existing foam continues expanding even after the supply stops.
- Keep the mechanical dog yard and Public Protector/stands distinct enough to preserve their different hazards. The Protector has two arms and tank treads, no legs, ordinary adult height.
- Keep the unusual hazard anchors—intrusion lane, acoustic garden, anti-loitering belt, evacuation bench, cordon cart and incident receiving yard—recognizable and separate.

## Codex batch planning and review gate

1. **B00:** `deathScreens:security_park/dont_whiz` is still its approved board-game-BOX reference, a separate 314×206 death image. It is not a main scene and does not affect this count. Include the actual approved reference file; exact WHIZ.
2. **B01:** `park_edge` and `secluded_shrubs` remain two distinct 314×206 scene images; previously prepared prompts remain valid.
3. **B02 onward:** group image generation by the 33 anchors above. Before each batch, read every source node for the anchor and its aliases; confirm that a neutral unmodified image and narrative-only changes are sufficient. If not, escalate the one exceptional viewpoint for Nate to decide before generating; do not silently add another unique image or distort a master.
4. Deliver exact native PNG and 4× nearest-neighbor preview (1256×824), direct comparisons with selected Chapter 2 art, honest provenance and a small clearly labeled review set. Keep everything **unselected** until Nate chooses.
5. At selection, register exact selected bytes through `tools/sync/register-art.mjs` and preserve SHA/provenance. Same-image aliases must be recorded explicitly and checked through the canonical schema/validator. Production `assetPath` and `integrated` status require real gameplay integration evidence; never set them during this art-plan phase.

**Budget consequence:** planned first-pass Chapter 5 main-scene images **43 → 33** (10 fewer, ~23% reduction). With 2 portrait foregrounds, 2 conversation backgrounds, 10 item images and 12 deaths unchanged, the first-pass overall art count becomes **59 instead of 69**. This is a production target, not a guarantee that all 33 pass visual QA.

## Other chapters

- Prologue, Chapter 1 and Chapter 2 are already integrated, with eight, fourteen and twenty-eight active main-scene records respectively. Preserve their approved bytes. Future planning should examine any duplicate locations before commissioning new art.
- Active Chapter 3 is **`chapter-03.reboot-candidate.json`** (14 integrated `pavilion_reboot/` scene IDs), not the obsolete 21-scene `chapter-03.draft.json`. The verification/urgency/locomotion/surprise stage variants, printer/paper emergency, and restroom entrance/scanner are logical future reuse examples; do not retire owner-selected art automatically.
- Chapter 4 currently uses 23 narrative scene IDs but **16 original main-scene images**, three intentional no-image/text-led transitions and four explicit scene reuses. Keep these exact existing approved choices.

## Do not change in this documentation-only PR

Do not change `story/chapters/chapter-05.draft.json`, `story/artwork.draft.json`, `story/artwork-preview.json`, `assets/selected/**`, game integration state, title, Chapter 5 `notForGameplay`, or any earlier selected PNG. No direct change to the private game.
