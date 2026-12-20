# Chapter 7 — Going Nowhere: artwork production register

**Planning checkpoint • 2026-12-16 • Not for gameplay**

Narrative authority: merged PR #96, `dea106f26e3a43323376993105b88e48e8050a6d`; [published Chapter 7 storyboard](https://interstellarharvest.github.io/CYOA-storyboard/tools/storyboard/). Review branch `art/ch07-going-nowhere-review-20261216`. The separate machine-readable [CH7_ARTWORK_REGISTER.json](CH7_ARTWORK_REGISTER.json) contains every scene reference, all 181 node IDs, checkpoint coverage, variant work packages and presentation requirements. This document is the owner-facing summary, not selection or integration authority.

## Audit and production policy

- Live viewer independently confirmed Chapter 7 selected and **181 nodes**. Pinned JSON confirms 181 nodes, 619 cards, 63 scenes, 34 dialogue nodes, 3 Focus nodes, five collectibles with two registered views each and eight fatality art refs; all existing Chapter 7 art placeholders remain not-started, with no selected path. Source reconciliation records 189 checkpoints, 50 checks and three surviving locations. The 12 existing consolidation aliases and 273 folded response nodes are kept; full art review must inspect the compact choice/SHOW/USE results as well as node text.
- Source coverage checks: zero unassigned registered scenes, story nodes, dialogue nodes, focus, death, item references or invalid variant node anchors. Coverage does **not** yet prove state-selection logic or visual continuity; that requires the binding-stage graph/renderer tests. No game activation or narrative change.
- Reviewed actual integrated artwork in live viewer: Chapter 2 Formal Entrance and Tour Tram (chunky industrial teal/cream/gray shapes, sign scale, coherent transport interiors); Chapter 5 Demonstration Yard (restrained environmental detail, clustered palette, readable mechanical forms); Chapter 6 Cafeteria Serving Hall base and state list, Catering Supervisor native composite/isolated foreground. See approved Chapter 6 [production register](../../chapter-06/artwork/CH6_ARTWORK_REGISTER.json) and [canonical bindings](../../chapter-06/artwork/CH6_CANONICAL_BINDINGS_20261209.json) for receipts and selector conventions.
- Architectural language: optimistic 1960s exhibition buildings, concrete, enamel, steel, cream, muted teal and restrained signal accents; actual municipal infrastructure becomes deliberately ordinary outside the exhibition. Main art typical 40–64 environment colors where suitable, not an arbitrary ramp cap. Separate portrait palettes; avoid continuous dark outlines, excessive dithering, smeared letters, gradients, saturation drift, blurry pixels and unnecessary background people. No dates in-world: COMING SOON. No protagonist face or bathroom relief. Use only necessary short readable focal signs; leave tiny labels as non-letter graphic marks.
- **Dimensions:** main 314×206 opaque PNG; exact 4× NN 1256×824. Portraits independently composed 564×278 opaque background / RGBA hard-alpha foreground, native 1×. Item slot 96×96 hard-alpha; item inspection 565×451 opaque, both 1×. Fatality 314×206 and exact 2× 628×412 review. The registered Ch7 Focus A placeholders say 565×451, but previous approved Ch6 focusProductionPolicy specifies runtime 564×278 native 1× verified against game stage ART_SPEC (also Chapter 2 integrated Focus records). Produce wide native 564×278 under this exception; correct only artwork metadata at future binding, after verification. No crop/upscale from main art. No source/UI frame baked in.

## Scene workload

63 references are retained, grouped into 57 independent base camera plans, 3 derived references and 3 reused references. A master camera can provide several local states and one state work package can contain multiple inserts or combinations; this is not a promised final PNG count. 59 state work packages (53 required, 2 conditional, 4 cue-review). Reuse same master camera instead of regenerating geometry. No new scenes or changes to narrative IDs. If a derived state needs a separate camera for legibility, flag the exception for review.

