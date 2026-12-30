# Batch C · Something Old, Something Sold and For Your Protection

30 December 2026. ED007–014 approved in c1d86073. Baseline storyboard cdc281f6ec6e58d0927509841bb89bc8958af78a, game 7996ae8d, content 32f44aeb1bb0. Release authority c8b4394e and REVIEW-04. Documentation only. Exact approved copy and proposed spans in CHANGES-C.json (9721445c), item and death records in AUDIT-C.json (a9882c3b). Nate decides, Claude integrates and tests. No content activation.

## Approved by Nate · queued

### FR23 · P1 · conditional route correction

`story/chapters/chapter-04.wip.json`, nodes hotel_seashell_room, hotel_seashell_inspect, hotel_seashell_first_attempt, hotel_seashell_instructions, hotel_seashell_complaint, hotel_seashell_second_attempt, hotel_seashell_assessment_appeal and hotel_bridal_lavatory_park_exit.

- Current instructions_retry “TRY THE THREE SEASHELLS AGAIN.” and complaint_second_try “TRY THE SEASHELLS AGAIN.” both jump to assessment with no first attempt. At either origin when neither failed flag is true offer “TRY THE THREE SEASHELLS.” to hotel_seashell_first_attempt. If ch4_seashell_first_attempt_failed alone is set keep original retry to assessment. If ch4_seashell_second_attempt_failed is true suppress both attempts, including room and inspect first-try cards even on older saves missing the first flag.
- Initial room text stays “You step through the unlocked door. A spotless little room awaits. Against one wall is a narrow counter bearing three seashells. There is no toilet, no other fixture, and no explanation. You check again. Still three shells.” On appeal return replace it with “You look back at the counter. Still three shells.” Use the appeal state. The entry flag is already set before text on the first visit.
- Preserve untried inspection, instructions and complaint, no duplicate reports or fees. When both questions have been asked, first try must still allow second and leave. Never offer a spent assessment. Keep exit available. Verify direct, inspect, instructions and complaint first, both orders, appeal with and without existing complaint, exhausted states and restored second-only saves.

### FR24–27 and FR74

- FR24 P2 hotel_chair_ring_focus. Use three short paragraphs from the manifest. Retain illustration, open-seam guaranteed recovery, ordinary check, both credential modifiers and later collection opportunity. Verify actual Focus page count.
- FR25 P2 ch5_pav_hat_fold.different_paper becomes BACK TO YOUR PAPERWORK. Keep uncommitted return and shared single check across sheets.
- FR26 P2 `story/chapters/chapter-05.draft.json` nodes ch5_gate_post and ch5_gate_approach after ch5_gate_post_examined. Offer GO BACK AND EXAMINE THE BIN. only if never inspected, spoon not acquired and no spoon held. Enter ch5_bin_inspect with full first text. Do not set ch5_bin_returned for first search. Entry sets ch5_bin_inspected. Suppress the undiscovered locked spoon hint, check compiled card display and inspector separately. Keep GO BACK TO THE BIN FOR THE TEASPOON. for a seen, untaken spoon only. Preserve acquisition, recorded destruction of paper, access to bypass and existing retry. Check taking, declining, stepping back, returning and older saves. Do not create an unlimited generic search.
- FR27 P2 CHANGES-C lists all 13 lines across Chapters 4–8. Remove only generic closing runs or paragraphs. Check Notes, retained last beat, transition printer, chapter order and banner. Keep Chapter 9 intact.
- FR74 P1 both bodies transcribed from REGISTER.md. Preserve titles, art, typography and controls. Verify clearance above controls in Chromium and Firefox, including keyboard navigation and accessibility. Retest all other deaths after integration.

## ED015–022 · approved in full by Nate on 30 December 2026 at the wording in fb747b99, queued for Claude

Only ED020 needs conditional selection. Remaining changes are prose, dialogue runs, cards or popup copy. Each row inherits its source path from CHANGES-C.json. Check both engines, Notes and clipping for every affected surface. Preserve routing, existing inventory effects, flags, odds and retries.

### ED015 · P2 · hotel_auctioneer_restroom_inventory

Current — HAVE YOU SOLD ALL THE RESTROOMS, OR IS THERE ONE LEFT?

Delete the specified span.

Delete only the destination player run. The spoken card already asks this. Keep the approach and auctioneer reply.

### ED015 · P2 · hotel_bride_ring_bathroom

Current — I STILL NEED A BATHROOM. CAN YOU HELP ME?

Delete the specified span.

Remove opening player run after spoken bride_ask_lavatory. Keep her directions.

### ED015 · P2 · hotel_groom_show_ring

Current — ASK HOW TO REACH THE BRIDAL LAVATORY.

Approved — HOW DO I REACH THE BRIDAL DRESSING ROOM?

Make ring_groom_get_directions a direct spoken question like groom_ask_directions.

### ED015 · P2 · hotel_groom_directions_to_lavatory

Current — HOW DO I GET TO THE BRIDAL DRESSING ROOM?

Delete the specified span.

Remove opening player run on both spoken entries. Start with the groom answering.

### ED015 · P2 · hotel_auction_reopen_53

Current — The porter ushers you toward the podium.

Delete the specified span.

Cut duplicate movement already shown at hotel_stall_porter_protest. Keep the delighted auctioneer.

### ED016 · P2 · hotel_commodore_bixby

Current — the stolen valve wheel

Approved — the brass shutoff wheel

Bixby paid twelve. Check direct, receipt and dispute approaches.

### ED016 · P2 · hotel_isolator_entire

