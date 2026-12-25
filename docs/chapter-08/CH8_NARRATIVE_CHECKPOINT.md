# Chapter 8 — There Goes the Neighborhood (working title): narrative checkpoint
Owner: Nate. Date: 2026-12-24. Review branch: `narrative/ch08-neighborhood-review-20261224`.
Base storyboard main: `b9d4a8e65bf99a760166d7c3a1d592c4b3588c5f`. Verified game main: `b7a1d00fbff8f4d27a8871b54aa9adb609c08916`.

## Owner-approved direction
- 2026-12-24: Chapter 8 is the penultimate chapter, in the player's actual residential neighborhood. Chapter 9 is the final chapter, centered on the player's actual home.
- The player wants to get home. Chapter 8 should feel like the practical reality of the promised future, not another exhibition.
- The house and successful toilet use are not reached at the opening of Chapter 8. Preserve the unresolved bathroom gag. Proposed Chapter 8 ending: arrival at the player's own front door; Chapter 9 begins there. Exact ending, title, and narrative mechanisms remain proposals.
- Narrative only: no artwork generation, engine modifications, game activation, merge or deployment.
- Collaborate incident by incident, continuing between major owner decisions. Never label a proposal as approved.
- Owner ruling (2026-12-24, follow-up): commit narrative progress and evolving production records to the dedicated storyboard review branch at sensible checkpoints; keep the working graph/records editable and revise them in place as decisions change. Commit before handoffs, not only at chapter completion. Stage the actual review chapter JSON as soon as a coherent graph batch is ready; keep incomplete/temporary boundaries clearly marked and never activate gameplay or deploy without approval.
- Audit each incident for meaningful SHOW/USE interactions with inventory carried from earlier chapters, actual possession and relevant flags/marks; design no required item-dependent route and do not create filler interactions. Track consumed/retained items and alternatives.
- Consider optional fatal outcomes at every incident where a dangerous device or action warrants one; keep fatalities surprising, fair enough to be interesting, and never make a roll or fatal hazard necessary to progress. No fixed quota. Explicitly warn/mark risky choices, use hidden d6 checks and one-attempt gates when appropriate, and track outcomes/art needs.
- Keep human NPCs to a minimum. Prefer automated infrastructure, disembodied voices, kiosks, intercoms, signage, and existing reusable systems instead of extra human character sprites. A rare human encounter is justified only when it contributes distinct narrative value; do not replace each human with a new humanoid robot sprite. Prioritize technological dystopian absurdity over social bureaucracy. Plan artwork reuse and avoid unnecessary separate state art.

## Source and continuity review
Read current storyboard README, canonical pipeline docs/105, story/storyboard-manifest.json, active Prologue and Chapters 1–7 (Chapter 3 reboot, not archived graph), story/items.draft.json, Chapter 7 narrative checkpoint; game README plus exploratory docs/00, docs/01 and dialogue-flow docs/45. Storyboards are authoritative; older game creative documents are exploratory, not canon. Storyboard main is the canonical creative source; do not edit generated game story.
- `ch7_final_exit` (07.189) is the surviving terminal; BEGIN AGAIN remains intact until an authorized later Chapter 8 linkage. Exact text locates player a few blocks from home, on foot, in recognizably actual residential streets.
- `ch7_exit_route`, `ch7_exit_approach`, any outstanding fare records (`ch7_bus_deferred_fare`, `ch7_bus_fare_recorded`), all prior flags, item possession and item marks remain unchanged on entry. Do not use `ch7_inventory_bucket` as current inventory count: it was computed at Chapter 7 entry, before later pickups/losses.
- `termination_status` may be acknowledged, disputed or delivery_declined; player may not possess `termination_notice`. Dismissal applies even if review requested. No assumption of a signed notice.
- Chapter 1: showroom household absences, automatic occupancy and family album are possible experiences, not the player's actual household history. `family_records_seen` and `family_album_inspected` can support optional callbacks; complimentary family portrait is a showroom image, not the actual player's family photo. Do not call the player Martin or assign a spouse/children/identity without direction.
- Chapter 3: visitor experience record claims completed restroom visit by YOU - ORIGINAL; `wc_key` may be marked read with apparently future returned signature. These are observed anomalies, not proof of a proposed explanation. Do not canonize the speculative Exchange mechanism, a dream, simulation, chosen-one plot, or universal conspiracy.
- Chapter 5 may have destroyed or altered personal property; inventory-dependent beats must test actual possession. Preserve all accepted previous events.