| Batch | Incident | Scene refs | Base cameras | Derived/reused | State packages |
|---|---|---:|---:|---:|---:|
| A | Opening, concourse and departures board | 5 | 4 | 1 | 3 |
| B | Moving sidewalks, conventional walking and lost property | 10 | 9 | 1 | 8 |
| C | Demonstration automobile | 5 | 3 | 2 | 13 |
| D | Automatic Taxi Service | 3 | 3 | 0 | 5 |
| E | Monorail of Tomorrow | 12 | 11 | 1 | 12 |
| F | Pneumatic Express and its two actual delivery routes | 9 | 8 | 1 | 9 |
| G | Automatic Baggage Transportation | 7 | 7 | 0 | 4 |
| H | City Center road, pedestrian option and Route 27 | 8 | 8 | 0 | 3 |
| I | Municipal Exchange and living chapter handoff | 4 | 4 | 0 | 2 |
| J | Fatal aftermaths and final continuity QA | 0 | 0 | 0 | 0 |

## Complete scene map

IDs below are shorthand for the exact `transportation/` keys; source node/checkpoint mappings, exact briefs and candidate trigger scopes are in the JSON register.

### A — Opening, concourse and departures board

| ID | Scene reference | Production treatment | Visual direction and state packages |
|---|---|---|---|
| A01 | `exterior` (2 nodes) | Independent base camera | Approach from the exhibition grounds; immense WORLD OF TRANSPORTATION marquee above a connected low 1960s exhibition complex and elevated decorative track. Road and pedestrian options visible; no people. |
| A02 | `concourse` (1 nodes) | Independent base camera | Interior arrival hall: mismatched large clocks, circular information desk below mechanical departures board, cream/teal wayfinding, real passenger-transport exits. Same architecture as exterior. |
| A03 | `information_desk` (3 nodes) | reuse from concourse | Same circular information desk; all three nodes are dialogue, so reuse the concourse fallback, and independently author the desk conversation background. Crossword, ticket and timetable props. |
| A04 | `departures_board` (1 nodes) | Independent base camera | Front-facing mechanical destination drums, CITY CENTER focal row. Demo mode has moving wait/inquiry language; actual mode has NO INFORMATION AVAILABLE; no microscopic gibberish. **States:** actual (required). |
| A05 | `departures_panel` (2 nodes) | Independent base camera | Open board mechanism adjacent to front; perforated paper loop, recessed DEMO/ACTUAL selector, stool and small flathead screwdriver. Keep selector visible from same view; preserve screw pickup state. **States:** screwdriver_removed (required); selector_actual (required). |

### B — Moving sidewalks, conventional walking and lost property

| ID | Scene reference | Production treatment | Visual direction and state packages |
|---|---|---|---|
| B01 | `promenade` (1 nodes) | Independent base camera | Wide hub view with 3 parallel independent moving lanes and ordinary static walkway, signs to attractions; clear end at automobile exhibition. WALKING WITHOUT WALKING. **States:** economy_marker (required). |
| B02 | `sidewalks` (1 nodes) | reuse from promenade | Same hub, readable lane names LEISURELY / BUSINESS / EXECUTIVE at boarding; ECONOMY MODE only when slowed. Design camera to work as both hub and lane selection. |
| B03 | `leisurely_sidewalk` (3 nodes) | Independent base camera | Along slow lane and dividing rail, ordinary footpath alongside, slower-than-walking gag. One elderly woman only if narrative-critical, no crowd. |
| B04 | `business_sidewalk` (3 nodes) | Independent base camera | Faster intermediate lane, dividing rail and several abandoned hats; distinctive brown fedora in reach. Native readable PREPARE TO DISEMBARK if feasible. **States:** fedora_absent (conditional). |
| B05 | `executive_entrance` (2 nodes) | Independent base camera | Fast lane boarding point: yellow belt markers, emergency stop context; COMMIT FULLY WHEN BOARDING if native size allows. Never use blurred rendering to imply speed. |
| B06 | `executive_sidewalk` (5 nodes) | Independent base camera | POV near fast lane exit, handrail and emergency stop; automobile exhibit/two tire exhibits ahead, safe hollow tire clearly different from solid concrete display. Stationary version for stop. **States:** stopped (required). |
| B07 | `sidewalk_controls` (3 nodes) | Independent base camera | Accessible control cabinet; mechanical velocity controls and latch. Locked/accessible/equalized/economy visual states without extra machinery or duplicated views. **States:** locked (required); economy_equalized (required). |
| B08 | `manual_walkway` (4 nodes) | Independent base camera | Painted starting line alongside ordinary manual walkway, timing station and young uniformed attendant with stopwatch when needed; no random pedestrians. |
| B09 | `auto_approach` (1 nodes) | Independent base camera | Convergence at automobile exhibition: revolving cream demo car, lost property table and pedestrian sign. Establish exact shared layout with C. |
| B10 | `lost_property` (3 nodes) | Independent base camera | Same exhibit table from nearer view: mismatched shoes, lensless spectacles, tagged toupee, small periscope and recoverable wood ball only when appropriate. No extra collectible. **States:** recoverable_wood (required); periscope_absent (required); fedora_surrendered (cue-review). |

