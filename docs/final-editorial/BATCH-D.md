# Batch D · At Your Service and Going Nowhere

30 December 2026. Nate approved all eight C decisions, ED015–022. See 52584d9f and 80dbc566. D covers story/chapters/chapter-06.draft.json and chapter-07.draft.json at storyboard cdc281f6, game 7996ae8d, content 32f44aeb1bb0. Release authority c8b4394e, REVIEW-05 and REVIEW-05B. Documentation only.

## Previously approved scope

CHANGES-D.json (4a28dc3a) uses zero-based text offsets, @choice IDs and all for the node body. Preserve wrapper, speaker and conditions unless explicitly varied. Approved scope includes the following editorial implementation drafts. FR33 wording is fixed. Keep ED decisions separate.

- FR28 · ch6_pressure_cabinet. Keep discovery while the handle is missing. With ch6_pressure_handle_retrieved and before ch6_handwasher_restored replace the introduction and fitting sentence together with “The handle is in place. DISHWASHER PRIORITY. The handwasher needle is still at the bottom.” Keep both restored variants and pocket state. At ch6_wc_repaired keep the whole first visit. With ch6_wc_aux_seen retain only the existing returning trolley and soup bowl paragraph followed by the static sign “AUXILIARY DISHWASHING STATION” and “NO PUBLIC ACCESS.” on separate paragraphs. No sign turn or repeated exchange. Retain the argument route.
- FR29 and FR61 · Red exterior, two benches. In the game art the panel is on the end of the right bench in both interior states. The door scene still shows the exterior, so append “One bench has a small control panel at the end.” on the blind approach. Use the neutral labels in the manifest until the salesman lifts the cushion or the player discovers the toilet. For both chauffeur questions retain the answer, with the blind-route opening “Simply lift the cushion above it.” Keep the sanitation warning. Cover privacy via the table. On blind boarding introduce the facility before any in-motion cards with a chauffeur line after the greeting, “Your toilet is situated beneath the cushion above the control panel.” On the opposite bench replace “You have an excellent view of a toilet.” with “You have an excellent view of the cushion.” Keep the following punchline. Avoid repeating the announcement on seat changes. No new knowledge assumed from merely examining the car. Use existing narrative routing or equivalent content variants, preserve old saves.
- FR30 · ch7_car_mode back to ch7_car_toilet. Replace the repeated uncovering and missing-handle paragraph on these edges with “The selector now reads AUTOMATIC.”, “The selector now reads MANUAL.”, “The selector now reads PURGE.” or “You leave the selector as it is.” After selector.back or underseat.back use “The cushion is still raised.” Preserve the initial socket clue and tool outcomes. After ch7_car_interior.back use “The passenger door is still open.” in ch7_car_door. Keep first opening on genuine approach, all one-attempt gates, inventory and single trip.
- FR31 · Keep complete first conversations. After ch7_car_feedback answers use “The salesman waits for your verdict.” After ch7_taxi_home follow-ups use “Shall I take you to the Municipal Transportation Exchange, sir?” without repeating the address. Upon returning to ch7_taxi_destination_confirm retain only the existing destination-specific line, dropping “Splendid!” On ch7_taxi_ready question returns keep the answer followed by “The driver waits.” Preserve first fare disclosure, luggage joke, ticket and deferred branches. Check distance, exception, both payment orders, local exit, change of destination, cancellation and fresh hire. Avoid stale destination or duplicate debit.
- FR32 · When ch7_car_feedback_taxi_asked is set, offer “FOLLOW THE SALESMAN'S DIRECTIONS TO THE TAXI STAND.” to ch7_taxi alongside current options. Keep LEAVE, pedestrian path, feedback and ch7_car_started guards.
- FR33 · Apply the three exact card labels. Inventory USE independently commits the ride, wafer race or dash immediately and can fail fatally. Test those separate check IDs, modifiers, retry and restored games with FR21. No extra confirmation, marker, probability or consumption change.
- FR34 · End JUST DESSERTS narration on “PERFECT RESULTS EVERY TIME.” Keep the popup and the display-toilet echo of “Nobody applauds.” Ending C remains protected.
- FR35 · Preserve ch7_pneumatic_loading on actual boarding. After tightening or securing keep the result and use “The lid is still open.” Check both orders, cancellation and reselection using actual restraint and belongings flags. At ch7_mono_assembly retain the first concrete-floor discovery. On inspection returns retain the existing equipment placard alone. Test periscope, help, connections, STOP, exit, resume and fresh ride. ch7_mono_stationary_known is set on entry, so it cannot by itself distinguish the reveal. Prefer return-edge copy. Never suppress the result that prompted a return.

## ED023–030 · approved in full by Nate, December 30

Exact current and replacement spans, triggers and source files in CHANGES-D.json. Preserve every unmentioned line, inventory action, check, result and outcome.

1. ED023 · Keep the timer running after either retreat. Only the spectator sees the whole setup. Preserve “There we are. A complete meal.” and the slump in all three cases.
2. ED024 · Reach before choosing. The hook works from behind the line and retreat remains possible.
3. ED025 · The delivery entrance can bypass every offer of bread. Let the packaging machine create the competition.
4. ED026 · The badge can come out after the demonstration. A speck works on the mound or the puddle. Keep the administrative vegetable question.
5. ED027 · The map's optional central card supplies the living-contents warning. No invented recollection. Priority skips both.
6. ED028 · Only capsule.out supplies the attendant's promise. Preserve “And it has!” and ch7_return_automatic_asked.
7. ED029 · On PURGE let the warning interrupt the action. Keep “IGNORE THE WARNING AND SIT.” and all obstruction outcomes.
8. ED030 · Four self-returns. Retain the answer or inspection, then one short orientation line. No second boarding, launch, return journey or climb out. Test both curtain positions, all four destinations, either question order and map inspection. Preserve first presentations.

## Evidence and handoff

AUDIT-D.json (f0232d5d) records nine item definitions, four READ actions, 63 explicit USE/SHOW bindings, 68 check definitions and 15 popups. Retain all popup copy. Check all rendered fits in Claude's regression pass. Keep “Thank you for collecting yourself.” and the four-minute journey's zero net displacement. A minor staging overlap remains between ch7_pneumatic_destination_dispatch and the two physical exits. Revisit in F alongside transition wording. Strip trailing line breaks from the two ch7_car_delayed_toilet duration/other replies only if visible spacing is unintended.

| Chapter | Nodes | Cards excluding restart | SHOW | USE | Checks including inventory | Tested outcomes | Fatalities |
|---|---:|---:|---:|---:|---:|---:|---:|
| 6 | 174 | 531 | 15 | 15 | 18 | 579 | 7 |
| 7 | 181 | 611 | 15 | 18 | 50 | 694 | 8 |

Compared source with compiled narrative fields. Isolated baseline rules.step fixtures supplied local prerequisites and varied seeds until both outcomes of each check were observed. All 1,273 results matched declared destinations. This tests local transitions only. Full route reachability, browser presentation, save regression and revised-copy integration remain separate. No changes to game, published content, artwork, engine or either main.

Next after approval is E, Chapters 8 and 9, then F. Preserve both endings and coordinate FR27 from C.