Current — You pull down the MAIN lever.

Approved — You pull down the ENTIRE HOTEL lever.

Match the engraved label at hotel_isolator_panel.

### ED017 · P1 · hotel_stall_public_corridor_walk

Current — One guest glances toward the disappearing toilet.

Approved — One guest looks up at the rising partitions.

Walk-away route. Only the enclosure goes up. Compare stall, mezzanine and fatal drop.

### ED018 · P2 · hotel_chair_staff_escort

Current — You point to the authorization for a service inspection. The porter reads it again.

Approved — You point to the department printed on the pass.

The Pavilion pass carries no inspection authorization. Keep the porter’s acceptance and recognition.

### ED018 · P2 · hotel_chair_staff_escort

Current — One service inspection. Doesn't say what sort.

Approved — Human Presentation. Well, we could use another human.

Check the strap handoff and later recognition. No new pass or state.

### ED019 · P2 · hotel_bridal_corridor_exit

Current — TRY THE STAFF LAVATORY AGAIN.

Approved — TRY THE STAFF LAVATORY.

Neutral across first and repeat approaches. Test direct wedding arrival and a previous staff lavatory visit. Keep provisional identity and fee.

### ED019 · P2 · hotel_staff_lavatory_move_boxes

Current — RETURN TO THE BOILER ROOM AND TRY ANOTHER TOILET.

Approved — TRY THE ENGINEERS’ LAVATORY.

Neutral across first and repeat approaches. Test direct wedding arrival and a previous staff lavatory visit. Keep provisional identity and fee.

### ED019 · P2 · hotel_staff_lavatory_temporary_use_permit

Current — LEAVE THE PAPERWORK BEHIND AND RETURN TO THE BOILER ROOM.

Approved — LEAVE THE PAPERWORK AND HEAD FOR THE BOILER ROOM.

Neutral across first and repeat approaches. Test direct wedding arrival and a previous staff lavatory visit. Keep provisional identity and fee.

### ED019 · P2 · hotel_bridal_autofit_survived

Current — For the first time since entering the hotel, a bathroom door actually opens for you.

Approved — The door opens for the bride.

Neutral across first and repeat approaches. Test direct wedding arrival and a previous staff lavatory visit. Keep provisional identity and fee.

### ED020 · P1 · fence_building_trapped_occupant

Current — The fence came up through the floor. Don't switch it back on.

Approved — The fence came up through the floor. I’d rather it didn’t come any farther.

Use replacement only when ch5_later_fence is active (pass or cable). Keep original after motor STOP. Verify old saves.

### ED020 · P1 · fence_building_trapped_occupant

Current — RETURN TO THE CONTROLS AND FIND A WAY TO LOWER THE FENCE.

Approved — FIND A WAY TO LOWER THE FENCE FROM THE SERVICE ROOM.

Neutral card across local stop, reader and cable.

### ED020 · P1 · rescue_retract

Current — Back in the service room, you find a handwheel beneath the control board.

Approved — In the service room, you find a handwheel beneath the control board.

No prior entry required. Keep manual retraction and clock punchline.

### ED021 · P2 · shutdown_staff

Current — Gate, left turn, rear door. I'll deal with this.

Approved — Gate, left turn, rear door. Leave the key on the hook. I'll deal with this.

Staff-pass route. The later hook reference now has a spoken instruction. Keep key as prop.

### ED022 · P2 · fatal_please_remain_dispersed

Current — The crust closes around your shoulders. THANK YOU FOR YOUR COOPERATION.

Approved — The path will reopen in ten minutes. Please allow twenty-four hours for the pedestrian to set.

Popup body only, pending creative approval. Preserve the narration, title, controls and illustration. Check exported copy, line fit and controls in both browsers.

## Evidence and handoff

Read all 120 + 181 canonical nodes and alternate runs. Runtime text and choice wording agree. Storyboard notes, missingReason and displayGroup metadata do not all project, so confirm locked hints in the actual UI. The runtime contains 31 checked cards and one separate chair stapler USE check. Chapter 4 has four direct fatal checks and Chapter 5 has thirteen, plus deterministic shrub, shutter and bin deaths. See AUDIT-C for individual risks. Keep checks hidden. The AutoFit choice commits before the checked CONTINUE, so the earlier motor warning matters. Verify retry separately.

Local Node rules traversal used synthetic chapter starts, selected inventories and reduced state keys, supplemented by targeted entries. Reached all 301 nodes across runs, all 16 fatalities, both outcomes of all 32 checks, three hotel exits and five Chapter 6 approaches. This is rules coverage, not complete playthroughs, visual evidence or all-state proof. Reproduced the three ED015 question echoes and FR23 complaint → assessment → appeal → first attempt. Preserve the auction call's deliberate staging unless separately reviewed.

20 property cases passed with clean test fixtures. All deposited versus each of four retained identities, flat or folded ticket, intact or broken. Retained objects absent before redemption were never regenerated. Intact returned only deposits. Broken returned only fragments. Bin destruction removed the claim ticket. Check full carry routes, earlier surrender to the House, losses to machines, scroll beyond six slots, reload and Notes in integration. Preserve the key, chair stapler and borrowed cloth. Distinguish trading the ball, surrendering the ring, robot or shrub stapler loss, and one-shot foam consumption.

D covers 174 + 181 nodes, FR28–35, FR61 and FR27 transitions. F should revisit the dropped ribbon after a slipped ring, repeated staff and boiler introductions, the hotel sale call across transitions and the pond approach to the keeper’s hatch. No extra scope approved.