### C — Demonstration automobile

| ID | Scene reference | Production treatment | Visual direction and state packages |
|---|---|---|---|
| C01 | `automobile` (5 nodes) | Independent base camera | Cream tail-finned car, panoramic glass, chrome and turntable; no steering wheel, pedals or driver. Facing upholstered benches visible. Salesman outside only; distinguish display from taxi fleet. **States:** door_open (required). |
| C02 | `car_interior` (16 nodes) | Independent base camera | Opposed upholstered benches around folding table, holder, ashtray and artificial flower, integrated READY/HAPPY panel and curved pale-green privacy curtain. No human or humanoid driver. **States:** curtain_closed (required); stationary_vs_moving (required); refreshment (required); underside_view (cue-review). |
| C03 | `car_toilet` (9 nodes) | Independent base camera | Lifted cushion reveals porcelain toilet, available/sanitation lamps, recessed manual override; three-mode selector and underseat pipes/plate in same physical layout. **States:** selector_modes (required); available (required); overflow (required). |
| C04 | `car_toilet_hazard` (6 nodes) | derived from car_toilet | Same fixture during automatic sanitation, purge and obstruction states; retain bowl, lamps, nozzle placement, curtain logic. F04/F05 separate aftermath, no face. **States:** auto_sanitation (required); purge_warning (required); purge_obstruction (required). |
| C05 | `car_suspension` (4 nodes) | derived from car_interior | Same interior, hydraulic telescopic bench supports deployed or lowered; potholes outside and visual seat height differences. Preserve player-seat logic without a protagonist face. **States:** suspended (required); lowered (required). |

### D — Automatic Taxi Service

| ID | Scene reference | Production treatment | Visual direction and state packages |
|---|---|---|---|
| D01 | `taxi_stand` (3 nodes) | Independent base camera | Canopy and identical yellow taxis, AVAILABLE; wall-mounted fare/map boards. Architecture and road approach consistent with promenade. **States:** expanded_service_area (cue-review). |
| D02 | `taxi_driver` (15 nodes) | Independent base camera | Close external passenger/driver-door angle into conventional steering-wheel cab; mechanical Model C humanoid, fixed smile, mechanical neck. Not a living human or autonomous demo-car panel. **States:** head_rotated (required). |
| D03 | `taxi_interior` (7 nodes) | Independent base camera | Rear bench POV facing steering wheel, meter and mechanical street directory; same Model C driver looking forward or mechanically turned back. Ordinary vehicle interior and recurring fountain/flowerbed/road sign. **States:** head_rearward (required); loop_landmarks (required); stopped_door_open (required). |

### E — Monorail of Tomorrow

