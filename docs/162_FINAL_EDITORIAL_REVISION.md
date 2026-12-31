# Final editorial revision (review branch)

**Branch:** `review/editorial-storyboard-20261230`, from `main` `cdc281f6ec6e58d0927509841bb89bc8958af78a`. Not merged, not published. The game branch `review/editorial-game-20261230` (game docs/122) pins **`62e8715892178d255feb85becd52d0485c98aa3f`**, the last commit here that changes `story/`. Later commits change documents only.

**Authority:** the approved package, branch `docs/final-editorial-implementation-20261230` commit `0fb63ac64f62b8d629379fbc2e773506f872b617`, `docs/final-editorial/`: 46 editorial decisions (ED001 to ED046) and 30 release corrections, 76 in all, 168 manifest entries. The package was read, never merged, and no part of it is a runtime file. **Not authorized:** merge, publication, release, tag, deployment.

## 1. Commits

| Commit | Change |
|---|---|
| `272532b8` | Batch A: Prologue and Chapter 1 |
| `fa46dd49` | Batch B: Chapters 2 and 3, and the three antidote items |
| `55a5387c` | Batch C: Chapters 4 and 5, and the three popup bodies |
| `5b8b8d7f` | Batch D: Chapters 6 and 7 |
| `570e1c34` | Batch E: Chapters 8 and 9 |
| `d5a739ae` | Batch F: whole-game reconciliation (Chapters 4 to 8) |
| `62e87158` | The revision record, its check, and the suites that read the earlier wording. **The game pins this commit.** |
| the commit after it | This document. |

## 2. What the record proves

`docs/editorial/EDITORIAL_REVISION_162.json` holds every change: 12 files, 149 nodes, 221 line ranges (146 and 203 before the correction of section 3a), each node with the decisions that changed it, and the Git blob of each file before and after. `node tools/sync/editorial-record.mjs` checks it. The change can be undone exactly, so every earlier proof (Chapters 6 to 9 rebuild their approved narrative byte for byte) still runs, on the text as it was approved then.

The graph has the same 954 nodes in the same order, 10 chapters and 42 fatalities. No node, card, item, check, roll, grant, fee or ending was removed or changed. What is new, besides wording:

- **11 cards**, each the approved wording for a state that had none: `instructions_first_try` and `complaint_first_try` (FR23), `examine_bin_first` at two nodes (FR26), `bench`, `opposite_bench`, `panel_cushion` and `panel` at two nodes (FR29), `taxi_stand` (FR32), `automatic_unpromised` (ED028). Each goes where the card beside it goes; only the label or the opening line differs.
- **11 flags**: `ch2_dosed_while_infected` (FR17), `ch4_lot58_asked_again` (ED041), `ch6_food_dinner_retreat` (ED023, FR33), `ch7_car_toilet_known` (FR29), `ch7_taxi_confirm_seen` (FR31), and `return_via` and `return_copy` for each of Chapters 7, 8 and 9. No flag was removed, so an old save gains them at their first value.

**Return copy.** A choice that leads back to a node sets `chN_return_via`. The node reads it once on arrival into `chN_return_copy`, clears it, and shows the approved return line. Any other arrival shows the full first passage. It uses conditions the model already had; there is no new engine or tool behavior.

## 3. Readings of the package to confirm

1. **FR29, opposite bench.** "The view of the cushion" is applied on every boarding by that card, as the approved result line reads.
2. **FR29, old saves.** A save made after the player already met the car's toilet starts without `ch7_car_toilet_known`, so it sees the neutral labels until the toilet is shown or named again.
3. **FR31, taxi.** Returning from the saved ticket (`ch7_taxi_save_ticket`, `return_1`) counts as a return to the taxi's question. The confirmation drops "Splendid!" only for a valid destination, and starts again with each new taxi.
4. **FR26.** The spoon card appears only after the bin has been inspected; until then the new card leads to it.
5. **FR28.** The cabinet's first passage follows whether the handle has been retrieved. Restoring it needs the handle, so one condition covers both states.
6. **Three handoffs with a paragraph break** (ED031, FR39, ED035) and the Chapter 6 auxiliary sign (FR28) use two line breaks, which is how the model separates a sign or a paragraph.
7. **Four manifest nodes are deliberately unchanged:** three of FR23's seashell nodes and `ch5_bin_inspect` (FR26). Their entries are guards and dependencies, not wording.
8. **FR17, one surface has no approved line.** Using the antidote straight from the open kit, before or after reading its label, has no authored result for any player, infected or not: the player returns to the exit, which shows its approved follow-up passage. The package asks for that feedback to be checked before anything is added, so no copy was written. **Superseded on 2026-12-31 by the owner's correction in section 3a.**