## Proposed chapter shape (not detailed graph)
1. Familiar residential streets, mundane public maintenance: ordinary technologies used for real tasks. Some incidents are genuinely helpful.
2. Nearby homes: private domestic technology intrudes; a single optional familiar human neighbor may provide contrast if the exchange earns its sprite. Prefer unattended systems and household machinery; no mandatory human dialogue.
3. Local shops and everyday services: not demo booths. Opportunity for a brief personal-stakes thread reflecting dismissal or changed account status, if the player encounters it.
4. A residential service disruption affects the last block; several sensible ways to get past it without mandatory inventory or dice. Concrete, distinct dilemmas instead of repeated permission desks.
5. Final surviving routes reach the front of the actual home. Reserve entry/interior, resolution of the day's story and any final toilet payoff for Chapter 9. Endpoint remains provisional.

## Complete narrative draft review 08.01–08.32
The editable working graph is now `story/chapters/chapter-08.draft.json` on this review branch. Its runtime-shaped node and choice text is the source of truth for this drafted batch; this checkpoint summarizes the review and production decisions. The graph remains explicitly `notForGameplay: true`. Owner authorized publication to the public storyboard on 2026-12-25, via manifest registration; this does not activate gameplay or approve unreviewed art/popups. The former 08.28 editorial boundary now leads to the final residential approach and the single proposed surviving review terminal at 08.32. Chapter 9 is not linked. Dialogue speech is unquoted in Dialogue mode; off-screen voices in Narrative B are quoted prose; player-spoken choice cards use kind `spoken`.

### 08.01 — Familiar pavement (`ch8_arrival`)
Mode: Narrative B. Objective: GET HOME.
Scene: existing `transportation/residential_street` (direct reuse of the approved Chapter 7 street; no new art record or modification).

The noise of the Exposition is finally behind you.

A radio plays through an open window. Somewhere, a sprinkler ticks. You even recognize the uneven stretch of pavement beneath your feet.

You know the way from here. Past the little row of shops, across the next street, and home.

You look down.

You know exactly which slab usually wobbles when you step on it.

It isn't there.

**CONTINUE.** → 08.02

### 08.02 — Pavement improvement (`ch8_pavement_works`)
Mode: Narrative B. Scene: `neighborhood/pavement_works`.

The missing slab is in a remarkably tidy stack on the back of a municipal truck. So are all the ones in front of you.

A compact machine is lifting the paving slabs, scrubbing them, and passing them onto the truck. Each one emerges sparkling clean.

A folding sign reads:

PEDESTRIAN IMPROVEMENTS IN PROGRESS

Your pavement ends at a shallow trench. There is a pedestrian crossing behind you. Beside the works, a familiar neighbor's garden gate stands ajar. The machine operates unattended. A yellow INFORMATION button sits beneath a small speaker grille.

Choices:
- **PRESS THE INFORMATION BUTTON.** → 08.03
- **EXAMINE THE PAVEMENT RECONDITIONER.** → 08.04
- **GO BACK TO THE CROSSING.** → 08.05 (safe)
- **APPROACH THE NEIGHBOR'S GATE.** → 08.06 (optional neighbor route)

### 08.03 — Municipal information speaker (`ch8_pavement_information`)
Mode: Narrative B, mechanical speaker voice in a quoted narrative passage; no separate character sprite/portrait required. Reuse pavement works scene.

A tiny green lamp illuminates.

"GOOD EVENING. YOUR PAVEMENT IS BEING IMPROVED."

Choices:
- **"WHEN ARE YOU PUTTING IT BACK?"** → 08.03a
- **"HOW AM I SUPPOSED TO GET PAST?"** → 08.03b
- **STEP AWAY.** → 08.02

08.03a response:
"THE PAVEMENT RECONDITIONING SERVICE DOES NOT PROVIDE PAVEMENT REPLACEMENT."

You wait for further information.

"THE PAVEMENT REPLACEMENT SERVICE WILL COMMENCE UPON COMPLETION OF PAVEMENT RECONDITIONING."

Return to 08.03 inquiry choices (one-shot response recommended; allow leaving).
08.03b response:
"PEDESTRIAN ACCESS IS AVAILABLE AT THE DESIGNATED CROSSING."

A small arrow lights up, pointing back the way you came.

Choices: GO BACK TO THE CROSSING → 08.05; APPROACH THE NEIGHBOR'S GATE → 08.06; STEP AWAY → 08.02.
No human municipal worker, no extra portrait, no mandatory identification or check.

### 08.04 — Reconditioner (`ch8_pavement_machine`)
Mode: Focus A (proposed 564×278 opaque; verify current engine contract at art handoff).
Scene: `neighborhood/pavement_works`; Focus: `neighborhood/pavement_reconditioner`.

The machine's little metal teeth lift each slab onto a conveyor. A brush passes over it. Water spurts from two nozzles.

The clean slab rolls out onto the truck.

Three brass panels identify the stages.

REMOVE.
CLEAN.
STACK.

There is no fourth stage.