| ID | Scene reference | Production treatment | Visual direction and state packages |
|---|---|---|---|
| E01 | `monorail_exterior` (1 nodes) | Independent base camera | Elevated platform, slender concrete decorative track on tapered supports, rounded aluminum carriage, booth/stair position consistent with later return. No exterior service door or additional passenger. |
| E02 | `monorail_booth` (4 nodes) | Independent base camera | Ticket/destination booth at same platform; female attendant, selector and green button. Background must remain identical pre/post ride. |
| E03 | `monorail_map` (5 nodes) | Independent base camera | Four illuminated direct colored branches to city, residential, Exchange, riverside; no intermediate stops/transfers, COMING SOON only. Destination lights/inset illustrations as local variants. **States:** destination_highlights (required). |
| E04 | `monorail_underplatform` (2 nodes) | Independent base camera | Polished panels conceal simulator underside; thick rubber hoses, pressure gauge and small dial. No early full reveal; normal/increased/decreased needle. **States:** pressure_increased_decreased (required). |
| E05 | `monorail_interior` (6 nodes) | Independent base camera | Solo empty carriage with one-seat passenger POV, TV-like windows concealed initially, luggage rack, announcements panel, floor trim, passenger door. Identical geometry for all destination media and later faults. **States:** destination_media (required); glitch_scanlines (required); display_dark_washed_stable_disabled (required); panel_loose_detached (required); arrival_platform (required). |
| E06 | `monorail_window_controls` (1 nodes) | Independent base camera | Close window rubber trim and recessed brightness/contrast/vertical hold. Clearly physical CRT screen mechanism, not a true window. Use faithful inset for variants. |
| E07 | `monorail_pressure_hazard` (5 nodes) | derived from monorail_interior | Same cabin, raised/tilted or dropped side depending on pressure, loose possessions and distorted CRTs; no genuine external motion. **States:** increased (required); decreased (required). |
| E08 | `monorail_motion_assembly` (2 nodes) | Independent base camera | Under detached floor panel, cables/rubber hoses/linkage; fixed concrete floor and distinct motion supply vs television. RUN/STOP position variants. **States:** motion_stopped (required). |
| E09 | `monorail_door` (2 nodes) | Independent base camera | Passenger door and covered emergency release, then door ajar revealing narrow maintenance walkway/concrete wall. Not a separate service door. **States:** ajar (required). |
| E10 | `monorail_chamber` (1 nodes) | Independent base camera | From narrow walkway, reveal stationary carriage on hydraulic platform inside industrial room: no wheels or rails, attached equipment cabinets and stairs. Still or tipping per motion state. **States:** stationary (required). |
| E11 | `monorail_video` (1 nodes) | Independent base camera | Industrial videotape playback cabinet with four destination sources and fifth universal arrival machine. Large readable key labels only. |
| E12 | `monorail_receiving` (1 nodes) | Independent base camera | Yellow line and stair approaching BAGGAGE RECEIVING DEPARTMENT; simulation freight crates and luggage trolley. Connect physically to G sorting area. |

### F — Pneumatic Express and its two actual delivery routes

| ID | Scene reference | Production treatment | Visual direction and state packages |
|---|---|---|---|
| F01 | `pneumatic_exterior` (1 nodes) | Independent base camera | Enormous curved tubes rise above building then sink below pavement; PNEUMATIC EXPRESS sign. Real transportation, distinct from monorail simulator. |
| F02 | `pneumatic_dispatch` (4 nodes) | Independent base camera | Dispatch counter, weighing scale, attendant position, label selector, capsule cradle; return-to-sender view uses dispatch continuity. **States:** return_capsule_open (required). |
| F03 | `pneumatic_capsule` (2 nodes) | Independent base camera | Aluminum capsule on horizontal cradle, rubber rings, hinged top, reclining padded seat, adjustable restraint, vents and acknowledgement button. Loading state consistent with dispatch. **States:** loaded (required). |
| F04 | `pneumatic_receiving_demo` (1 nodes) | Independent base camera | Descending receiving tube feeds padded cradle; demonstration capsule, collection button and indicator. Closed/open variants. **States:** open (required). |
| F05 | `pneumatic_map` (3 nodes) | Independent base camera | Municipal pneumatic network lit routes to residential and Exchange; Central Parcel Office shown but not a selectable initial destination. Readable labels/insets, no dates. **States:** destination_highlights (required). |
| F06 | `pneumatic_interior` (8 nodes) | Independent base camera | Enclosed near-dark capsule POV with amber lamp, restraint, vents and delivery acknowledgement; after impact loose contents, orientation and lid states. No visible protagonist face. **States:** loose_contents (required); upright_vs_inverted (required); acknowledged_open (required). |
| F07 | `pneumatic_receiving` (1 nodes) | reuse from destination-specific | Node routes to actual residential collection or Exchange receiving; choose existing destination scene/receiving view by ch7_pneumatic_residential. No fourth invented terminal; retain reference. **States:** destination (required). |
| F08 | `residential_collection_point` (2 nodes) | Independent base camera | Small municipal parcel-locker building, receiving capsule and glass doors looking onto real houses, parked cars/hedges; exterior step-out variant shares authentic streets. **States:** outside (required). |
| F09 | `central_parcel_office` (1 nodes) | Independent base camera | Large parcel sorting room with cardboard boxes, mechanical sorting arms and capsule at clerk station. Distinct from public baggage demo and quiet residential facility. |

### G — Automatic Baggage Transportation

