# Chapter 8 — Narrative production register
Working title: There Goes the Neighborhood. Status: opening incident in review. Owner ruling 2026-12-24: Chapter 8 neighborhood, Chapter 9 home/finale. See CH8_NARRATIVE_CHECKPOINT.md for text, exact proposed routes, source pins and continuation.

## Incident and narrative coverage

| Review range | Incident | Status | Dependencies / convergence |
| --- | --- | --- | --- |
| 08.01 | Actual neighborhood arrival | Proposed | All Ch7 survivors; no flag or inventory changes |
| 08.02–04 | Pavement reconditioning, worker and Focus | Proposed | Safe path available; no required item, roll, or fatality |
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
| neighborhood/pavement_works#portraitBackground | Background | Closer composition for human municipal worker conversation |
| ch8_municipal_worker | NPC | Human worker, reassuring and competent within limited role; no mandatory costume or name yet |
| ch8_pavement_reconditioner | Focus A | Three-stage mechanical operation with crisp REMOVE / CLEAN / STACK labels |
| neighborhood/pedestrian_crossing | Main | Safe pedestrian crossing, recognizably actual neighborhood; no need for multiple state variants at present |
| neighborhood/neighbor_garden | Main | Gate and accessible garden of familiar neighbor; modest lived-in property; exact technology TBD |
| neighborhood/neighbor_garden#portraitBackground | Background | Closer garden context |
| ch8_neighbor | NPC | Familiar human neighbor; no name or family role specified yet |

No artwork generated, no catalog changes, no conditional-state variants requested yet.

## Existing-item callback candidates (not approved interactions)
Check actual `has` at use; item mark predicates only where relevant. Retain items unless explicit story consequence. No new item mandatory.
| Item ID | Candidate payoff |
| --- | --- |
| termination_notice | Optional SHOW to neighbor or residential service; distinguish acknowledgement and disputed notice; never assume possession |
| timing_clicker | Practical timing or callback to six-second applause; avoid making every use a timed puzzle |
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
Opening reads/writes no existing flags or items. No new collectibles. No dice yet. No fatalities yet. Proposed one-shot inquiry state if necessary, not a registered flag. No new engine requirements. Preserve all inputs, including the earlier route and approach markers, whether or not explicitly reflected. Use actual inventory checks rather than stale Ch7 entry tally.

## Validation / restrictions
- Current storyboard/game main SHAs verified; branch created directly from current storyboard main. This is a review-only docs checkpoint following the early Chapter 7 collaboration pattern.
- No changes to Chapters 0–7, manifest, artwork or gameplay files. No PR, merge, publish, or deploy.
- When assembled, run canonical sync and storyboard QA and audit all narrative/item/state routes. Partial docs drafts are not eligible for full runtime validation.
- Exact context capacity not available; checkpoint after each meaningful group, and prepare handoff before beginning a group likely to exceed context.