A narrow steel loading plate spans part of the trench. It is level with the pavement at the beginning of each cycle, then rises with the next slab. A warning is stamped into its edge:

KEEP OFF LOADING PLATE.

Choices:
- **STEP BACK.** → 08.02
- **QUICKLY CROSS THE LOADING PLATE.** → 08.04a (risk marker; explicit commitment/reconsider)
- **GO BACK TO THE CROSSING.** → 08.05
- **APPROACH THE NEIGHBOR'S GATE.** → 08.06
- USE `timing_clicker` (if possessed, once): time the reconditioner's cycle. "You press the button as the plate rises. Six seconds later, it rises again. You press the clicker a second time. Six seconds. You have finally found a use for your professional experience." Set `ch8_pavement_timed` true; retain clicker; return to Focus with +1 preparation to the optional risky crossing. No random truth or required item.

08.04a — Optional risky shortcut (proposed; one hidden d6 need 4; +1 if ch8_pavement_timed; 3/6 or 4/6 passing faces).
"You can probably cross the plate before the mechanism starts again. The sign clearly advises against it."
Choices: **CROSS NOW.** (risk marker, single roll; no retries) / **THINK BETTER OF IT.** → 08.04.
Pass → 08.04b:
You hurry across the plate as it starts to tilt. Your last step lands on the far pavement. Behind you, another slab disappears into the machine.
Choice CONTINUE TOWARD THE SHOPS → 08.07 convergence.
Fail → 08-F01:
The plate rises. You pass through the machine as part of its next scheduled load.

The pavement comes out beautifully.

Proposed death popup:
**SURFACE RESTORED**
Thank you for helping us maintain a uniform pavement.

Proposed aftermath art: immaculate stacked slabs with a small piece of anonymous clothing caught beneath one, no visible protagonist face or gore. Use the established fatality presentation; no additional sprite or elaborate action-state sequence.
A successful risky shortcut advances immediately; failure is terminal. Safe crossing/neighbor alternatives always remain available before commitment. Proposed check ID ch8_pavement_plate; no new engine behavior assumed. Exact words, odds and fatality title remain reviewable.

### 08.05 — A perfectly ordinary crossing (`ch8_crossing`)
Mode: Narrative B. Scene: `neighborhood/pedestrian_crossing`.

You walk back to the crossing, wait for the signal, and cross the street.

Nothing unusual happens.

You find this rather encouraging.

On the other side, you turn toward the shops.

**CONTINUE TOWARD THE SHOPS.** → 08.07 neighborhood shops approach (safe route).

### 08.06 — Familiar neighbor (`ch8_neighbor_gate`)
Mode: Narrative B; familiar off-screen voice from an open window, no portrait or sprite. Scene: `neighborhood/neighbor_gate`.
- The neighbor calls: "Oh, hello! Mind your step. They've taken the pavement away again. ... You look as though you've had a day."
- Ask to cut through: 08.06a permission, the far garden gate is open; beware the new water-saving device.
- Say you've lost your job (one-shot): the wireless said half a million people were being given an opportunity to enjoy more free time; sincere sympathy. No new identity detail.
- SHOW `termination_notice` if actually possessed (once): conditional comments about the disputed or acknowledged notice; retained. Does not require telling the neighbor first. Both visible card and SHOW action use one flag.
- Ask for bathroom (one-shot): house water is currently allocated to lawn. No toilet use or additional interior art.
- Go around -> safe crossing. The optional garden does not gate progress.

### 08.06b–e — Water conservation garden (`ch8_garden`, `ch8_garden_detector`, `ch8_garden_wet`, `ch8_garden_dry`)
Main scene `neighborhood/neighbor_garden`; Focus `neighborhood/irrigation_detector`.
- The sprinkler waters grass and the path. WATER CONSERVATION UNIT / DOMESTIC SUPPLY TEMPORARILY SUSPENDED. INSUFFICIENT MOISTURE, despite puddles.
- Optional USE small desk plant (`desk_plant`, once): water the plant and retain it; set `ch8_plant_watered` for a potential Chapter 9 callback. No required item or route advantage.
- Focus: the detector is sheltered beneath a deep transparent weatherproof hood. The plate itself is perfectly dry. MOISTURE DETECTOR — PROTECT FROM RAIN.
- Optional USE yellow maintenance cloth (`park_maintenance_cloth`): wet cloth from spray, press to detector; system detects moisture, stops sprinkler. Retrieve retained cloth. Immediate dry shortcut through gate, neighbor calls out in relief. Set `ch8_garden_sensor_wet`.
- Without item, walk through the ordinary low-pressure spray: two thoroughly watered, heavier shoes, safe. Can also turn back to crossing.
- No contrived fatal outcome introduced here; it is a deliberately small domestic inconvenience contrasting the genuinely dangerous pavement machine. No rolls. No new item, sprite, special wet-clothing state or new machinery art variants.
- All surviving opening routes record new `ch8_opening_route` (crossing, pavement_shortcut, garden_wet, garden_dry) without altering earlier chapter markers.