| ID | Scene reference | Production treatment | Visual direction and state packages |
|---|---|---|---|
| G01 | `baggage_exhibit` (2 nodes) | Independent base camera | Public polished display: colorful luggage, rollers, mechanical arms, rotating platforms. One attendant when supported; public-side continuity with receiving department. |
| G02 | `baggage_intake` (1 nodes) | Independent base camera | Waist-high conveyor, chrome sorter and brown demo suitcase; fedora test, demo suitcase sent and returned/claim states only if graph supports them. Suitcase never inventory. **States:** demo_sent (required); fedora_test (cue-review). |
| G03 | `baggage_carousel` (1 nodes) | Independent base camera | Circular collection belt with nearly identical cases; accessible enquiries route. Same type/color of demo suitcase and fedora as intake. **States:** claim_status (required). |
| G04 | `baggage_sorting` (1 nodes) | Independent base camera | Industrial intersection of conveyors to carousel and protective wrapper/outbound platform; pedestrian walkway maintained; connecting receiving entry from E. |
| G05 | `baggage_wrapping` (2 nodes) | Independent base camera | Huge rotating wrapping drums on outbound conveyor and visible maintenance escape platform/railing. No gore. F08 separately. **States:** drums_active (required). |
| G06 | `baggage_loading` (1 nodes) | Independent base camera | Small flat-bed motorized baggage vehicle beside dock, arms loading suitcases, attendant/manifest and pedestrian signs. Not public-road truck. |
| G07 | `baggage_vehicle` (1 nodes) | Independent base camera | Low cargo-bed POV among suitcases, real service gate/public road; arrives at Exchange. No additional passenger or invented delivery truck. |

### H — City Center road, pedestrian option and Route 27

| ID | Scene reference | Production treatment | Visual direction and state packages |
|---|---|---|---|
| H01 | `city_center_road` (1 nodes) | Independent base camera | Road away from exhibition with city skyline and restricted private-auto access signage; pedestrian alternative. |
| H02 | `traffic_control` (1 nodes) | Independent base camera | Mundane automatic traffic barrier and speaker, adjacent practical pedestrian gate; keep road continuity. |
| H03 | `pedestrian_footpath` (1 nodes) | Independent base camera | Narrow pavement toward city, signs to Exchange and Route 27. No futuristic gimmick, safe choice visually credible. |
| H04 | `original_bus_stop` (1 nodes) | Independent base camera | Ordinary Route 27 pole with relocation notice, no shelter; exact relationship to footpath and exhibit arrow. |
| H05 | `street_furniture` (1 nodes) | Independent base camera | Small outdoor display of bins, benches, streetlights and public conveniences. Original ordinary bus shelter under fancy canopy, Route 27 sign; does not serve buses. |
| H06 | `public_convenience_display` (2 nodes) | Independent base camera | Gleaming compact cubicle with COMING SOON; closed door vs open illuminated plumbing/mechanical cutaway; no toilet in cutaway. **States:** cutaway (required). |
| H07 | `temporary_bus_stop` (1 nodes) | Independent base camera | Roadside temporary Route 27 pole only, no shelter/bench/equipment; same city road. |
| H08 | `municipal_bus` (4 nodes) | Independent base camera | Normal human-driven Route 27 bus at temporary stop; door/boarding view and independent conventional cabin ride view. Real buildings pass windows, no onboard automation gimmick. **States:** boarding (required); ride_interior (required). |

### I — Municipal Exchange and living chapter handoff

| ID | Scene reference | Production treatment | Visual direction and state packages |
|---|---|---|---|
| I01 | `transportation_exchange` (3 nodes) | Independent base camera | Imposing MUNICIPAL TRANSPORTATION EXCHANGE real municipal facade, restroom pictogram leading inside. Same exterior for taxi/bus/walk/baggage; separately authored pneumatic receiving room and interior route/deferred fare desk if necessary. **States:** pneumatic_receiving (required); deferred_fare (conditional). |
| I02 | `exchange_restroom` (1 nodes) | Independent base camera | Ordinary closed convenience doors with readable TEMPORARILY CLOSED focal notice; no working toilet. |
| I03 | `central_parcel_street` (1 nodes) | Independent base camera | Outside Central Parcel Office distribution building, delivery vehicles passing in yard per canon, street sign toward residential district. No futuristic ride. |
| I04 | `residential_street` (1 nodes) | Independent base camera | Actual familiar quiet residential streets, modest houses, hedges; final convergence. Do not show protagonist entering their house, bathroom relief or Chapter 8 content. |

## Dialogue, focus, inventory and fatalities

