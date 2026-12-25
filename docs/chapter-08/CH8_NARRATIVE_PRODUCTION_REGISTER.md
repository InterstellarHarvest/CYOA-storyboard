# Chapter 8 — Narrative production register
Working title: There Goes the Neighborhood. Status: opening incident in review. Owner ruling 2026-12-24: Chapter 8 neighborhood, Chapter 9 home/finale. See CH8_NARRATIVE_CHECKPOINT.md for text, exact proposed routes, source pins and continuation.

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
| 08.06 | Familiar neighbor | In development | Optional garden shortcut and talk, fallback to crossing |
| 08.07+ | Local shops, services and last block | Unwritten | All surviving routes toward actual house |
| Final | Own front door | Proposed boundary | Chapter 9 begins here; not yet an active link |

## Artwork requirements (briefs only — no production)
Native main scenes 314×206, exact 4× preview; NPC portraits/opaque backgrounds 564×278; current registered Focus A 564×278 opaque, inventory inspect 565×451 and slots 96×96; check current authoritative contracts at handoff. Never assume new art if exact approved reuse works; preserve approved Ch7 image.

| Proposed key | Kind | Requirement / state |
| --- | --- | --- |
| neighborhood/residential_street | Main | Familiar residential street continuing from Ch7; assess approved Ch7 reuse or distinct next block |
| neighborhood/pavement_works | Main | Working street, shallow pavement trench, machine, clean slab stack, municipal truck, pedestrian improvement sign; no exposition pavilion |
| neighborhood/pavement_works | Reuse | Information button/speaker incorporated into the main scene; no municipal worker or portrait background needed |
| ch8_pavement_reconditioner | Focus A | Three-stage mechanical operation with crisp REMOVE / CLEAN / STACK labels; loading plate and KEEP OFF LOADING PLATE warning |
| neighborhood/ch8_surface_restored | Death | Proposed 08-F01: immaculate stacked slabs with a small anonymous clothing detail; no protagonist face or gore; no action-specific sequence |
| neighborhood/pedestrian_crossing | Main | Safe pedestrian crossing, recognizably actual neighborhood; no need for multiple state variants at present |
| neighborhood/neighbor_garden | Main | Gate and accessible garden of familiar neighbor; modest lived-in property; exact technology TBD |
| neighborhood/neighbor_garden#portraitBackground | Background | Closer garden context |
| ch8_neighbor | NPC (optional proposal) | Familiar human neighbor; only if personal recognition justifies sprite, otherwise voice/intercom; no name or family role specified yet |

No artwork generated, no catalog changes, no conditional-state variants requested yet.

## Existing-item callback candidates (not approved interactions)
Check actual `has` at use; item mark predicates only where relevant. Retain items unless explicit story consequence. No new item mandatory.
| Item ID | Candidate payoff |
| --- | --- |
| termination_notice | Optional SHOW to neighbor or residential service; distinguish acknowledgement and disputed notice; never assume possession |
| timing_clicker | Proposed 08.04: time the six-second reconditioning cycle, +1 on optional loading-plate crossing; retain, once only; professional callback |
| desk_plant | Neighbor's garden or genuine kindness; don't assume it was kept or retrieved |
| red_stapler | Secure a mundane receipt/form rather than repeat printer sabotage |
| rubber_band_ball | Improvised tool; possession may have changed in previous incidents |
| property_claim_ticket | Optional inquiry into belongings still held |
| expo_examiner_badge | Bureaucratic status vs genuine neighborhood recognition; don't imply employment is restored |
| wc_key | Optional record contradiction; signature callback only if appropriate |
| family_portrait_photo | Showroom photo, not player's real family; possible recognition of showroom absurdity |
| wedding_ring_lot31 | Optional AS IS, WHERE IS callback; not evidence of player's marriage |
| park_maintenance_cloth / park_teaspoon / ch7_flathead_screwdriver | Distinct practical USE opportunities if later circumstances justify |
| park_boathook / ch7_pocket_periscope | Reach or look where player cannot; avoid redundant use solely to create branches |
| ch6_concentrated_emergency_dinner / ch6_complimentary_dinner_voucher | Real food/shop or doing a favor, with suitable limitations |
| ch6_educational_wooden_ball / ch6_detachable_selector_handle | Optional fitting/mechanical or novelty interaction if justified |
| ch7_brown_fedora | Optional ownership/social callback, not guaranteed |
| ch7_route27_timetable / ch7_single_journey_ticket | Transit artifacts, optional only; don't imply ticket remains unspent |
| ch7_bus_deferred_fare + ch7_bus_fare_recorded | Flags, not items; meaningful possible residential billing callback |

## Mechanics and flags
Opening preserves all existing state. Proposed 08.04 optional USE timing_clicker requires actual possession and notFlag ch8_pavement_timed, sets flag, retains item. Proposed hidden d6 ch8_pavement_plate need 4, +1 if flag is set; immediate success advances to shops, failure terminal 08-F01. No required item or check; no new collectibles. Proposed one-shot inquiry state if necessary. No new engine requirements assumed; validate existing check/modifier shape during graph assembly. Preserve earlier route/approach markers whether or not explicitly reflected. Use actual inventory checks rather than stale Ch7 entry tally.

## Validation / restrictions
- Current storyboard/game main SHAs verified; branch created directly from current storyboard main. This is a review-only docs checkpoint following the early Chapter 7 collaboration pattern.
- No changes to Chapters 0–7, manifest, artwork or gameplay files. No PR, merge, publish, or deploy.
- After the coherent opening batch is ready, stage editable review JSON on this branch, then commit incremental changes and keep the documentation in sync. When assembled, run canonical sync and storyboard QA and audit all narrative/item/state routes. Partial docs drafts are not eligible for full runtime validation.
- Exact context capacity not available; checkpoint after each meaningful group, and prepare handoff before beginning a group likely to exceed context.