### 08.07 — Neighborhood shops (`ch8_shops_approach`)
Mode: Narrative B. Scene: `neighborhood/local_shops`. Conditional one-line callback based on chosen opening route, then:
The little row of neighborhood shops comes into view.

You recognize the grocer's awning, the chemist's sign and the bright red post box at the corner.

Your house is on the next block.

All four opening routes converge; optional shop hub choices now lead to 08.08 grocery window, 08.11 post box, or directly to 08.12 next block. Chemist's sign is environmental flavor for now; no chemist NPC/interior commissioned.

### 08.08–09 — Automatic grocer (`ch8_grocer`, `ch8_grocer_account`)
Main scene `neighborhood/automatic_grocer`: shop window has mechanical shelves, household-charge terminal and return machine, no humans.
- SHOP WITHOUT CASH! / YOUR PURCHASES CHARGED TO YOUR HOUSEHOLD ACCOUNT
- Optional one-shot account inquiry: type home address, service receives employment status change and temporarily suspends purchases pending reclassification. The machine suggests cash, but has no cash slot. This is a local shop account policy, not a decision about access to the house or the final mystery.
- Show MUNICIPAL TRANSPORTATION CHARGE — PENDING only if inherited `ch7_bus_fare_recorded` is true; no invented amount, no state write to prior fare/termination flags.
- No purchases required; return to hub or examine bottle return.

### 08.10–10b — Bottle return and local service token
Focus `neighborhood/bottle_return`: circular intake, rubber fingers, rotating cradle, KEEP CLEAR OF INTAKE DURING COLLECTION warning, refund cup, brass token stranded on inner ledge.
- Token `ch8_local_service_token` (new draft item in shared item registry): small brass ring token, LOCAL SERVICES — ONE OPERATION / NO CASH VALUE. Optional future use at residential service; guarantee a genuine but nonmandatory payoff later, retain or consume when that use is specified.
- Safe USE `park_boathook` if possessed: keep outside yellow line, retrieve token through center hole, retain tool; awards token once.
- USE `ch7_pocket_periscope` if possessed: see timing of rotating cradle, +1 for optional bare-hand retrieval check, retain; once. No direct reward.
- Bare-hand route: explicit risk/commitment/reconsider. Hidden d6 `ch8_bottle_token_reach`, need 5 (2/6), +1 if periscope observation (3/6). Pass retrieves same token and ends attempt, fail fatal. One attempt, no retry. All acquisition variants set `ch8_service_token_taken`; hide duplicate retrieval and periscope options after acquisition. Actual periscope flag only set if used. Token acquisition is optional; shops can be completely bypassed.
- 08-F02 proposed popup **DEPOSIT RECEIVED** — Your container has been accepted. No further action is required. Aftermath: token in refund cup below intake, anonymous scrap of clothing if needed; no face/gore. Distinct suction/intake mechanism; no elaborate action sequence or new NPC.
- Back to grocery window / shop hub.

### 08.11–11b — Postal forwarding (`ch8_post_box`, `ch8_post_forward`, `ch8_post_confirmation`)
Focus `neighborhood/post_box`, reuse shop-row scene: familiar red box with document window, keyboard, official request slot.
- Sign MUNICIPAL POSTAL SERVICE / AUTOMATIC FORWARDING AND DELIVERY INQUIRIES; documents can be read without being posted.
- Optional SHOW `property_claim_ticket` if actually possessed. The machine reads blank departure field. Player explicitly chooses request forwarding of anything **still held** toward home or keep existing arrangement.
- Request sets `ch8_property_forward_requested` once; ticket retained; display FORWARDING REQUEST REGISTERED / DELIVERY SUBJECT TO PROPERTY BEING AVAILABLE. This does not create or restore belongings, infer which are still held, change earlier property flags, or guarantee delivery. Potential later acknowledgement (physical delivery requires separate inventory continuity audit).
- Safe exit to shop hub; no fatality forced into informational postal action.

### 08.12 — Next block (`ch8_next_block`)
Mode Narrative B, proposed scene `neighborhood/next_block`.
> You pass the end of the little row of shops and turn the corner.
>
> Beyond the next junction, you recognize the rooflines of your own street.
>
> You are getting closer.

08.12 now continues directly to the municipal utility works, no temporary endpoint here.

