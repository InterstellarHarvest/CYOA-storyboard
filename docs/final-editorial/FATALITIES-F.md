# Fatality comparison and popup copy

42 distinct presentations. All 42 baseline title, body and art IDs matched the game death presentation export. The table gives the intended final bodies. Only the two FR74 bodies and ED022 change. Preserve all titles, subtitles, art, labels, buttons and existing formatting. Incoming nodes may be intermediate narration. See CHECKS-F.json for individual actions, modifiers and both results.

| Ch | Node | Title | Final body | Decision | Incoming |
|---|---|---|---|---|---|
| 1 | exit_chair_fatal | PERMANENTLY SATISFIED. | You have achieved permanent relaxation. The House is delighted to report that its newest customer has stopped complaining. | Keep | chair_locked |
| 2 | fatal_sorter | CLASSIFIED AS COMPOST. | The groundskeeper has converted your unsuccessful escape into a successful disposal. It records the improvement without requesting a signature. | Keep | gardener_jam_failure |
| 2 | fatal_hopper | NEW ARRIVAL. | The Park welcomes its newest addition. Your commemorative marker is installed before anyone notices the visitor is missing. | ED009 setup | gardener_choices |
| 2 | fatal_transformation | PERSONAL GROWTH. | The Park has improved your relationship with nature considerably. There is no recognizable visitor left to dispute the result. | Keep | breakout_failed |
| 2 | fatal_planting | RECLASSIFIED. | You attempted to leave through the waste hatch. The planting system has found a more productive destination for you. | Keep | breakout_failed |
| 2 | fatal_roots | SITE IMPROVEMENT. | The roots finish sealing the service duct. Above you, the translator requests another buried fixture without bothering to ask its name. | Keep | sabotage_cable_alarm |
| 4 | fatal_stall_final_occupancy | FINAL OCCUPANCY | Lot Fifty-Three is damaged beyond repair. Your restroom visit is recorded as COMPLETED. The auctioneer reports excellent customer satisfaction. | FR74 | hotel_stall_lot_claimed |
| 4 | fatal_boiler_pressed_and_steamed | PRESSED AND STEAMED | The emergency pressure test has passed. Your formalwear has never looked better. Unfortunately, its former occupant is unavailable for comment. | Keep | hotel_boiler_pressure_intro |
| 4 | fatal_lot61_folded | FOLDED FOR CONVENIENCE | Lot Sixty-One has been reduced to its transport dimensions. The unit is somewhat heavier than specified. The auction clerk amends the manifest: CONTENTS INCLUDED. | FR74 | hotel_lot61_pod_auction |
| 4 | fatal_bridal_made_to_measure | MADE TO MEASURE | The AutoFit system guarantees a perfect silhouette. Breathing room is available at additional cost. | Keep | hotel_bridal_gown_try |
| 5 | ch5_open_fatal_well_grounded | DON’T WHIZ ON THE ELECTRIC FENCE! | The park's new security installation records one successfully neutralized intrusion. The landscaping remains undamaged. | Keep | ch5_open_shrub_discovery, ch5_open_squirrels |
| 5 | ch5_rest_fatal_squeaky_clean | SQUEAKY CLEAN | The facilities pass their hygiene inspection. No trace of the previous occupant remains. | Keep | ch5_restroom_door |
| 5 | ch5_robot_read_only | READ ONLY | Your feedback has been received. Unfortunately, the Public Protector is unable to learn from this experience. | Keep | ch5_robot_pickup |
| 5 | ch5_lake_fatal_clear_the_deck | CLEAR THE DECK | The intruder has been successfully repelled. The demonstration craft is no longer accepting passengers. | Keep | ch5_lake_boat_countermeasures |
| 5 | ch5_lake_fatal_bycatch | BYCATCH | The swimmer-retention system has recovered one unauthorised occupant. Recovery does not include resuscitation. | Keep | ch5_lake_boat_countermeasures |
| 5 | ch5_boathouse_fatal_under_cover | UNDER COVER | The hull remains undamaged. The storage system reports no missing equipment. | Keep | ch5_boathouse_storage_active |
| 5 | ch5_bin_fatal_nothing_to_hide | NOTHING TO HIDE | Your request has been processed in strict confidence. A complete recording remains available for inspection. | Keep | ch5_bin_recess |
| 5 | ch5_gate_fatal_closed_to_the_public | CLOSED TO THE PUBLIC | The welcoming function reports one visitor admitted. The security function reports one intrusion prevented. Both tests have passed. | Keep | ch5_gate_approach |
| 5 | fatal_perimeter_complete | PERIMETER COMPLETE | INSTALLATION COMPLETE. NO PERSONNEL REQUIRED. | Keep | fence_arrival, fence_release |
| 5 | fatal_please_remain_dispersed | PLEASE REMAIN DISPERSED | The path will reopen in ten minutes. Please allow twenty-four hours for the pedestrian to set. | ED022 | foam_arrival |
| 5 | ch5_grounds_fatal_padded | PADDED FOR YOUR PROTECTION | The padding prevents damage to the demonstration equipment. | Keep | ch5_grounds_lane_reset |
| 5 | ch5_grounds_fatal_off_target | OFF TARGET | The evacuation succeeds. The landing is outside the equipment's remit. | Keep | ch5_grounds_evacuation_apron, ch5_grounds_spring_adjuster |
| 6 | ch6_beverage_institutional_fatal | BOTTOMLESS REFILLS | You have received more than your recommended daily allowance. | Keep | ch6_beverage_institutional_cup |
| 6 | ch6_food_dinner_fatal | SERVES ONE | One complete dinner. One satisfied serving. No room for seconds. | Keep | ch6_food_dinner_commit |
| 6 | ch6_pudding_fatal | JUST DESSERTS | You have successfully prevented a hundred portions of pudding from reaching the floor. | FR34 narration | ch6_pudding_rescue |
| 6 | ch6_digestive_toilet_fatal | SEAT OF LEARNING | The audience receives an unexpected practical demonstration of gravity. The digestive cycle remains incomplete. | Keep | ch6_digestive_toilet_attempt |
| 6 | ch6_scullery_tray_fatal | NOT DISHWASHER SAFE | Your tray is spotless. Unfortunately, the load was not suitable for machine washing. | Keep | ch6_scullery_tray |
| 6 | ch6_banquet_cross_fatal | TABLE FOR ONE | Your place has been set. You will be kept warm until the remaining guests arrive. | Keep | ch6_banquet_cross_setup |
| 6 | ch6_dispatch_self_fatal | MAY CONTAIN TRACES OF VISITOR | One complete dinner has been dispatched to your requested destination. Contents may vary. | Keep | ch6_dispatch_self_commit |
| 7 | ch7_f01 | EXECUTIVE SPEED | Thank you for choosing our fastest service. | Keep | ch7_business_exec_transfer, ch7_executive |
| 7 | ch7_f02 | RETURN SERVICE | Continuous service for your convenience. | Keep | ch7_executive_ride |
| 7 | ch7_f03 | DISPLAY MODEL ONLY | Actual product may differ from illustration. | Keep | ch7_executive_ride |
| 7 | ch7_car_f04 | PERSONAL CONVENIENCE | Passenger compartment successfully sanitized. | Keep | ch7_car_automatic, ch7_car_still_here |
| 7 | ch7_car_f05 | FLUSHED WITH SUCCESS | Obstruction removed. Ready for next passenger. | Keep | ch7_car_purge_obstruction |
| 7 | ch7_f06 | SIMULATED ACCIDENT | No actual derailment has occurred. | Keep | ch7_mono_rack_death, ch7_mono_wedge_death |
| 7 | ch7_f07 | DAMAGED IN TRANSIT | Some contents may have shifted during transportation. | Keep | ch7_pneumatic_await |
| 7 | ch7_f08 | SEALED FOR YOUR PROTECTION | Baggage prepared for convenient transportation and storage. | Keep | ch7_baggage_wrap |
| 8 | ch8_f01 | SURFACE RESTORED | Thank you for helping us maintain a uniform pavement. | Keep | ch8_pavement_commit |
| 8 | ch8_f02 | DEPOSIT RECEIVED | Your container has been accepted. No further action is required. | Keep | ch8_bottle_commit |
| 8 | ch8_f03 | NO INTERRUPTION TO SERVICES | All municipal utilities are operating normally. | Keep | ch8_bridge_commit |
| 8 | ch8_f04 | BREAKING NEWS | The evening edition has been delivered. | ED035 narration | ch8_news_commit |
| 9 | ch9_f01 | SIGNED FOR | Your delivery has reached the correct address. | Keep | ch9_capsule_commit |

