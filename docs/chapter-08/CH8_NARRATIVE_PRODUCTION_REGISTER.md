# Chapter 8 — Narrative production register
Working title: There Goes the Neighborhood. Status: editable opening graph 08.01–08.07 in review (15 nodes, 36 choices, 4 SHOW/USE mappings, 1 check, 1 proposed fatality). Owner ruling 2026-12-24: Chapter 8 neighborhood, Chapter 9 home/finale. See CH8_NARRATIVE_CHECKPOINT.md for text, exact proposed routes, source pins and continuation.

## Owner production rules (2026-12-24)
- Commit incremental narrative/graph and production-record changes on this review branch at coherent checkpoints; keep editable drafts synchronized. No main, merge, activation, or deployment without approval.
- At every incident audit prior-chapter inventory, useful SHOW/USE, item retention/consumption, and no-item alternatives. Audit plausible fatality potential before settling incident outcomes; do not force risk or impose a quota.
- Minimize human NPCs, new humanoid sprites and avoidable state art; let automated residential infrastructure carry the satire. A rare human earns a sprite only for distinct narrative value.

## Incident and narrative coverage

| Review range | Incident | Status | Dependencies / convergence |
| --- | --- | --- | --- |
| 08.01 | Actual neighborhood arrival | Proposed | All Ch7 survivors; no flag or inventory changes |
| 08.02–04 | Unattended pavement reconditioning, information speaker and Focus | Revised proposal | Safe path available; optional clicker preparation and risky shortcut; no human worker |
| 08.04a–b / 08-F01 | Loading plate shortcut | Proposed | Hidden d6 need 4, +1 if clicker used; pass shops, fail fatal; never mandatory |
| 08.05 | Ordinary pedestrian crossing | Proposed | Safe route to 08.07 |
| 08.06–06a | Familiar neighbor and permission | Drafted | Off-screen familiar voice; optional SHOW termination notice; no portrait; safe crossing alternative |
| 08.06b–e | Water conservation garden | Drafted | Optional USE desk plant / maintenance cloth, safe wet passage or dry shortcut, fallback to crossing |
| 08.07 | Local shops approach | Drafted boundary | All four surviving opening routes converge; temporary choices pending |
| 08.07+ | Local shops, services and last block | Unwritten | Continue from shop approach |
| Final | Own front door | Proposed boundary | Chapter 9 begins here; not yet an active link |

## Artwork requirements (briefs only — no production)
Native main scenes 314×206, exact 4× preview; NPC portraits/opaque backgrounds 564×278; current registered Focus A 564×278 opaque, inventory inspect 565×451 and slots 96×96; check current authoritative contracts at handoff. Never assume new art if exact approved reuse works; preserve approved Ch7 image.

| Proposed key | Kind | Requirement / state |
| --- | --- | --- |
| transportation/residential_street | Main reuse | Directly reuse the approved Chapter 7 scene key; no new art |
| neighborhood/pavement_works | Main | Working street, shallow pavement trench, machine, clean slab stack, municipal truck, pedestrian improvement sign; no exposition pavilion |
| neighborhood/pavement_works | Reuse | Information button/speaker incorporated into the main scene; no municipal worker or portrait background needed |
| neighborhood/pavement_reconditioner | Focus A | Three-stage mechanical operation with crisp REMOVE / CLEAN / STACK labels; loading plate and KEEP OFF LOADING PLATE warning |
| neighborhood/ch8_surface_restored | Death | Proposed 08-F01: immaculate stacked slabs with a small anonymous clothing detail; no protagonist face or gore; no action-specific sequence |
| neighborhood/pedestrian_crossing | Main | Safe pedestrian crossing, recognizably actual neighborhood; no need for multiple state variants at present |
| neighborhood/neighbor_gate | Main | Ajar garden gate beside a modest lived-in house, open window from which neighbor calls; no visible NPC needed |
| neighborhood/neighbor_garden | Main | Automatic irrigation sprinkler, path to far garden gate, puddles, water conservation sign, no visible NPC |
| neighborhood/irrigation_detector | Focus A | Dry detector plate protected by clear deep rain hood, label MOISTURE DETECTOR — PROTECT FROM RAIN, surrounding wet lawn |
| neighborhood/local_shops | Main | Familiar small neighborhood shop row, grocer's awning, chemist's sign and red post box; next block is home |
| Familiar neighbor | Voice only | Quoted off-screen dialogue in Narrative B; no sprite or portrait background |