### 08.13–14 — Utility crossing and manual controls
Main `neighborhood/utility_crossing`: actual residential road trench with brightly colored utility pipes, hinged pedestrian bridge, fixed-footway sign. No attendants. Bridge retracts repeatedly because service operations take priority; waiting one-shot demonstrates the flaw and returns to choices.
- MUNICIPAL SERVICE CROSSING / PEDESTRIAN PRIORITY EXCEPT DURING SERVICE OPERATIONS.
- Follow fixed footway safe, always available; inspect controls; voluntary risky run between service operations.
- Focus `neighborhood/bridge_control`: AUTO SERVICE / PEDESTRIAN dial, token slot MANUAL PEDESTRIAN OPERATION — ONE SERVICE TOKEN, square recessed socket SELECTOR HANDLE REMOVED FOR YOUR SAFETY.
- **Token payoff:** USE `ch8_local_service_token` when possessed. Consume one token; mark `ch8_service_token_spent`, set bridge mode token; bridge locks down for one guaranteed crossing. This is a real optional service, not an obligatory inventory gate. Arrival flavor and `ch8_utility_route=token`.
- Alternative USE `ch6_detachable_selector_handle` if carried. Hidden d6 need 3 (4/6), one attempt across visible card and USE mapping (`ch8_bridge_handle_attempted`). Pass locks bridge manually and retains handle; fail springs back to automatic and sends player to safe fixed footway, also retains handle. No fatality for this attempt. Distinct check IDs for mirrored card/USE, same attempt flag. Pass sets bridge mode handle and eventual route handle.
- Both manual success paths share `ch8_bridge_held` crossing narration; no new separate scene necessary. If a visual locked-down bridge state is commissioned, preserve background exactly; no artwork presently generated.

### 08.15–15a — Run between service operations
Explicit warning and reconsider, one hidden d6 check `ch8_bridge_run`, need 4 (3/6). Pass reaches far side and route bridge_run; no reward or mandatory risk. Fail -> 08-F03 falling fatality:
> The bridge folds back toward its housing.
>
> For one very brief moment, you are standing on something that is now a wall.
>
> The space between the pipes is considerably deeper than it appeared from above.

Proposed popup **NO INTERRUPTION TO SERVICES** — All municipal utilities are operating normally.
Aftermath art: upright folded bridge, trench and an anonymous shoe or clothing remnant if necessary, no protagonist face/body/gore. Distinct fall mechanism (not automated intake or suction). Safe alternative remains visible before commitment.

### 08.16–16b — Fixed footway and service indicators
Main `neighborhood/service_footway`; actual fixed footway runs freely around end of utility trench. Guaranteed survival with no inventory, check, employment status, or new flag requirement. Also receives failed handle attempt.
- Optional Focus `neighborhood/service_indicators`: four gauges all NORMAL: HOT WATER, COLD WATER, PUBLIC CONVENIENCES, DOMESTIC CONVENIENCES. These are the machine's claims, not proof of usable home toilet.
- Something rattles through PUBLIC CONVENIENCES pipe; someone somewhere seems to have been successful.
- Optional one-shot LOOK FOR PUBLIC CONVENIENCES: arrow is indicating direction of fluid flow, not the location of a restroom. No toilet or mandatory delay.
- Follow footway around trench -> far side, route footway. No additional fatality warranted by ordinary fixed footway.

### 08.17 — Your own street (`ch8_residential_lane`)
Proposed main `neighborhood/residential_lane`. Distinct conditional flavor from token/handle/run approaches; then:
> You pass the utility works and reach the beginning of your own street.
>
> You recognize the little front gardens and the particular arrangement of wires above the rooftops.
>
> You have almost made it.

08.17 now offers optional residential arrival terminal or walk past it. No gate; no actual home arrival yet.

### 08.18–20 — Residential arrival record
Main `neighborhood/arrival_terminal`: unattended cabinet by first garden wall, keyboard, document reader, little display. WELCOME HOME / RESIDENTIAL RETURN RECORD / PLEASE ENSURE THAT YOUR ARRIVAL HAS BEEN RECORDED. Player can ignore it completely.
- Enter your actual home address (never author exact address). Screen displays ADDRESS RECOGNIZED / RESIDENTIAL ARRIVAL — COMPLETED / PERSON: YOU — ORIGINAL. Player can see house is still farther down the street. Deliberate optional echo of Chapter 3's existing record anomaly; does not prove Exchange, substitution, prediction, family identity or other final explanation.
- INQUIRY: press NOT YET ARRIVED -> arrival status determined from residential record; one-shot. REQUEST A CORRECTION -> confirmation, ARRIVAL DISCREPANCY REGISTERED; status still completed, new CORRECTION REQUESTED line. Set `ch8_arrival_disputed` for possible Chapter 9 recognition; do not change actual house access, prior facts, or employment status.
- SHOW `expo_examiner_badge` if held (once, retained): read-only Office of Unverified Conditions inquiry view. SOURCE: EXISTING RESIDENTIAL RECORD / INDEPENDENT VERIFICATION: NOT AVAILABLE / RECORD STATUS: COMPLETE. No definitive causal answer. `ch8_arrival_diagnostic_seen`.
- SHOW `family_portrait_photo` if held (once, retained): reader examines stamp rather than faces. HOUSEHOLD RECORD — COMPLIMENTARY COPY / SOURCE: HOUSE OF TOMORROW / RESIDENTIAL ADDRESS: NOT PROVIDED. Confirms showroom provenance, **never** claims photograph depicts actual household. `ch8_showroom_photo_verified`.
- If `ch8_property_forward_requested`, optional check shows FORWARDING REQUEST: REGISTERED / DELIVERY: NOT CONFIRMED. New one-shot flag `ch8_forward_status_checked`; no inventory restoration/dispatch guarantee.
- All inquiry paths can leave toward 08.21. No fatality manufactured for a harmless informational cabinet; no separate speaker/portrait or scene state required.