## 3a. Correction, 2026-12-31: using the antidote straight from the kit

Owner-approved extension of FR17, on branch `agent/final-release-antidote-20261231`. The PMO accepted readings 1 to 7 as they stand, and replaced reading 8 with this.

Using the antidote straight from an open kit rolled its check and returned the player to the exit without a word. The same antidote used from the inventory already said what happened. The six direct-use cards now say the same thing, in the same approved words:

| Kit | Card, label unread | Card, label read |
|---|---|---|
| Public | `public_kit_focus` / `use_public_from_open_kit` | `public_kit_read_focus` / `use_public_after_read` |
| Maintenance | `maintenance_kit_focus` / `use_maintenance_from_open_kit` | `maintenance_kit_read_focus` / `use_maintenance_after_read` |
| Customs | `customs_kit_focus` / `use_customs_from_open_kit` | `customs_kit_read_focus` / `use_customs_after_read` |

| Before the dose | The check passes | The check fails |
|---|---|---|
| Infected (spores, thorn or both) | The injector clicks and empties. The unsettling biological sensations fade. An indicator confirms complete reversal of botanical contamination. | The expired medicine has no effect. The troubling biological signs remain exactly as they were. |
| Clean | The injector clicks. You feel exactly as you did before, only punctured. | The injector clicks. You feel exactly as you did before, only punctured. |

- **No new wording.** Each card's two result lists were copied by program from the inventory action of the same kit (`public_exit_staging`, `maintenance_exit_staging`, `customs_exit`), and so were the two effects that note an infection before the dose.
- **Order of effects.** A cured player has no infection flags left when the result is chosen. As for the inventory action, the card first sets `ch2_dosed_while_infected` if either infection flag is up, then rolls, then clears the flags on a pass, and the result reads that flag. A cured player therefore gets the cure line, not the clean one. No flag is new: FR17 introduced this one.
- **Nothing else changes.** The checks (`ch2_*_kit_direct`, `ch2_*_kit_read_use`), their dice, needs and modifiers, the kit flags (`*_kit_handled`, `*_kit_spent`), the destinations and the exits' own passages are as they were. The inventory actions are untouched.
- **Record.** The three unread kit nodes are new in the revision record, under FR17 (`tools/sync/editorial-record.mjs`, `EXTENDED`); the three read ones were already there. Rebuilt with the same base and manifest: 149 nodes, 221 line ranges, 76 decisions.
- **Proof.** The game proves every route, label state, infection and outcome in its engine and in both browsers (game docs/122).

## 4. Disposition by decision

"Entries" is the manifest's count. Every entry was applied by exact match on its named node, field or card. No search and replace was run and no node was replaced whole.

