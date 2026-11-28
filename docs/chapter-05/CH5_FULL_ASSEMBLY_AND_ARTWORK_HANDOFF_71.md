# Chapter 5 — full assembly, condition ledger and artwork handoff / 71

Date: 2026-11-28 (America/New_York). Branch `story/ch5-later-section-assembly-20261127`, draft PR #48. Implements [handoff 70](CLAUDE_FULL_CHAPTER_ASSEMBLY_HANDOFF_70.md) against the [audit 69](WHOLE_NARRATIVE_COVERAGE_AND_EXIT_AUDIT_69.md) baseline.

**Status:** complete narrative assembly for Nate's assembled-story review. **Not** artwork production (every Chapter 5 image record is an unproduced `not-started` demand), **not** game integration (`development.notForGameplay=true`; the death export intentionally skips it), **not** merged or published. The chapter title is a provisional label; *A Little Privacy* remains a working title only.

## What was built

| File | Content |
| --- | --- |
| `story/chapters/chapter-05.draft.json` | One canonical chapter: 180 nodes, 299 choices (+4 USE/SHOW entries) |
| `story/storyboard-manifest.json` | Chapter 5 appended after Chapters 0–4 (review branch only) |
| `story/storyboard-layout.json` | Chapter 5 timeline: 19 incident groups, every node once |
| `story/items.draft.json` | Five new items appended; earlier definitions untouched |
| `story/artwork.draft.json` | 56 scene, 2 portrait (+2 conversation backgrounds), 5 item (slot + inspect) and 12 death demands, all `not-started` |
| `tools/storyboard/qa-ch5-chapter.mjs` + `qa-fixtures/ch5-acceptance.json` | Whole-chapter route/state audit (PR CI) |
| `tools/storyboard/qa-ch5-browser.js` | Chapter 5 viewer check, Chromium + Firefox (PR CI) |
| `docs/chapter-05/CH5_SOURCE_TO_NODE_MAP_71.tsv` | Record/section → node coverage map (181 rows) |

`story/review/chapter-05-later-park/` stays byte-identical as the approved subsection record; its QA still runs. The 51 earlier records are unchanged (verified against their preservation manifest).

## Counts and definitions

- **Nodes / choices:** 180 nodes; 299 player cards (BEGIN AGAIN restart cards excluded); 4 contextual USE/SHOW entries.
- **Nonfatal terminal entries (4):** `canal_towpath` → `ch5_grounds_towpath_exit`; `dispatch_gate` → `dispatch_gate_exit`; `service_pedestrian_gate` → `service_gate_exit`; `service_road` → `ch5_grounds_service_road`. The service road is one node with launched/walked provenance (`ch5_exit_approach`), not a fifth destination. All end "END CHAPTER 5." with no Chapter 6 hand-off.
- **Fatal presentations (12):** one node each; shared routes point at the same node (gate timing/climb; fence squeeze/climb; robot base/stapler; launch base/PASSENGER).
- **Hidden-d6 check families (21) / check ids (24):** the three extra ids are the explicit +1 commitment variants (escort clicker, robot stapler, PASSENGER). Variants sit on mutually exclusive cards; the audit proves no run rolls two variants of one family.

### Fatal register

| Title | Node | Art key | Reached by |
| --- | --- | --- | --- |
| DON’T WHIZ ON THE ELECTRIC FENCE! | `ch5_open_fatal_well_grounded` | `security_park/dont_whiz` | ch5_open_shrub_discovery/urinate_shrub (certain); ch5_open_squirrels/urinate_shrub (certain) |
| SQUEAKY CLEAN | `ch5_rest_fatal_squeaky_clean` | `security_park/squeaky_clean` | ch5_restroom_door/slip_shutter (certain) |
| READ ONLY | `ch5_robot_read_only` | `security_park/read_only` | ch5_robot_pickup/struggle (ch5_robot_struggle fail); ch5_robot_pickup/jam_stapler (ch5_robot_struggle_stapler fail) |
| CLEAR THE DECK | `ch5_lake_fatal_clear_the_deck` | `security_park/clear_the_deck` | ch5_lake_boat_countermeasures/steer (ch5_lake_steer fail) |
| BYCATCH | `ch5_lake_fatal_bycatch` | `security_park/bycatch` | ch5_lake_boat_countermeasures/swim (ch5_lake_swim fail) |
| UNDER COVER | `ch5_boathouse_fatal_under_cover` | `security_park/under_cover` | ch5_boathouse_storage_active/follow_strip (ch5_boathouse_load_strip fail) |
| NOTHING TO HIDE | `ch5_bin_fatal_nothing_to_hide` | `security_park/nothing_to_hide` | ch5_bin_recess/use_bin_as_toilet (certain) |
| CLOSED TO THE PUBLIC | `ch5_gate_fatal_closed_to_the_public` | `security_park/closed_to_the_public` | ch5_gate_approach/step_through (ch5_gate_timing fail); ch5_gate_approach/climb_gate (ch5_gate_climb fail) |
| PERIMETER COMPLETE | `fatal_perimeter_complete` | `security_park/perimeter_complete` | fence_arrival/climb_fence (ch5_later_fence_climb fail); fence_release/squeeze_past (ch5_later_fence_release fail) |
| PLEASE REMAIN DISPERSED | `fatal_please_remain_dispersed` | `security_park/please_remain_dispersed` | foam_arrival/ride_foam (ch5_later_foam_climb fail) |
| PADDED FOR YOUR PROTECTION | `ch5_grounds_fatal_padded` | `security_park/padded_for_your_protection` | ch5_grounds_lane_reset/cross_lane (ch5_intrusion_lane fail) |
| OFF TARGET | `ch5_grounds_fatal_off_target` | `security_park/off_target` | ch5_grounds_evacuation_apron/launch_direct (ch5_evacuation_launch fail); ch5_grounds_spring_adjuster/launch_passenger (ch5_evacuation_launch_passenger fail) |

### Check register

| Family | Need | Check id(s) | Failure | Authority |
| --- | --- | --- | --- | --- |
| Hat memory | 4 | `ch5_hat_memory` | nonfatal | 55-56 |
| Disconnect shrub cable | 4 | `ch5_shrub_cable` | nonfatal | 05-06 |
| Cross in commotion | 4 | `ch5_commotion_crossing` | nonfatal | 08-09 |
| Follow representative timing | 4 | `ch5_rep_timing`, `ch5_rep_timing_clicker` (+1) | nonfatal | 45-46 |
| Resist mechanical dog | 4 | `ch5_dog_resist` | nonfatal | 16-18 |
| Struggle out of Public Protector | 6 | `ch5_robot_struggle`, `ch5_robot_struggle_stapler` (+1) | READ ONLY | 20-23 |
| Steer security boat | 4 | `ch5_lake_steer` | CLEAR THE DECK | 27-29 |
| Swim clear of capture net | 5 | `ch5_lake_swim` | BYCATCH | 27-29 |
| Time internal gate | 4 | `ch5_gate_timing` | CLOSED TO THE PUBLIC | 36-37 |
| Climb internal gate | 5 | `ch5_gate_climb` | CLOSED TO THE PUBLIC | 36-37 |
| Run folding boathouse aisle | 4 | `ch5_boathouse_aisle` | nonfatal | 39-40 |
| Follow yellow load-travel strip | 5 | `ch5_boathouse_load_strip` | UNDER COVER | 39-40 |
| Reach captured-boat latch | 4 | `ch5_boathouse_cage_latch` | nonfatal | 40-41 |
| Property parcel intact | 3 | `ch5_property_parcel` | nonfatal | 44-45, 53-54 |
| Squeeze over spring-return fence section | 3 | `ch5_later_fence_release` | PERIMETER COMPLETE | 51 |
| Climb rising fence | 3 | `ch5_later_fence_climb` | PERIMETER COMPLETE | 51 |
| Climb expanding foam | 3 | `ch5_later_foam_climb` | PLEASE REMAIN DISPERSED | 51 |
| Sprint backwards walkway | 4 | `ch5_walkway_sprint` | nonfatal | 57-58 |
| Cross intrusion-response lane | 4 | `ch5_intrusion_lane` | PADDED FOR YOUR PROTECTION | 59-60 |
| Tip marker cart | 4 | `ch5_marker_tip` | nonfatal | 63-64 |
| Evacuation launch | 4 | `ch5_evacuation_launch`, `ch5_evacuation_launch_passenger` (+1) | OFF TARGET | 67-68 |