There are no Chapter 7 portrait records yet. Eight embodied speakers cover 32 dialogue nodes. Propose eight layered conversation sets (16 native sources), plus one integrated non-anthropomorphic chauffeur panel at 564×278 opaque for its two dialogue nodes, following the House intercom precedent. Taxi shares a single fixed-smile default portrait across 16 external/arrival dialogue nodes if background resolution supports the same view; a second matching close-up is a conditional technical decision, not one of the 57 main camera plans. Narrative-only speakers use minimal necessary in-scene staging/voice; don't create a portrait simply because a narrative run has a speaker ID. Review all narrative-only speaker anchors in JSON.

| Batch | Portrait / voice | Dialogue nodes | Plan |
|---|---|---:|---|
| A | `ch7_information_attendant:default` | 3 | Female desk attendant, crossword and institutional uniform; composed helpfulness. Desk background excludes her. |
| B | `ch7_elderly_gentleman:default` | 1 | Elderly leisurely-lane gentleman, hatless as dialogue implies; stable belt rail viewpoint, no generic bystanders. |
| C | `ch7_car_salesman:default` | 2 | Enthusiastic period salesman OUTSIDE car; bench/toilet display supports sales pitch with vehicle continuity. |
| D | `ch7_taxi_driver:default` | 16 | Original Model C mechanical humanoid head, molded fixed reassuring smile, distinct joints and conventional steering wheel. Same cab and model in both conversation phases. |
| E | `ch7_monorail_attendant:default` | 4 | Female attendant at booth selector, reassuring posture; same place at return. |
| F | `ch7_pneumatic_attendant:default` | 3 | Dispatch attendant at scale/labels/capsule cradle; no human in passenger capsule. |
| G | `ch7_baggage_attendant:default` | 1 | Public baggage attendant, sorting display behind, uniform distinct from other services. |
| H | `ch7_bus_driver:default` | 2 | Ordinary human municipal bus driver, plain uniform, conventional front cab and fare box. |
| C | `ch7_automatic_chauffeur:default` | 2 | Close integrated polished READY/HAPPY panel/speaker within driverless passenger compartment. Absolutely no face, body, steering wheel or pedals. Follow House intercom opaque-complete precedent; no-image voice alternative only after verifying runtime/display behavior. |

| Batch | Focus reference | Native output | Brief |
|---|---|---|---|
| C | `transportation/car_toilet/convenience` | 564×278 | Exposed porcelain convenience beneath bench cushion; two lamps AVAILABLE IN MOTION / SANITATION IN PROGRESS, missing MANUAL OVERRIDE handle. Native close detail and preserve car geometry. |
| D | `transportation/taxi_map` | 564×278 | Illuminated map: green authorized region ends abruptly, many streets beyond, service-area button; household outside region, Exchange symbol if legible. Expanded yellow momentary mode only if cue binding possible. |
| D | `transportation/taxi_driver` | 564×278 | Model C plate MUNICIPAL AUTOMATIC TRANSPORTATION / COURTESY DRIVER / MODEL C / PERSONALITY FACTORY INSTALLED; fixed smile, mechanical neck/hands and real steering wheel. No invented model lettering. Match both taxi views. |

| Batch | Collectible | 96×96 slot + 565×451 inspect direction |
|---|---|---|
| A | COMPLIMENTARY SINGLE-JOURNEY TICKET | Paper travel ticket, distinct from dinner voucher; slot icon with punched/graphic marks, inspection exact name and one-continuous-journey disclaimer. |
| A | ROUTE 27 BUS TIMETABLE | Printed municipal timetable; slot non-letter rows/blocks, inspection readable ROUTE 27, weekday departures every 20 minutes, temporary relocation notice direction. |
| A | FLATHEAD SCREWDRIVER | Small flat-head screwdriver from stool; simple period handle, slotted steel tip; consistent silhouette and color at both sizes. |
| B | BROWN FEDORA | Brown felt fedora with band, clear silhouette and brim; exactly the Business lane hat and lost-property/fedora test prop. |
| B | POCKET PERISCOPE | Compact two-mirror pocket periscope from the lost-property table, period metal/body, optical ends distinct; same prop in all inspections. |

### J — Eight aftermaths

Generate against approved incident bases; review at game resolution and 2× before selection. No gore, protagonist face, baked UI or additional fatality.