### 08.21–21a — Automatic evening bulletin delivery
Main `neighborhood/newspaper_distributor`: driverless curbside trolley, mechanical arm sweeping toward garden baskets, KEEP CLEAR OF DELIVERY ARC warning. No human or mandatory newspaper reading. 
Focus `neighborhood/news_headline`: HALF A MILLION BEGIN NEW LIFE OF LEISURE! / OUTPUT AT COMPANY FACILITIES UNCHANGED. Newspaper describes employees as released to spend more time at home. Canonical 500,000, no real date; propaganda phrasing, not genuine consent. All players can read the headline without item or risk.
- Complimentary sample protrudes from separate jammed slot; optional examine or walk safely past marked delivery arc.

### 08.22–22c — Jammed complimentary sample
Focus `neighborhood/news_sample`: folded newspaper, sample button, trapped corner in spring clip; release notch outside delivery arc. Loose paper corner is inside the arm's path.
- USE `ch7_flathead_screwdriver` (if held) at release notch: hidden d6 need 2 (5/6), retained. USE `park_teaspoon` at same notch: need 4 (3/6), retained. Both are safe-side operations. Fail pulls paper into machine, closes sample opportunity and advances to 08.22c (no fatality). Distinct card and USE check IDs, same shared attempt flag `ch8_news_sample_closed`. No repeat or second method after committed failure because sample is withdrawn.
- Bare-hand route explicitly warns against leaning into delivery arc; optional reconsider. Hidden d6 need 5 (2/6), pass gets same sample, fail 08-F04. All three success methods award `ch8_evening_bulletin` once. No mandatory collectible, roll, or hazard.
- New readable item: **EVENING BULLETIN**, folded complimentary edition, front-page mass dismissal propaganda; small print DOMESTIC SERVICES ARE PREPARING FOR AN INCREASE IN DEMAND. EXPANDED CAPACITY COMING SOON. Actual domestic problem/cause not confirmed. READ mark only; preserve item for possible practical or narrative Chapter 9 use. No required later use; headline also available free.
- Success and nonfatal failure continue toward 08.23.
- 08-F04: delivery arm swings while reaching into arc; impact fatality, not another suction or fall. **BREAKING NEWS** — The evening edition has been delivered. Aftermath only: unattended trolley and scattered papers, optional anonymous clothing detail, no face/body/gore.

### 08.23 — Familiar houses
Main `neighborhood/residential_houses`.
> You leave the delivery trolley to its work.
>
> House after house passes on either side of you. Everything is familiar: the front paths, the hedges, the little repairs that have been made to the pavement.
>
> You have walked this way hundreds of times without finding anything remarkable about it.
>
> Today you are beginning to wonder how you ever managed it.

08.23 now leads to 08.24, the combined domestic service truck.

### 08.24 — Combined household refuse and repair service
Main `neighborhood/household_service_truck`: unattended municipal truck, repair window, automatic collection arm, ordinary dustbin surrounded by a contained mound of white foam. Sign COMBINED HOUSEHOLD REFUSE AND REPAIR SERVICE / NOTHING WASTED. Actual domestic application of the familiar Chapter 5 security-foam technology; no people, no exposition.
- Inspect repair window or collector; ordinary opposite pavement always available around truck.
- No additional fatality forced here: foam hazard has already been explored explicitly in Ch5, so this is a smaller practical callback, not another duplicate foam trap. Considered death potential; do not reward reckless action with a necessary route.