Representation choice (not a design change): the clicker is an explicit +1 card shown only with an actually held clicker (review 45 gives it its own card; audit 69/handoff 70 class it as an explicit commitment; review 46's "+1 if actually held" would also allow a passive modifier — collapse to one check with `mods:[{if:{has:"timing_clicker"},add:1}]` if Nate prefers).

## Route joins

| Join node | Entered from | Provenance flag |
| --- | --- | --- |
| `ch5_park_edge` | chapter start (all three Chapter 4 park exits) | `ch4_exit_route` (read only) |
| `ch5_restroom_door` | hat, cable, stapler, commotion, escort timing, representative distraction | `ch5_crossing_method` |
| `ch5_pond_keeper` | failed commotion / failed escort timing | `ch5_pond_drenched`, `ch5_crossing_method=pond_diversion` |
| `ch5_dog_yard` | behind the stands; Examiner Badge technical access | `ch5_dog_yard_via` |
| `ch5_protector_intro` | behind the stands; dog yard path | `ch5_protector_via` |
| `ch5_park_map` | robot carry; following the robot | `ch5_map_arrival` |
| `ch5_lake_landing` | staff passage (dog outcomes, robot escape, STAFF AMENITIES sign); map lake path | `ch5_lake_via` |
| `ch5_long_way` | LEAVE THE BOAT AND WALK AROUND THE LAKE | — |
| `ch5_property_station` | keeper runoff directions; map service track; internal gate; boat dispatch; boathouse rear exit | `ch5_station_via` |
| `later_park_arrival` | station continuation (redeem or skip), once | — |
| `ch5_walkway_arrival` | depot CONTINUE THROUGH THE SECURITY GROUNDS | `ch5_depot_variant` |

## Inventory ledger

| Item | Given at | Taken at | Gated at |
| --- | --- | --- | --- |
| `acting_director_badge` | — | — | control_hut/acting_director_badge |
| `broken_property_bits` | ch5_property_station/collect_broken_waiting<br>ch5_station_broken/take_broken_bits | — | — |
| `ch5_foam_release_cartridge` | take_cartridge | ch5_grounds_hatch_release | ch5_grounds_underside/dissolve_hatch_seal |
| `desk_plant` | ch5_property_station/collect_intact_waiting<br>ch5_station_intact/collect_belongings | — | — |
| `expo_examiner_badge` | — | — | ch5_pav_rep_footprints/show<br>ch5_pav_rep_footprints/show_badge<br>ch5_pav_rep_hub/show<br>ch5_pav_rep_hub/show_badge<br>ch5_pav_rep_refusal/show<br>ch5_pav_rep_refusal/show_badge |
| `family_portrait_photo` | — | — | ch5_rest_lens/cover_family_portrait_photo |
| `lot_53_dispute_ticket` | — | ch5_bin_inspect/feed_lot_53_dispute_ticket<br>ch5_bin_spoon/feed_lot_53_dispute_ticket | ch5_bin_inspect/feed_lot_53_dispute_ticket<br>ch5_bin_inspect/show_lot_53_dispute_ticket<br>ch5_bin_spoon/feed_lot_53_dispute_ticket<br>ch5_bin_spoon/show_lot_53_dispute_ticket<br>ch5_pav_hat_paper/paper_lot_53_dispute_ticket<br>ch5_rest_lens/cover_lot_53_dispute_ticket |
| `park_boathook` | ch5_boathouse_cabinet/take_boathook | — | ch5_grounds_walkway_belt/boathook_loop |
| `park_maintenance_cloth` | ch5_keep_conversation/take_cloth<br>ch5_lake_cloth_crossing/recover_cloth | ch5_lake_boat_countermeasures/cover_camera | ch5_lake_boat_countermeasures/cover_camera<br>ch5_rest_lens/cover_cloth |
| `park_teaspoon` | ch5_bin_spoon | — | ch5_gate_approach/use_teaspoon_cover<br>ch5_gate_post/use<br>ch5_gate_post/use_teaspoon_cover |
| `pavilion_temporary_staff_pass` | — | — | control_hut/pavilion_temporary_staff_pass<br>fence_building_approach/pavilion_temporary_staff_pass |
| `property_claim_ticket` | — | ch5_bin_inspect/feed_property_claim_ticket<br>ch5_bin_spoon/feed_property_claim_ticket<br>ch5_property_station/redeem_claim | ch5_bin_inspect/feed_property_claim_ticket<br>ch5_bin_inspect/show_property_claim_ticket<br>ch5_bin_spoon/feed_property_claim_ticket<br>ch5_bin_spoon/show_property_claim_ticket<br>ch5_pav_hat_paper/paper_property_claim_ticket<br>ch5_property_station/redeem_claim<br>ch5_rest_lens/cover_property_claim_ticket |
| `red_stapler` | ch5_property_station/collect_intact_waiting<br>ch5_station_intact/collect_belongings | ch5_pav_demo_mode/stapler_jam<br>ch5_robot_pickup/jam_stapler fail<br>ch5_robot_pickup/jam_stapler pass | ch5_pav_demo_mode/stapler_jam<br>ch5_robot_pickup/jam_stapler |
| `rubber_band_ball` | ch5_property_station/collect_intact_waiting<br>ch5_station_intact/collect_belongings | ch5_yard_handler/use_ball<br>ch5_yard_lead/use_ball_charge | ch5_yard_handler/use_ball<br>ch5_yard_lead/use_ball_charge<br>fence_release/rubber_band_ball |
| `termination_notice` | — | ch5_bin_inspect/feed_termination_notice<br>ch5_bin_spoon/feed_termination_notice | ch5_bin_inspect/feed_termination_notice<br>ch5_bin_inspect/show_termination_notice<br>ch5_bin_spoon/feed_termination_notice<br>ch5_bin_spoon/show_termination_notice<br>ch5_pav_hat_paper/paper_termination_notice<br>ch5_rest_lens/cover_termination_notice |
| `timing_clicker` | ch5_property_station/collect_intact_waiting<br>ch5_station_intact/collect_belongings | — | ch5_pav_rep_escort_demo/follow_timing_clicker |

Rules enforced by the audit: no give of an held item, no restoration of anything consumed in Chapter 5 or earlier (the cloth placed on the boat camera is the one approved place-and-recover pair), no take of an item not held, only approved Chapter 5 items or the deposited parcel subset appear, and every incoming item is still held at a nonfatal ending unless an approved consumption removed it (stapler, ball, claim ticket, fed papers).

## Condition ledger (flags written by Chapter 5)

Chapter 5 writes only `ch5_` flags; earlier flags (`ch4_exit_route`, `property_record`, `retained_item`, infections, fees) are read, never written.

| Flag | Values | Written at | Read at |
| --- | --- | --- | --- |
| `ch5_actor_ally` | true | `ch5_yard_lead/resist pass` | write-only (record/provenance) |
| `ch5_actor_pinned` | true | `ch5_yard_lead/let_go` | write-only (record/provenance) |
| `ch5_actor_staff_vouch` | true | `ch5_yard_lead/resist pass` | write-only (record/provenance) |
| `ch5_aisle_manual_ratchet_engaged` | true | `ch5_boathouse_cabinet` | write-only (record/provenance) |
| `ch5_announcer_disowns_player` | true | `ch5_yard_lead/resist fail` | write-only (record/provenance) |
| `ch5_automatic_collection_ridden` | true | `ch5_boathouse_dispatch` | write-only (record/provenance) |
| `ch5_behind_stands_via` | "hedge_path", "service_hatch" | `ch5_keep_hatch_answer/continue`, `ch5_rest_service_passage/continue` | `ch5_keep_behind_stands` |
| `ch5_bin_copy` | "claim_all", "claim_three", "lot53", "notice_plain", "notice_review", "notice_signed" | `ch5_bin_inspect/feed_lot_53_dispute_ticket`, `ch5_bin_inspect/feed_property_claim_ticket`, `ch5_bin_inspect/feed_termination_notice`, `ch5_bin_spoon/feed_lot_53_dispute_ticket`, `ch5_bin_spoon/feed_property_claim_ticket`, `ch5_bin_spoon/feed_termination_notice` | `ch5_bin_copy` |
| `ch5_bin_copy_retained` | true | `ch5_bin_feed` | write-only (record/provenance) |
| `ch5_bin_feeding` | "lot_53_dispute_ticket", "property_claim_ticket", "termination_notice" | `ch5_bin_inspect/feed_lot_53_dispute_ticket`, `ch5_bin_inspect/feed_property_claim_ticket`, `ch5_bin_inspect/feed_termination_notice`, `ch5_bin_spoon/feed_lot_53_dispute_ticket`, `ch5_bin_spoon/feed_property_claim_ticket`, `ch5_bin_spoon/feed_termination_notice` | write-only (record/provenance) |
| `ch5_bin_hat_unfolded` | false, true | `ch5_bin_inspect/feed_lot_53_dispute_ticket`, `ch5_bin_inspect/feed_property_claim_ticket`, `ch5_bin_inspect/feed_termination_notice`, `ch5_bin_inspect/show_lot_53_dispute_ticket`, `ch5_bin_inspect/show_property_claim_ticket`, `ch5_bin_inspect/show_termination_notice` +6 | `ch5_bin_feed`, `ch5_bin_show` |
| `ch5_bin_inspected` | true | `ch5_bin_inspect` | `ch5_gate_approach/back_to_bin`, `ch5_gate_post/back_to_bin` |
| `ch5_bin_reading` | "claim_all", "claim_three", "lot53", "notice_plain", "notice_review", "notice_signed" | `ch5_bin_inspect/show_lot_53_dispute_ticket`, `ch5_bin_inspect/show_property_claim_ticket`, `ch5_bin_inspect/show_termination_notice`, `ch5_bin_spoon/show_lot_53_dispute_ticket`, `ch5_bin_spoon/show_property_claim_ticket`, `ch5_bin_spoon/show_termination_notice` | `ch5_bin_show` |
| `ch5_bin_returned` | true | `ch5_bin_feed`, `ch5_bin_show`, `ch5_gate_approach/back_to_bin`, `ch5_gate_post/back_to_bin` | `ch5_bin_inspect` |
| `ch5_bin_showing` | "lot_53_dispute_ticket", "property_claim_ticket", "termination_notice" | `ch5_bin_inspect/show_lot_53_dispute_ticket`, `ch5_bin_inspect/show_property_claim_ticket`, `ch5_bin_inspect/show_termination_notice`, `ch5_bin_spoon/show_lot_53_dispute_ticket`, `ch5_bin_spoon/show_property_claim_ticket`, `ch5_bin_spoon/show_termination_notice` | `ch5_bin_show` |
| `ch5_bin_shown_lot_53_dispute_ticket` | true | `ch5_bin_inspect/show_lot_53_dispute_ticket`, `ch5_bin_spoon/show_lot_53_dispute_ticket` | `ch5_bin_inspect/show_lot_53_dispute_ticket`, `ch5_bin_spoon/show_lot_53_dispute_ticket` |
| `ch5_bin_shown_property_claim_ticket` | true | `ch5_bin_inspect/show_property_claim_ticket`, `ch5_bin_spoon/show_property_claim_ticket` | `ch5_bin_inspect/show_property_claim_ticket`, `ch5_bin_spoon/show_property_claim_ticket` |
| `ch5_bin_shown_termination_notice` | true | `ch5_bin_inspect/show_termination_notice`, `ch5_bin_spoon/show_termination_notice` | `ch5_bin_inspect/show_termination_notice`, `ch5_bin_spoon/show_termination_notice` |
| `ch5_bin_spoon_taken` | true | `ch5_bin_spoon` | `ch5_bin_inspect`, `ch5_bin_inspect/take_teaspoon`, `ch5_gate_approach/back_to_bin`, `ch5_gate_post/back_to_bin` |
| `ch5_boat_countermeasure_fired` | true | `ch5_lake_boat_countermeasures/steer pass` | write-only (record/provenance) |
| `ch5_boathook_taken` | true | `ch5_boathouse_cabinet/take_boathook` | `ch5_boathouse_cabinet/take_boathook` |
| `ch5_boathouse_cage_released` | true | `ch5_boathouse_cage/reach_latch pass` | write-only (record/provenance) |
| `ch5_boathouse_far_landing_reached` | true | `ch5_boathouse_cage/reach_latch pass`, `ch5_boathouse_manual_crossing`, `ch5_boathouse_storage_active/follow_strip pass`, `ch5_boathouse_storage_active/hurry_aisle pass` | write-only (record/provenance) |
| `ch5_boathouse_rear_exit` | true | `ch5_boathouse_toilet_collapse` | write-only (record/provenance) |
| `ch5_boathouse_route` | "aisle", "cage_escape", "dispatched", "manual", "storage_capture", "wall" | `ch5_boathouse_cabinet`, `ch5_boathouse_cage/reach_latch pass`, `ch5_boathouse_dispatch`, `ch5_boathouse_storage_active/follow_strip pass`, `ch5_boathouse_storage_active/hurry_aisle fail`, `ch5_boathouse_storage_active/hurry_aisle pass` | write-only (record/provenance) |
| `ch5_boathouse_seal_engaged` | true | `ch5_boathouse_cage/reach_latch fail` | write-only (record/provenance) |
| `ch5_boathouse_toilet_destroyed` | true | `ch5_boathouse_toilet_collapse` | write-only (record/provenance) |
| `ch5_boundary_continued` | true | `ch5_grounds_boundary_stair/continue_along_wall` | `ch5_grounds_evacuation_apron` |
| `ch5_cabinet_locked` | true | `ch5_pav_cabinet/disconnect_cable fail` | `ch5_pav_rep_escort_demo/decline_cabinet`, `ch5_pav_rep_footprints/go_cabinet`, `ch5_pav_rep_hub/go_cabinet`, `ch5_pav_rep_refusal/go_cabinet` |
| `ch5_cleaning_instructions_read` | true | `ch5_pav_cabinet/examine_conveniences` | `ch5_pav_cabinet`, `ch5_pav_cabinet/examine_conveniences`, `ch5_restroom_door` |
| `ch5_cleaning_leaf_restart_seen` | true | `ch5_rest_wait` | `ch5_rest_lens/catch_leaf`, `ch5_rest_rear_service` |
| `ch5_cleanliness_rejects_hand` | true | `ch5_rest_catch_leaf` | `ch5_rest_lens/catch_leaf` |
| `ch5_crossing_method` | "cable", "commotion", "escort_timing", "hat", "pond_diversion", "representative_distraction", "stapler" | `ch5_pav_cable_success/continue`, `ch5_pav_commotion_fail/continue`, `ch5_pav_commotion_success/continue`, `ch5_pav_hat_success/continue`, `ch5_pav_rep_distraction/continue`, `ch5_pav_rep_timing_fail/continue` +2 | write-only (record/provenance) |
| `ch5_demonstration_mode` | true | `ch5_pav_cabinet/activate_demo` | write-only (record/provenance) |
| `ch5_display_damaged` | true | `ch5_yard_lead/resist fail` | write-only (record/provenance) |
| `ch5_display_displaced` | true | `ch5_yard_lead/shout_sit` | write-only (record/provenance) |
| `ch5_dog_charge_diverted` | true | `ch5_yard_lead/use_ball_charge` | write-only (record/provenance) |
| `ch5_dog_distracted` | true | `ch5_yard_handler/use_ball`, `ch5_yard_lead/use_ball_charge` | write-only (record/provenance) |
| `ch5_dog_has_rubber_ball` | true | `ch5_yard_handler/use_ball`, `ch5_yard_lead/use_ball_charge` | write-only (record/provenance) |
| `ch5_dog_lead_taken` | true | `ch5_yard_handler/take_lead` | write-only (record/provenance) |
| `ch5_dog_outcome` | "ball_charge", "ball_entry", "declined", "let_go", "resist_fail", "resist_pass", "sign", "sit" | `ch5_yard_decline`, `ch5_yard_dog_request`, `ch5_yard_handler/use_ball`, `ch5_yard_lead/let_go`, `ch5_yard_lead/resist fail`, `ch5_yard_lead/resist pass` +2 | write-only (record/provenance) |
| `ch5_dog_sit_known` | true | `ch5_yard_lead/shout_sit` | write-only (record/provenance) |
| `ch5_dog_yard_via` | "badge_access", "behind_stands" | `ch5_keep_behind_stands/demonstration_yard`, `ch5_pav_rep_badge/take_technical_path` | `ch5_dog_yard` |
| `ch5_dog_yard_visited` | true | `ch5_dog_yard` | write-only (record/provenance) |
| `ch5_examiner_technical_access` | true | `ch5_pav_rep_badge/take_technical_path` | write-only (record/provenance) |
| `ch5_exit_approach` | "launched", "walked" | `ch5_grounds_evacuation_apron/launch_direct pass`, `ch5_grounds_landing_gate/leave_by_service_walk`, `ch5_grounds_spring_adjuster/launch_passenger pass` | `ch5_grounds_service_road` |
| `ch5_exit_route` | "canal_towpath", "dispatch_gate", "service_pedestrian_gate", "service_road" | `ch5_grounds_service_road`, `ch5_grounds_towpath_exit`, `dispatch_gate_exit`, `service_gate_exit` | write-only (record/provenance) |
| `ch5_foam_cartridge_spent` | true | `ch5_grounds_hatch_release` | write-only (record/provenance) |
| `ch5_garden_horn_redirected` | true | `ch5_grounds_quiet_garden/redirect_horn` | write-only (record/provenance) |
| `ch5_garden_route` | "crossed", "hedge", "redirected" | `ch5_grounds_quiet_garden/cross_lawn`, `ch5_grounds_quiet_garden/hedge_path`, `ch5_grounds_quiet_garden/redirect_horn` | `ch5_grounds_evacuation_apron` |
| `ch5_gate_cover_open` | true | `ch5_gate_cover` | write-only (record/provenance) |
| `ch5_gate_crossing` | "climbed", "service", "timed" | `ch5_gate_approach/climb_gate pass`, `ch5_gate_approach/step_through pass`, `ch5_gate_cover/engage_bypass` | write-only (record/provenance) |
| `ch5_gate_passed` | true | `ch5_gate_approach/climb_gate pass`, `ch5_gate_approach/step_through pass`, `ch5_gate_cover/engage_bypass` | write-only (record/provenance) |
| `ch5_gate_post_examined` | true | `ch5_gate_post` | `ch5_gate_approach/back_to_bin`, `ch5_gate_approach/examine_post`, `ch5_gate_approach/use_teaspoon_cover` |
| `ch5_gate_seen` | true | `ch5_gate_approach/examine_post` | `ch5_gate_approach` |
| `ch5_gate_service_bypass` | true | `ch5_gate_cover/engage_bypass` | write-only (record/provenance) |
| `ch5_hat_empty_hand_tested` | true | `ch5_pav_hat_empty_hand/empty_hand`, `ch5_pav_hat_fail/empty_hand`, `ch5_pav_hat_gesture/empty_hand`, `ch5_pav_hat_options/empty_hand` | `ch5_pav_hat_empty_hand/empty_hand`, `ch5_pav_hat_fail/empty_hand`, `ch5_pav_hat_gesture/empty_hand`, `ch5_pav_hat_options/empty_hand` |
| `ch5_hat_folded` | false, true | `ch5_bin_inspect/feed_lot_53_dispute_ticket`, `ch5_bin_inspect/feed_property_claim_ticket`, `ch5_bin_inspect/feed_termination_notice`, `ch5_bin_spoon/feed_lot_53_dispute_ticket`, `ch5_bin_spoon/feed_property_claim_ticket`, `ch5_bin_spoon/feed_termination_notice` +2 | `ch5_bin_inspect/feed_lot_53_dispute_ticket`, `ch5_bin_inspect/feed_property_claim_ticket`, `ch5_bin_inspect/feed_termination_notice`, `ch5_bin_inspect/show_lot_53_dispute_ticket` +10 |
| `ch5_hat_paper` | "lot_53_dispute_ticket", "property_claim_ticket", "termination_notice", false | `ch5_bin_inspect/feed_lot_53_dispute_ticket`, `ch5_bin_inspect/feed_property_claim_ticket`, `ch5_bin_inspect/feed_termination_notice`, `ch5_bin_spoon/feed_lot_53_dispute_ticket`, `ch5_bin_spoon/feed_property_claim_ticket`, `ch5_bin_spoon/feed_termination_notice` +6 | `ch5_bin_inspect/feed_lot_53_dispute_ticket`, `ch5_bin_inspect/feed_property_claim_ticket`, `ch5_bin_inspect/feed_termination_notice`, `ch5_bin_inspect/show_lot_53_dispute_ticket` +11 |
| `ch5_hat_paper_available` | false, true | `ch5_pav_hat_gesture`, `ch5_pav_hat_options` | `ch5_pav_hat_gesture/fold_hat`, `ch5_pav_hat_options/fold_hat` |
| `ch5_intrusion_route` | "hatch_cartridge", "lane_crossed", "lane_failed", "outer_railing", "service_gap" | `ch5_grounds_hatch_release`, `ch5_grounds_lane_reset/cross_lane fail`, `ch5_grounds_lane_reset/cross_lane pass`, `ch5_grounds_lane_reset/outer_railing`, `ch5_grounds_underside/open_service_gap` | write-only (record/provenance) |
| `ch5_intrusion_side` | "control", "outer" | `ch5_grounds_hatch_release`, `ch5_grounds_lane_reset/cross_lane pass`, `ch5_grounds_lane_reset/outer_railing`, `ch5_grounds_underside/open_service_gap` | `ch5_grounds_cordon_arrival` |
| `ch5_keeper_cloth_taken` | true | `ch5_keep_conversation/take_cloth` | write-only (record/provenance) |
| `ch5_keeper_directions_received` | true | `ch5_keep_way_out` | write-only (record/provenance) |
| `ch5_keeper_hatch_answer_heard` | true | `ch5_keep_hatch_answer` | write-only (record/provenance) |
| `ch5_keeper_met` | true | `ch5_keep_conversation` | `ch5_rest_catch_leaf/service`, `ch5_rest_catch_leaf/service_keeper_again`, `ch5_rest_lens/service`, `ch5_rest_lens/service_keeper_again` |
| `ch5_keeper_via` | "pond", "rear_service" | `ch5_keep_rear_meeting/cross_plank`, `ch5_pond_keeper`, `ch5_rest_rear_hatch/cross_plank` | `ch5_keep_conversation` |
| `ch5_lake_cloth_on_camera` | false, true | `ch5_lake_boat_countermeasures/cover_camera`, `ch5_lake_cloth_crossing/recover_cloth` | `ch5_lake_cloth_crossing/recover_cloth` |
| `ch5_lake_cloth_recovered` | true | `ch5_lake_cloth_crossing/recover_cloth` | write-only (record/provenance) |
| `ch5_lake_crossing` | "cloth", "manual", "swim" | `ch5_lake_boat_countermeasures/cover_camera`, `ch5_lake_boat_countermeasures/steer pass`, `ch5_lake_boat_countermeasures/swim pass` | write-only (record/provenance) |
| `ch5_lake_drenched` | true | `ch5_lake_boat_countermeasures/swim pass` | `ch5_boathouse_entry` |
| `ch5_lake_via` | "map", "staff_passage" | `ch5_park_map/follow_lake_path`, `ch5_robot_escape/continue`, `ch5_robot_put_down/follow_sign`, `ch5_yard_ball_charge/take_staff_passage`, `ch5_yard_ball_entry/continue`, `ch5_yard_decline/continue` +5 | `ch5_lake_landing` |
| `ch5_later_cartridge_taken` | true | `take_cartridge` | `depot_offer/take_cartridge` |
| `ch5_later_coat_torn` | true | `fence_climb_success`, `fence_squeeze_success` | write-only (record/provenance) |
| `ch5_later_depot_arrival` | "early", "late" | `depot_early`, `depot_late` | write-only (record/provenance) |
| `ch5_later_dispatch_connection_observed` | true | `dispatch_yard` | write-only (record/provenance) |
| `ch5_later_fence` | "active", "not_triggered", "paused", "retracted" | `fence_arrival`, `fence_building_service_room`, `later_park_arrival`, `rescue_retract` | `shutdown_help` |
| `ch5_later_fence_enabled` | false, true | `fence_building_service_room`, `later_park_arrival`, `rescue_retract`, `shutdown_director/continue`, `shutdown_help/continue`, `shutdown_staff/continue` | write-only (record/provenance) |
| `ch5_later_fence_section_held` | true | `fence_band` | write-only (record/provenance) |
| `ch5_later_first_door` | "local_stop", "service_bypass", "staff" | `fence_building_cable`, `fence_building_service_room`, `fence_building_staff_reader` | write-only (record/provenance) |
| `ch5_later_foam_discharge` | "not_triggered", "running", "stopped" | `foam_arrival`, `foam_valve`, `later_park_arrival`, `shutdown_director/continue`, `shutdown_help/continue`, `shutdown_staff/continue` | `control_hut`, `shutdown_help` |
| `ch5_later_foam_expanding` | true | `foam_arrival` | write-only (record/provenance) |
| `ch5_later_foam_triggered` | false, true | `foam_arrival`, `later_park_arrival` | write-only (record/provenance) |
| `ch5_later_hut_entry` | "back", "front", "window" | `foam_climb_success`, `foam_stand`, `foam_valve` | `control_hut` |
| `ch5_later_local_shutdown` | false, true | `later_park_arrival`, `shutdown_director/continue`, `shutdown_help/continue`, `shutdown_staff/continue` | write-only (record/provenance) |
| `ch5_later_occupant_rescued` | true | `rescue_brace`, `rescue_retract` | write-only (record/provenance) |
| `ch5_later_wet` | true | `fence_drainage` | write-only (record/provenance) |
| `ch5_launch_result` | "landed", "off_target" | `ch5_grounds_evacuation_apron/launch_direct fail`, `ch5_grounds_evacuation_apron/launch_direct pass`, `ch5_grounds_spring_adjuster/launch_passenger fail`, `ch5_grounds_spring_adjuster/launch_passenger pass` | write-only (record/provenance) |
| `ch5_launch_setting` | "passenger", "test_load" | `ch5_grounds_evacuation_apron/launch_direct fail`, `ch5_grounds_evacuation_apron/launch_direct pass`, `ch5_grounds_spring_adjuster/launch_passenger fail`, `ch5_grounds_spring_adjuster/launch_passenger pass` | `ch5_grounds_fatal_off_target`, `ch5_grounds_launch_landing` |
| `ch5_leaf_in_hand` | false, true | `ch5_rest_catch_leaf`, `ch5_rest_catch_leaf/service`, `ch5_rest_catch_leaf/service_keeper_again`, `ch5_rest_lens/service`, `ch5_rest_lens/service_keeper_again`, `ch5_rest_rear_service` +1 | `ch5_rest_lens/cover_leaf` |
| `ch5_long_way_taken` | true | `ch5_long_way` | write-only (record/provenance) |
| `ch5_map_arrival` | "carried", "on_foot" | `ch5_robot_carry/continue`, `ch5_robot_put_down/follow_robot` | `ch5_park_map` |
| `ch5_map_visited` | true | `ch5_park_map` | write-only (record/provenance) |
| `ch5_marker_state` | "contained", "following", "statue", "tipped" | `ch5_grounds_cordon_marker/tip_cart fail`, `ch5_grounds_cordon_marker/tip_cart pass`, `ch5_grounds_cordon_marker/walk_with_cordon`, `ch5_grounds_incident_reception`, `ch5_grounds_statue` | write-only (record/provenance) |
| `ch5_paper_fed_lot_53_dispute_ticket` | true | `ch5_bin_inspect/feed_lot_53_dispute_ticket`, `ch5_bin_spoon/feed_lot_53_dispute_ticket` | write-only (record/provenance) |
| `ch5_paper_fed_property_claim_ticket` | true | `ch5_bin_inspect/feed_property_claim_ticket`, `ch5_bin_spoon/feed_property_claim_ticket` | `ch5_property_station` |
| `ch5_paper_fed_termination_notice` | true | `ch5_bin_inspect/feed_termination_notice`, `ch5_bin_spoon/feed_termination_notice` | write-only (record/provenance) |
| `ch5_parcel_collected` | true | `ch5_property_station/collect_broken_waiting`, `ch5_property_station/collect_intact_waiting`, `ch5_station_broken/take_broken_bits`, `ch5_station_intact/collect_belongings` | `ch5_property_station`, `ch5_property_station/collect_broken_waiting`, `ch5_property_station/collect_intact_waiting`, `ch5_station_broken/take_broken_bits` +1 |
| `ch5_parcel_result` | "broken", "intact" | `ch5_property_station/redeem_claim fail`, `ch5_property_station/redeem_claim pass` | `ch5_property_station/collect_broken_waiting`, `ch5_property_station/collect_intact_waiting` |
| `ch5_pond_drenched` | true | `ch5_pav_commotion_fail/continue`, `ch5_pav_rep_timing_fail/continue` | `ch5_keep_conversation` |
| `ch5_pond_origin` | "commotion", "escort_timing" | `ch5_pav_commotion_fail/continue`, `ch5_pav_rep_timing_fail/continue` | write-only (record/provenance) |
| `ch5_property_claim_resolved` | true | `ch5_property_station/redeem_claim` | `ch5_property_station`, `ch5_property_station/redeem_claim` |
| `ch5_property_record_claimable` | true | `ch5_property_station` | `ch5_property_station/redeem_claim` |
| `ch5_protector_activated` | true | `ch5_robot_pickup` | write-only (record/provenance) |
| `ch5_protector_via` | "behind_stands", "dog_yard" | `ch5_keep_behind_stands/behind_stands_path`, `ch5_yard_ball_charge/follow_path_behind_stands`, `ch5_yard_let_go/follow_path_behind_stands`, `ch5_yard_resist_fail/follow_path_behind_stands`, `ch5_yard_resist_pass/follow_path_behind_stands`, `ch5_yard_sit/follow_path_behind_stands` | `ch5_protector_intro` |
| `ch5_protector_visited` | true | `ch5_protector_intro` | write-only (record/provenance) |
| `ch5_rear_hatch_examined` | true | `ch5_rest_rear_hatch` | write-only (record/provenance) |
| `ch5_rear_service_access_found` | true | `ch5_rest_rear_service` | write-only (record/provenance) |
| `ch5_rep_route_asked` | true | `ch5_pav_rep_footprints` | `ch5_pav_cabinet/leave_to_rep_again`, `ch5_pav_cabinet/leave_to_rep_first`, `ch5_pav_cable_fail/to_front_again`, `ch5_pav_cable_fail/to_front_first` |
| `ch5_rep_shutdown_refused` | true | `ch5_pav_rep_footprints/switch_off`, `ch5_pav_rep_hub/switch_off`, `ch5_pav_rep_refusal/switch_off` | `ch5_pav_rep_footprints/switch_off`, `ch5_pav_rep_hub/switch_off`, `ch5_pav_rep_refusal/switch_off` |
| `ch5_representative_splashed` | true | `ch5_pav_rep_distraction/continue` | write-only (record/provenance) |
| `ch5_restroom_cleaning_active` | true | `ch5_restroom_door` | write-only (record/provenance) |
| `ch5_restroom_door_reached` | true | `ch5_restroom_door` | `ch5_rest_cloth_return` |
| `ch5_restroom_maintenance_required` | true | `ch5_rest_cover_sensor` | write-only (record/provenance) |
| `ch5_restroom_sensor_cover` | "cloth", "family_portrait_photo", "leaf", "lot_53_dispute_ticket", "property_claim_ticket", "termination_notice" | `ch5_rest_lens/cover_cloth`, `ch5_rest_lens/cover_family_portrait_photo`, `ch5_rest_lens/cover_leaf`, `ch5_rest_lens/cover_lot_53_dispute_ticket`, `ch5_rest_lens/cover_property_claim_ticket`, `ch5_rest_lens/cover_termination_notice` | write-only (record/provenance) |
| `ch5_restroom_sensor_obstructed_once` | true | `ch5_rest_cover_sensor` | write-only (record/provenance) |
| `ch5_restroom_service_passage_used` | true | `ch5_rest_service_passage` | write-only (record/provenance) |
| `ch5_restroom_shutter_slip_fatal` | true | `ch5_rest_fatal_squeaky_clean` | write-only (record/provenance) |
| `ch5_restroom_wash_resumed` | true | `ch5_rest_cover_sensor` | `ch5_rest_service_passage` |
| `ch5_return_desk_plant` | false, true | `ch5_property_station/collect_intact_waiting`, `ch5_station_intact/collect_belongings` | `ch5_property_station/collect_intact_waiting`, `ch5_station_intact/collect_belongings` |
| `ch5_return_red_stapler` | false, true | `ch5_property_station/collect_intact_waiting`, `ch5_station_intact/collect_belongings` | `ch5_property_station/collect_intact_waiting`, `ch5_station_intact/collect_belongings` |
| `ch5_return_rubber_band_ball` | false, true | `ch5_property_station/collect_intact_waiting`, `ch5_station_intact/collect_belongings` | `ch5_property_station/collect_intact_waiting`, `ch5_station_intact/collect_belongings` |
| `ch5_return_timing_clicker` | false, true | `ch5_property_station/collect_intact_waiting`, `ch5_station_intact/collect_belongings` | `ch5_property_station/collect_intact_waiting`, `ch5_station_intact/collect_belongings` |
| `ch5_robot_assistance_complete` | true | `ch5_robot_carry/continue` | write-only (record/provenance) |
| `ch5_robot_delivered_to_map` | true | `ch5_robot_carry/continue` | write-only (record/provenance) |
| `ch5_robot_escape` | true | `ch5_robot_pickup/jam_stapler pass`, `ch5_robot_pickup/struggle pass` | write-only (record/provenance) |
| `ch5_robot_guidance_on_foot` | true | `ch5_robot_put_down/follow_robot` | write-only (record/provenance) |
| `ch5_robot_outcome` | "carried", "escaped", "on_foot", "sign" | `ch5_robot_carry/continue`, `ch5_robot_pickup/jam_stapler pass`, `ch5_robot_pickup/struggle pass`, `ch5_robot_put_down/follow_robot`, `ch5_robot_put_down/follow_sign` | write-only (record/provenance) |
| `ch5_robot_released` | true | `ch5_robot_put_down` | write-only (record/provenance) |
| `ch5_robot_stapler_used` | true | `ch5_robot_pickup/jam_stapler fail`, `ch5_robot_pickup/jam_stapler pass` | `ch5_robot_escape`, `ch5_robot_read_only` |
| `ch5_sabotage_caught` | true | `ch5_pav_cabinet/disconnect_cable fail` | `ch5_pav_rep_footprints` |
| `ch5_security_detected_crossing` | true | `ch5_pav_commotion_fail/continue`, `ch5_pav_rep_timing_fail/continue` | write-only (record/provenance) |
| `ch5_security_exposed` | true | `ch5_pav_cabinet/activate_demo` | write-only (record/provenance) |
| `ch5_sensor_service_failover_known` | true | `ch5_rest_lens` | `ch5_rest_lens`, `ch5_rest_rear_hatch` |
| `ch5_service_hatch_released` | true | `ch5_rest_cover_sensor` | write-only (record/provenance) |
| `ch5_shrub_cable_disconnected` | true | `ch5_pav_cabinet/disconnect_cable pass` | write-only (record/provenance) |
| `ch5_shrub_joint_jammed` | true | `ch5_pav_demo_mode/stapler_jam` | write-only (record/provenance) |
| `ch5_squirrels_inspected` | true | `ch5_open_shrub_discovery/inspect_squirrels`, `ch5_open_squirrels/inspect_squirrels` | `ch5_open_shrub_discovery/inspect_squirrels`, `ch5_open_squirrels/inspect_squirrels` |
| `ch5_staff_passage_from` | "dog_yard", "protector" | `ch5_robot_escape/continue`, `ch5_robot_put_down/follow_sign`, `ch5_yard_ball_charge/take_staff_passage`, `ch5_yard_ball_entry/continue`, `ch5_yard_decline/continue`, `ch5_yard_dog_request/continue` +4 | write-only (record/provenance) |
| `ch5_station_ticket_unfolded` | false, true | `ch5_property_station/redeem_claim` | `ch5_station_broken`, `ch5_station_intact` |
| `ch5_station_via` | "boat_dispatch", "boathouse_rear", "internal_gate", "keeper", "map" | `ch5_boathouse_dispatch_walk/continue`, `ch5_boathouse_rear_walk/continue`, `ch5_gate_bypass/continue`, `ch5_gate_climbed/continue`, `ch5_gate_timed/continue`, `ch5_keep_runoff_path/continue` +1 | `ch5_property_station` |
| `ch5_station_visited` | true | `ch5_property_station` | write-only (record/provenance) |
| `ch5_stored_with_boat` | true | `ch5_boathouse_storage_active/hurry_aisle fail` | write-only (record/provenance) |
| `ch5_walkway_belt_stopped` | true | `ch5_grounds_walkway_belt/boathook_loop` | write-only (record/provenance) |
| `ch5_walkway_result` | "boathook_stop", "chute", "sprint_failed", "sprinted" | `ch5_grounds_walkway_belt/boathook_loop`, `ch5_grounds_walkway_belt/ride_chute`, `ch5_grounds_walkway_belt/run_far_end fail`, `ch5_grounds_walkway_belt/run_far_end pass` | `ch5_grounds_removal_chute` |

Earlier flags read: `ch4_exit_route`, `property_record`, `retained_item`.

## Verification (local, 2026-11-28)

Whole-chapter audit `node tools/storyboard/qa-ch5-chapter.mjs`: **OK** (13321 assertions). State exploration (exact liveness-projected equivalence; every raw d6 1–6 at the bonus actually in effect):

- profile `itemless`: 1353 distinct states
- profile `stored_all_full_kit`: 49425 distinct states
- profile `stored_three_kept_timing_clicker`: 11989 distinct states
- profile `stored_three_kept_desk_plant`: 11983 distinct states
- profile `stored_three_kept_red_stapler`: 23660 distinct states
- profile `stored_three_kept_rubber_band_ball`: 23567 distinct states
- profile `stored_three_stapler_consumed_earlier`: 11983 distinct states
- profile `donated_notice_only`: 2925 distinct states

Scenarios:

- itemless safe route: distraction, keeper directions, skip station, depot service gate — ok (18 steps)
- itemless post-depot: chute, open gap, statue, garden crossing, maintenance walk, explicit departure — ok (32 steps)
- stored_all intact parcel: four originals returned, ticket consumed, >6 held items kept — ok (14 steps)
- stored_all damaged parcel: one broken-bits item only, existing belongings intact — ok (14 steps)
- stored_three intact, retained timing_clicker: deposited three returned, retained item not duplicated — ok (14 steps)
- stored_three intact, retained desk_plant: deposited three returned, retained item not duplicated — ok (14 steps)
- stored_three intact, retained red_stapler: deposited three returned, retained item not duplicated — ok (14 steps)
- stored_three intact, retained rubber_band_ball: deposited three returned, retained item not duplicated — ok (14 steps)
- stored_three, retained stapler consumed in an earlier chapter: never reappears — ok (14 steps)
- donation record: no redemption possible, walking past is the only way on — ok (12 steps)
- fed claim ticket: destroyed for good, never redeemable (screen copy is not a ticket) — ok (23 steps)
- teaspoon: explicit pickup opens the gate cover, no gate roll, spoon retained — ok (25 steps)
- robot stapler variant: one roll, +1, stapler consumed once — ok (14 steps)
- dog ball diversion: guaranteed, ball gone permanently — ok (14 steps)
- cloth: explicit keeper taking, placed on the boat camera, explicitly recovered once — ok (23 steps)
- keeper directions alone grant no cloth — ok (12 steps)
- cartridge: taken once at the depot, spent on the lower hatch — ok (23 steps)
- cartridge: safe open gap never spends it; carried to the walked service-road ending — ok (33 steps)
- no boathook without the explicit cabinet pickup — ok (19 steps)
- direct launch success: service road with launched provenance — ok (31 steps)
- PASSENGER adjustment: single +1 launch roll; base card can no longer be taken — ok (31 steps)
- no eligible paper: the fold-a-hat card is visibly locked, empty hand and retreat remain — ok (4 steps)
- teaspoon first, then FEED still available at the bin (review 35) — ok (21 steps)

Graph traversal alone is not the claim: the exploration applies the game rule semantics (ordered conditional effects, check before effects, one-shot checks, `once`, SHOW only in dialogue). It is a faithful port, not the private game build; browser-review success is not private-game success.

## Integration fixes and normalisations

Three schema bugs in the preserved section were fixed in the full chapter only (the section file is unchanged): one-element `item`/`itemNot` conditions (the cartridge pickup was never gated; the rubber-band-ball, Staff Pass and credential actions could never appear) became `has`/`lacks`; `{if,text}` runs inside run lists (not renderable) became `{if,desc}` (Chapter 4 convention).

- WHIZ: curly apostrophe per audit 69/addendum; art key security_park/dont_whiz (existing addendum brief)
- ch5_bin_spoon: SHOW/FEED (review 35) stay available after the teaspoon pickup; departure lines left to the gate node
- ch5_boathouse_strip_success: survivor waits clear of (not beneath) the descending cradle
- ch5_gate_approach: GO BACK TO THE BIN FOR THE TEASPOON also offered after stepping back from the post (review 36 B)
- ch5_grounds_service_road: nonfatal ending keeps no endingArt (Chapter 4 convention; its scene carries the art demand)
- ch5_grounds_towpath_exit: nonfatal ending keeps no endingArt (Chapter 4 convention; its scene carries the art demand)
- ch5_park_map: 22A descriptive line replaced by review 52 corrected sentence (not both)
- ch5_pav_arrival: unsourced hat-doffing beat cut so the hat discovery stays at review 02 (old man still enters the restroom for route B)
- ch5_pav_cable_success: trailing ONE MOMENT. dropped (door scene opens with it)
- ch5_pav_commotion_fail: scene pond_margin -> keeper_pond (same physical place as the keeper landing)
- ch5_pav_commotion_success: trailing ONE MOMENT. dropped (door scene opens with it)
- ch5_pav_hat_success: trailing ONE MOMENT. dropped (door scene opens with it)
- ch5_pav_rep_distraction: trailing ONE MOMENT. dropped (door scene opens with it)
- ch5_pav_rep_refusal: player line varied (squirrels already raised at the footprints); approved reply unchanged
- ch5_pav_rep_timing_fail: scene pond_margin -> keeper_pond (same physical place as the keeper landing)
- ch5_pav_rep_timing_success: invented misplaced representative line removed
- ch5_pav_rep_timing_success: trailing ONE MOMENT. dropped (door scene opens with it)
- ch5_pav_stapler_jam: trailing ONE MOMENT. dropped (door scene opens with it)
- ch5_property_station: dropped 3 via-arrival runs duplicated by upstream walk nodes
- ch5_property_station: plain fed-ticket line; redeem reason names the stored-property requirement
- ch5_rest_cloth_return: pond variant walks round the building instead of re-crossing the guarded lawn
- ch5_robot_put_down: scene stands_path_fork -> stands_path
- hat: fold card visibly locked without an eligible paper (reviews 02, 55)
- stapler missing-item label unified
- 42 `{if,text}` runs converted to `{if,desc}` across the merged fragments.
- Later-section ids renamed so the four toilets stay distinct: `first_restroom_approach`→`fence_building_approach`, `first_service_room`→`fence_building_service_room`, `first_staff_reader`→`fence_building_staff_reader`, `first_cable`→`fence_building_cable`, `trapped_occupant`→`fence_building_trapped_occupant`, `rear_restroom`→`foam_rear_restroom`, `fatal_fence`→`fatal_perimeter_complete`, `fatal_foam`→`fatal_please_remain_dispersed`.

## Connective prose (not verbatim in the records)

Short bridging lines were written only where an approved outcome had a direction but no prose. Listed for review; none adds an exhibit, NPC, item or mechanic. Notable: the park-map body around review 52's corrected line (52 approves the scene without quoting it), the pavilion arrival (approved in chat per 02/05 but unrecorded), and the representative footprints/refusal wording (02/03/05 record only the substance).

- `ch5_park_edge` — One-line Ch4 exit recognitions (service gate / lobby / gown removed) are new; review 01 body is verbatim.
- `ch5_pav_arrival` — Pavilion-arrival staging for review 02's three retained routes is not recorded verbatim: introduces the green-blazered representative, cable/packing cases, turning shrubs and the old man entering the restroom. No hat-doffing gesture is shown before the player follows his path.
- `ch5_pav_hat_gesture` — First paragraph (shrub rotates, chirps) expands review 02's terse route note; rest verbatim.
- `ch5_pav_hat_options` — Two-line return point after putting paperwork away uncommitted.
- `ch5_pav_hat_paper` — One-line paper-selection prompt; choice texts new (55 requires selection before commit).
- `ch5_pav_rep_footprints` — Opening of the exchange (question, 'Electrocuted?', squirrels, pointing at footprints/hedge) expands review 02/03's terse note; from 'You look from the footprints...' verbatim 03.
- `ch5_pav_rep_hub` — Return-point line for the representative.
- `ch5_pav_rep_refusal` — Refusal lines written from review 05's approved summary (operating normally; animals not supposed to be there); exact wording not recorded.
- `ch5_pav_rep_timing_success` — 45 gives only the result direction; crossing prose mirrors the approved demonstration (three clicks, two quick steps) plus the shared door/knock lines.
- `ch5_pav_rep_timing_fail` — Two-sentence lead-in into review 08's approved duck/pond prose.
- `ch5_pav_rep_escort_demo` — Clicker variant card text 'TIME THE SWEEP WITH YOUR APPLAUSE TIMING CLICKER.' is new (45 gives only the variant line).
- `ch5_pav_cabinet` — Short return-visit variant is new. Cabinet description renders the approved elements (05/02) but the original scene prose is not in the records.
- `ch5_pav_demo_mode` — Final sentence establishing that this camera covers the crossing (spatial requirement of review 07).
- `ch5_pav_rep_distraction` — Door/knock tail (shared upstream arrival) appended to verbatim 46 prose.
- `ch5_pav_rep_badge` — Choice text TAKE THE PATH BEHIND THE STANDS. is new.
- `ch5_pond_keeper` — Review 12 gives only the direction (keeper lays plank onto firm ground at pond edge; player climbs out). Short prose written.
- `ch5_keep_conversation` — Dry-entry crossing line 'You cross the plank over the drainage channel to the hut.' and the drenched 'He offers you the cloth.' stage direction expand 12's terse variant notes; all spoken lines verbatim.
- `ch5_rest_rear_hatch` — EXAMINE THE REAR SERVICE HATCH result: 48 only rules the hatch stays closed unless released. Short closed-hatch description + optional lens-plate memory written.
- `ch5_rest_rear_service` — Review 11's 'knowledge callback if player already saw leaf restart' had no prose; one line 'Somewhere inside, the wash starts over.' added in the restart-seen variant.
- `ch5_rest_lens` — Already-examined text variant (reuses plate wording) for players who return after inspecting.
- `ch5_rest_cover_sensor` — Forward card DUCK THROUGH THE SERVICE HATCH. derived from 48's first line (47/48 give no card text).
- `ch5_rest_cloth_return` — Keeper option A 'return to the restroom' has no arrival prose; dry (door seen) and pond (first sight, still mid-cycle) variants written; leads to the lens/cover options.
- `ch5_keep_return` — Stage-direction-only return to the keeper for a cloth holder who goes round again; reuses the approved B/C questions without replaying the first meeting.
- `ch5_rest_lens + ch5_rest_catch_leaf (choice service_keeper_again)` — Card text GO BACK ROUND TO THE KEEPER'S HUT. authored as the keeper-met variant of LOOK FOR A SERVICE ENTRANCE.
- `ch5_rest_lens` — Cover card wordings 'COVER THE LENS WITH THE <ITEM>.' authored from 47's 'COVER THE LENS WITH AN OPAQUE ITEM' split per approved material.
- `ch5_dog_yard` — Arrival lines for behind_stands and badge_access (records give the yard description but 15's 'You emerge from the service passage' does not fit either current entry).
- `ch5_yard_handler` — 'He points between the stands, then offers you the lead.' implements 15's clarification that the handler points to the passage before offering the lead.
- `ch5_yard_sit` — Ruling 18 gave only a directed replacement closing for SIT (actor steps aside, dog slides past, actor asks whether anybody still needs him to run); the two lines between 'The plinth scrapes sideways.' and the handler line are authored to th
- `ch5_protector_intro` — Arrival lines for dog_yard/behind_stands; tank-tread body sentence added per review 23; behind_stands line reconciles 48's neck-panel fitting with 20's cable/console staging and the loose neck cover required by 21.
- `ch5_robot_escape` — Stapler-variant lines written from review 20's direction (neck arcs, head jerks sideways, arms loosen briefly; robot stays active).
- `ch5_robot_read_only` — Stapler-variant lines (jam with no release; stapler wedged beside the switch) written from 20-21 direction; base sequence verbatim.
- `ch5_yard_let_go|ch5_yard_resist_pass|ch5_yard_resist_fail|ch5_yard_sit|ch5_yard_ball_charge` — Onward card wording: TAKE THE STAFF PASSAGE TOWARD THE RESTROOM. (17/18 'staff passage toward restroom') and FOLLOW THE PATH BEHIND THE STANDS. (48 wording; 20 replaced the 'servicing walkway' with the ordinary path behind the stands).
- `ch5_lake_cloth_crossing` — Approved sentence 'At the landing, you step ashore and pull the cloth free.' split so recovery is an explicit action; choice text PULL THE CLOTH FREE. and page-2 'You pull the cloth free.' are connective.
- `ch5_boathouse_entry` — Conditional drenched line 'Lake water drips from your clothes onto the threshold.' (swim arrival continuity only; no state change).
- `ch5_boathouse_storage_active` — 'Stencilled along it: YELLOW LINE INDICATES LOAD TRAVEL.' places review 39's required pre-commit warning.
- `ch5_boathouse_aisle_success` — 39 A raw 4-6 has terse direction only.
- `ch5_boathouse_strip_success` — 39 B raw 5-6 has terse direction only.
- `ch5_boathouse_cabinet` — Choice text CROSS THE HELD AISLE. (records specify crossing but no card).
- `ch5_boathouse_cabinet_boathook` — Pickup confirmation line for TAKE THE BOATHOOK.
- `ch5_boathouse_manual_crossing` — 39 C crossing has terse direction only.
- `ch5_boathouse_cage` — Inspection-ledge sentence required by 40 to establish the ledge before the latch commitment.
- `ch5_boathouse_cage_released` — 40 A raw 4-6 has terse direction only.
- `ch5_boathouse_seal_engaged` — 40 A raw 1-3 has terse direction only (SECURITY SEAL ENGAGED is verbatim).
- `ch5_long_way` — Walking lines merged from 29/31 proposals (band removed); no approved standalone long-way prose beyond 26's direction.
- `ch5_bin_inspect` — Return-visit lines ('You turn back to the bin...', tray still/empty) for coming back from SHOW/FEED or the gate.
- `ch5_bin_spoon` — 33 asks for 'short linking narration' to the gate: 'You leave the bin and continue towards the gate.' / return variant.
- `ch5_bin_show` — Folded-hat unfold/refold lines (35/55 require the unfold-and-restore behaviour but give no prose); notice_plain reading is a defensive fallback.
- `ch5_bin_feed` — Folded-hat unfold line.
- `ch5_bin_copy` — Framing line 'The display shows the document you have just destroyed.' and 'line of smaller text' framing for the approved closing line; copy bodies reuse canonical item descriptions.
- `ch5_gate_approach` — Lead-in from the bin and fence/sign lines (31 proposal); third indicator line added per 37's approval of anti-climb indicator; return-visit line.
- `ch5_gate_post` — GO BACK TO THE BIN / STEP BACK cards (36 allowed a finite return link 'if kept').
- `ch5_gate_climbed` — 'The ANTI-CLIMB indicator flashes.' replaces 36's 'A second indicator lights' since the indicator is already shown before commitment.
- `ch5_gate_fatal_closed_to_the_public` — Climb failure lead-in expanded from 36's terse direction.
- `ch5_park_map` — The approved map-scene prose (approved in 52) is not in the records; map body built from 22's PUBLIC TOILETS line + 52's corrected geography sentence + connective blue-line/service-track lines. On-foot arrival lines authored (22 B gives onl
- `ch5_property_station` — Recognition lines for a fed ticket, a folded ticket, a waiting parcel and an empty hatch (52 directs recognition but gives only the valid-ticket line).
- `ch5_station_intact` — Unfold-hat line before feeding a folded ticket.
- `ch5_grounds_lane_cleared` — 59/60 give only the direction for the raw4-6 crossing (clears lane during reset, reaches control side); three connective lines written.
- `ch5_grounds_service_gap` — 59 B gives only the direction (crouch along the open gap, emerge outside the railing on the outer path).
- `ch5_grounds_cordon_arrival` — Opening lines reuse review 61's two approaches, trimmed before the withdrawn pavilion sentences (review 62 replaced the pavilion); joined to 62's outdoor arrival.
- `ch5_grounds_evacuation_apron` — Boundary-wall arrival opener ('You follow the wall until the boundary path bends away from it, towards an open demonstration apron.') written from 66's direction; lawn arrivals keep the approved line.
- `ch5_grounds_launch_landing / ch5_grounds_fatal_off_target` — PASSENGER card's physical adjustment line ('You slide the spring stop out of TEST LOAD and into the slot marked PASSENGER.') written from 67 B's direction; then the approved launch prelude.

## Known review points (no routine decision requested)

- Review 48's silent-partition line in the service passage cannot play: 47's approved cover prose always takes the covering back, so the wash resumes (`ch5_restroom_wash_resumed`). Prose unchanged.
- Re-asking the representative after the escort demo replays the demonstration; `ch5_keep_return` re-offers already-answered questions. Neither farms a check or reward (checks are one-shot).
- The FEED card carries review 35's subtitle in its text (PERMANENTLY DESTROYS THE SELECTED DOCUMENT.) because the schema has no card-subtitle field.
- Disabled-card presentation (REQUIRES / NOT IN INVENTORY / ALREADY ATTEMPTED) is annotated with `missingReason`; showing such cards disabled is the outstanding engine requirement (game issue #29), not implemented here.
- New speaking roles from the dog-yard records: `park_announcer`, `park_clock_maintainer`, `park_demonstrator`, `park_dispatch_worker`, `park_handler`, `park_hired_actor`, `park_keeper`, `park_mechanic`, `park_protector`, `park_reader`, `park_recording`, `park_representative`, `park_technician_1`, `park_technician_2`, `park_visitor`.

## Codex artwork PMO handoff

No image was generated. Every record below is `not-started`, `assetPath: null`, with a `suggestedFilename` and prompt; selection and production follow [docs/129](../129_PERMANENT_PIXEL_ART_PRODUCTION_STANDARD_20261122.md) and the current art-type contracts (`tools/sync/lib.mjs`):

- **Scenes** 314×206 opaque RGB, exact 4× nearest-neighbour 1256×824 review preview. **Portrait foregrounds** 564×278 transparent RGBA with paired 564×278 opaque conversation backgrounds. **Item slots** 96×96 transparent (hard alpha); **item inspection** 565×451 opaque. **Death screens** 314×206 opaque, shown at 2× in the A1 popup; title/body/button/frame stay engine UI. No Focus A close-ups are demanded: Chapter 5 has no `focus` nodes, so the Focus-versus-item-inspection distinction is not reinterpreted.
- **Electric-shrub death** (`security_park/dont_whiz`): the approved freestanding board-game BOX itself, our shrub incident printed on the cover; no hands/arms holding it; protagonist from behind, face never visible; exact WHIZ wording. Primary reference `libfile_e60eb921b1fc8191ba9d84ccea090b2b`; follow [the addendum](CH5_ELECTRIC_SHRUB_ARTWORK_ADDENDUM.md) verbatim.
- **Scene masters (56 scene ids → 43 master compositions).** States and angles are drawn from a master, not one image per node:

  - `security_park/anti_loitering_walkway`
  - `security_park/behind_the_stands` ← `security_park/protector_assembly`, `security_park/stands_path`
  - `security_park/boathouse_far_bank`
  - `security_park/boathouse_restroom`
  - `security_park/boathouse_storage` ← `security_park/boathouse_collection_bay`, `security_park/boathouse_storage_cage`
  - `security_park/boundary_walk`
  - `security_park/brick_restroom_front` ← `security_park/brick_restroom_interior`
  - `security_park/brick_restroom_rear` ← `security_park/restroom_service_passage`
  - `security_park/canal_towpath`
  - `security_park/control_hut`
  - `security_park/cordon_lawn`
  - `security_park/demonstration_yard`
  - `security_park/dispatch_gate`
  - `security_park/dispatch_yard`
  - `security_park/drainage_channel`
  - `security_park/evacuation_apron`
  - `security_park/exhibit_wall`
  - `security_park/fence_side_building` ← `security_park/first_service_room`
  - `security_park/foam_lawn`
  - `security_park/foam_rear_restroom`
  - `security_park/foam_walkway`
  - `security_park/incident_reception`
  - `security_park/incinerator_bin`
  - `security_park/internal_gate`
  - `security_park/intrusion_yard` ← `security_park/intrusion_underside`
  - `security_park/keeper_hut`
  - `security_park/keeper_pond`
  - `security_park/lake_landing` ← `security_park/lake_security_boat`
  - `security_park/lake_shore_path`
  - `security_park/later_park_paths`
  - `security_park/maintenance_walk` ← `security_park/landing_mat_gate`
  - `security_park/park_edge`
  - `security_park/park_map`
  - `security_park/pavilion_lawn` ← `security_park/control_cabinet`, `security_park/pavilion_stand`
  - `security_park/planting_bed`
  - `security_park/property_return_station`
  - `security_park/quiet_garden`
  - `security_park/rising_fence` ← `security_park/fence_mechanism`
  - `security_park/runoff_channel_path`
  - `security_park/secluded_shrubs`
  - `security_park/service_depot`
  - `security_park/service_gate`
  - `security_park/service_road_landing`

- **Portraits:** `park_representative:default` (background `security_park/pavilion_stand`), `park_keeper:default` (background `security_park/keeper_hut`; also serves the rear-of-restroom meeting). Every other speaker is voice-only narration.
- **Items:** `park_maintenance_cloth`, `park_teaspoon`, `park_boathook`, `broken_property_bits`, `ch5_foam_release_cartridge` (slot + inspect each).
- **Deaths:** `security_park/dont_whiz`, `security_park/squeaky_clean`, `security_park/read_only`, `security_park/clear_the_deck`, `security_park/bycatch`, `security_park/under_cover`, `security_park/nothing_to_hide`, `security_park/closed_to_the_public`, `security_park/perimeter_complete`, `security_park/please_remain_dispersed`, `security_park/padded_for_your_protection`, `security_park/off_target`. Each record's notes carry the node's approved art direction (face concealed, no gore).

Recommended production order: the board-game box (its brief is the most specific), then scene masters in route order, the two portraits, the five items and the remaining deaths. Keep every candidate unselected until Nate reviews it.