| Fatality | Related batch | Aftermath |
|---|---|---|
| EXECUTIVE SPEED (ch7_f01) | B | Shoes delivered separately at automobile exhibit; no visible body/face, no gore. |
| RETURN SERVICE (ch7_f02) | B | Underside of Executive belt mechanism; caught clothing only, no body/face. |
| DISPLAY MODEL ONLY (ch7_f03) | B | Solid concrete tire display undamaged, overturned sign; clearly not hollow tire. No visible body/face. |
| PERSONAL CONVENIENCE (ch7_car_f04) | C | Car toilet compartment foam, discarded shoe, red sanitation light; no gore or face. |
| FLUSHED WITH SUCCESS (ch7_car_f05) | C | Empty damaged compartment with porcelain and clothing fragments; distinct from foam sanitation, no face. |
| SIMULATED ACCIDENT (ch7_f06) | E | Tilted empty simulator cabin, CRT distortion, dislodged possessions; no actual railway derailment, no face. |
| DAMAGED IN TRANSIT (ch7_f07) | F | Dented capsule at receiving station, red DAMAGED GOODS indicator if readable; no face. |
| SEALED FOR YOUR PROTECTION (ch7_f08) | G | Irregular wrapped package leaving wrapper, no visible injury or face. |

## Proposed calibration — Batch A (10 native candidate PNGs)

One coherent entrance/desk/board environment, demonstrating exterior, interior, native-sign reading, same-camera state edits, two-layer conversation and item pair. Generate only after this plan is accepted; nothing has been produced yet.

1. A01 exterior base — 314×206
2. A02 concourse base — 314×206
3. A04 departures board DEMO base — 314×206
4. A04 departures board ACTUAL variant — 314×206
5. A05 maintenance panel tool present — 314×206
6. A05 maintenance panel tool absent — 314×206
7. Information desk background — 564×278 opaque
8. Information attendant foreground — 564×278 hard-alpha RGBA
9. Single-journey ticket slot — 96×96 hard-alpha RGBA
10. Single-journey ticket inspection — 565×451

Review main images in native and exact 4× nearest neighbor, invariant geometry outside board/tool masks, portrait composite/foreground/background at native 1×, ticket slot native and crisp enlarged preview, readable inspection at native. Remaining A work after approval: selector position combinations; timetable and screwdriver item pairs; validate all five scene refs. Pause after this compact calibration for owner feedback on palette/architecture/legibility/portrait likeness. Subsequent batches B–I group related base/variant/portrait/Focus work, J fatalities once their parent environments are established. Do not request isolated single-image review except where a fundamental design ruling is needed.

## Integration and context gates

- Keep every existing scene reference; reuse means same selected bytes or compatible state mapping, never remove narrative node IDs.
- Variant work packages are not finalized PNG count; local edits and independent camera inserts must be reconciled after calibrated art and runtime selector supports.
- Folded response-only beats are audited by CH7_CONSOLIDATION_MAP; if a momentary action needs a visible transition, review exact outcome cue support before committing. Never persist a temporary visual based only on a knowledge flag.
- Before canonical art binding, verify at/if selections against graph and actual viewer/runtime, priority/exclusivity, expected dimensions, alpha, native/NN preview hash, deterministic filename and actual git blob. No story rewrite or gameplay activation.
- No previous asset regeneration. Keep previous chapter selected bytes, manifest, runtime and narrative unchanged.
- Review at exact native resolution; no face in fatal artworks; 2× nearest neighbor. No tiny pseudo-text or dates; COMING SOON.
- Exact remaining context capacity unavailable; commit/record at batch boundaries, stop before large generation batches if context is uncertain; hand off exact branch/commit, next IDs, owner notes and open gates.
- Use established art register palette guidance: roughly 40–64 environment colors where suitable, no arbitrary global combined NPC cap. Preserve independently authored portrait ramps; art direction is not palette quantization by itself.
- Any approved source art corrections use native pixel edits with explicit changed-pixel masks; prove unchanged pixels outside mask and exact nearest-neighbor review scale. Full regeneration only for camera/perspective/style failure.

Plan-only state: the sources are pinned; no art approved, no PNGs created, no selected/binding path changed, no story rewrite, no manifest/runtime or deployment change. Branch remains review-only. Next task: generate first calibration from actual selected visual samples, then record native hashes, dimensions, alpha, preview comparison, source provenance and owner feedback in this register before proceeding.