### 08.25–25b — Repair exchange
Focus `neighborhood/repair_exchange`: small inspection shelf, material drawer, collection cup and standard replacement components. HOUSEHOLD REPAIR EXCHANGE / DAMAGED ARTICLES ACCEPTED FOR RECOVERABLE MATERIAL / STANDARD REPLACEMENT COMPONENTS ISSUED SUBJECT TO MATERIAL VALUE. Removed items and replacement components appear never to meet.
- Optional SHOW `red_stapler`: reads maker's name, ARTICLE TYPE: OFFICE EQUIPMENT / OWNERSHIP: NOT ESTABLISHED / REPAIR: NOT INDICATED. Retain and preserve the original prologue ambiguity; no new ownership ruling. One-shot.
- Optional SHOW `broken_property_bits` if actually carried from Chapter 5: ORIGINAL ARTICLE: UNRECOGNIZABLE / RECOVERABLE MATERIAL: SUFFICIENT / ONE STANDARD HOUSEHOLD REPAIR COMPONENT AVAILABLE. Offers ordinary rubber washer; no automatic item loss.
- Explicit confirm EXCHANGE THE BROKEN BITS FOR THE WASHER -> consume bits, give `ch8_household_washer` once, set `ch8_repair_exchange_done`. KEEP THE BROKEN BITS -> preserve and return. This deliberately does not restore the unknown original or any missing office possessions.
- New draft inventory item **HOUSEHOLD REPAIR WASHER** (small rubber sealing washer in paper packet; claimed to fit most applications). Concrete optional candidate for Chapter 9 domestic plumbing/repair; do not make necessary or imply exact home fault/final resolution in advance.
- Exchange result REPAIR SUCCESSFULLY COMPLETED, despite no resemblance to original. Safe exit, no checks or item requirement.

### 08.26–26b — Refuse collector / paper collection tag
Focus `neighborhood/refuse_label`: folded paper tag on wire clip, two faces COLLECT and RETURN TO HOUSEHOLD. Fold has sprung open; scanner alternates instructions, sprays more foam at stationary bin.
- Fold tag by hand (optional one-shot, no risk/check): it springs open again after player steps back. Ordinary safe bypass remains.
- **USE `red_stapler`** if carried: fold tag and staple paper edges together with COLLECT visible. Machine reads tag and collects bin plus foam; retain stapler, guaranteed immediate direct route, `ch8_refuse_route=stapler`.
- **USE `ch5_foam_release_cartridge`** if actually held: use the sealed one-charge applicator at mound edge; consume cartridge, foam collapses into pale puddle, step around bin; `ch8_refuse_route=cartridge`. No new physical properties beyond established cartridge and foam.
- **USE `ch8_evening_bulletin`** if held -> explicit confirmation to use as stiff paper backing and leave with bin, or keep. On confirm, consume newspaper, hold COLLECT tag closed beneath wire clip, machine collects bin plus paper. `ch8_refuse_route=bulletin`. No item loss on cancel. Optional practical use of previous Chapter 8 collectible; if spent, no future possession/READ assumption.
- All three direct solutions share cleared narration, preserve unrelated items and prior state. No new extra sprite, no required animation, assess one small scene variant only if narrative needs it.

### 08.27 — Walk around
Safe ordinary pavement bypass, no item/check/permission. "The machine appears to have found a reliable way of increasing the quantity of refuse." New `ch8_refuse_route=around`. All routes converge.

### 08.28 — Last houses
Main `neighborhood/last_houses`; optional repair-exchanged and stapler-use flavor, then:
> The fronts of the last few houses come into view.
>
> You can see the familiar gap between the hedges farther up the street.
>
> You would very much like this to be the last machine you have to deal with today.

08.28 now continues to the final residential approach.

### 08.29–08.31 — On-demand street lighting
Main scene `neighborhood/street_lighting`; Focus `neighborhood/lighting_control`. Late daylight at the last bend before the familiar gap in the hedges. The player is still outside the home. One final brief, optional practical absurdity rather than another permission desk or mandatory encounter.

- ON-DEMAND STREET LIGHTING / LIGHT ONLY WHERE NEEDED. A reassuring sign, unlit lamp, and ordinary spring-loaded hand lever; pavement clear and still visible. **WALK CAREFULLY ALONG THE PAVEMENT** is guaranteed safe immediately, even without items or prior flags.
- Focus: KEEP LEVER DEPRESSED FOR DURATION OF JOURNEY / AUTOMATIC CUT-OFF AFTER ONE MINUTE. Test the lever (once, `ch8_lighting_tested`): the lamp illuminates the path while pressed; releasing the hand turns it off. “You will apparently have to stay here until you get home.”
- Optional USE `rubber_band_ball` if actually possessed, via mirrored visible card and inventory USE. The player can peel one outer rubber band from the ball to secure the lever to its guard, keeping it depressed. Explicit confirm or keep the band; cancellation changes nothing. On confirm, retain the still-substantial ball, relinquish only one untracked band; `ch8_lighting_band_used=true`, `ch8_lighting_route=band`. Independent automatic cut-off limits operation. No further reward or item is created; no new item mark/effect type.
- Ordinary route sets `ch8_lighting_route=ordinary`. Both routes converge at 08.31 and then the front door. No new human or mechanical character. No need for a separate lamp-lit main state unless later visual review identifies a real narrative need.
- Fatality audit: this is a conventional low-voltage user control with no exposed mechanism and a visibly walkable pavement; deliberately no new lethal action or hidden dice, following four already proposed fatalities. The optional practical improvisation is not a risk or a necessary route.