No artwork generated, no catalog changes, no conditional-state variants requested yet.

## Existing-item callback candidates (not approved interactions)
Check actual `has` at use; item mark predicates only where relevant. Retain items unless explicit story consequence. No new item mandatory.
| Item ID | Candidate payoff |
| --- | --- |
| termination_notice | Drafted 08.06 SHOW to familiar voice/window; distinct acknowledgement/disputed responses, once, retained; no requirement |
| timing_clicker | Proposed 08.04: time the six-second reconditioning cycle, +1 on optional loading-plate crossing; retain, once only; professional callback |
| desk_plant | Drafted 08.06b USE to water plant, once, retained, ch8_plant_watered for later flavor; no requirement |
| red_stapler | Secure a mundane receipt/form rather than repeat printer sabotage |
| rubber_band_ball | Improvised tool; possession may have changed in previous incidents |
| property_claim_ticket | Optional inquiry into belongings still held |
| expo_examiner_badge | Bureaucratic status vs genuine neighborhood recognition; don't imply employment is restored |
| wc_key | Optional record contradiction; signature callback only if appropriate |
| family_portrait_photo | Showroom photo, not player's real family; possible recognition of showroom absurdity |
| wedding_ring_lot31 | Optional AS IS, WHERE IS callback; not evidence of player's marriage |
| park_maintenance_cloth | Drafted 08.06c USE to wet dry detector plate; retain cloth, immediate dry shortcut; no check |
| park_teaspoon / ch7_flathead_screwdriver | Distinct practical USE opportunities if later circumstances justify |
| park_boathook / ch7_pocket_periscope | Reach or look where player cannot; avoid redundant use solely to create branches |
| ch6_concentrated_emergency_dinner / ch6_complimentary_dinner_voucher | Real food/shop or doing a favor, with suitable limitations |
| ch6_educational_wooden_ball / ch6_detachable_selector_handle | Optional fitting/mechanical or novelty interaction if justified |
| ch7_brown_fedora | Optional ownership/social callback, not guaranteed |
| ch7_route27_timetable / ch7_single_journey_ticket | Transit artifacts, optional only; don't imply ticket remains unspent |
| ch7_bus_deferred_fare + ch7_bus_fare_recorded | Flags, not items; meaningful possible residential billing callback |

## Mechanics and flags
Opening preserves all existing state. Graph defines optional USE timing_clicker (one-shot, retained) and hidden d6 ch8_pavement_plate need 4, +1 from timing, one attempt; immediate pass advances, failure fatal. Uses existing Ch7 mods format, no new engine behavior. Four nonfatal arrival route values in ch8_opening_route; prior chapter route markers unchanged. One-shot inquiries, neighbor SHOW termination_notice, USE desk_plant, USE park_maintenance_cloth use current possession predicates and persistent flags; all items retained. No new collectible or mandatory item or check. Fatality considered at garden: low-pressure irrigation is a small nuisance, not a second contrived death; reserve later hazards for substantive machinery.

## Validation / restrictions
- Current storyboard/game main SHAs verified; branch created directly from current storyboard main. This is a review-only docs checkpoint following the early Chapter 7 collaboration pattern.
- No changes to Chapters 0–7, manifest, artwork or gameplay files. No PR, merge, publish, or deploy.
- Editable working graph staged at story/chapters/chapter-08.draft.json, not manifest-registered, development.notForGameplay=true, explicit 08.07 temporary editorial boundary. 15/15 nodes reachable, all in-batch references resolve, no unknown item IDs or unsupported top-level fields in targeted graph audit. Full project/runtime QA deferred until chapter assembly; existing manifest/QA unchanged. Extend in place and commit coherent batches.
- Exact context capacity not available; checkpoint after each meaningful group, and prepare handoff before beginning a group likely to exceed context.