## Comparative rulings

- Keep the House and Biology Park title punctuation. The first chair treatment and dehumanizing Park reports use complete administrative sentences. The planter, hopper and sorter have different physical fates. ED009 establishes the hopper earlier.
- Keep the hotel pressure and clothing jokes. The AutoFit CONTINUE resolves the choice to try on the gown, already made at one of three origins. Preserve the hidden roll. Verify the two shortened lot reports above the separator with the existing font.
- The security park has the broadest range. The foam popup now supplies a setting-time joke rather than repeating the shoulders. Keep the gate's conflicting success reports, bin privacy reversal and deliberate equipment-protection pairing. PADDED and SEALED echo different machinery. Do not collapse them.
- Keep the dinner, guest and dispatch variations. The serving, warming and shipping jokes escalate differently. End the pudding on the recording. The display toilet alone keeps the deliberate applause echo before Ending C.
- Keep the terse manufacturer notices in transit. SIMULATED ACCIDENT follows either fatal escape sequence, with the derailment denial intact. The other six-second intervals remain ordinary narrative until the explicit final hold.
- The last five reports close on machine efficiency. Let BREAKING NEWS own the pun. SIGNED FOR is the final death, distinct from both surviving restarts. No new explanatory copy.

## Test boundary

124 choice checks, 50 with immediate fatal targets. 23 separate inventory checks, four with immediate fatal targets. Totals are 147 distinct IDs and 54 immediate fatal checks reaching 36 distinct popup nodes. Six others arrive through non-check edges or intermediate scenes. Never infer whole-route mortality from this count. Keep hidden checks, retry behavior, risks and probabilities.

Reproduce all 42 in Chromium and Firefox. Check illustration, title, subtitle, complete final line, separator, button bounds, pointer and keyboard, Notes, retry and restart. Capture both FR74 cases and ED022 at normal and accelerated speeds. No screen-fit claim from text length. Keep all public content untouched until separately authorized.