| ID | Batch | Entries | Nodes and items changed | Form | Disposition |
|---|---|---|---|---|---|
| ED001 | A | 1 | `personal_effects_handoff` | wording | Applied |
| ED002 | A | 1 | `expo_reception_handoff` | wording | Applied |
| ED003 | A | 1 | `badge_registration` | wording | Applied |
| ED004 | A | 1 | `dinner_arrival` | wording | Applied |
| ED005 | A | 1 | `martin_bedroom` | wording | Applied |
| ED006 | A | 1 | `bathroom_fake_flush` | wording | Applied |
| ED007 | B | 1 | `end_public` | wording; conditional text | Applied |
| ED008 | B | 4 | `public_exit_staging`, `maintenance_exit_staging`, `customs_exit` | wording; conditional text, flag | Applied |
| ED009 | B | 1 | `gardener_choices` | wording | Applied |
| ED010 | B | 1 | `gardener_review` | wording | Applied |
| ED011 | B | 1 | `spore_garden` | wording | Applied |
| ED012 | B | 1 | `photo_verification` | wording | Applied |
| ED013 | B | 1 | `authentic_urgency_reply` | wording | Applied |
| ED014 | B | 1 | `door_reverse_end` | wording | Applied |
| ED015 | C | 5 | `hotel_auction_reopen_53`, `hotel_bride_ring_bathroom`, `hotel_groom_show_ring`, `hotel_groom_directions_to_lavatory`, `hotel_auctioneer_restroom_inventory` | wording | Applied |
| ED016 | C | 2 | `hotel_isolator_entire`, `hotel_commodore_bixby` | wording | Applied |
| ED017 | C | 1 | `hotel_stall_public_corridor_walk` | wording | Applied |
| ED018 | C | 2 | `hotel_chair_staff_escort` | wording | Applied |
| ED019 | C | 4 | `hotel_staff_lavatory_move_boxes`, `hotel_staff_lavatory_temporary_use_permit`, `hotel_bridal_autofit_survived`, `hotel_bridal_corridor_exit` | wording; conditional text, flag | Applied |
| ED020 | C | 3 | `fence_building_trapped_occupant`, `rescue_retract` | wording; conditional text | Applied |
| ED021 | C | 1 | `shutdown_staff` | wording | Applied |
| ED022 | C | 1 | `fatal_please_remain_dispersed` | wording; popup body | Applied |
| ED023 | D | 2 | `ch6_food_dinner_watch`, `ch6_food_dinner_challenge` | wording; conditional text, flag | Applied |
| ED024 | D | 1 | `ch6_pudding_rescue` | wording | Applied |
| ED025 | D | 1 | `ch6_dispatch_unwrapped` | wording | Applied |
| ED026 | D | 1 | `ch6_food_vegetation` | wording; conditional text | Applied |
| ED027 | D | 1 | `ch7_pneumatic_verify` | wording; conditional text | Applied |
| ED028 | D | 1 | `ch7_pneumatic_returned` | wording; card, card condition, conditional text, flag | Applied |
| ED029 | D | 1 | `ch7_car_toilet_motion` | wording | Applied |
| ED030 | D | 4 | `ch7_car_first_road`, `ch7_mono_depart`, `ch7_pneumatic_returned`, `ch7_residential_collection` | wording; card, card condition, conditional text, flag | Applied |
| ED031 | E | 1 | `ch8_neighbor_gate`, `ch8_garden` | wording; conditional text, flag | Applied |
| ED032 | E | 1 | `ch8_shops_approach`, `ch8_grocer`, `ch8_post_box`, `ch8_post_confirmation` | wording; conditional text, flag | Applied |
| ED033 | E | 2 | `ch8_utility_crossing`, `ch8_bridge_control`, `ch8_bridge_commit` | wording; conditional text, flag | Applied |
| ED034 | E | 2 | `ch8_news_taken`, `ch9_kitchen_bulletin` | wording; flag | Applied |
| ED035 | E | 1 | `ch8_f04` | wording | Applied |
| ED036 | E | 2 | `ch8_last_houses` | wording | Applied |
| ED037 | E | 1 | `ch9_capsule_focus` | wording | Applied |
| ED038 | E | 2 | `ch9_kitchen`, `ch9_kitchen_plant` | wording; conditional text, flag | Applied |
| ED039 | F | 1 | `hotel_ring_slips` | wording | Applied |
| ED040 | F | 1 | `hotel_boiler_pressure_intro` | wording; conditional text | Applied |
| ED041 | F | 2 | `hotel_staff_lavatory_storage`, `hotel_staff_lavatory_move_boxes` | wording; conditional text, flag | Applied |
| ED042 | F | 1 | `ch5_pav_rep_escort_demo` | wording | Applied |
| ED043 | F | 1 | `ch6_food_dinner_foam` | wording | Applied |
| ED044 | F | 1 | `ch7_car_automatic` | wording | Applied |
| ED045 | F | 2 | `ch7_taxi_neck`, `ch8_pavement_machine` | wording; flag | Applied |
| ED046 | F | 1 | `ch7_pneumatic_destination_dispatch` | wording | Applied |
| FR08 | A | 1 | `street_expo` | wording | Applied |
| FR12 | A | 1 | `orientation_storage` | wording; conditional text | Applied |
| FR13 | A | 1 | `comfort_offer` | wording; conditional text | Applied |
| FR14 | A | 1 | `foyer_attempt` | wording | Applied |
| FR15 | A | 1 | `service_breach` | wording | Applied |
| FR16 | B | 6 | `public_kit_read_focus`, `maintenance_kit_read_focus`, `customs_kit_read_focus` | wording | Applied |
| FR17 | B | 9 | `public_exit_staging`, `maintenance_exit_staging`, `customs_exit`, `public_kit_read_focus`, `maintenance_kit_read_focus`, `customs_kit_read_focus` | wording; conditional text, flag | Applied |
| FR18 | B | 1 | `attendant_greeting` | wording | Applied |
| FR19 | B | 1 | `backstage_exit` | wording | Applied |
| FR20 | B | 5 | `locomotion_fail`, `paper_problem_end`, `door_dash_fail`, `door_reverse_end`, `backstage_exit` | wording | Applied |
| FR23 | C | 8 | `hotel_seashell_room`, `hotel_seashell_inspect`, `hotel_seashell_instructions`, `hotel_seashell_complaint`, `hotel_bridal_lavatory_park_exit` | wording; card, card condition, conditional text | Applied |
| FR24 | C | 1 | `hotel_chair_ring_focus` | wording | Applied |
| FR25 | C | 1 | `ch5_pav_hat_fold` | wording | Applied |
| FR26 | C | 3 | `ch5_gate_approach`, `ch5_gate_post` | wording; card, card condition | Applied |
| FR27 | C | 13 | `hotel_service_park_exit`, `hotel_bridal_corridor_park_exit`, `hotel_bridal_lavatory_park_exit`, `service_gate_exit`, `dispatch_gate_exit`, `ch5_grounds_towpath_exit`, `ch5_grounds_service_road`, `ch6_exit_public_walkway`, `ch6_exit_exhibition_side`, `ch6_exit_staff_passage`, `ch6_exit_dispatch_road`, `ch7_final_exit`, `ch8_front_door` | wording | Applied |
| FR28 | D | 2 | `ch6_pressure_cabinet`, `ch6_wc_repaired` | wording; conditional text | Applied |
| FR29 | D | 13 | `ch7_car_salesman`, `ch7_car_door`, `ch7_car_interior`, `ch7_car_chauffeur`, `ch7_car_chauffeur_inner`, `ch7_car_toilet`, `ch7_car_privacy`, `ch7_car_board_toilet`, `ch7_car_board_opposite` | wording; card, card condition, conditional text, flag | Applied |
| FR30 | D | 5 | `ch7_car_door`, `ch7_car_toilet`, `ch7_car_selector`, `ch7_car_mode`, `ch7_car_underseat` | wording; card, card condition, conditional text, flag | Applied |
| FR31 | D | 4 | `ch7_car_feedback`, `ch7_taxi_home`, `ch7_taxi_exception`, `ch7_taxi_save_ticket`, `ch7_taxi_destination_confirm`, `ch7_taxi_ready` | wording; card, conditional text, flag | Applied |
| FR32 | D | 2 | `ch7_car_feedback`, `ch7_taxi` | wording; card, conditional text, flag | Applied |
| FR33 | D | 3 | `ch6_tray_race`, `ch6_food_dinner_commit`, `ch6_scullery_tray` | wording; flag | Applied |
| FR34 | D | 1 | `ch6_pudding_fatal` | wording | Applied |
| FR35 | D | 2 | `ch7_mono_assembly`, `ch7_mono_connections`, `ch7_pneumatic_loading` | wording; conditional text, flag | Applied |
| FR36 | E | 1 | `ch8_residential_lane` | wording | Applied |
| FR37 | E | 1 | `ch8_residential_lane` | wording | Applied |
| FR38 | E | 1 | `ch8_news_commit` | wording | Applied |
| FR39 | E | 6 | `ch8_neighbor_gate`, `ch8_garden`, `ch8_arrival_record`, `ch8_arrival_correction`, `ch8_refuse_label`, `ch8_refuse_paper_offer`, `ch8_lighting_control`, `ch8_lighting_band_offer`, `ch9_clock`, `ch9_finished`, `ch9_token_offer` | wording; conditional text, flag | Applied |
| FR40 | E | 1 | `ch9_capsule` | wording | Applied |
| FR61 | D | 1 | `ch7_automobile` | wording | Applied |
| FR74 | C | 2 | `fatal_stall_final_occupancy`, `fatal_lot61_folded` | wording; popup body | Applied |

## 5. Checks

Run on this branch, 2026-12-30: canon check, editorial record, QA smoke, death export `--check`, Prologue static, the Chapter 3 to 9 suites, both Chapter 3 reference suites, the art integration checks of Chapters 6 to 9, and the sync QA all pass. In Chromium and Firefox: the Chapter 5 reader 28/28, the storyboard viewer 32/32, the timeline 136/136, the artwork preview 64/64. The Pages site and the art lab suites have no failures. The Chapter 6 artwork browser suite passes 22/22.

These are source and local browser checks. Nothing here was checked on a published page.