### 08.32 — Your own front door (`ch8_front_door`)
Mode Narrative B, main `neighborhood/own_front_door`. Proposed surviving endpoint; exterior only. Exact runtime-shaped text in graph:

> You turn through the familiar gap in the hedges and walk up your own front path.
>
> You are home.

Optional conditional lines:
- If `ch8_arrival_record_seen`: “You feel able, at last, to confirm the residential arrival record.”
- If actual `desk_plant` possession AND `ch8_plant_watered`: “You glance at the little plant. At least one of you received some attention on the way home.”

> You stop in front of your front door.
>
> For the first time today, the next door you need to open is your own.
>
> END CHAPTER 8.

The player has not touched the door, attempted entry, seen the inside, established who lives there, or reached the toilet. This is the sole surviving review terminal, `end:true`, with a temporary BEGIN AGAIN fallback consistent with the previous chapter's unlinked terminal. Chapter 9 will begin at the same physical threshold and can develop whatever home-access/interior/final resolution is approved later. No Chapter 9 graph, linked chapter transition, changes to Chapter 7, or gameplay activation. All prior inventory, marks and flags remain intact except the explicitly chosen existing item exchanges/consumptions already authored in Chapter 8. Do not infer current holdings from past acquisition flags.

## Completed narrative draft validation — 2026-12-25
- Current graph: 60 nodes, 140 choice cards, 19 SHOW/USE mappings, 7 hidden-check families (10 check mappings), 4 proposed fatalities, 3 optional collectibles; 1 surviving endpoint. All 60 nodes structurally reachable and able to reach a terminal. All in-chapter targets resolve; all referenced items exist; all chapter/node/card/entry fields conform to the current sync contract; all hidden-check IDs unique.
- Exactly the 54 nodes preceding 08.28 are unchanged from verified branch head `a6032063e446a5157e607e7a73eb11db5a0ebdf5`. 08.28's text is unchanged; its placeholder choices/notes are replaced, and five new nodes are appended. Shared item registry unchanged.
- Exercised safe, no-item/no-dice path from chapter start to own front door, preserving sample inherited termination/fare flags. Tested new inventory USE, explicit confirm, cancellation, absence gate, one-shot gate, retained ball and other carried items, and inherited/sample Chapter 8 flags. This is a targeted authored-graph audit, not a full canonical sync/browser/gameplay QA pass.
- The preceding checkpoint was review-only. Owner subsequently authorized public storyboard publication; the manifest, timeline, catalog briefs and corresponding viewer test baselines are prepared separately. The graph remains marked not-for-gameplay; no playable-game work.

## Open decisions and continuation
- Chapter 8 narrative draft is complete and owner-authorized for public storyboard publication. Title **There Goes the Neighborhood**, exact encounter text, locations, odds/fatality wording and proposed 08.32 front-door ending are the published narrative baseline; revisions and individual art/popup approval remain owner decisions.
- Artwork PMO can proceed against the published Chapter 8 narrative; see CH8_ARTWORK_PMO_HANDOFF.md. Next narrative PMO work: Chapter 9, the final chapter, begins outside the player's actual front door. Carry actual possession, item marks and all prior flags; in particular preserve `ch8_arrival_record_seen`, `ch8_arrival_disputed`, `ch8_arrival_diagnostic_seen`, `ch8_property_forward_requested`, `ch8_forward_status_checked`, `ch8_plant_watered`, `ch8_repair_exchange_done`, `ch8_lighting_band_used`, and the opening/utility/refuse/lighting route flags. The repair washer is an optional candidate for a real domestic repair, not a required gate. Do not presume missing property or consumed newspaper, token or cartridge is still held. A forwarding request is not proof of delivery.
- Reserve actual entry, door-access mechanics, interior, household details, final explanation and toilet outcome for Chapter 9. Preserve the existing record anomalies without canonizing a speculative explanation. No date-specific signage, new identity or family facts.
- Publish this narrative only through the normal storyboard PR/Pages workflow; maintain `notForGameplay: true`, don't link Chapter 7 runtime to Chapter 8, don't activate game or alter the game repository. Artwork PMO works on a separate review branch after publication. Cross-chapter runtime linkage, art selection, and gameplay activation remain separate owner decisions.
