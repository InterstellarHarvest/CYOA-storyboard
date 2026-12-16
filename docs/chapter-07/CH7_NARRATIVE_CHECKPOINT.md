# Chapter 7 — Going Nowhere: collaborative narrative checkpoint
Date: 2026-12-14. Base: e295e85 (Chapter 6 closed). Review only; not for gameplay. No main-branch changes or publication.

## Collaboration
Develop one incident and its player choices at a time with Nate. Follow each outcome to its next decision or natural convergence. Return to outstanding branches; never treat a placeholder as approved narrative. Continue means advance to the next creative checkpoint, not author the full chapter independently. Preserve accepted decisions and reconcile affected earlier branches. This is a working narrative record, not a registered or complete chapter JSON.

## Reviewed opening and working connections
- 07.01–03: four Chapter 6 arrival variants converge on the transportation exhibition exterior. Player reflects on losing their job and the simplicity of their own toilet; objective GET HOME. Inventory-count-dependent reflection (thresholds 0, 1–3, 4–7, 8–12, 13+ provisional pending achievable inventory and engine audit). Exterior choices: enter exhibition; follow CITY CENTER road; look for pedestrian exit.
- 07.04: concourse: disagreeing local clocks, mechanical departures board, circular information desk, signs for passenger transportation. Announcement: ATTENTION, PLEASE. VISITORS WHO ARE NOT GOING ANYWHERE ARE REQUESTED TO KEEP MOVING. Choices: information desk, departures board, passenger transportation, go back outside.
- 07.05–13: attendant conversation with HOME, quickest way out, bus into town, and time inquiries. HOME branches into arrival method (walked/straight from work/relevance); walking classified as independently operated, attendant directs to pedestrian exit beyond automobile exhibition via moving sidewalks or recommends conventional bus; termination notice SHOW optionally awards a complimentary single-journey ticket, retained notice, once only. Express service is enlarged pneumatic mail tube; monorail longest-established experimental service. Route 27 municipal bus stop relocated near pedestrian exit, shelter displayed at Street Furniture of Tomorrow; optional timetable, once only, READ: weekday departures every 20 minutes, temporary stop relocation, see notices at original stop; no time simulation. Time question: evening rush starts upon announcement. All inquiry branches return to attendant with exit to concourse.
- 07.14–15: demo departures board shows exposition destinations and CITY CENTER status cycles PLEASE INQUIRE / PLEASE WAIT / WAITING / THANK YOU. Waiting repeatedly uses short acknowledgment after first sequence. Choices: wait, inspect board side, approach attendant, return to concourse.
- 07.16–17: open maintenance panel with stool and optional flathead screwdriver (once only); examine mechanism or return to front. Pick-up narration: You pick up the screwdriver. You find its simplicity rather comforting. Turning it in one direction tightens things. Turning it in the other loosens them. You sincerely hope nobody is working on an improvement.
- 07.18–19: perforated paper loop, recessed INFORMATION SOURCE selector DEMO / ACTUAL. Success stops drums briefly then every row rotates to NO INFORMATION AVAILABLE. Narration: You suspect this is the most accurate the board has been all day. On subsequent attendant visit: Oh, good. They've finally fixed it. She returns to her crossword. Board state reversible only using a remaining unattempted method.
- Above are review-session working decisions; opening and selector odds explicitly accepted. Other details remain subject to collaborative edits.

## 07.18 — Approved revised dice mechanics (supersedes guaranteed tool success)
Every method has a hidden d6 check and risk marker. OWNER CORRECTION: one attempt per method for this encounter, whether pass or fail, including the bare finger. No rerolls on revisits, after a change of board mode, or through alternate representations of the same USE action. Failure moves the player forward to a narrated consequence and a different node; it never returns directly to the same check. No item consumption, damage or fatality. Success toggles the current mode and advances to the appropriate board view. An unused method may be attempted on a later visit; no unused method is required to progress.

| Method | Need | Successful faces | Chance |
| --- | ---: | --- | ---: |
| Finger | 6 | 6 | 1/6 |
| USE Teaspoon (park_teaspoon) | 4 | 4,5,6 | 3/6 |
| USE Flathead Screwdriver (proposed ID ch7_flathead_screwdriver) | 2 | 2,3,4,5,6 | 5/6 |

Finger pass: With considerable effort, you manage to turn the selector. You examine your fingertip. It now has a small indentation.
Finger fail: You press your fingertip against the selector and twist. Your finger turns. The selector doesn't. You take your hand out of the panel and examine your fingertip. Proposed destination: maintenance panel (07.16), finger attempt exhausted.
Teaspoon pass: The spoon fits surprisingly well. You turn the selector with a satisfying click.
Teaspoon fail: The edge of the spoon slips out of the slot and strikes the surrounding panel. Somewhere inside the machine, a little bell rings. You walk around to the front to see what you've accomplished. Nothing changes. Proposed destination: front of board (07.14), spoon attempt exhausted.
Screwdriver pass: The selector turns precisely as intended. A refreshingly uneventful experience.
Screwdriver fail: The screwdriver slips out of the slot. Apparently, even a screwdriver requires a certain degree of competence. The information attendant calls over: PLEASE LEAVE THAT TO MAINTENANCE. You put the screwdriver away. Proposed destination: concourse (07.04), screwdriver attempt exhausted.

### Implementation contract (verified against existing Chapter 6 choice and USE check shapes)
Use check objects with sides: 6 and need: 6/4/2, no modifiers; unique check IDs. Suggested IDs ch7_selector_finger, ch7_selector_spoon_use, ch7_selector_screwdriver_use (distinct suffixes if separate reverse-direction nodes are authored). Use inventory possession conditions for tools; existing teaspoon ID park_teaspoon. Gate each method with a persistent notFlag condition (proposed ch7_selector_finger_attempted, ch7_selector_spoon_attempted, ch7_selector_screwdriver_attempted). Set the matching flag on BOTH pass and fail; share it between any forward/reverse or choice/USE variants. The roll is not offered again even after leaving and returning. Failure destinations above are proposed narrative routing, not yet registered nodes. Proposed flag ch7_board_source, default DEMO when unset. Success routes set ACTUAL or DEMO according to source state; failure routes leave board source unchanged and record the attempted-method flag. No runtime changes needed for the three roll definitions. Exact node and item IDs not yet registered. Inventory count support remains a separate open audit.

## Inventory ledger
- Complimentary single-journey ticket (proposed): SHOW termination notice at information desk, once only; no confiscation; READ: Valid for one continuous journey. Arrival at a destination is not guaranteed. Later use undecided.
- Route 27 Bus Timetable (proposed): ask attendant, once only, READ directions and schedule; later uses undecided.
- Flathead Screwdriver (proposed): board maintenance stool, once only, USE recessed selector; retained.
- Existing teaspoon: alternative selector USE; retained.
- No other changes to prior items; six visible inventory slots and scrolling preserved.

## 07.20–45 — Moving sidewalks: collaborative development checkpoint
Working narrative reviewed incrementally in chat; all details remain editable. 07-F01 explicitly accepted by owner; 07-F02/F03 developed and advanced past in review, not separately locked. 07.44–45 are current proposals. No registered nodes or gameplay activation yet.

### Connections and route outcomes
- 07.20 promenade: WALKING WITHOUT WALKING / Put Your Feet Up While Standing Up! Three independent sidewalks plus ordinary pedestrian walkway. Automobile exhibition at far end, onward monorail/taxi signs. Choices inspect sidewalks, walk normally, return to concourse.
- 07.21: LEISURELY (safe), BUSINESS (safe boarding), EXECUTIVE (danger), speed controls, reconsider walking. All available without inventory.
- 07.22–27 Leisurely: elderly woman on foot repeatedly overtakes player. Wait -> auto exhibition, woman already eating ice cream. Walk on belt -> announcement PLEASE DO NOT DUPLICATE THE SERVICE -> auto exhibition. Attempt transfer to Business: optional commitment, d6 need 4; pass joins Business journey with transfer-specific entrance text; fail trousers snag, sit for remaining journey, arrive at auto exhibition. Decline returns to Leisurely choices. Elderly gentleman rides for pleasure, wife at cars, lost hat on Business, hints at hat collector and pedestrian exit; came by bus. Three questions once each, then leave -> gentleman goes round again, player arrives.
- 07.28–31 Business: feet depart first, hats beside railing; PREPARE TO DISEMBARK / The stationary floor is traveling toward you at considerable speed. Handrail careful dismount safe. Run: d6 need 4, pass graceful dismount and reflexively time applause, fail lands in promotional tire around waist, salesman frees player; both reach auto exhibition. Transfer to Executive: confirm or reconsider; need 5, pass joins Executive journey, fail 07-F01. Hat retrieval: reach need 4 or USE boathook need 2, shared one opportunity across methods and revisits (no repeated farming); success collect Brown Fedora; failure hat disappears onto Executive; decline leaves hat; all advance to auto exhibition. Proposed later lost-property interaction.
- 07.32–35 Executive entrance: COMMIT FULLY WHEN BOARDING / management cannot accommodate partial commitments. Standard boarding d6 need 5, pass Executive journey, fail 07-F01 with boarding-specific text. Inspect boarding platform: yellow marks appear continuous. USE timing_clicker: deterministic +1 boarding preparation, retained. USE ch6_educational_wooden_ball: deterministic +1 preparation, removed from inventory and transferred to recoverable location at automobile exhibition; distant wooden clatter. USE rubber-band ball: need 3; success retains ball +1 preparation; failure loses ball permanently, returns to general sidewalk entrance. Each preparation once; bonuses cumulative (max +3, boarding survival 5/6), not lane-transfer modifiers. Confirm actual IDs, flags and modifier support before implementing.
- 07.36–39 Executive journey: rapidly passes exhibits, sign gives approximately three seconds to enjoy remainder. Handrail dismount need 5: pass safe arrival, fail 07-F02. Jump into tire display need 4: pass rolls in tractor tire, salesman praises shock absorption; fail 07-F03 (concrete display tire; eventual artwork/text must distinguish safe tire from concrete display). Emergency stop: deterministic survival, slide to stop, walk remaining distance, maintenance attendant approaches.
- 07.40 attendant asks Did you have an emergency? YES -> first confirmed emergency today, several suspected. TRYING TO GET OFF -> difficulty disembarking, considering moving automobile exhibition farther away. IT'S OVER NOW -> emergency reported/resolved. All converge on attendant restarting sidewalk and safe auto exhibition arrival. No punishment for emergency stop.
- 07.41–43 control cabinet: PEDESTRIAN VELOCITY CONTROL / ADJUST ONLY WHEN PASSENGERS ARE IN MOTION. Increase Leisurely -> delighted elderly passengers, WHEEEEEEE!, attendant restores original setting, one-time incident. Reduce Executive -> ECONOMY MODE, persistent safe boarding/journey/dismount (bypass normal checks and speed experiments; no extra bonus). Equalize all -> confused queues; attendant asks how people know which service; same place -> supposed to get there differently; change signs -> different department; walk away. Standard speeds restored, cabinet locked, Economy Mode cleared. Leave alone -> sidewalk entrance. Need explicitly reconcile Economy Mode with lane transfer options, signage, return routes and one-shot flags at implementation; do not reuse standard-speed danger when slowed without a narrative reason.
- 07.44 locked cabinet proposal: PLEASE DO NOT IMPROVE THE EQUIPMENT. USE Facilities Key (wc_key, verify): deterministic open, retained, joke about key opening everything except original target. USE screwdriver: d6 need 4, pass latch releases, return controls; failure scratches cabinet, advances to sidewalk entrance; attempt permanently exhausted, retained. Neither mandatory. Cabinet remains locked after failure; key alternative remains if carried.
- 07.45 ordinary walkway proposal: MANUAL TRANSPORTATION / Demonstration Area. Young uniformed attendant at painted starting line with stopwatch: Ready when you are! Choices READY FOR WHAT?, WALK PAST HIM, WOULD YOU LIKE ME TO TIME YOU INSTEAD? Next develop responses and direct bypass. Consider timing clicker callback; no mandatory participation.

### Fatality register
- 07-F01 EXECUTIVE SPEED (accepted): failed direct boarding or Business-to-Executive transfer; shoes delivered to auto exhibition; Thank you for choosing our fastest service. Shared art/popup, distinct route-specific lead-in.
- 07-F02 RETURN SERVICE (reviewed proposal): failed handrail dismount; The sidewalk completes its circuit. So do you. Continuous service for your convenience. Future art underside mechanism and caught clothing, no face.
- 07-F03 DISPLAY MODEL ONLY (reviewed proposal): failed leap to concrete tire; You put your faith in the cushioning properties of reinforced concrete. Actual product may differ from illustration. Future art undamaged concrete tire and overturned signage, no face.
No production art. One-shot dice checks on pass and fail, advancing consequences, no repeat-until-success. Preserve established fatality presentation/restart contracts.

### Inventory additions / continuity
- Brown Fedora (proposed fourth collectible): successful Business retrieval, single opportunity; possible return to elderly gentleman or lost property. No further uses approved.
- Educational Wooden Ball: recoverable at automobile exhibition ONLY if moved there by Executive test, clear recovery state on pickup. No duplicate granting. Rubber-band ball lost on failed test, no recovery.
- Existing boathook: hat retrieval bonus alternative; retained. Timing clicker: preparation retained, possible ordinary walkway callback. Facilities Key and screwdriver: cabinet opening options, retained.
- Pending: complete ordinary walkway conversation and bypass; wooden ball recovery; lost property; automobile exhibition; monorail/taxi/pneumatic routes; baggage; CITY CENTER road; pedestrian exit/bus stop; restroom encounters; later endings. Chapter 8 destination still undecided.

## 07.46–65 — Pedestrian, lost property and automobile checkpoint
Incremental review material, not a registered playable graph. Owner specifically rejected human occupants/driver in the automobile and requested a concealed seat toilet as a motivation to board. 07.63–65 newly proposed, not locked.

- 07.46–48 manual transportation: demonstrator times ordinary walking (38 seconds, faster than expected); run invalidates walking test; walk backward recorded as negative journey; decline or bypass safe. Player can offer to time demonstrator, cite experience, dismiss difficulty, SHOW timing_clicker or decline. No dice required.
- 07.49–50 role reversal: demonstrator walks 36 seconds. Player reports actual time (faster than Leisurely), SIX SECONDS. ACCEPTED. (Prologue callback, demonstrator informs Executive department), or requests another attempt then leaves. Borrowed stopwatch returned; timing clicker retained. All reach automobile approach.
- 07.51 convergence: all surviving sidewalk/pedestrian routes arrive at automobile exhibition approach. Lost-property table, revolving automobile, pedestrian exit sign; choices lost property, auto display, pedestrian exit, return along ordinary walkway.
- 07.52–55 lost property: tags indicate source sidewalk, mostly Executive. Attendant sorts mismatched shoes; unclaimed property goes to auction hall at end of day. Recover educational wooden ball only if previously sent down Executive, tag DESCRIPTION: ROUND; restore same item and clear recovery state, keep preparation knowledge, prevent repeat experiment/duplicate pickup. SHOW Brown Fedora: attendant identifies Business, asks whether to leave it; optional surrender removes item, keeping retains it. No mandatory surrender.
- 07.56 unclaimed property: three left shoes, lensless spectacles, toupee tagged DESCRIPTION: UNKNOWN ANIMAL, pocket periscope offered by attendant. Take once, ask about loss (came off Business), examine other belongings, or leave. Pocket periscope proposed fifth collectible: compact two-mirror device, INSPECT/USE, no mandatory use; later inspect around obstacles/under machinery.
- 07.57–58 automobile design, revised per owner: empty cream-colored mid-century automobile, tail fins, chrome, panoramic windshield, two facing upholstered benches and folding table, no steering wheel, pedals, driver's compartment or human NPC inside. Automatic chauffeur integrated voice and panel, salesman stays outside. Slogan NOW EVERYONE CAN BE A PASSENGER. Remove superseded demonstration-model NPC and dialogue. Exterior choices listen to salesman, examine automobile, examine chauffeur, automatic taxi, return promenade.
- Owner-requested concealed toilet beneath section of passenger bench: Integrated Personal Convenience System. Salesman demonstrates cushion lifting. Motion-activated toilet and automatic sanitation (no successful relief); malfunction to be developed collaboratively. Journey provides motivation to board despite destination restriction. 07.59–60 questions DOES IT WORK? only while vehicle itself moves (rotating platform not sufficient); CAN I TRY IT? demonstration road includes different surfaces, recommends waiting until after cobblestones; WHERE DOES EVERYTHING GO? salesman has no idea.
- 07.61 destination via conversational instructions (try to be specific); chauffeur decides if stopping is appropriate; demo car restricted to exhibition network, automatic taxis operate farther afield. No claim taxi reaches home.
- 07.62 ride request: salesman stops platform using remote, opens door; player may sit on toilet-equipped bench, sit opposite, inspect compartment before boarding, or change mind. Actual journey not developed yet.
- 07.63–65 proposed next inspection: interior resembles living room, folding table, cigarette lighter, artificial flower, chauffeur panel READY and HAPPY. Choices examine chauffeur, lift toilet cushion, inspect folding table, return door. Chauffeur voice promises safety, comfort, satisfaction unless manufacturer instructs otherwise. Home question: four-minute circular demo journey. Toilet: lift cushion, do not interrupt sanitation. Emergency: will notify when it determines one exists. Concealed porcelain toilet has unlit AVAILABLE IN MOTION / SANITATION IN PROGRESS lamps, recessed MANUAL OVERRIDE with missing handle. Choices examine override, look beneath seat, lower cushion. Proposed tool opportunities: Ch6 detachable selector handle (best fit), screwdriver (alternative), pocket periscope (inspection). No checks or consequences finalized yet. Next develop these and folding table inspection, then seating and journey branches.

Inventory: five proposed new items total (ticket, timetable, screwdriver, fedora, pocket periscope). Existing wooden ball recovery and optional fedora surrender are developed review material. Preserve one-time acquisitions. No successful restroom use, no additional fatalities yet (three from sidewalks). Outstanding: automobile inspection/boarding/test route and malfunction, automatic taxi, pedestrian exit/bus, exterior city road, monorail, pneumatic and baggage branches, surviving departures. No Chapter 8 destination decision.

## Outstanding branches / next creative checkpoint
1. 07.65 concealed toilet inspection: develop override and under-seat branches, then folding table and seating choices; proceed collaboratively into demonstration journey. Continue other transportation branches incrementally.
2. Exterior CITY CENTER road branch.
3. Exterior pedestrian exit branch, including relocated Route 27 stop.
4. Restroom temptation, fatalities, surviving departures (no relief; Chapter 8 destination undecided).
5. Revisit ticket/timetable uses and any new connections as developed.
6. Eventually register storyboard-only chapter, art demands, validate all routes and checks, open draft PR; no merge or deployment without owner authorization.

This checkpoint is intentionally not a playable graph. No complete chapter authored; no engine, artwork, manifest or existing chapter files changed.

## 07.66–105 — Automobile inspection, departure and in-motion encounters
Checkpoint supersedes earlier next-step notes concerning the inspection and initial journey. Reviewed incrementally with owner; the selector-handle dice correction was explicitly accepted, and 07-F04 was accepted. Other developed outcomes remain review material until graph reconciliation. This is a narrative route ledger with key prose, not a full transcription or playable graph.

### 07.66–76: inspection and boarding
- 07.66–69: recessed sanitation control has AUTOMATIC (default), MANUAL, PURGE. Chauffeur explains pressure-sensitive departure detection, even smallest weight change. USE detachable selector handle (Ch6): hidden d6 natural 2–6 succeeds (83.3%, explicitly revised from guaranteed); USE flathead screwdriver: 5–6 (33.3%). One attempt per tool for this mechanism, retained, failure leaves existing mode unchanged and returns to compartment inspection. Handle fits but may refuse to turn; screwdriver slips, chauffeur: Good afternoon! Please refrain from servicing me. Successful access permits mode selection before departure, no repeated check to choose setting while access remains open. Manual prevents automatic sanitation but not plumbing malfunction. Purge is aggressive. Automatic is default. Reconcile exact access lifetime in graph.
- 07.70 under seat: pipes, cables, cylinders, instruction plate facing away. Try reading: only PASSENGER REMOVAL visible. Ask chauffeur: automatic sanitation apparatus removes obstructions; Please do not obstruct it. Return to toilet inspection. 
- 07.71 USE pocket periscope: no roll, retained; reads plate: 1 Detect passenger departure. 2 Secure seat assembly. 3 Engage sanitation apparatus. CAUTION: Passenger departure must be confirmed before commencing sanitation. Knowledge flag grants +1 on applicable escape or stillness checks, not from merely reading two words.
- 07.72 folding table with cup holders, ashtray, REFRESHMENTS, ENTERTAINMENT, PRIVACY. No STOP. 
- 07.73 stationary refreshments: compartment opens empty; beverages only during journey, appropriate temperature for prevailing road conditions.
- 07.74 entertainment preview: welcome to automatic motoring; average motorist spends approximately ninety percent of time in automobile traveling somewhere. Toggle recording on/off; no item/dice.
- 07.75 privacy: curved ceiling rail, pale green substantial washable curtain around toilet bench. Your privacy is assured. I will, of course, continue monitoring your activities. Label PLEASE REMAIN INSIDE UNTIL THE PROCEDURE IS COMPLETE. Inspect, retract or leave closed. Closed curtain gives −1 to physical escape, not stillness. Toggle before malfunction; no permanent obstruction.
- 07.76 board, door closes: Welcome aboard! Please select your preferred seating arrangement. Sit toilet bench, sit opposite, or request open door. Exterior inspection access without ride and return links still need consolidation.

### 07.77–79: first road
- 07.77 toilet bench: pleased to encounter equipment; READY, passenger detected, convenience unavailable until underway. Opposite bench: excellent view, not the relationship hoped for. Request door open: Certainly! Thank you for considering automatic motoring. Your journey has been recorded as satisfactory. Return exterior, can board later.
- 07.78 both seats converge preserving states. Salesman waves, Ideal Road Surface; absence of discomfort. Green AVAILABLE IN MOTION (if applicable). Choices attempt toilet, refreshments, entertainment, request stop, enjoy journey; conditional curtain toggle. Route: ideal surface, cobblestones (Traditional Road Construction), smooth transition, pothole/suspension demonstration, return exhibition.
- 07.79 lift cushion, green indicator: No locked door. No attendant. No certificate to complete. Just a toilet. Chauffeur announces Traditional Road Construction and variation in comfort. Sit/use (mode dispatch), wait until smooth, lower cushion and return seat. No actual relief.

### 07.80–84: Automatic mode
- 07.80 first cobblestone, then hundreds; player bounces slightly above seat. Passenger departure detected. Thank you for using our Integrated Personal Convenience System. Player lands back; green out, red on, Commencing automatic sanitation. Choices escape immediately, I'M STILL HERE!, remain still, conditional USE selector handle.
- 07.81 physical escape: d6 ≥4 base 50%; knowledge +1, curtain closed −1, single attempt. Pass throw self onto opposite bench; arms and cleaning fluid behind, relief only at watching from here. Fail 07-F04. Successful paths disable toilet for trip.
- F04 PERSONAL CONVENIENCE (owner accepted): The sanitation system encounters a particularly stubborn obstruction. It completes the procedure regardless. Popup kicker Passenger compartment successfully sanitized. Art: enclosed seat, apparatus, foam, discarded shoe; no face/gore.
- 07.82 I'M STILL HERE!: contradicts seat info; Are you absolutely certain you're still there? YES I'M ABSOLUTELY CERTAIN → thank you, sanitation already in progress, please remain clear → F04. CHECK AGAIN → guaranteed survival, passenger detected, How extraordinary. You appear to have arrived during sanitation. Apparatus retracts, toilet suspended. Abandon conversation and escape → same check with additional −1 for delay (base ≥5, 33.3%); no retries.
- 07.83 remain still: d6 ≥3 (66.7%), knowledge +1, curtain irrelevant. Pass alternating passenger detected/departure readings repeatedly start/stop machinery; facilities temporarily withdrawn. Fail substantial cobblestone, chauffeur satisfied passenger departed → F04.
- 07.84 emergency USE detachable handle: ≥2 (83.3%), retained. Pass switch Manual, arms stop, cleanliness now your responsibility; toilet unavailable for remainder. Fail handle refuses, intervention unavailable during automatic operation → F04. Prior proposed gating unavailable if predeparture attempt exhausted; reconcile with general one-attempt-per-item/method-per-encounter rule (distinct phase, no retries within either). No screwdriver emergency option currently developed.

### 07.85–88: Manual mode (all nonfatal)
- 07.85 alternating departure detection on cobblestones, but player elected responsibility for cleanliness. Water moving considerably more than automobile; WASTE RECEPTACLE FULL. You haven't even started. Choices ask empty, flush manually, give up.
- 07.86 empty? Disposal automatically at conclusion of journey; unfortunately currently middle; offer reminder. NO or sigh → opposite bench.
- 07.87 flush: pump operates, water rises, continues rising; recommended capacity reached. Close cushion → water escapes edges, converted toilet problem into upholstery problem. Ask chauffeur deal → selected manual, wouldn't wish to undermine independence. Move opposite → congratulated on different seating arrangement. Set overflow state once flushed; no repeat checks, no relief.
- 07.88 give up: considerable trouble to prevent toilet killing you; might have been nice if it had done something else. All converge opposite bench, trip continues.

### 07.89–93: Purge mode
- 07.89 lift cushion, amber flashing, nozzles emerge; remove belongings from vicinity, confirm area unoccupied. Choices THE AREA IS OCCUPIED, CONFIRMED, lower cushion/move away, ignore and sit.
- 07.90 occupied → purge postponed, notify when unoccupied; player retreats opposite. 07.91 CONFIRMED → player clear on opposite bench, curtain closes, high pressure rushing/shudder; less water and considerably less toilet bowl. Safe; toilet out of service. 07.92 lower cushion/leave → purge awaiting confirmation, no activation.
- 07.93 ignore/sit: Passenger detected. Obstruction detected. Initiating obstruction removal prior to purge operation. Escape physical d6 ≥5 (33.3%) with knowledge +1, curtain −1, one attempt. Pass opposite bench, compliment on obstruction removal; fail F05. CANCEL PURGE → cancels purge but obstruction removal continues → F05. HOLD ON TIGHT → stubborn obstruction → F05.
- F05 FLUSHED WITH SUCCESS (developed review): The Automobile of Tomorrow successfully removes its last remaining passenger. Kicker: Obstruction removed. Ready for next passenger. Art: empty compartment, damaged upholstery, broken porcelain seat, single clothing article; no body/face. No fatality merely for selecting mode.

### 07.94–99: delayed toilet and refreshments
- 07.94 wait through cobblestones, artificial flower vibrates, traditional road complete, green still lit if applicable. Choices attempt now, ask next surface, forget toilet.
- 07.95 lift cushion, green out, advanced suspension demonstration requires seat. HOW LONG? Approximately remainder of journey. I NEED IT FOR SOMETHING ELSE → record interest in alternative seating applications. Lower cushion → familiar stages of disappointment. Safe in all modes; no second sanitation encounter.
- 07.96 ask next surface: worst city roads painstakingly reproduced, improvements include larger potholes. Optional advance warning flag; exact bonus pending. 07.97 forget: perfectly good toilet at home, stop being distracted by toilets, even when they come to you. 
- 07.98 refreshments in motion: porcelain cup, complimentary coffee, advanced beverage stabilization. Leave cup in holder → cup stationary, coffee spills onto table. Pick up/sip d6 ≥4 (50%), pass a little surprisingly good coffee, fail cup hits nose and coffee down shirt, Would you care for another? Both safe advance, no repeated roll. Ask lid → porcelain saucer placed over cup, coffee survives, not automatically drunk. Preserve relevant spill/shirt/covered cup states for suspension callbacks.
- 07.99 SHOW complimentary dinner voucher (Ch6) via optical reader: can offer equivalent in coffee. HOW MUCH? Approximately forty-seven cups. NO THANK YOU also returns to refreshments decisions. No redemption/consumption, no extra beverage inventory, no new roll.

### 07.100–105: entertainment and stop requests
- 07.100 entertainment: orchestral fanfare, Welcome to the wonderful world of automatic motoring! Past motorists burdened with decisions when to accelerate, turn, stop; thanks to technology need never make them again. Listen rest → research on thinking about destination, engineers eliminating distraction; player sees departure building. Turn off → Complimentary silence selected. Ask something else → same fanfare/introduction, player turns off. All advance beyond cobblestones; if enabled predeparture begins automatically. No roll/item.
- 07.101 request stop: Certainly. I will bring the automobile to a complete stop upon reaching our destination. We anticipate arriving at precisely the location from which we departed. Choices STOP NOW, THIS IS AN EMERGENCY, TAKE ME HOME INSTEAD, give up.
- 07.102 stop now → appreciate enthusiasm for arriving; incomplete journey would fail to demonstrate successful completion of journey. Safe onward.
- 07.103 emergency → identify nature. NEED BATHROOM → already in most appropriate vehicle, integrated convenience. AUTOMOBILE UNSAFE → comprehensive self-assessment, emergency resolved. DON'T WANT TO BE HERE → dissatisfaction recorded; HAPPY light briefly out then back. All safe onward.
- 07.104 take me home → player supplies address, recognized, regrettably outside demo roadway; recommend Automatic Taxi Service: all advantages of automatic motoring with additional advantage of going somewhere. No real address data, no forced taxi route.
- 07.105 enjoy journey/passive convergence: rather relaxing to have absolutely no influence over circumstances; you suppose that is what they mean by progress. Advance to advanced suspension demonstration.

### Current state and outstanding branches
- Five fatality concepts total: three sidewalk, F04 automatic sanitation, F05 purge. Five proposed new collectibles unchanged: single-journey ticket, bus timetable, screwdriver, brown fedora, pocket periscope. No bathroom relief anywhere. 
- Next incident: suspension demonstration (potholes), including callbacks for knowledge, coffee spills/covered cup, manual overflow, toilet disabled, entertainment, curtain and chosen bench; then return to salesman and exterior choices. Ensure every survivor crosses remaining road section once, do not force a second toilet attempt, and avoid replaying first road choices. Define if reboarding after completed ride is possible and its reset/one-shot behavior. Reconcile stationary inspection choices vs direct boarding and emergency handle gating; no hidden retry loops. 
- Later: automatic taxi, monorail, pneumatic express, baggage, CITY CENTER road, pedestrian exit/bus stop, other restroom temptation, surviving exits; Chapter 8 destination undecided. Revisit ticket/timetable and previous item uses. 
- No registered graph, artwork, game integration, main-branch changes or publication. Exact dialogue/card IDs, route testing, engine flag support and achievable inventory thresholds still require later reconciliation.

## 07.106–119 — Suspension, automobile closeout, automatic taxi opening
Date: 2026-12-14. This section supersedes the earlier outstanding notes on suspension and automobile reboarding. Prose and outcomes developed during collaborative review; not yet registered as playable graph.

### 07.106 — Advanced suspension
All surviving automobile paths converge here. Preserve state (seat, sanitation, curtain, entertainment, refreshment outcomes, prior road warning).
Narrative: The automobile slows as it approaches a particularly neglected stretch of roadway. You can see several potholes ahead. Some appear to have been deliberately excavated.
Chauffeur: We will now demonstrate our revolutionary Independent Passenger Suspension System. Conventional suspension systems attempt to compensate for irregularities in the road surface. Our engineers have approached the problem from an entirely different direction.
Action: Something clicks beneath your seat.
Chauffeur: We have suspended the passengers independently of the automobile.
Narrative: Your bench rises several inches.
Choices: A REMAIN SEATED; B EXAMINE THE SUSPENSION MECHANISM; C “I'D PREFER NOT TO PARTICIPATE.”; D PLACE YOUR FEET FIRMLY ON THE FLOOR.

### 07.107 — A comfortable ride
A: The automobile descends into the first pothole. You don't. For a brief moment, the experience is quite impressive. The automobile emerges from the pothole. Your seat descends. The two movements coincide rather abruptly.
Chauffeur: As you can see, we have successfully reduced two separate impacts to a single impact.
Safe onward. Conditional variations: coffee spilled on table → A little wave of coffee travels across the table and disappears into the ashtray. Coffee on shirt → You are pleased to discover that the coffee stain is no longer spreading. Saucer covering cup → The saucer rises into the air, rotates neatly and returns beneath the cup. Apparently, it was designed for that position after all. Toilet overflow → A small quantity of water emerges from beneath the opposite seat. You lift your feet. Curtain closed → The curtain sways violently around the unoccupied toilet. At least it is experiencing this privately.
Apply only compatible states; check occupied bench/curtain wording when compiling. No forced second toilet attempt. Consider applying compatible callbacks across suspension variants without duplicating narration.

### 07.108 — Independent suspension
B: You lean forward. Each passenger bench is supported by a pair of telescoping hydraulic cylinders. A small manufacturer's plate is attached to the nearest cylinder.
Plate: INDEPENDENT PASSENGER SUSPENSION / Automatically adjusts to passenger weight. / DO NOT REMOVE PASSENGER WHILE IN OPERATION.
Narrative: You are becoming rather tired of machinery referring to you as a removable component.
Choices A ASK HOW THE SYSTEM WORKS; B ATTEMPT TO CHANGE SEATS [risk]; C SIT BACK.
A: Your seat is constantly attempting to determine where you would be if the road were perfectly smooth. It then attempts to put you there. Occasional discrepancies are to be expected. Return inspection choices.
B: You wait for the two benches to reach approximately the same height. You make your move. Hidden d6 ≥4 (50%), +1 if prior pothole warning (66.7%). One attempt. Pass: You land neatly on the opposite bench. Passenger redistribution detected. Both benches adjust their height. You are rewarded with precisely the same degree of comfort. Fail: The opposite bench rises just as you attempt to sit on it. You land underneath the folding table. Unconventional seating arrangement detected. Please be advised that this position is not independently suspended. Both safe onward; set under-table state on fail, update bench on pass. No inventory loss.
C: You decide against introducing any additional variables into the machinery's calculations. Safe onward.

### 07.109 — Voluntary participation
C from 07.106. Chauffeur: Of course. Participation in our suspension demonstration is entirely voluntary.
Your bench descends to its original position.
Chauffeur: You are now experiencing conventional motoring.
The automobile strikes a pothole. Then another. Then something you suspect may once have been a pothole before undergoing considerable enlargement.
Chauffeur: Would you care to reconsider?
A “YES, PLEASE.” → Your bench rises again. The chauffeur thanks you for your renewed confidence in modern engineering. You hadn't intended to express anything of the sort.
B “NO, THANK YOU.” → Very well. Your preference for discomfort has been recorded. The automobile strikes another pothole. You immediately regret establishing a preference.
Both safe advance to end of demonstration, no repeated choice.

### 07.110 — Feet on the ground
D from 07.106: You place both feet firmly on the floor. The automobile descends into a pothole. Your seat remains suspended. You discover that the lower and upper halves of your body are participating in two entirely different demonstrations.
Chauffeur: Resistance to passenger suspension detected. Increasing compensation.
Your bench rises further.
Choices A LIFT YOUR FEET; B CONTINUE RESISTING [risk]; C “STOP COMPENSATING!”
A: The bench returns to its previous height. Passenger cooperation restored. You wonder how many machines have congratulated you today for doing absolutely nothing.
B: You brace yourself against the floor. The suspension system appears to interpret this as a sudden increase in your body weight. Hidden d6 ≥5 (33.3%); no warning modifier; one attempt. Pass: The suspension reaches its maximum extension and disengages. Passenger weight exceeds demonstration parameters. You find this unnecessarily personal. Fail: Your feet slide forward. The bench rises sharply. Your head strikes the padded ceiling. You have just experienced our supplementary passenger cushioning system.
C: Certainly. Compensation discontinued. The bench descends. Please accept my apologies for the uncompensated portion of your journey.
All safe onward. No additional fatality.

### 07.111 — Journey completed
The road becomes smooth again. Both passenger benches descend into their original positions. Outside, you recognize the exhibition building. Then the revolving platform. Then the salesman. He is standing almost exactly where you left him.
Chauffeur: We have arrived at our destination. Journey duration: four minutes. Distance traveled: approximately one mile. Net displacement: zero. Thank you for choosing the Automobile of Tomorrow.
If under-table flag: You extricate yourself from beneath the table.
Choices A EXIT THE AUTOMOBILE; B “CAN I USE THE TOILET NOW?”; C “WHAT WAS THE POINT OF THAT?”
B: Personal convenience facilities are unavailable while stationary. [REMOVE original offer of another journey per owner ruling.] You open the passenger door. If damaged/disabled: Personal convenience facilities are currently undergoing assessment. Your interest in their continued operation has been noted.
C: You have successfully demonstrated that it is possible to travel without operating an automobile. HAPPY illuminates. Where you travel is an entirely separate consideration.
All exit.

### 07.112–113 — A satisfied passenger / Customer feedback
Salesman: Well! What did you think? Remarkable, isn't it? Four minutes ago you were standing right here, wondering what it would be like to experience the future. And now here you are!
Choices A “I HAVEN'T GONE ANYWHERE.”; B “THERE'S SOMETHING WRONG WITH YOUR TOILET.”; C “TELL ME ABOUT THE AUTOMATIC TAXIS.”; D LEAVE.
A: Well, no. It's a demonstration automobile. You wouldn't expect a demonstration refrigerator to come with a week's groceries, would you? You stare at him. Perhaps you'd be more interested in our taxi service.
B conditional response: Automatic malfunction → Ah, yes. We've had some difficulty distinguishing between passengers who have left the seat and passengers who are temporarily above it. We're hoping to resolve that before production begins. Manual overflow → Oh, dear. He peers through the passenger window. That's going to affect the next demonstration of our waterproof upholstery. Purge activated → He examines the remains of the toilet. I see you've discovered the industrial setting. We don't normally demonstrate that. Otherwise → Well, it is rather difficult to demonstrate the convenience of something without inconveniencing somebody.
C: Same basic technology, of course. Rather less luxurious. No refreshments, entertainment or personal convenience facilities. But they can actually leave the exhibition grounds. He points toward a nearby covered roadway. Departures are just over there.
D return automobile approach. No fines, repair tasks, more automobile incidents. Conversation choices can remain available after journey.

### LOCKED OWNER RULING — automobile one run only
Owner: “only 1 run thru with the car, its already long.” One started demonstration journey per playthrough. May inspect/decline before departure and board later, but once departed must finish or die; after survival no reboarding, sanitation reset, or replay of missed checks. Remove offer of another journey from 07.111. Persist journey-started/completed state; no reset on returning to exhibit. If player asks for another ride: I'm afraid we limit demonstrations to one journey per visitor. Otherwise, some people might spend the entire afternoon going nowhere. Automobile narrative is finished for review; graph reconciliation only, no additional onboard incidents.

### 07.114 — Automatic Taxi Service
Available independently of whether player rode the demonstration automobile.
Main scene: covered taxi roadway/canopy, row of identical yellow mid-century cabs with illuminated AVAILABLE signs. Advertisement ANYWHERE YOU WANT TO GO! / Within designated service areas.
Narrative: A row of identical yellow automobiles waits beneath a canopy. Each displays an illuminated sign. AVAILABLE. Above the roadway hangs a large advertisement. For the first time in quite a while, you feel as though you might actually get home.
Choices A APPROACH AN AVAILABLE TAXI; B EXAMINE THE SERVICE AREA MAP; C EXAMINE THE FARE INFORMATION; D RETURN TO THE PROMENADE.
Keep taxi substantially shorter than demonstration automobile; no onboard toilet, refreshment, entertainment or suspension encounters. Potential real exit rather than another circular ride; exact route/ending unresolved.

### 07.115 — Your automatic driver (owner direction)
Owner: “taxis are automated, like johnny cab and the tram in an earlier chapter.”
Mechanical humanoid taxi driver (distinct from the integrated voice of demonstration automobile); conventional driver position/steering wheel, chauffeur cap/uniform, molded fixed smile, turning mechanical head, conversational voice with canned laughter and limited comprehension. Earlier Chapter 2 tram conductor is in-game tone reference. No human driver. Yellow conventional cab, separate rear passenger area.
Narrative: You approach the nearest taxi. The rear passenger door opens automatically. The driver's head turns toward you. His smile doesn't change.
Driver: Good afternoon! I'm your automatic taxi driver. Where may I take you today?
Choices A “HOME.”; B “THE CITY CENTER.”; C “HOW MUCH WILL IT COST?”; D EXAMINE THE DRIVER; E STEP AWAY FROM THE TAXI. Conditional SHOW SINGLE-JOURNEY TICKET (not yet developed).

### 07.116 — Destination: Home
A: Home! Certainly, sir! His head turns toward the dashboard. Several indicator lights illuminate. And where is home? You provide your address. One moment, please! A mechanical street directory begins revolving inside the dashboard. Eventually, it stops. Address located! Unfortunately, your residence is situated outside my authorized operating area. The nearest authorized destination is the Municipal Transportation Exchange. Would you like me to take you there?
Choices A “HOW CLOSE IS THAT TO MY HOUSE?”; B “CAN'T YOU MAKE AN EXCEPTION?”; C “HOW MUCH IS THE FARE?”; D “NO, THANK YOU.”
No real address shown/recorded.

### 07.117 — Within walking distance
A: Approximately thirty-seven minutes on foot! The driver's smile remains unchanged. Of course, if you could walk that distance, you wouldn't require a taxi! Ha! Ha! Ha! His laughter stops abruptly. Returns to destination conversation.

### 07.118 — Special circumstances
B: Certainly! Please describe your special circumstances.
A “I'VE JUST LOST MY JOB.” → I'm terribly sorry to hear that! Would you prefer to be transported to an employment office?
B “I DESPERATELY NEED A TOILET.” → I understand completely! Although, strictly speaking, I don't! Ha! Ha! Ha!
C “I'VE HAD A VERY LONG DAY.” → There are twenty-four hours in every day, sir! Isn't that remarkable?
All conclude: Unfortunately, your circumstances have not altered your geographical location. Return to destination conversation. No roll. No actual new destination from employment-office suggestion yet.

### 07.119 — Destination: City Center
B from 07.115: City Center! Excellent choice! The mechanical street directory revolves. Unfortunately, private automobile access to the City Center has been discontinued in favor of public transportation. I can take you to the Municipal Transportation Exchange! From there, you'll have access to a wonderful variety of transportation alternatives. You look back at the transportation exhibition.
Choices A “HOW MUCH IS THE FARE?”; B “IS THERE ANYWHERE ELSE YOU CAN TAKE ME?”; C “FORGET IT.”
Home and City Center can converge on same available taxi trip; fare requirements and trip remain to be developed. Exchange is a working proposal, not confirmed Chapter 8 destination. City Center road/pedestrian routes must eventually be reconciled with proposed access restriction.

## Fresh-chat handoff — authoritative continuation point
- Work as Chapter 7 — Going Nowhere Narrative PMO for Out of Order. Continue from 07.120, first develop the taxi fare conversation from 07.115 C / 07.116 C / 07.119 A and related fare information, then single-journey ticket SHOW, service area map, driver inspection, alternate destination question, actual taxi journey/exit. Do not bulk-author the rest of the chapter. Use actual second-person present prose, dialogue and player choices, follow outcomes and converge, track open routes. Nate's “cont”/“ok” advances to next creative checkpoint, not blanket approval. Keep taxi short.
- Current totals: numbered checkpoints through 07.119 (not validated engine node count), five fatality concepts (F01–F05), five proposed collectibles. No successful toilet relief. No new items or fatalities in 07.106–119.
- Locked: one automobile run per playthrough; no human or driver position in demonstration automobile; separate humanoid mechanical driver in taxi; hidden d6, risk marker, one attempt per item/method per encounter whether pass or fail; no retry loops, an item may be reused in distinct encounters; six visible inventory slots with scrolling; NPC speech unquoted, spoken player cards quoted, actions red; fatal art no face. Selector handle predeparture ≥2, screwdriver ≥5. Keep earlier accepted branches.
- Outstanding reconciliation: emergency handle one-shot scope vs predeparture attempt (distinct encounter question); preboarding/inspection links; compatible state-driven narration (including curtain/bench and green lamp vs mode); exact routes/IDs, inventory flag support, inventory threshold audit, fatality art briefs; no graph registered or QA yet.
- Other pending incidents: monorail, pneumatic express, baggage transportation, exterior CITY CENTER road, pedestrian exit, relocated Route 27 bus stop/shelter, other restroom encounters and surviving chapter exits. Chapter 8 location undecided. Preserve optional paths and avoid making car/taxi mandatory.
- Repository review branch narrative/ch07-going-nowhere-review-20261214; prior checkpoint through 07.105 commit 6e3a76ecf8c618920fc84c20d18fb347e26cac27. This update records all remaining developed narrative through 07.119 and owner rulings. No main changes, no PR merge, no deployment, no artwork, no gameplay edits. The ledger is comprehensive for working route/decision continuity, but earlier entries are summaries with key prose, not a verbatim transcript or importable graph.


## 07.120–125 — Taxi fares, ticket, map, driver and destinations
Collaborative review checkpoint; not a playable graph. 07.120–124 presented and advanced past in review; owner explicitly corrected map expansion wording to remove dates. 07.125 is the latest proposal, not locked. No new fatality or collectible.

### 07.120 — Taxi fares
Incoming 07.115 C / 07.116 C / 07.119 A. Preserve selected destination if any; otherwise ask before departure.
Driver: Our fares are extremely reasonable! Twenty-five cents for any journey within our authorized operating area.
Action: You glance at the meter mounted beside his steering wheel.
Driver: For your convenience, we also offer deferred payment. Your fare can be delivered directly to your home!
Action: You look at him.
Driver: Unfortunately, we cannot offer the same service to passengers. Ha! Ha! Ha!
Choices:
- “HOW DOES DEFERRED PAYMENT WORK?” → Simply provide your residential address. Our accounting department will send you a bill. There is a ten-cent administrative charge for this service. [You sigh.] Naturally, there is no charge for the delivery of your bill. We wouldn't dream of charging you for transportation you haven't received! FINE. I'LL PAY LATER. selects deferred payment, total 35 cents, no money/invoice item; record only on actual departure. I'LL THINK ABOUT IT returns to fare choices. Address never shown/recorded as real data.
- “DO YOU ACCEPT TRANSPORTATION TICKETS?” → Certainly! We participate in the Municipal Integrated Transportation Scheme. A valid single-journey ticket entitles you to one journey. [You wait for the inevitable qualification.] Passengers requiring two journeys will require two tickets! Return fare choices.
- “THAT SOUNDS REASONABLE.” → Splendid! And how would you like to pay? [His mechanical head tilts slightly to one side.] Offer deferred payment or conditional SHOW ticket. Cash acknowledged as accepted, but no new currency system; do not imply player has cash or add mandatory money.
- “NO, THANK YOU.” → Thank you for considering Automatic Taxi Service! [You step away from the automobile.] I hope you get wherever you're going! Return 07.114.
- Conditional SHOW Complimentary Single-Journey Ticket → 07.122.
No roll, no mandatory ticket, no inventory change yet.

### 07.121 — Fare information
Independent 07.114 C. Sign: AUTOMATIC TAXI SERVICE / Modern Transportation at Yesterday's Prices! / Standard journey 25¢ / Deferred payment surcharge 10¢ / Valid transportation ticket FREE / NO TIPPING NECESSARY / Our drivers have no personal expenses.
Narrative: You find the last statement rather reassuring.
Choices approach taxi, examine service area map, step away. No dice.

### 07.122 — One continuous journey
Conditional SHOW ticket in driver, destination or fare conversation.
Action: You hold the ticket up to the driver's window.
Driver: Ah! A complimentary transportation ticket!
Action: His head extends several inches from his collar. His eyes make a faint mechanical whirring sound as he examines the ticket.
Driver: Valid for one continuous journey. Excellent!
Action: His head retracts.
Driver: You may travel absolutely free of charge. Where would you like to go?
If destination already selected (Exchange or other accepted destination), name it and ask Shall we be on our way?
Choices:
- “DOES THIS GUARANTEE THAT I'LL GET THERE?” → Certainly not! Your ticket entitles you to transportation, not arrival. [You turn the ticket over and read the small print again.] We do, however, make every reasonable effort to ensure that the two coincide! Return ticket conversation; question exhausted.
- “CAN I USE IT TO GET HOME?” → Unfortunately, a complimentary ticket does not extend our authorized operating area. [You look at your ticket.] You are entitled to travel considerably farther than I am permitted to take you! Return; question exhausted.
- “LET'S GO.” → Splendid! [The driver extends a mechanical hand toward the rear passenger compartment.] Please retain your ticket until we are ready to depart. Select ticket payment and proceed to destination selection or confirmation.
- “I'LL SAVE IT FOR LATER.” → Of course! There is no expiration date. We anticipate that transportation will continue to be necessary for the foreseeable future. Return previous conversation, retain ticket.
Guaranteed recognition; consume only on actual departure, never merely SHOW or cancel; no extra fare or roll. Unredeemed ticket remains available for future services, not yet decided. Payment selection is not a commitment to board.

### 07.123 — Within designated service areas
Focus A, illuminated street map. A large illuminated street map occupies the wall beside the taxi stand. A substantial portion of the surrounding city is shaded green. You follow the roads leading away from the exhibition. The green area ends rather abruptly. A considerable number of streets continue beyond it.
Map concept: YOUR CITY BY AUTOMATIC TAXI; green authorized zone, red restricted City Center, unshaded future service area/residential districts; exhibition and Municipal Transportation Exchange within green, house beyond boundary. OUR SERVICE AREA IS EXPANDING! / Expansion subject to municipal approval. No real geography or address; map sketch not art.
Choices:
- LOCATE YOUR HOUSE → You recognize your neighborhood. Your street lies just beyond the green area. You trace the distance between the nearest authorized road and your house with your finger. It doesn't look particularly far when your finger is doing the walking. Return map.
- EXAMINE MUNICIPAL TRANSPORTATION EXCHANGE → illustration of building, buses, elevated railway tracks, covered walkways; ALL YOUR TRANSPORTATION NEEDS UNDER ONE ROOF! You study the illustration carefully. There appears to be a public restroom symbol near the entrance. At least it offers some possibilities. Return map; knowledge flag for restroom advertisement, not proof it works.
- PRESS THE SERVICE AREA BUTTON → You press a small illuminated button beneath the map. The green area disappears. In its place, an enormous yellow area illuminates, covering nearly the entire city. EXPANDED SERVICE AREA — COMING SOON! You release the button. Your house becomes inaccessible again. Return map; no actual service change.
- STEP AWAY FROM THE MAP → You have a considerably better understanding of where you cannot go. Return 07.114.
OWNER RULING: “no dates. just ‘coming soon’ or something like that.” Remove original 1985 proposal; avoid explicit calendar dates/years in Chapter 7 in-world content. Use COMING SOON, PLANNED, IN DEVELOPMENT. No roll or item.

### 07.124 — Your friendly automatic driver
Focus A, molded plastic face, perforations at ears, pressed uniform, navy cap, mechanical hands on conventional steering wheel. Brass plate: MUNICIPAL AUTOMATIC TRANSPORTATION / COURTESY DRIVER / MODEL C / PERSONALITY FACTORY INSTALLED.
Driver: Is there something I can help you with? [His fingers tap the steering wheel in a perfectly regular sequence.]
Choices (conversation questions once each):
- “HOW LONG HAVE YOU BEEN DRIVING?” → I have the combined driving experience of twelve thousand professional motorists! [You raise an eyebrow.] Personally, I've been driving since Tuesday. Ha! Ha! Ha!
- “ARE YOU A GOOD DRIVER?” → I'm pleased to report that I've never been involved in an accident for which I've accepted responsibility. [His smile remains unchanged.] Passenger confidence is extremely important to us.
- “DO YOU EVER GET TIRED?” → Never! I don't require sleep, refreshments, holidays or personal convenience breaks. [You sigh.] I'm told these were significant disadvantages of the previous generation of taxi drivers. You suspect you know how the previous generation feels.
- EXAMINE THE BACK OF HIS HEAD → His head rotates as you move alongside the driver's door. You move a little farther. His head continues rotating. You eventually realize that examining the back of his head is going to require his cooperation. Driver: Please don't hesitate to look directly at me. Maintaining eye contact is an important aspect of friendly customer service.
  - “LOOK STRAIGHT AHEAD, PLEASE.” → Certainly! His head rotates toward the windshield. His eyes remain turned toward you. Read neck plate.
  - USE Pocket Periscope (if held) → You extend the little periscope behind his head. For once, you have found a practical application for something you picked up today. Read neck plate; retain item.
  - GIVE UP → return inspection.
  Neck plate: SERVICE INSTRUCTIONS / DO NOT ADJUST PERSONALITY / DO NOT LUBRICATE SMILE / IN THE EVENT OF NAVIGATIONAL ERROR, REQUEST A RETURN TO THE LAST RECOGNIZED LOCATION. This final instruction may prove useful. Both reading methods guaranteed; set navigation recovery knowledge flag. Once read, no need to reoffer methods. Later optional dialogue solution during short taxi journey; exact application undecided. Return inspection.
- RETURN TO THE CONVERSATION → driver hub.
No dice, new item, fatality.

### 07.125 — Anywhere else? (latest proposal)
From 07.119 B; also offer from destination discussions, including 07.115/116 as appropriate.
Driver: Certainly! I have an extensive knowledge of the surrounding area. [The mechanical street directory revolves inside the dashboard.] I can take you to hundreds of exciting destinations! [The directory stops.] Which particular destination excites you?
Choices:
- “THE NEAREST PUBLIC TOILET.” → Certainly! One moment, please. [The street directory revolves.] The nearest public convenience accessible by automatic taxi is located at the Municipal Transportation Exchange. Would you like me to take you there? If map restroom known: You remember the little restroom symbol on the illustration. Otherwise: You hadn't intended to visit another transportation facility today, but this one sounds promising. Select Exchange, fare/departure confirmation. Advertised restroom not guaranteed operational.
- “THE PEDESTRIAN EXIT.” → Certainly! The pedestrian exit is approximately two hundred yards from our present location. [He points through the windshield.] Would you prefer to travel there by automobile? It is, of course, considerably more convenient than walking to the place where you intend to begin walking! YES PLEASE selects pedestrian exit, a short optional local ride connecting to the existing exterior pedestrian/relocated Route 27 branch, not a chapter exit itself. I THINK I'LL WALK returns to taxi stand; walking remains free and available. This additional taxi destination is a new proposal.
- “AN EMPLOYMENT OFFICE.” → Excellent! Seeking employment is an extremely productive use of your time! [The street directory revolves.] Unfortunately, all municipal employment offices are currently closed due to an exceptional increase in demand. Would you care to visit one of our recreational facilities instead? You have had quite enough recreation for one day. Return destination choices; question exhausted. Callback to 07.118.
- “AS CLOSE TO MY HOUSE AS POSSIBLE.” → An excellent compromise! [You provide your address, if you haven't already done so.] The closest authorized destination is the Municipal Transportation Exchange. From there, you will be free to continue your journey without me! You consider this one of the more appealing features of the service. Select Exchange.
- “NEVER MIND.” → Certainly! Please take all the time you require. I have nowhere else to be until somebody tells me where to go. Return driver hub.
No rolls or changes to inventory. Home outside zone, City Center automobile access restricted, closest authorized point Exchange. Either proposed valid taxi destination can be selected without ticket via deferred payment.

## Current continuation — supersedes previous handoff next-step
Resume at 07.126: confirm selected destination and payment, allow cancel without charge or ticket loss, then short actual taxi ride. Develop one incident at a time, not entire remaining chapter. Consider payoff of navigation knowledge with a single brief incident; do not turn taxi into another demo car. Exchange may be a legitimate chapter exit but Chapter 8 setting not approved. Pedestrian exit taxi arrival proposed as local connection, reconcile with walk and Route 27. Define whether local journey permits another taxi later and what one-shot gating applies; do not apply demonstration automobile one-run rule indiscriminately to taxi. Keep no-date ruling. No successful restroom relief.
Remaining chapter branches: monorail, pneumatic express, baggage transportation, City Center road, pedestrian exit/relocated bus stop, other restroom temptations, surviving exits, Chapter 8 destination. Preserve optional routes. Five fatality concepts and five proposed collectibles unchanged; numbered narrative checkpoints through 07.125, not actual node count. No art, gameplay, main merge or deployment. Earlier graph reconciliation items remain open.


## 07.126–131 — Taxi departure, journey and arrival
Collaborative review material, developed incrementally and advanced past; no graph registered. The owner explicitly agreed to the proposed single short navigation incident before 07.128. Keep taxi substantially shorter than demonstration automobile.

### 07.126 — Ready for departure
Driver: Excellent! I have all the information necessary to commence your journey.
Action: A small printer beneath the dashboard produces a strip of paper. The driver tears it off and examines it.
Driver: One passenger. One destination. No luggage. [He glances at your belongings.] No luggage of any conventional description, at least.
Conditional payment: ticket → Your transportation is complimentary. Please deposit your ticket in the receptacle when you are seated. Deferred → Your fare of thirty-five cents will be billed to your residential address. Rest assured that our accounting department knows exactly where you live!
Rear passenger door opens. Choices:
- GET INTO THE TAXI → You slide onto the rear bench. It is an entirely conventional automobile seat. Nothing rises, unfolds, vibrates or attempts to determine your weight. You find this enormously reassuring. Ticket route: insert in receptacle, mechanism draws inside; Fare accepted! Thank you for participating in our integrated transportation scheme. Deferred route: Payment arrangements confirmed! Your financial obligation will arrive shortly. Commit payment at departure, remove ticket only then if selected; no money item, no real address recorded.
- “HOW LONG WILL IT TAKE?” → Exchange: Approximately eight minutes, under normal operating conditions! [You look at him.] We are currently anticipating normal operating conditions. Pedestrian exit: Approximately forty seconds! Allow an additional twenty seconds for the opening and closing of doors. Return confirmation; question once.
- “IS THERE A TOILET IN THIS ONE?” → No, sir! Our vehicles are designed exclusively for transportation. [You inspect the rear bench.] We do not anticipate passengers remaining inside our vehicles long enough to require such facilities. If completed demo automobile: You are surprised to find yourself rather pleased by the absence of a toilet. Otherwise: You suppose eight minutes without a toilet is preferable to another hour looking for one. Substitute another minute for eight minutes on local route. Return confirmation, question once.
- “I'VE CHANGED MY MIND.” → Certainly! No journey, no charge! [The rear passenger door closes.] Another satisfied prospective customer! AVAILABLE sign illuminates, return 07.114; no charge/ticket loss.

### 07.127 — Underway
The rear passenger door closes. The driver turns his head completely around to face you.
Driver: Please make yourself comfortable! [The taxi begins moving. His head remains facing you.] I sincerely hope you enjoy your journey.
His head finally rotates toward the windshield. You watch the exhibition buildings begin to move past the window. For once, in the direction you expect.
No roll. Preserve destination/payment; no changes to automobile demonstration states.

### 07.128 — A minor navigational discrepancy
Rear seat view. Taxi passes ornamental fountain, municipal flower bed and courteous driving sign, turns left, passes same landmarks and turns left again. You begin to recognize the flowers.
Driver: We are making excellent progress! [You lean forward to examine the street directory.] Our estimated time of arrival remains unchanged.
Choices:
- “WE'RE GOING AROUND IN CIRCLES.” → That's quite impossible! Our navigation system automatically prevents unnecessary repetition. [The fountain appears again.] Ah! A fountain! [You stare at him.] Municipal landscaping has improved considerably, hasn't it? Return remaining choices; one-time dialogue.
- GIVE THE DRIVER DIRECTIONS [risk] → You lean forward and study the approaching intersection. You recognize enough of the surrounding area to make a reasonably informed suggestion. [You point toward the next turning.] Hidden d6 need 4 (4–6, 50%), +1 if examined service area map (3–6, 66.7%). One attempt, persistent flag both outcomes. Success: Turn right? Certainly! Taxi turns right; directory advances; Ah! We appear to have discovered an alternative route! Thank you for participating in our continuous improvement program. Fountain disappears behind. Safe direct arrival. Failure: Turn right? Certainly! Taxi stops at locked municipal maintenance gate. You appear to have directed me toward a destination for which neither of us has any particular requirement. Ha! Ha! Ha! Driver reverses: I shall resume responsibility for navigation. Automatic route recovery; delayed arrival. No reroll, loss or death.
- “RETURN TO THE LAST RECOGNIZED LOCATION.” conditional neck-plate knowledge from 07.124 → Service instruction recognized. Directory rotates backward, taxi slows and turns. Navigational discrepancy resolved. [His head turns toward you.] Good afternoon! I hope you're enjoying your journey! You suspect that he has forgotten the last several minutes. Guaranteed direct arrival, no roll.
- WAIT FOR THE DRIVER TO CORRECT HIMSELF → count flowers across two circuits; An unexpected repetition has been detected! [He consults directory.] Please accept our apologies for the additional sightseeing. Taxi takes different turning. Guaranteed arrival with narrative delay, no real wait.
- “LET ME OUT HERE.” → Certainly! Taxi stops at roadside passenger unloading area. Thank you for choosing Automatic Taxi Service! Player steps onto pavement; sign toward exhibition pedestrian exit; You could probably have walked here. Join pedestrian branch directly, no refund, skip arrival feedback if disembarked early.
All outcomes advance; no second navigation incident, no fatality. Record outcome for arrival commentary; map modifier requires examination, not merely entering stand. Reconcile precise knowledge flag with map choices.

### 07.129–130 — Arriving somewhere / Customer satisfaction
Taxi slows; player doesn't recognize building ahead, encouraging development. For local destination adjust building wording if needed. Driver: We are approaching your destination! [Adjusts cap.] Please remain seated until the automobile has stopped moving.
Conditional commentary: direction success → Your assistance in navigating our municipal road network is greatly appreciated! Failure → I trust you've enjoyed our excursion to the municipal maintenance gate! Service instruction → Your journey has proceeded without any recorded navigational discrepancies! Wait → We have traveled slightly farther than anticipated at no additional expense to yourself!
Taxi stops, meter stops, rear door opens. We have arrived! [Head rotates.] Before you leave, would you describe your experience as satisfactory?
- “ACTUALLY, YES.” → Wonderful! Another satisfied passenger! You find yourself sharing his enthusiasm. You have, after all, gone somewhere.
- “EVENTUALLY.” → Excellent! Eventual satisfaction is one of our primary objectives! Little dashboard counter advances.
- “I STILL HAVEN'T GOT HOME.” → Of course not! This isn't where you live! Ha! Ha! Ha! Player gets out before laughter ends.
- GET OUT WITHOUT ANSWERING → No objections recorded. Thank you for your positive feedback! Hear counter advance.
Converge on chosen destination, no roll or additional charge.

### 07.131 — Arrival outcomes
A Exchange: You step onto the pavement. Behind you, the taxi's AVAILABLE sign illuminates. It pulls away from the curb. You watch it disappear into traffic. For the first time in quite a while, you are standing somewhere other than an exhibition. Sign MUNICIPAL TRANSPORTATION EXCHANGE / THE CONNECTION THAT MAKES THE DIFFERENCE! Familiar restroom pictogram with arrow near entrance. You haven't given up hope. Potential surviving Chapter 7 transition, not approved Chapter 8 location; no interior or relief developed.
B Pedestrian exit: You step onto the pavement. You recognize the automobile exhibition in the distance. It is considerably closer than you had expected. Driver: Thank you for choosing Automatic Taxi Service! We hope we've saved you a considerable amount of walking! Taxi leaves. You turn toward pedestrian exit. Join existing exterior pedestrian/relocated Route 27 branch, not chapter end.
Reconcile local taxi revisit policy, payment and navigation one-shot states later; no repeat navigation roll. Taxi developed for review, no new collectibles or fatalities.

## 07.132 — The Monorail of Tomorrow (latest proposal)
Main scene: A slender concrete track extends above the exhibition grounds, supported by a series of elegantly tapered columns. A streamlined passenger train glides into an elevated station. Its rounded nose, panoramic windows and polished aluminum body make it look considerably faster than it is moving.
Sign: THE MONORAIL OF TOMORROW / HALF THE RAILS. TWICE THE POSSIBILITIES. / PROVEN EXPERIMENTAL TRANSPORTATION.
Narrative: You recall the information attendant describing the monorail as their longest-established experimental service. You wonder how long something has to remain experimental before somebody decides it doesn't work.
A staircase leads to boarding platform; small ticket booth with uniformed attendant.
Choices: APPROACH THE TICKET ATTENDANT; EXAMINE THE MONORAIL ROUTE MAP; GO UP TO THE BOARDING PLATFORM; EXAMINE THE SUPPORTING STRUCTURE; RETURN TO THE PROMENADE.
Proposed direction, not approved: functioning network extends beyond exhibition; not every advertised station allows disembarkation. Central incident about train stopping vs actually being able to get off. Possible unfinished station, inventory-assisted solution, legitimate exit and potential sixth fatality, not yet developed or counted. Keep shorter than automobile, one principal hazardous incident, no dates or relief, optional ride. No art produced; review sketch only.
## Current continuation
Resume 07.133 ticket attendant, then return to route map, platform and supporting structure choices; develop one incident at a time. Determine whether unredeemed complimentary ticket accepted; no forced inventory or ride. Other branches remain pneumatic express, baggage transportation, City Center road, pedestrian exit/relocated Route 27, additional restroom temptations, surviving exits and Chapter 8 destination. All earlier reconciliation remains outstanding. 132 numbered narrative checkpoints (not validated graph node count), five developed fatality concepts and five proposed collectibles. No gameplay, art, main merge or publication.


## Monorail — superseding owner rulings
Owner rejected the functioning network proposal at 07.132. First requested a closed-loop illusion, then refined it to a stationary simulated journey: “heck, maybe the monorail doesnt actually go anywhere ... fake moving things outside the windows, fake motors moving the cars to simulate turning ... the windows are tv screens ... some are obviously broken or glitching as time goes on in the narrative. they look fine at first but you notice scanlines, VHS like glitching, etc.” Owner also specified “only one passenger at a time is on the monorail. so we ride alone.”
- LOCKED: one passenger per journey, player alone, no onboard personnel/NPCs, automated announcements. Carriage stays in concealed simulation bay, motion machinery simulates movement, CRT windows provide initially convincing scenery; destination selection changes displayed scenery/announcements but not physical location. Normal completion returns to original platform. Optional discovery of deception and unconventional escape during ride; no normal passenger operation provides actual transport.
- Revise 07.132 exterior: monorail appears ready at elevated station; do not depict an actual arriving train or real operational track movement in objective narration. Apparent overhead track and sightlines sustain illusion. Ticket attendant remains outside. No calendar dates or years.
- Possible shared progression: convincing departure → subtle scanlines/repetition → increasingly obvious analog tracking faults, frozen/rolling displays → simulated station or motion machinery incident → potential maintenance exit or normal return. Exact incident choices, rolls, fatality and service connections not yet established. SIMULATED ACCIDENT is a possible fatality title only, not counted. Do not expose simulation prior to boarding. No production art.

### 07.133 — A railway of your own
Female attendant outside behind booth window, mechanical destination selector and ticket dispenser.
Attendant: Good afternoon! Where may we take you today? With our revolutionary Personalized Transportation System, every passenger enjoys exclusive use of an entire carriage! No overcrowding. No undesirable fellow passengers. No unnecessary stops to accommodate other people's destinations. [She smiles.] The entire railway operates exclusively for you!
Choices:
- “CAN YOU GET ME HOME?” → Let's find out! [You provide your address. She consults a large directory beside the ticket machine.] Ah, yes! The Residential District service should suit you perfectly. You can continue on foot from the station. For once, somebody provides a relatively straightforward answer. Set intended destination Residential District. No real address displayed or recorded.
- “WHERE DOES THE MONORAIL GO?” → We currently serve four major destinations. [She points toward the illuminated route map.] And several more are planned! Advertised CITY CENTER / RESIDENTIAL DISTRICT / MUNICIPAL TRANSPORTATION EXCHANGE / RIVERSIDE RECREATION DISTRICT. Unlike conventional railways, our system takes you directly to your chosen destination without stopping anywhere in between. Offer destination selection or return.
- “HOW MUCH IS A TICKET?” → Today, all first journeys are complimentary! We're confident that once you've experienced personalized transportation, you'll never want to travel any other way. [She rests her hand on the ticket dispenser.] All I require is your destination. Free admission, no currency or required item.
- “WHY ONLY ONE PASSENGER?” → Conventional public transportation attempts to accommodate numerous people traveling to numerous destinations. Our engineers identified this as the principal source of difficulty. [She gestures toward the monorail.] By eliminating all the other passengers, we've eliminated virtually every inconvenience associated with public transportation! You suppose there is a certain logic to it. Question exhausted, return.
- SHOW Complimentary Single-Journey Ticket if held → Oh, you won't need that here! [She hands the ticket back to you.] Your first journey is already complimentary. You can save that for another form of transportation. Retain, no roll or redemption.
- LEAVE THE TICKET BOOTH → 07.132.
Attendant enthusiastic, not overtly dishonest or suspicious; knowledge of deception ambiguous. Four destinations/free admission review material. No item changes, dice or fatalities.

### 07.134 — The direct route
Focus A: illuminated metropolitan map beside booth, four lines extending from exhibition with no intermediate stops/transfers; four buttons. PERSONALIZED MONORAIL / YOUR DESTINATION. YOUR RAILWAY. / NO TRANSFERS. NO INTERMEDIATE STOPS. / Additional destinations coming soon!
Press destination: corresponding line and small illustration illuminate, recorded announcement and narrative duration:
- CITY CENTER: Enjoy the convenience of modern metropolitan living! Six minutes.
- RESIDENTIAL DISTRICT: There's no place like home! Nine minutes. Quiet streets, modest houses, neat lawns. You find the prospect of an entirely uneventful residential neighborhood increasingly attractive.
- TRANSPORTATION EXCHANGE: Your gateway to further transportation possibilities! Five minutes.
- RIVERSIDE RECREATION DISTRICT: Get away from it all without going very far! Seven minutes.
After each, select or examine another. Destination changes opening scenery/announcements/indicator only; shared route, hazards and original-platform arrival; no real-time waiting.
- EXAMINE THE MAP MORE CLOSELY → You follow the four colored lines back toward the exhibition. Curiously, they all terminate at exactly the same boarding platform. There doesn't appear to be a junction anywhere near it. Recording: Our revolutionary routing technology eliminates the need for conventional railway junctions! You suppose that explains it. It doesn't explain how. Optional route-discrepancy knowledge flag for possible later route indicator interaction, not yet specified.
- STEP AWAY → 07.132.
No dice, items or fatalities. Map review sketch not artwork.

### 07.135 — An engineering achievement (latest proposal)
Main scene beneath station: You walk beneath the monorail platform. The concrete supporting columns taper elegantly toward the ground. Between them, a series of polished metal panels conceals the underside of the station. The structure appears considerably more substantial than the lightweight railway it supports.
Plaque: AN ACHIEVEMENT IN MODERN ENGINEERING / Maximum passenger comfort through the elimination of unnecessary mechanical movement. / MUNICIPAL TRANSPORTATION RESEARCH DIVISION.
Choices:
- FOLLOW THE OVERHEAD TRACK → You follow the elevated track with your eyes. It curves gently away from the platform before disappearing behind a large exhibition building. Beyond it, you can see another section of elevated track between two distant buildings. You cannot see how the two sections connect, but you presume the engineers have worked that out. Return inspection. Decorative track; no early revelation.
- EXAMINE THE MACHINERY BENEATH THE PLATFORM → A low mechanical hum emanates from behind the metal panels. You notice several thick rubber hoses entering the underside of the platform. A pressure gauge is visible through a ventilation grille. Its needle rises. Somewhere above you, something moves. The needle settles again. Notice: PASSENGER COMFORT SYSTEM / AUTOMATIC PRESSURE REGULATION / Do not interfere with equipment during passenger journeys. You assume it has something to do with the suspension. Proposed hydraulic-system knowledge flag (+1 on relevant later machinery check, exact check not yet authored). Return inspection; no roll.
- EXAMINE THE SERVICE DOOR → narrow metal door behind column, AUTHORIZED MAINTENANCE PERSONNEL ONLY, handle but no conventional keyhole. TRY THE HANDLE → You pull the handle. The door moves approximately half an inch before stopping. A small indicator beside it illuminates: ACCESS CONTROLLED FROM WITHIN. You release the handle. The indicator goes out. LISTEN AT THE DOOR → You press your ear against the metal. From somewhere inside, you hear a cheerful voice: We hope you've enjoyed your journey! There is a brief silence. Then a loud mechanical clunk. You step away from the door. LEAVE IT ALONE returns inspection. Door cannot open from exterior; possible later maintenance exit from inside, not necessarily chapter exit. No key interaction here.
- RETURN TO THE ENTRANCE → You walk back toward the staircase. From here, the monorail still looks like a perfectly reasonable means of getting home. Return 07.132.
No dice, item changes or fatality. All exterior inspection optional. Avoid explicit revelation of simulation before boarding.

## Current continuation
Resume 07.136 boarding platform. Develop destination selection if unset, free admission and one-passenger boarding; preserve ability to decline. Then convincing departure, early visual discrepancies, deteriorating simulation, optional investigations/mechanical hazards, maintenance escape, normal arrival and post-journey dialogue. One incident at a time; no bulk authoring. Exact ride revisit policy and later knowledge payoffs still undecided. Other Chapter 7 branches remain pneumatic express, baggage transportation, City Center road, pedestrian exit/Route 27, additional restroom temptations, surviving exits, Chapter 8 destination. 135 numbered review checkpoints (not graph node count), five developed fatality concepts, five proposed collectibles. No artwork, gameplay, main merge or deployment. Earlier reconciliation remains outstanding.


## 07.135 revision and 07.136 — Pressure tampering and boarding
Owner ruling: “Mess with the pressure. Leads to fatality later. Dice roll save yourself. No service door. You choose your destination. Attendant wishes you well. You board.”
Supersedes prior 07.135 service-door branch in its entirety: no exterior service door, handle, listening interaction, or return connection through such a door. Preserve optional overhead track inspection and return to entrance; any later maintenance escape must originate within carriage and is not yet specified. No early explicit revelation.
- Revised machinery inspection: Beneath the platform, you notice several thick rubber hoses, a pressure gauge and a small adjustment dial. The needle on the gauge rises and falls intermittently. Notice PASSENGER COMFORT SYSTEM / AUTOMATIC PRESSURE REGULATION / DO NOT ADJUST.
- INCREASE THE PRESSURE [risk] → You turn the dial. The needle rises considerably. Something above you makes a rather satisfying mechanical noise. You wait. Nothing else happens. You return to the entrance, reasonably satisfied that you've accomplished something.
- DECREASE THE PRESSURE [risk] → You turn the dial. The needle drops. A prolonged hiss emanates from beneath the platform, followed by a substantial metallic thud. You glance upward. Everything still appears to be in its proper place. You return to the entrance.
- LEAVE IT ALONE → For once, you resist the temptation to improve something. Return entrance.
- Proposed persistent pressure state normal/increased/decreased; one adjustment total across either direction per playthrough. Declining is not an adjustment. No roll or immediate harm at adjustment; no reset or repeat. If player never boards, no forced delayed death. Later, an ambitious simulated maneuver causes violent banking (increased) or sudden one-sided drop (decreased). Normal pressure skips this specific hazard. Proposed later survival check d6 need 4 (4–6 survives, 50%; 1–3 fatal, 50%), no modifiers currently established, one attempt, no reroll. Earlier hydraulic inspection +1 proposal is not automatically applied here; exact actions/any modifiers to be resolved in the later encounter. Risk signaled on adjustment and later risky check. No item change.
- Proposed F06 SIMULATED ACCIDENT: The Monorail of Tomorrow successfully reproduces the experience of a catastrophic railway accident without requiring an actual railway. Kicker: No actual derailment has occurred. Title/prose and precise survival check remain review proposals, owner requested delayed fatal risk and survival roll. Fatal art no protagonist face; no art production.

### 07.136 — All aboard
Attendant turns destination selector toward player: And where would you like to go?
Choices CITY CENTER / RESIDENTIAL DISTRICT / MUNICIPAL TRANSPORTATION EXCHANGE / RIVERSIDE RECREATION DISTRICT / “I'VE CHANGED MY MIND.” Decline returns entrance. If already selected via booth/map, skip redundant selection; can decline before commitment. Admission free, no new ticket item or consumption.
Attendant: Excellent choice! [The attendant turns the selector and presses a large green button.] Your monorail is ready for departure. Have a pleasant journey!
Narrative: You climb the staircase to the platform. The carriage door slides open. Inside, you find an immaculate passenger compartment with upholstered seating, polished metal fittings and enormous panoramic windows. There is nobody else aboard. You step inside. The door closes behind you.
Direct boarding, no extra platform conversation or mandatory examination. One passenger, no personnel, no normal destination changes actual location. Preserve selected destination and pressure state. No roll.
## Current continuation
Resume 07.137 convincing departure, then gradual analog display discrepancies and investigation. Later mandatory pressure-related hazard only if tampered, with one survival roll; author action, outcome and fatality in context. Preserve possibility of optional unconventional escape from inside, not exterior service door. Normal journey returns original platform. Other branch ledger unchanged. 136 numbered review checkpoints, five previously developed fatalities plus proposed F06, five proposed collectibles. No graph, art, gameplay, main merge or deployment.


## 07.137–141 — Simulated departure, display faults and pressure hazard
Collaborative review material. Owner explicitly ruled: “If you have already checked out the window it’s not a choice again.” Apply persistent one-time interaction gating across the entire ride, not per node; don't reoffer the same window inspection, destination indicator, INFORMATION, COMFORT or ATTENDANT once used. Ordinary looking out at 07.137 must count as checking out the window for choice gating; don't require repeat inspection to obtain later clues. New materially different interactions such as pulling trim or adjusting controls may appear as faults develop. Mandatory narrative glitches still occur regardless of optional inspections. No onboard NPCs or exterior service door. The carriage does not actually travel.

### 07.137 — Personalized transportation
Main scene, upholstered seating, chrome luggage racks, lamps, curved panoramic CRT windows apparently showing grounds, destination indicator, orchestral music. Announcement: Welcome aboard the Monorail of Tomorrow! Your personalized journey is about to commence. Please make yourself comfortable while we take care of everything else. [Compartment vibrates gently.] We are now departing.
Narrative: The platform begins moving past the windows. You feel yourself pressed gently into the seat as the monorail accelerates. The exhibition buildings disappear behind you. For the first time today, you feel as though things might finally be going your way.
Choices:
- LOOK OUT OF THE WINDOW → monorail appears to pass broad municipal avenue, orderly traffic/pedestrians/trees; Everything looks rather pleasant from up here. You wonder why the city never seems quite so pleasant when you're actually in it. Advance 07.138; exhaust window inspection per owner ruling.
- EXAMINE DESTINATION INDICATOR → PERSONALIZED JOURNEY INDICATOR / DESTINATION [selected] / JOURNEY STATUS IN PROGRESS / ALL SYSTEMS NORMAL. No current location. Route map discrepancy known: You had hoped the indicator might explain how the monorail navigates without junctions. Apparently, knowing where you are going eliminates the need to know where you are. Otherwise: At least the machine remembers where you want to go. Exhaust indicator; return remaining choices.
- EXAMINE PASSENGER COMPARTMENT → armrest INFORMATION / COMFORT / ATTENDANT buttons; recessed red EMERGENCY EXIT RELEASE near passenger door, warning against operation while in motion. Introduce controls for later interactions; inspection once. No separate lengthy predeparture sequence.
- SIT BACK AND ENJOY THE JOURNEY → You lean back. Nobody asks you to fill out a form. Nobody attempts to sell you anything. Nobody requires you to demonstrate your proficiency at sitting down. You begin to relax. Advance 07.138.
No roll; even altered pressure initial movement appears normal.

### 07.138 — A slight disturbance in the scenery
Gentle banking, flock of birds, thin horizontal lines across clouds briefly disappear; same birds cross in precisely same formation. Announcement: Our elevated railway offers passengers an unobstructed view of the city, free from the visual distractions associated with conventional transportation.
Choices:
- EXAMINE WINDOW MORE CLOSELY only if not checked earlier → faint horizontal lines across scenery, perspective doesn't change when head moves, tap glass causes little burst of color. Set window discrepancy knowledge and exhaust window inspection.
- WATCH THE BIRDS → count seven, one distinctive irregularity in left wing, repeated identical flock. You are beginning to take a rather personal interest in the movements of these seven birds. Repeating scenery knowledge; one-time.
- INFORMATION → You are currently traveling toward your selected destination. Your journey is proceeding exactly as anticipated. Thank you for requesting information. Indicator IN PROGRESS. Exhaust button.
- COMFORT → For your comfort, we have reduced the apparent speed of your journey. Scenery slows but mechanical humming unchanged. Your estimated journey duration remains unchanged. Comfort flag affects apparent video speed only, not pressure hazard. Exhaust button.
- ATTENDANT → Your request for personal assistance has been received. For your convenience, our Personalized Transportation System operates without the need for onboard personnel. We hope this answers your inquiry. Button goes dark. You suppose it does, in a way. Exhaust button.
- IGNORE IT → You settle back into your seat. Whatever minor imperfections the monorail might have, it still appears to be taking you somewhere. That puts it considerably ahead of most things you've encountered today. Advance.
Optional interactions return to remaining choices; no repeated checks or indefinite extension. No rolls/items.

### 07.139 — Technical difficulties
Apparent descent; whole city moves up, thick black horizontal band rolls, static, picture upside down. Announcement: Passengers may experience occasional variations in visibility as we travel through areas of atmospheric disturbance. [Look opposite window.] We apologize for any inconvenience. Weather apparently better on opposite side.
Choices:
- EXAMINE WINDOW only if never previously checked → unmistakable TV horizontal lines, perspective unchanged. You are not entirely convinced that this is a window. Set discrepancy knowledge; exhaust.
- PULL BACK WINDOW TRIM → loose rubber corner, recessed controls PANORAMIC VISUAL SYSTEM / BRIGHTNESS / CONTRAST / VERTICAL HOLD / FACTORY ADJUSTED — DO NOT ALTER. You recognize these controls. Your television at home has almost exactly the same ones. You hadn't realized that the weather required a vertical hold adjustment. Confirm TV display; unlock 07.140.
- LOOK THROUGH OPPOSITE WINDOW → distinct malfunction investigation, city apparently normal but automobile/pedestrians/dog/bird move backward. Announcement: We are currently making excellent progress toward your destination. One-time. Keep distinct from generic window inspection and avoid redundant choices for prior viewers.
- EXAMINE DESTINATION INDICATOR only if unused → selected destination, IN PROGRESS, ALL SYSTEMS NORMAL. You are beginning to develop a rather different definition of normal. Exhaust.
- CONTINUE JOURNEY → picture corrects itself (only when compatible with current display state). The city is right-side up again. You find yourself grateful for something you previously took for granted. Advance.
Unused armrest buttons remain accessible once; preserve all previous gating. No dice/items.

### 07.140 — Picture adjustment
Focus exposed controls, optional via trim. Each control one use; maintain coherent selected display state, other screens continue independently.
- ADJUST BRIGHTNESS → afternoon sunnier, then darkness. Announcement: We hope you are enjoying the changing scenery. Picture disappears at extreme; dark reflective screen shows carriage interior. It is definitely a television. Confirm simulation, display dark. Return remaining compatible controls; disable vertical hold and other ineffective controls if no visible picture.
- ADJUST CONTRAST → city like badly printed newspaper, then indistinct gray haze. You hadn't realized municipal architecture was so easily adjusted. Washed-out display; return remaining compatible controls.
- ADJUST VERTICAL HOLD [risk] only with visible picture → city rolls upward; hidden d6 need 3 (3–6 succeeds 66.7%, 1–2 fails 33.3%), no modifiers; one attempt, both outcomes advance. Pass: picture settles, PLAY / PROGRAM 04 appears; You sit back. Apparently, your journey has been prerecorded. Confirm prerecorded playback. Fail: picture rolls faster, collapses to bright horizontal line, pop, dark screen. Announcement: Visibility on this side of the carriage is temporarily restricted. You are fairly certain that you've broken the countryside. Display permanently disabled; no injury/loss, no retry.
- RETURN TO SEAT → You find it difficult to appreciate the scenery quite as much as you did when you believed it was scenery. Advance 07.141.
Pressure state unaffected. Use compatible artwork/narrative for dark/washed-out/stable/disabled display, comfort playback speed, and prior knowledge. Do not imply a visible horizon through a disabled window.

### 07.141 — A particularly sharp bend (latest proposal)
All onboard paths converge; pleasant chime interrupts music. Announcement: We are now approaching one of the most technically demanding sections of our railway. Thanks to our advanced passenger comfort system, you will scarcely notice the considerable forces involved. Please remain comfortably seated. Mechanical humming grows louder, carriage tilts.
- NORMAL pressure: carriage banks gently, apparent horizon tilts (conditional visible screen), slight sideways pressure, returns horizontal. We trust you've enjoyed this demonstration of advanced railway engineering. You have experienced more discomfort getting out of bed. Safe advance 07.142; no roll.
- INCREASED pressure: carriage keeps tilting, humming becomes shriek, player slides across seat. Announcement: Our automatic banking system compensates for the natural tendency of passengers to move toward the outside of a curve. Carriage tilts farther. You are fairly certain that the system is now responsible for this tendency. Luggage rack directly beneath player. GRAB THE OVERHEAD LUGGAGE RACK [risk] → hidden d6 need 4, natural 4–6 survive (50%), 1–3 fatal (50%), no modifiers. Pass: You seize the rack just as you slide off the seat. For several uncomfortable seconds, you hang from it. Machinery shudders, carriage slowly levels. Passenger comfort has been restored. You lower yourself onto the floor. You would describe your current condition as something considerably less ambitious than comfort. Safe advance. Fail → F06. REMAIN SEATED AS INSTRUCTED → F06 guaranteed.
- DECREASED pressure: prolonged hiss, one side drops, player briefly suspended above seat. Please excuse this temporary reduction in passenger support. Carriage attempts correction, drops again. WEDGE YOURSELF BETWEEN THE SEATS [risk] → same hidden d6 need 4, 50%, no modifiers. Pass: You brace yourself between the two facing benches. Compartment drops once more. Something heavy strikes underside of floor. Humming stops. We apologize for the brief interruption in our passenger comfort service. You cautiously extricate yourself from between the seats. Safe advance. Fail → F06. REMAIN SEATED AS INSTRUCTED → F06 guaranteed.
One survival attempt per playthrough, no retry, no COMFORT protection or automatic hydraulic knowledge modifier. No pressure hazard for normal state. Set variant and recovered-state flags; later reconcile whether motion remains degraded. Exact lethal lead-in for each failure/obedience still needed at graph reconciliation.

### 07-F06 — SIMULATED ACCIDENT
Proposed fatality prose: The Monorail of Tomorrow successfully reproduces the experience of a catastrophic railway accident without requiring an actual railway.
Kicker: No actual derailment has occurred.
One shared fatality for increased/decreased pressure with route-specific lead-ins; art could depict tilted empty compartment, distorted displays, dislodged possessions/clothing, no protagonist face. Review mockup not production artwork or new popup contract; use previously established fatality presentation and actual restart button behavior. Owner requested delayed fatality and survival roll; precise 50% and obedience-fatal outcome are current review proposals.

## Current continuation
Resume 07.142, aftermath and potential discovery of machinery. Develop one incident at a time. Keep remaining monorail short; optional escape from inside only, no exterior service door. Normal completion returns original platform; one-passenger ride, no real movement, no dates, no relief. Clarify route/map knowledge payoff, window/indicator gating, compatible display narration, pressure aftermath, potential unconventional exit, post-journey dialogue and ride revisit rules. Other transportation/exterior branches remain open. 141 numbered review checkpoints (not registered node count), six developed fatality concepts including proposed F06, five proposed collectibles. No art/gameplay/main merge/publication.


## 07.142–150 — Monorail discovery, escape and closeout
Collaboratively developed review material; stationary solo simulator, no exterior service door, one-time interaction gating, no explicit dates or bathroom relief. Pressure-related F06 remains the only monorail fatality. Latest 07.150 dialogue and one-journey policy are review proposals, not explicitly owner-locked.

### 07.142 — Behind the illusion
Carriage levels, music resumes (adapt if motion system degraded). Announcement: We are now approaching the final stage of your personalized journey. We hope the experience has exceeded your expectations.
Decorative wall panel near floor vibrates loose; normal pressure rattles in mounting, increased-pressure survivor partially detached, decreased-pressure survivor lies on floor.
Choices EXAMINE BEHIND THE PANEL / PULL THE EMERGENCY EXIT RELEASE (07.145) / REMAIN SEATED UNTIL ARRIVAL (07.149).
Examine: You move the panel aside. Behind it are several electrical cables, rubber hoses and a substantial mechanical linkage. Beyond the linkage, you can see the concrete floor of a large, dimly illuminated room. The concrete floor isn't moving. You look toward the windows. The city continues passing at considerable speed. You look back at the concrete floor. You haven't gone anywhere. Use compatible screen narration. Confirm stationary simulation; 07.143.

### 07.143 — Passenger motion assembly
Plate PASSENGER MOTION ASSEMBLY / SIMULATED ACCELERATION / SIMULATED BRAKING / SIMULATED CORNERING / KEEP CLEAR DURING TRANSPORTATION. Apparently, the only thing being transported is your sense of perspective.
Choices:
- USE Pocket Periscope if held → You extend the little periscope through the opening. Beyond the machinery, you can see a narrow maintenance walkway running alongside the carriage. A short staircase descends from the walkway to the concrete floor. At the far end of the room, an illuminated arrow points toward another corridor. There is somewhere else to go. Set walkway knowledge for later +1, item retained, no roll. Return remaining choices, one-time.
- EXAMINE ELECTRICAL CONNECTIONS → cables at metal socket labeled MOTION SYSTEM — MAIN SUPPLY. TV power separate. Theoretically, it should be possible to stop the monorail without interrupting its journey. Unlock 07.144.
- CALL OUT FOR HELP → player leans toward opening, "HELLO?" Echo. Announcement: Your personalized journey is nearing completion. Please ensure you have collected all your personal belongings. Apparently, there is nobody out there either. One-time, return remaining choices.
- RETURN TO YOUR SEAT → You replace the panel as best you can. You have traveled an impressive distance without having moved more than several feet. Proceed normal arrival.
No checks, no inventory change. Reconcile ability to access periscope before or after examining supply, without duplicate inspections.

### 07.144 — Interrupting the journey
Focus recessed switch RUN / STOP, DO NOT INTERRUPT PASSENGER MOVEMENT.
- SWITCH OFF THE MOTION SYSTEM → You move the switch to STOP. Mechanical humming and vibration cease; visible screen scenery continues. Announcement: You may notice a considerable improvement in the smoothness of your journey. Our advanced suspension system has virtually eliminated all perceptible movement. You stand in the middle of the carriage. You have never experienced a smoother railway journey. Decreased-pressure survivor variant: The remaining electrical hum disappears. Whatever the machinery beneath you was attempting to accomplish, it has finally stopped trying. Music and indicator IN PROGRESS remain. You have successfully stopped the monorail without stopping the journey. Guaranteed disable, persistent, no restart, no roll. Return to remaining passenger choices, emergency release or normal arrival.
- LEAVE THE MACHINERY ALONE → You decide against interfering with the mechanism. Considering what you've experienced today, you are beginning to appreciate the value of leaving things alone. Return remaining choices, emergency release or normal arrival.
Motion shutdown guarantees safe walkway escape, distinct from pressure survival. No inventory change.

### 07.145–146 — Please remain aboard / Between destinations
Emergency red handle under transparent cover, EMERGENCY EXIT RELEASE / DO NOT OPERATE WHILE IN MOTION. You find yourself contemplating the precise meaning of in motion.
- LIFT THE COVER AND PULL THE HANDLE → bell, passenger door opens several inches and stops. Announcement: An unauthorized passenger departure has been detected. For your safety, please remain aboard until your destination has been adequately simulated. See maintenance walkway, concrete wall, industrial room; no city/rail/countryside. If periscope knowledge: There it is, precisely where you expected it to be. Otherwise: You hadn't expected the outside of a monorail to resemble the inside of a factory. 07.146.
- "I'D LIKE TO GET OFF." → Certainly! Your request to disembark has been recorded. You will be permitted to disembark upon completion of your journey. You suspect that asking was an unnecessary intermediate step. One-time, return remaining choices.
- RETURN TO YOUR SEAT → You decide to let the monorail finish pretending to take you somewhere. Normal arrival.
07.146 choices STEP ONTO MAINTENANCE WALKWAY / conditional USE Boathook if carried and motion active / CLOSE DOOR AND REMAIN ABOARD.
Disabled motion: squeeze through, step onto walkway, behind you announcements and visible illuminated windows continue; sound of train traveling city. You are rather pleased that it has decided to continue without you. Guaranteed escape 07.147, no roll.
Active motion: carriage rocking, wait for alignment and make move. Shared hidden d6 need 4 base (4–6 success 50%, 1–3 fail 50%); +1 for USE Boathook (extend and catch railing, retained), +1 for previously discovered walkway using periscope. Either single bonus succeeds 3–6 (66.7%); both 2–6 (83.3%). No other modifier. One attempt shared across methods, persistent on both outcomes. Success: You step onto the walkway just as the carriage begins tilting in the opposite direction. You steady yourself against the railing. For the first time since boarding, you have actually traveled somewhere. Approximately eighteen inches. 07.147. Failure: carriage moves unexpectedly, fall backward into passenger compartment, door closes. Announcement: Passenger departure unsuccessful. Your journey will now resume. You decide against another attempt. Advance 07.149; no retry, no fatality or item loss.
Close door and remain aboard → 07.149. No extra forced check after pressure hazard. Risk marker on active escape only. Explicitly distinguish degraded pressure mechanism from intentional shutdown when compiling; no motion narration after shutdown.

### 07.147 — Behind the scenery
Main scene simulation chamber. Narrow maintenance walkway overlooking industrial room. Carriage on hydraulic platform, no wheels or rails, cables to equipment cabinets. Announcement inside carriage: We are now approaching your destination. Please ensure you have collected all your personal belongings. Empty carriage leans if motion active; adapt otherwise. At least somebody is getting where they're going. Staircase descends to room floor.
- EXAMINE VIDEO EQUIPMENT → industrial playback cabinet, videotape reels labeled CITY CENTER / RESIDENTIAL DISTRICT / TRANSPORTATION EXCHANGE / RIVERSIDE RECREATION. REWIND DESTINATION AFTER EACH JOURNEY. Fifth machine ARRIVAL — ALL DESTINATIONS. You examine its label. Apparently, everybody arrives at the same place. Definitive recording knowledge, additional later attendant dialogue. Return remaining choices, once.
- EXAMINE MOTION PLATFORM → plaque UNIVERSAL TRANSPORTATION SIMULATOR / Suitable for railway, maritime and aviation applications / Optional earthquake attachment available. You sincerely hope they haven't purchased the attachment. Increased-pressure variant bent cylinder; decreased-pressure variant pool of hydraulic fluid; disabled motion reassuringly still; normal platform gently simulates slowing. Damage and shutdown can coexist; apply compatible lines. Return, once.
- FOLLOW EXIT ARROW → descend stairs, yellow painted line, sign SIMULATION EQUIPMENT DELIVERY / Freight and materials handling. You follow the line. Whatever lies at the other end, you are reasonably certain you will actually have to walk there. 07.148.
No checks or inventory changes.

### 07.148 — Freight and materials handling
Industrial connecting corridor; monorail noise fades, rhythmic clatter. Receiving area with wooden crates, stationary luggage trolley, conveyor carrying suitcases through wall. AUTOMATIC BAGGAGE TRANSPORTATION / RECEIVING DEPARTMENT / BAGGAGE ARRIVALS ONLY. You appear to have reached another transportation service without actually using one.
- EXAMINE SHIPPING CRATES → empty crates labeled PANORAMIC TELEVISION ASSEMBLY / PASSENGER MOVEMENT EQUIPMENT / SIMULATED MUNICIPAL SCENERY; large crate THIS SIDE UP — REGARDLESS OF SIMULATED ORIENTATION. Nothing useful; one-time, return.
- EXAMINE LUGGAGE TROLLEY → freely turning wheels, mechanical handle, no electrical connections/indicators/instructions. You push it a few inches. It moves a few inches. An outstanding piece of engineering. Leave it; one-time, return.
- FOLLOW CONVEYOR BELT → walk alongside, suitcases emerge regularly, mechanical arm diverts some to another belt. Follow into adjoining room; baggage branch receiving-side entry variant to develop later.
- LOOK FOR PUBLIC EXIT → painted VISITORS line through short passage, emerge beside public entrance to baggage exhibition. Nobody appears particularly interested in where you've come from. Return promenade, no mandatory baggage participation.
No exterior monorail service door added. Connection via interior machinery corridor only. No dice, new items or fatalities; local alternative branch exit, not necessarily chapter exit. Reconcile baggage entry when developing it.

### 07.149 — You have arrived
Music triumphant; station approaches on functioning screens, carriage rocks backward if active. If motion disabled: The sound of braking is particularly impressive given the complete absence of movement.
Announcement: We have arrived at your selected destination. We trust that our Personalized Transportation System has demonstrated the considerable advantages of direct travel. Please take all your personal belongings with you. Thank you for traveling with us!
Door opens; recognize original platform, staircase, booth. You are exactly where you started. Compatible conditional text: simulation discovered → considerably less surprised; pressure survived → only remaining disappointment geographical; failed escape → apparently only authorized way out; no investigation → stand in doorway trying to reconcile journey with location.
- "THIS ISN'T MY DESTINATION." → You have arrived at your selected destination. [You point toward booth.] Please ensure that you have selected the correct destination before commencing your journey. Speakers silent. Apparently, your conversation with the monorail has concluded. Step out.
- EXAMINE DESTINATION INDICATOR only if never previously inspected → JOURNEY STATUS COMPLETE / DESTINATION REACHED YES. You look through open door. You disagree. Exhaust inspection, disembark.
- GET OUT OF MONORAIL → descend stairs; attendant recognizes and waves enthusiastically. You cannot think of an appropriate response.
All converge 07.150, no roll, no item changes. All destinations same physical platform. One-time window and indicator rules preserved.

### 07.150 — A satisfied traveler (latest proposal)
Attendant: Welcome back! I trust you had a pleasant journey? [You look at the staircase behind you.] Isn't personalized transportation wonderful?
Choices, each one-time, return to remaining conversation unless leave:
- "I'M EXACTLY WHERE I STARTED." → Oh, how convenient! [You stare at her.] Most passengers have considerable difficulty finding their way back to the exhibition. You've managed it without requiring a second journey!
- "THOSE WINDOWS ARE TELEVISION SCREENS." conditional TV knowledge → Yes! Our panoramic visual system guarantees excellent views regardless of weather conditions. [You point toward the monorail.] Conventional railway passengers are entirely dependent upon whatever happens to be outside. Broken display variant: Although I understand we've experienced a temporary shortage of scenery on one side of the carriage.
- "THE MONORAIL DOESN'T ACTUALLY MOVE." conditional stationary simulation knowledge → Well, of course not! Moving an entire railway carriage requires an extraordinary amount of energy. [She gestures toward a promotional brochure.] Our engineers have eliminated virtually all the inefficiencies associated with traditional transportation. You can think of one fairly significant efficiency they have also eliminated. If video equipment examined and subsequently returned to booth: All our destinations are recorded in advance. This ensures they'll be available whenever passengers require them!
- "I WAS ALMOST KILLED IN THERE." conditional survived pressure hazard → Oh, dear! I'm terribly sorry to hear that. [She makes a small notation on a sheet of paper.] Was it a particularly convincing experience? You decide not to answer. I'll inform the realism department.
- "CAN I HAVE ANOTHER JOURNEY?" → I'm afraid we limit complimentary journeys to one per visitor. Besides, you've already demonstrated that you can return to the exhibition without any difficulty whatsoever! Proposed one started ride per playthrough, including escape; no replay, reset, pressure retampering or rerolls. For returning escaped player adapt second sentence to avoid implying authorized return; adapt greeting as necessary. Before boarding decline still permitted.
- WALK AWAY → You leave the ticket booth. Behind you, the attendant calls out: Enjoy the rest of your visit! You would much prefer to enjoy the end of your visit. Return promenade.
Escaped players may return optionally, not required; no forced confrontation. No new collectible, dice or fatality.

## Current continuation
Monorail narratively complete for review, no further onboard incidents unless owner requests revision. Resume 07.151 Pneumatic Express introduction, one incident and its choices at a time. Preserve baggage receiving-side entry from 07.148 for later baggage branch development. Other branches open: Baggage Transportation, City Center road, pedestrian exit/relocated Route 27, additional restroom temptations, surviving chapter exits and Chapter 8 location. 150 numbered review checkpoints (not graph node count), six developed fatality concepts including F06, five proposed collectibles. Reconcile earlier provisional hydraulic knowledge flag (currently no modifier in final proposed checks), route-map knowledge narration, active/degraded/stopped motion, display states, one-shot/revisit flags, baggage connection and exact engine IDs during graph assembly. No registered graph, artwork production, gameplay integration, main merge or deployment.


## Owner correction — 07.150
Owner explicitly removed “CAN I HAVE ANOTHER JOURNEY?” choice. Delete that choice and its response from final monorail dialogue. Preserve proposed one-started-journey restriction (including escape); hide boarding choices after use rather than offering futile repeat request. No pressure, display or check resets. No other monorail extension.

## 07.151–155 — Pneumatic Express opening and dispatch options
Collaborative review material, not registered nodes. Latest 07.155 is a proposal. Unlike monorail, pneumatic transportation actually moves capsules. Compact encounter; passenger treated as parcel, no mandatory inventory, no dates or bathroom relief. Potential real exit, misdelivery or return; exact Chapter 8 location undecided.

### 07.151 — Pneumatic Express
Main scene building surrounded by enormous tubes, some rise/curve over roof, others disappear beneath pavement. Deep rushing noise and metallic clunk at intervals. Ad smiling reclining passenger in capsule: PNEUMATIC EXPRESS / WHY TRAVEL WHEN YOU CAN BE DELIVERED? / THE SPEED OF COMMUNICATION. THE CONVENIENCE OF POSTAGE.
Narrative: You remember the information attendant describing the service as a considerably enlarged version of a pneumatic mail tube. You had assumed she was joking. Apparently not. Another rushing sound passes through the pipes. You wonder whether that was somebody.
Choices APPROACH DISPATCH ATTENDANT; EXAMINE PASSENGER CAPSULE; EXAMINE ARRIVALS TERMINAL; EXAMINE DESTINATION BOARD; RETURN TO PROMENADE. Proposed themes: classification, weight/inventory, mechanical routing, acceleration hazard, delivery acknowledgement and automatic return. No art produced.

### 07.152 — Where would you like to be sent?
Uniformed attendant behind counter, scale, mechanical address printer, adhesive labels, open cylindrical chamber.
Attendant: Good afternoon! Are you sending something today? [You glance toward the passenger capsule.] Or will you be sending yourself?
Choices:
- “I JUST WANT TO GET HOME.” → Certainly! Is your residence equipped with a pneumatic receiving terminal? [You shake your head.] Not to worry. We offer a collection service at several convenient municipal locations. You simply collect yourself upon arrival! Produces directory, unlock destination selection without commitment.
- “HOW DOES THIS WORK?” → The principle is remarkably simple. We place you inside a protective capsule, establish a considerable difference in air pressure and allow nature to take its course. [You look toward dispatch chamber.] In many respects, you're already familiar with the technology. Have you ever used a drinking straw? You suddenly feel a considerable amount of sympathy for the contents of a drinking straw. Return.
- “IS IT SAFE?” → Oh, absolutely! Our capsules have been tested extensively using delicate glassware. [He produces small porcelain cup.] This particular cup has made the journey seventeen times! The cup has no handle. You decide against asking about it. Return.
- “HOW MUCH DOES IT COST?” → Ordinary dispatch charges are determined by weight and destination. However, we're currently offering complimentary passenger transportation as part of our public demonstration program. [He examines scale.] We still have to weigh you, of course. The machinery needs to know how enthusiastically to propel you. Free dispatch; weighing later, no item disposal.
- SHOW Complimentary Single-Journey Ticket if held → Ah! A passenger transportation ticket. [He examines both sides.] Unfortunately, our department operates under the municipal parcel delivery scheme. Technically speaking, you cease to be a passenger when we put you inside the capsule. He returns ticket. You find this distinction somewhat troubling. Retain, no roll.
- STEP AWAY FROM COUNTER → another capsule passes overhead; You haven't entirely ruled out walking. Return 07.151.
All questions one-time; no money/inventory change, dice or fatality. Proposed weight/inventory-count narration, not actual weight model or mandatory discard.

### 07.153 — Suitable packaging
Focus empty capsule on horizontal cradle; rounded aluminum shell, rubber rings, hinged upper half, reclining upholstered seat, adjustable restraint, ventilation holes. Plate PERSONAL DISPATCH CAPSULE / MODEL P-1 / CAPACITY: ONE STANDARD ADULT / REUSABLE CONTAINER — RETURN AFTER DELIVERY. You have seen more inviting containers for sandwiches.
Choices:
- EXAMINE RESTRAINT → padded bar like amusement ride, SECURE CONTENTS BEFORE DISPATCH. Attendant: That's particularly important when we send things around corners. You hadn't given much consideration to corners until now. Proposed restraint knowledge/secured restraint survival modifier; define later and do not penalize mandatory safety without clear player choice.
- EXAMINE VENTILATION HOLES → count six small holes. Attendant: We've made several modifications to accommodate the requirements of living contents. [You point toward holes.] Yes! Those are among the most significant. You wonder what the other modifications might be.
- EXAMINE INSIDE OF LID → luminous INSTRUCTIONS FOR CONTENTS: 1. Remain securely restrained. 2. Keep personal belongings away from ventilation openings. 3. Do not attempt to determine your orientation during dispatch. 4. Await collection. Large illuminated DELIVERY ACKNOWLEDGEMENT button. You make a mental note of it. Knowledge flag for delivery interaction, exact payoff later.
- “HOW DO I GET OUT?” → The receiving terminal opens the capsule automatically upon successful delivery. [You glance at underside of lid.] There is no need for the contents to concern themselves with the opening procedure. You are becoming increasingly uncomfortable with being referred to as the contents. Reconcile this sales claim with actual collection acknowledgement/return behavior.
- STEP AWAY → capsule looks smaller after considering spending minutes inside; return 07.151.
All inspection choices once, no commitment or checks/items/fatality.

### 07.154 — Special delivery
Main receiving terminal, descending tube into horizontal chamber, padded cradle. Sign PASSENGER COLLECTION POINT / PLEASE COLLECT YOURSELF PROMPTLY UPON ARRIVAL. Bell, shudder, metallic clunk, hiss, indicator AWAITING DELIVERY → DELIVERED, capsule rolls onto cradle. You wait for somebody to emerge. Nobody does.
Choices:
- WAIT FOR CAPSULE TO OPEN (before collection) → minute passes, announcement: An uncollected delivery is awaiting collection. Please collect your delivery. [You look around.] Uncollected deliveries will be returned to sender. Capsule remains closed. You wonder how somebody inside the capsule is supposed to collect it. Return-knowledge flag; one-time, no actual timer or forced mannequin return before player can inspect.
- EXAMINE DELIVERY LABEL → PNEUMATIC EXPRESS / CONTENTS: DEMONSTRATION PASSENGER / HANDLING: FRAGILE / DELIVERY STATUS: SUCCESSFUL / THIS END FIRST, arrow; label applied upside down. One-time.
- PRESS COLLECTION BUTTON → green button disengages clamps, lid opens, department-store mannequin in business suit/tie/optimistic expression, head neatly beside feet. Announcement: Delivery successfully completed! Thank you for choosing Pneumatic Express. You examine mannequin's detached head. You sincerely hope it was dispatched in this condition. Capsule stays open, no item pickup or fatality.
- EXAMINE RECEIVING MECHANISM → spring assembly absorbs impact, mechanical SUCCESSFUL DELIVERIES counter 00847, Delivery success determined by capsule arrival. There doesn't appear to be a corresponding counter for the condition of the contents. You are beginning to understand the department's definition of success.
- RETURN TO DISPATCH AREA → somewhat less enthusiastic about delivery; return 07.151.
One-time interactions, conditional capsule-open state, no dice/items. Proposed delivery acknowledgement may prevent automatic return for player later; define actual collection sequence.

### 07.155 — Where would you like to be delivered? (latest proposal)
Focus illuminated municipal network board, colored lines from exhibition to actual receiving terminals. MUNICIPAL PNEUMATIC NETWORK / DIRECT DELIVERY TO DESIGNATED RECEIVING TERMINALS / Condition of contents may vary upon arrival. Conceptual board only.
Choices:
- EXAMINE RESIDENTIAL COLLECTION POINT → illustration municipal collection building surrounded by residential streets, recognizable neighborhood closer to home. Attendant: An excellent choice! All deliveries to residential collection points are held until collected by the intended recipient. [You look at him.] In this particular instance, that would be yourself. Available passenger destination; potential surviving chapter exit.
- EXAMINE MUNICIPAL TRANSPORTATION EXCHANGE → illustration of facility, public convenience pictogram. Attendant: A very popular destination! Our receiving terminal is conveniently located within the building. We can deliver you directly into the municipal transportation system! You aren't entirely sure you want to be inside the municipal transportation system. You've spent most of the day trying to get out of it. Available passenger destination, potential convergence with taxi route, not locked Chapter 8.
- EXAMINE CENTRAL PARCEL OFFICE → distribution building, vehicles/loading bays/conveyors. Attendant: Ah! Our principal distribution facility. Unfortunately, that particular terminal is not yet authorized to receive living contents. [He studies directory.] We are hoping to resolve that distinction shortly. You decide against asking how. Not normally selectable; potential misdelivery if routing goes wrong, not yet developed.
- “CAN YOU DELIVER ME DIRECTLY TO MY HOUSE?” → Do you have a pneumatic receiving terminal installed at your residence? [You shake your head.] We do offer a residential installation service! Would you like us to arrange for an engineer to visit your home? You would rather arrange for yourself to visit your home. Return; one-time.
- STEP AWAY → return dispatch area, idea of being posted home increasingly attractive; 07.151.
After examining either authorized terminal, allow select and proceed to weighing/classification or reconsider. Both share capsule journey/hazards, only delivery location varies. No direct home delivery, no rolls/items/fatalities yet. Actual routes, destination convergence and Chapter 8 location unresolved; keep optional.

## Current continuation
Resume 07.156 weighing and parcel classification, one incident at a time, then dispatch, journey/hazards and delivery outcomes. Keep compact, use prior inventory where appropriate, one-shot checks and advancing failures. Reconcile free dispatch, restraint/acknowledgement knowledge, receiving mechanism and return-to-sender. Monorail removed repeat journey choice recorded. Other open branches: Baggage Transportation (public and receiving side), City Center road, pedestrian exit/Route 27, remaining restroom temptations, surviving exits, Chapter 8. 155 numbered review checkpoints (not graph count), six fatality concepts, five proposed collectibles. No graph, artwork, gameplay integration, main merge or deployment.


## Pneumatic Express — dispatch and journey continuation (07.156–07.161)

### 07.156 — Gross weight
From selected authorized destination, attendant requires gross weight before dispatch. Attendant: We will first need to establish the gross weight of the contents.
Choices:
- STEP ON SCALE → one-time weighing. Inventory count is flavor only (no modeled weight; all counts accepted, no confiscation; ranges subject to engine inventory-count feasibility):
  - 0: Traveling light! Excellent.
  - 1–3: A modest quantity of personal effects. Perfectly acceptable.
  - 4–7: I see you've accumulated a few souvenirs during your visit.
  - 8–12: Are you sending yourself or moving house?
  - 13+: Good heavens! Have you considered our commercial freight service?
  Proceed to 07.157.
- “WHAT DO YOU MEAN BY CONTENTS?” → attendant explains that contents include yourself and possessions; return to weighing choice, question once.
- “I'VE CHANGED MY MIND.” → return to terminal without dispatch.
Owner ruling: REMOVE “CAN'T YOU JUST ESTIMATE MY WEIGHT?” and its associated response entirely. Do not restore. No alternative weighing shortcut. 

### 07.157 — Handling classification
One label applied to capsule (not inventory); choice is mutually exclusive, fixed for journey. Attendant enquires whether you are particularly fragile. Options FRAGILE (+1 impact survival), URGENT (−1 acceleration/impact survival; intended priority routing), THIS WAY UP (orientation protection, define in later checkpoint), STANDARD (no modifier). Advance to loading. Priority and orientation outcomes still to be developed. No additional item, no fare.

### 07.158 — Secure contents
You climb inside the aluminum capsule. The attendant lowers the padded restraint, without checking its fit. Preparation before the lid closes:
- TIGHTEN RESTRAINT → guaranteed, +1 to upcoming impact survival; once. Prior restraint inspection is knowledge/flavor only, no automatic bonus.
- SECURE PERSONAL BELONGINGS (only if inventory count >0) → guaranteed; prevent loose-belongings obstruction in 07.161; no loss, once.
- “I'M READY.” → lid closes, committed to one journey; 07.159.
- “I'VE CHANGED MY MIND.” → release restraint and step out before dispatch; back to terminal.
No rolls for preparation; FRAGILE and tight restraint stack. Once dispatched, no cancellation or repeat journey. 

### 07.159 — Awaiting dispatch
The lid closes above you, leaving you in near darkness. A small amber indicator illuminates the interior of the capsule.
The attendant's voice comes through a small loudspeaker beside your head.
Dispatch Attendant: Destination confirmed. Please remain comfortable during transportation.
A mechanical clunk sounds beneath you.
Your journey will commence automatically when sufficient pressure becomes available.
You wait. Somewhere outside, a motor begins to hum. The amber indicator turns green.
Thank you for choosing Pneumatic Express.
The capsule suddenly accelerates.
Risk-marked action choices, mutually exclusive, all proceed into 07.160:
- BRACE YOURSELF → +1 impact survival.
- GRIP THE RESTRAINT → no additional modifier.
- REMAIN RELAXED → no additional modifier.
Carry earlier preparation/classification forward.

### 07.160 — Sudden acceleration
You are pressed into the padded seat as the capsule gathers speed.
A cheerful recorded message plays through the loudspeaker.
Automatic Announcement: You are now traveling considerably faster than conventional surface transportation. Please enjoy the time you are saving.
A metallic rumble grows louder. Without warning, the capsule changes direction.
Hidden d6 survival: effective roll >=4; FRAGILE +1, tightened restraint +1, brace yourself +1, URGENT -1; THIS WAY UP and STANDARD 0. Net -1: natural 5–6 (2/6, 33.3%); 0: 4–6 (3/6, 50%); +1: 3–6 (4/6, 66.7%); +2: 2–6 (5/6, 83.3%); +3: 1–6 (6/6, 100%). Careful preparation can guarantee survival of this check. One roll only, no retries.
Success: Your entire body jerks sideways against the restraint. For a moment, you are fairly certain you are traveling backward.
Automatic Announcement: Your delivery remains on schedule.
You sincerely hope the same can be said for your internal organs. → 07.161.
Failure: The capsule strikes the junction with a tremendous metallic bang. Everything goes black.
Automatic Announcement: Delivery interruption detected. We apologize for any inconvenience to the recipient.
F07 DAMAGED IN TRANSIT — Some contents may have shifted during transportation. Proposed future artwork: visibly dented capsule at a pneumatic receiving terminal, red DAMAGED GOODS indicator; protagonist's face not visible. Terminal fatality.

### 07.161 — Contents may have shifted (latest proposal for review)
Only if carrying at least one item and belongings not secured at 07.158. Otherwise bypass this incident.
Something lands beside your head. Several of your possessions have escaped from their usual places. One is now covering the ventilation openings.
The amber indicator begins flashing.
Automatic Announcement: An obstruction has been detected. Please ensure that the contents of your consignment do not interfere with the comfort of the contents of your consignment.
Choices:
- MOVE YOUR BELONGINGS → You gather your possessions and hold them against your chest. The amber light goes out. Automatic Announcement: Thank you for cooperating with yourself. Journey continues normally, no inventory loss.
- IGNORE THE WARNING → A second warning sounds. Automatic Announcement: Your consignment has been identified for inspection. Your delivery destination is subject to amendment. You feel the capsule change direction. Set diversion-for-inspection flag, distinct receiving facility to be resolved.
No dice or fatality; once only, no retry. Secured/no items route skips incident entirely. Both surviving outcomes advance into the next shared journey event, with destination/diversion state retained.

## Current continuation (supersedes preceding continuation)
07.156–07.160 reviewed and accepted by continuation; 07.161 latest proposal. Next: 07.162 — orientation/routing incident. Keep the remaining pneumatic sequence compact. Resolve THIS WAY UP orientation protection, URGENT priority routing, inspection diversion, destination-specific arrival, collection acknowledgement vs automatic return, and possible misdelivery to Central Parcel Office (not authorized passenger destination). Authorized destinations Residential Collection Point and Municipal Transportation Exchange are potential Chapter 7 exits, not yet approved Chapter 8 location. No direct home or bathroom relief. Outstanding: baggage public/receiving branches, City Center road, pedestrian exit and relocated Route 27, additional restroom temptations where appropriate, surviving chapter exits and Chapter 8 destination. Current review totals 161 checkpoints, seven fatality concepts, five proposed collectibles. Checkpoint is ledger, not playable graph. No artwork production, gameplay integration, main merge or deployment.


## Pneumatic Express — orientation, collection and delivery outcomes (07.162–07.168)

### 07.162 — This way up
The capsule slows as it enters a sorting mechanism. You hear a series of metallic clicks as the capsule gradually rotates. Your stomach informs you that you are now upside down.
Automatic Announcement: Your consignment is undergoing automatic orientation verification. Please refrain from adjusting your own orientation.
THIS WAY UP: The capsule rotates again until you are lying comfortably against the seat.
Automatic Announcement: Special handling requirements acknowledged. Correct orientation confirmed.
For once, something works exactly as advertised. The capsule resumes its journey. Arrival orientation upright.
All other classifications (FRAGILE, URGENT, STANDARD): The rotation stops. You remain suspended upside down by the padded restraint.
Automatic Announcement: No special orientation requirements detected. Your consignment is correctly positioned for onward transportation.
You would strongly disagree. The capsule resumes its journey. Arrival orientation upside down.
No choice/check; earlier mutually exclusive handling label determines status used in 07.164. Retain diversion state.

### 07.163 — Automatic sorting
The capsule comes to a halt. You hear several relays clicking in succession.
Automatic Announcement: Your consignment has reached the municipal distribution junction. Please stand by for automatic destination verification.
If inspection diversion (07.161 ignore warning): overrides any handling classification. Inspection requirement confirmed. Forwarding to Central Parcel Office. No verification choice.
Otherwise URGENT: Priority consignment detected. Destination verification waived. Capsule immediately accelerates toward originally chosen authorized destination. No routing check.
Otherwise: Destination label could not be verified. Default destination: Central Parcel Office.
You remember what the attendant said about the Central Parcel Office not being authorized to receive living contents.
Please state your intended destination clearly.
Choices:
- “RESIDENTIAL COLLECTION POINT!” [risk] or “MUNICIPAL TRANSPORTATION EXCHANGE!” [risk] → one shared hidden d6 recognition check, need natural 3–6 (4/6, 66.7%); natural 1–2 fails (2/6, 33.3%), no mods. Success: Destination confirmed. Thank you for clarifying your delivery requirements. Proceed toward requested destination, including changed destination if selected. Failure: Destination not recognized. Proceeding to default destination. Set Central Parcel Office destination.
- “I'M NOT A PARCEL!” → Unclassified contents detected. Forwarding to Central Parcel Office for identification.
- SAY NOTHING → No correction received. Proceeding to default destination.
All proceed 07.164 with actual destination. One attempt, no return to sorting choices. URGENT priority genuinely bypasses routing hazard in exchange for earlier impact survival penalty; inspection override retained. Central Parcel Office is unintended destination, not instant fatality.

### 07.164 — Awaiting collection
The capsule slows, rattles through a final section of tubing and settles into a receiving cradle. A bell rings somewhere outside.
Automatic Announcement: Delivery successfully completed. Please collect your consignment.
You wait for the lid to open. It doesn't. The small DELIVERY ACKNOWLEDGEMENT button illuminates.
Automatic Announcement: Uncollected deliveries will be returned to sender.
Choices:
- PRESS DELIVERY ACKNOWLEDGEMENT → upright automatic success, upside down hidden d6 need 4 (natural 4–6, 3/6, 50%). +1 if examined delivery acknowledgement button at 07.153 (natural 3–6, 4/6, 66.7%). Risk indicator only when rolled.
- USE SPOON — REACH THE BUTTON (upside down and park_teaspoon possessed) → hidden d6 need 3 (natural 3–6, 4/6, 66.7%), same +1 knowledge modifier if button examined (natural 2–6, 5/6, 83.3%); risk indicator; spoon retained.
- WAIT FOR SOMEONE TO OPEN THE CAPSULE → automatic return, no check.
Exactly one collection attempt total (not one per alternate method); no real-time timer. On success: The indicator turns green. Automatic Announcement: Recipient identification confirmed. Thank you for collecting yourself. The clamps disengage and the lid opens. You emerge at your assigned receiving terminal. Branch actual destination 07.166/167/168.
Failure or wait: Before you can do anything else, the capsule moves. Automatic Announcement: Collection period expired. Returning undelivered contents to sender. You hear a familiar mechanical hum. → 07.165. No rerolls or repeated journey hazards on return. Reconcile internal button acknowledgement and public external collection button from 07.154.

### 07.165 — Returned to sender
After another thoroughly unpleasant journey, the capsule comes to rest. You hear someone press a button outside. The lid opens. The dispatch attendant peers down at you.
Dispatch Attendant: Ah! You're back! Unfortunately, the intended recipient was unavailable to accept delivery.
You stare at him.
Choices:
- “I WAS THE INTENDED RECIPIENT.” → Yes, that's what makes it particularly unfortunate. We generally recommend arranging for someone to be available at the destination. Return remaining choices, once.
- “YOU SAID IT WOULD OPEN AUTOMATICALLY.” → And it has! [He gestures toward the open lid.] Return remaining choices, once.
- GET OUT OF THE CAPSULE → You release the restraint and climb unsteadily onto the platform. Dispatch Attendant: Thank you for demonstrating our complimentary return service! You leave the dispatch area feeling considerably less grateful than he seems to think you should be. Return to exhibition, other transportation choices remain. All possessions retained, no repeat pneumatic journey or rerolls.

### 07.166 — Residential Collection Point
You climb out of the capsule into a small municipal building lined with parcel lockers. Beyond the glass doors, you can see houses, parked cars and neatly trimmed hedges. Actual houses. Not demonstration houses.
Automatic Announcement: Welcome to your designated Residential Collection Point. We hope your contents have arrived in satisfactory condition.
You straighten your clothes. For the first time since entering the World of Transportation, you appear to have been transported somewhere useful.
- EXAMINE THE NEIGHBORHOOD MAP → A red YOU ARE HERE marker identifies your location. You recognize several nearby streets. You are not home, but you are considerably closer than you were before. At least you know which direction to walk. Once, return remaining choice.
- LEAVE THE COLLECTION POINT → You step outside into the residential neighborhood. You have had quite enough of the future's transportation solutions. Perhaps walking home isn't such a terrible idea after all. Potential surviving Chapter 7 exit, specific Chapter 8 location pending. No further hazard/charge/item.

### 07.167 — Municipal Transportation Exchange
You emerge from the capsule into a receiving room. Along one wall, several pneumatic tubes disappear into the ceiling. A small sign directs passengers toward the public entrance.
Automatic Announcement: Your delivery is complete. For onward travel, please consult one of our convenient transportation services.
You are becoming rather apprehensive about the word convenient.
- FOLLOW THE EXIT SIGN → You emerge onto the pavement in front of an imposing municipal building. Converge with 07.131A taxi arrival at shared exterior signage: MUNICIPAL TRANSPORTATION EXCHANGE / The connection that makes the difference! Beside the entrance, a familiar restroom symbol points inside. You haven't given up hope.
Adapt arrival-specific lead-in only; share actual exit narrative. Potential surviving chapter exit, interior and Chapter 8 location not approved/developed. No dice or items.

### 07.168 — Central Parcel Office (latest proposal for review)
You emerge into an enormous parcel sorting room. Conveyors carry cardboard boxes beneath mechanical sorting arms. A clerk approaches your capsule, holding a clipboard. He looks at you. Then he looks at his clipboard.
Parcel Clerk: Oh, dear. We aren't authorized to receive living contents. Are you the recipient or the consignment?
Choices:
- “BOTH.” → That would certainly simplify the paperwork. Sign here, please. [You sign for yourself.] He examines your signature, stamps the consignment record and points toward the public exit. Proceed to street outside parcel office, potential Chapter 7 exit; paperwork is not a collectible.
- “I'VE BEEN DELIVERED TO THE WRONG ADDRESS.” → Yes. That's generally how people end up here. [He studies his clipboard.] If nobody is expecting you, you're perfectly welcome to collect yourself. Return remaining choices, once.
- “PLEASE SEND ME BACK.” → Certainly. Undelivered goods are returned free of charge. You reluctantly climb back into the capsule. Return 07.165 without journey replays/hazards.
- SHOW STAFF PASS (if possessed) → Identification confirmed. [He compares your name with the delivery record.] I can release the consignment into your custody. You take custody of yourself and proceed toward the public exit. Staff pass retained; no roll.
Misdelivery can be a surviving exit or voluntary return; destination not locked Chapter 8. No additional fatality/item. No repeat dispatch.

## Current continuation (supersedes previous continuation)
07.162–07.167 reviewed via continuation; 07.168 latest proposal. Pneumatic Express now developed through all destination outcomes, pending owner review of latest proposal and later graph reconciliation. Next: 07.169 — Baggage Transportation (public entrance and receiving side, including 07.148 monorail escape). Keep remaining encounters short. Remaining ledger: baggage transportation, City Center road, pedestrian exit/relocated Route 27 bus stop, additional restroom temptations where appropriate, surviving chapter exit convergence and Chapter 8 destination. Estimated narrative remaining ~15–29 checkpoints after 07.168 (rough estimate, not graph size); current 168 review checkpoints, seven fatality concepts, five proposed collectibles. Potential exit sites Residential Collection Point, Municipal Transportation Exchange, Central Parcel Office; no Chapter 8 location finalized. No artwork, gameplay integration, main merge or deployment.


## Automatic Baggage Transportation (07.169–07.176)

Owner workflow adjustment at 07.173: explicitly requested all remaining baggage material in a single review batch to accelerate chapter completion. 07.169–07.172 accepted by continuation; 07.173–07.176 latest batch proposal, pending owner review. Pneumatic branch 07.168 accepted by continuation.

### 07.169 — Automatic Baggage Transportation
A series of conveyor belts carries brightly colored suitcases through an elaborate arrangement of rollers, mechanical arms and rotating platforms.
AUTOMATIC BAGGAGE TRANSPORTATION / Your belongings can be there before you are!
You watch a brown suitcase disappear through a rubber curtain. Moments later, an identical suitcase emerges from another opening. You aren't entirely certain it is the same suitcase.
Attendant beside baggage intake counter. Choices APPROACH BAGGAGE ATTENDANT → 07.170; EXAMINE BAGGAGE INTAKE → 07.171; INSPECT COLLECTION CAROUSEL → 07.172; LEAVE EXHIBITION → public promenade.
Alternative entry: 07.148 monorail machinery escape receiving-side FOLLOW CONVEYOR BELT → 07.173 sorting area directly. Other options in 07.148 unchanged.

### 07.170 — Baggage attendant
Baggage Attendant: Good afternoon! Where will your luggage be traveling today?
You look down at your belongings.
- “HOME.” → Excellent! Will you be traveling with your belongings or independently of them? Player: “I'D PREFER TO TRAVEL WITH THEM.” Attendant: Then I would recommend arranging transportation for yourself separately. Your belongings needn't be inconvenienced simply because you're having difficulty getting somewhere.
- “I'M NOT ACTUALLY CARRYING ANY LUGGAGE.” → if carrying inventory: Personal effects are generally considered baggage when accompanied by a person. Without the person, they become freight. If empty: Oh! Then everything appears to be in order.
- “CAN YOU TRANSPORT ME?” → Certainly not. Our equipment has been specifically designed for objects incapable of complaining about their treatment.
- “HOW DOES THIS WORK?” → Our automatic system identifies, sorts, transports and delivers your luggage without human intervention. Simply place an article on the intake conveyor and our equipment will determine its requirements. You look toward the conveyor. You wonder whether those requirements will correspond to your own.
- STEP AWAY → return 07.169. Inquiries one-time, return remaining choices. No inventory surrender.

### 07.171 — Automatic baggage intake
Waist-high conveyor into chrome sorter. Three indicators IDENTIFY — CLASSIFY — TRANSPORT. Small brown demonstration suitcase sits beside conveyor.
- PLACE DEMONSTRATION SUITCASE ON CONVEYOR → suitcase passes sensing apparatus, lights illuminate. Automatic Announcement: Baggage successfully identified. Destination information unavailable. Selecting most appropriate destination. Suitcase disappears; DELIVERY IN PROGRESS indicator; flag demo dispatched; no inventory.
- USE BROWN FEDORA (if carried) → machine examines hat. Automatic Announcement: Incomplete consignment detected. Associated head not present. Conveyor reverses and returns hat. You decide not to provide the missing component. Fedora retained.
- EXAMINE SORTING MACHINE → reinforced glass, arms sort by shape and size; one conveyor leads to collection carousel, another through OUTBOUND BAGGAGE opening. You wonder where that one goes.
- STEP AWAY → 07.169. Other interactions once, no dice/loss. Outbound belt connects to loading facilities.

### 07.172 — Baggage collection carousel
Circular conveyor carries assortment of suitcases of near identical appearance; loudspeaker announces baggage despite absence of arriving passengers.
Automatic Announcement: Please ensure that the baggage you collect is the baggage you intended to collect.
- COLLECT DEMONSTRATION SUITCASE (if previously dispatched, not yet collected) → recognize brown suitcase, lift off carousel, bell. Automatic Announcement: Please verify the contents of your baggage. Open suitcase: smaller brown suitcase. Open that: photograph of suitcase. Close everything and return to carousel. No item.
- EXAMINE UNCLAIMED BAGGAGE → NOTICE: UNCLAIMED BAGGAGE WILL BE TRANSPORTED TO THE LOST PROPERTY DEPARTMENT FOR SUBSEQUENT LOSS. You leave them alone. Once.
- FOLLOW BAGGAGE ENQUIRIES SIGN → around back of carousel, sorting/loading area 07.173, public entry variant.
- RETURN TO INTAKE AREA → 07.171; respect flags.

### 07.173 — Baggage sorting and loading department (batch proposal)
You enter a large industrial room filled with intersecting conveyor belts. One carries suitcases toward collection carousel. Another leads through automatic protective wrapping machine toward outbound loading platform. A pedestrian walkway runs alongside the machinery.
Choices:
- EXAMINE OUTBOUND DESTINATION INDICATOR → NEXT OUTBOUND BAGGAGE DELIVERY — MUNICIPAL TRANSPORTATION EXCHANGE. Apparently, the suitcases have somewhere to go. Once.
- FOLLOW PEDESTRIAN WALKWAY → safely 07.175, ordinary visitor access.
- CLIMB ONTO OUTBOUND CONVEYOR [risk] → 07.174 one-shot hazard.
- GO BACK → carousel 07.172 (public entry) or receiving department 07.148 (monorail entry); no return to ride.
Receiving and public variants converge here.

### 07.174 — Protective baggage wrapping (batch proposal)
The conveyor carries you toward a pair of enormous rotating drums.
Automatic Announcement: Irregularly shaped baggage detected. Preparing consignment for protective packaging.
The drums begin to rotate. You notice a maintenance platform alongside the conveyor.
Choices:
- JUMP ONTO MAINTENANCE PLATFORM [risk] → hidden d6 need 4, rolls 4–6 (50%).
- USE BOATHOOK — REACH PLATFORM RAILING [risk] (if present) → hidden d6 need 2, rolls 2–6 (83.3%), retained.
- REMAIN MOTIONLESS [risk] → deterministic fatality, no dice or survival.
One attempt total, no modifiers or repeats. Success: You scramble onto the maintenance platform as the conveyor carries on beneath you. Automatic Announcement: Consignment removed prior to packaging. You sincerely hope it doesn't come looking for you. Follow platform directly into restricted outbound loading area 07.175, bypass attendant checkpoint (board authorization flag).
Failure: The machine closes around you. Automatic Announcement: Preparing baggage for maximum storage efficiency. The conveyor continues moving.
F08 SEALED FOR YOUR PROTECTION — Baggage prepared for convenient transportation and storage. Future fatality art: tightly wrapped irregular package emerging onto conveyor; no face or graphic injury. No production now.

### 07.175 — Outbound loading platform (batch proposal)
Small motorized baggage vehicle beside loading platform, arms deposit suitcases onto flat cargo bed. Attendant checks manifest.
Loading Attendant: Please stand clear. This vehicle is scheduled to depart shortly.
- “WHERE IS THIS GOING?” → Municipal Transportation Exchange. You look at the vehicle. It certainly seems more dependable than some of your previous transportation options. Once, return remaining choices.
- “HOW DO I GET OUT OF HERE?” → Through the gate beside the loading yard. Follow the pedestrian signs. Safe route joining existing pedestrian exit/relocated Route 27 branch. Offer FOLLOW PEDESTRIAN SIGNS after inquiry.
- SHOW STAFF PASS (possession, not yet shown) → attendant examines pass. Oh! Personnel. You're welcome to accompany the consignment if you're responsible for its delivery. You find yourself acquiring responsibilities despite no longer being employed. Authorize boarding, pass retained, return remaining choices. No roll.
- CLIMB ABOARD BAGGAGE VEHICLE (checkpoint bypass via 07.174 successful escape OR staff pass authorization) → 07.176.
- RETURN TO EXHIBITION → public baggage area. No repeat conveyor hazard; retain flags.
If player previously visited authorized side, retain authorization. No requirement to board vehicle.

### 07.176 — Traveling with the luggage (batch proposal)
You settle yourself between two large suitcases. The baggage vehicle pulls away from the loading platform. You pass through a service gate, travel along a public road and eventually arrive at another municipal building. The vehicle stops. A loading mechanism begins transferring the suitcases. You climb down before it decides to transfer you as well.
Beyond the loading area, you recognize the sign (adapt if destination sign previously unknown): MUNICIPAL TRANSPORTATION EXCHANGE.
You have finally managed to travel as a piece of baggage without actually becoming one.
Converge with 07.131A/07.167 shared Exchange arrival as candidate surviving exit, no further checks, fare or losses. No repeat journey.

## Current continuation (supersedes preceding continuation)
07.169–07.172 accepted; 07.173–07.176 batch pending approval, proposed F08 (eight fatality concepts if accepted), five collectibles unchanged. Baggage route ledger: public demonstration and carousel → promenade; public walkway → safe pedestrian exit/Route 27 (ask attendant); staff pass or survived conveyor → outbound vehicle to Exchange or pedestrian exit; failed conveyor → F08; 07.148 monorail receiving route → sorting area with same options. No mandatory participation. Next after review: City Center road, pedestrian exit and relocated Route 27 bus stop, additional restroom opportunities where appropriate and surviving chapter exits/Chapter 8 location. Owner requested batch for remaining baggage to accelerate review; ask no extra confirmation beyond normal review; continuation scope follow owner preference. 176 numbered review checkpoints (not actual graph nodes). No artwork, gameplay, main merge or deployment.


## City Center road (07.177–07.179; reviewed by owner continuation)

Owner accepted 07.173–07.176 baggage batch by continuation. F08 included in reviewed fatalities. Continue remaining sections as complete review batches to accelerate narrative completion; no independent graph assembly before narrative approval.

### 07.177 — The road to the City Center
You follow the road away from the exhibition. In the distance, you can see the familiar outline of the city.
Sign: CITY CENTER / PUBLIC TRANSPORT ACCESS ONLY / Private automobile access has been discontinued for your convenience.
You don't have an automobile. This is the first transportation restriction today that appears to be in your favor.
Choices CONTINUE ALONG THE ROAD → 07.178; RETURN TO THE EXHIBITION → exterior; LOOK FOR PEDESTRIAN EXIT → 07.180.

### 07.178 — Municipal Traffic Control
You approach an automatic traffic barrier. A small speaker crackles into life.
Traffic Control: Good afternoon. Please remain in your vehicle while your access authorization is verified.
You look around.
- “I'M WALKING.” → Pedestrian transportation is not subject to motor vehicle restrictions. Please proceed through the pedestrian access point. Once, remaining choices.
- “I DON'T HAVE A VEHICLE.” → No vehicle detected. Congratulations on your compliance with municipal traffic restrictions. Once.
- EXAMINE THE PEDESTRIAN GATE → Beside the elaborate traffic barrier stands a perfectly ordinary pedestrian gate. You push it open. It works. You are almost disappointed. → 07.179.
- TURN BACK → exterior.

### 07.179 — The pedestrian footpath
Beyond the barrier, a narrow pavement follows the road toward the city. Signpost MUNICIPAL TRANSPORTATION EXCHANGE / MUNICIPAL BUS STOP — ROUTE 27.
You consider the state of your bladder. Walking isn't particularly appealing, but neither is another experimental transportation system.
- WALK TO THE TRANSPORTATION EXCHANGE → You walk. Nothing straps you into a seat, measures your weight, asks you to identify yourself or determines your destination on your behalf. Eventually, you arrive at the Municipal Transportation Exchange. You had forgotten that transportation could be so straightforward. Shared Exchange arrival.
- FOLLOW THE SIGN TO BUS STOP → 07.180 pedestrian exit/stop branch.
- RETURN TO THE EXHIBITION → exterior.
Safe optional bypass from opening, consistent with taxi's private automobile restriction. No checks, items, fatalities.

## Pedestrian exit and Route 27 (07.180–07.185; latest batch proposal for review)

### 07.180 — The pedestrian exit
All existing local pedestrian routes (exterior, 07.51 auto approach, taxi local destination and early disembark, baggage loading yard gate, 07.179 road footpath) converge with suitable entrance flavor. You arrive at a traditional bus stop pole beside the pavement. There is no shelter. A notice has been attached to the pole.
ROUTE 27 — TEMPORARY STOP RELOCATION / For improved passenger comfort, your existing bus shelter has been relocated to the Street Furniture of Tomorrow exhibition.
An arrow points toward a nearby pavilion.
- FOLLOW ARROW TO EXHIBITION → 07.181.
- EXAMINE RELOCATION NOTICE → directions to actual temporary stop beyond pavilion, unlock direct FOLLOW TEMPORARY STOP DIRECTIONS → 07.183.
- READ ROUTE 27 TIMETABLE (if possessed) → confirms relocation details; if already read, knowledge persists and direct stop choice available, don't require rereading. Preserve timetable text from opening (departures every 20 minutes, relocation, see notices at original stop); no calendar dates or simulated time. Direct route available without item by examining notice.
- WALK TO TRANSPORTATION EXCHANGE → safe 07.179 walking arrival route.
- RETURN TO TRANSPORTATION EXHIBITION → exterior/public exhibition access.
No mandatory street furniture participation.

### 07.181 — Street Furniture of Tomorrow
You enter a small outdoor exhibition featuring litter bins, benches, streetlights and public conveniences. Under an impressive new canopy stands a remarkably ordinary bus shelter. Its sign still reads ROUTE 27.
- SIT IN BUS SHELTER → You sit down. A bus passes the exhibition without stopping. You watch it disappear around the corner. Exhibition Attendant: Very comfortable, isn't it? The shelter has been quite popular since we relocated it. Once.
- “WHERE DOES THE BUS STOP?” → At the temporary stop, naturally. [He points toward the pavement beyond the pavilion.] We couldn't very well have buses driving through the exhibition. Once.
- INSPECT AUTOMATIC PUBLIC CONVENIENCE → 07.182.
- CONTINUE TO TEMPORARY BUS STOP → 07.183.
Previous optional inspection flags persist.

### 07.182 — The automatic public convenience
Compact, gleaming cubicle beside display. THE PUBLIC CONVENIENCE OF TOMORROW / Coming soon to public spaces everywhere!
You approach the door with renewed optimism.
- OPEN THE DOOR → The door opens smoothly. Inside, you discover an illuminated cutaway showing the plumbing and mechanical equipment that will eventually occupy the cubicle. There is no toilet. You close the door. Once.
- “IS THIS WORKING?” → Exhibition Attendant: The door is absolutely functional. The remaining components are currently in development. You consider which component you would have prioritized. Once.
- WALK AWAY → 07.181 remaining choices. No relief, fatality, item or roll; suppress redundant convenience revisit after completion.

### 07.183 — The temporary bus stop
A small pole stands beside the road. There is no bench, no shelter and no experimental equipment of any description. Handwritten sign TEMPORARY ROUTE 27 STOP.
You find its lack of sophistication immensely reassuring.
- WAIT FOR THE BUS → After a short wait, a municipal bus approaches and stops beside you. The doors open. An ordinary human driver looks down at you. Bus Driver: Getting on? → 07.184.
- READ THE TIMETABLE (if carried and not already read) → knowledge unchanged, no item consumption.
- WALK TO TRANSPORTATION EXCHANGE → same safe walking arrival route.
- RETURN TO EXHIBITION → return pedestrian/exhibition approach.
No clock simulation, reroll or repeated wait. Ordinary bus, not the demonstration automobile or mechanical taxi.

### 07.184 — A normal bus
- “DOES THIS GO TOWARD TOWN?” → Bus Driver: Stops at the Transportation Exchange. Plenty of connections from there. Once; return boarding choices.
- SHOW SINGLE-JOURNEY TICKET (if possessed) → That'll do. Board; consume ticket on actual departure only, not merely viewing/showing. No roll.
- “I DON'T HAVE ANY CHANGE.” → You can settle the fare at the Exchange. Go on, take a seat. Board without currency item, no debt/receipt collectible. Deferred fare is narrative, exact settlement continuity to reconcile with Exchange transition; no forced additional encounter.
- DECIDE TO WALK INSTEAD → safe pedestrian route to Exchange, no ticket consumption. No retry ride after boarding/departure.
Two boarding methods ticket or deferred fare; walking non-boarding alternative. Integrate with taxi ticket used flag and preserve one-time acquisition.

### 07.185 — Going somewhere
You take a seat. The doors close. The bus pulls away from the stop. There are no announcements about the future of transportation. Nobody weighs you. Nothing attempts to classify you. You watch real buildings pass the window.
Eventually, the driver calls out.
Bus Driver: Transportation Exchange!
The bus stops and you step onto the pavement.
You have successfully traveled somewhere using a bus. Somehow, this feels like the most remarkable demonstration of the entire exhibition.
Proceed shared Municipal Transportation Exchange arrival with bus-specific lead-in (07.131A, 07.167, 07.176, 07.179). No extra checks or inventory loss except ticket redemption if used.
No new collectibles or fatalities in exterior batch. Safe bus or walking routes available without experimental machines.

## Current continuation (supersedes preceding continuation)
City Center road 07.177–07.179 accepted by owner continuation. Pedestrian exit, Street Furniture and Route 27 07.180–07.185 latest batch awaiting owner review. All major transportation branches now narratively developed. Next is final surviving exits/Chapter 8 convergence decision and transition batch; do not silently choose Chapter 8 location or force identical arrival narratives. Proposed surviving sites: Municipal Transportation Exchange (taxi, pneumatic, baggage, walking, bus), Residential Collection Point (pneumatic), Central Parcel Office (pneumatic misdelivery). All need coherent transitions, no successful bathroom relief; preserve prior paper-form transition convention and reconcile deferred fares. 185 numbered review checkpoints, eight fatality concepts, five proposed collectibles. No complete playable graph yet, no art or gameplay integration, main merge or deployment. After final narrative approval reconcile earlier route ledger, inventory, dice, one-shot conditions and fatalities before assembling storyboard chapter/draft PR.


## Surviving chapter endings and proposed Chapter 8 convergence (07.186–07.189; final narrative batch for owner review)

Owner accepted pedestrian and Route 27 batch (07.180–07.185) by continuation. All major transportation branches developed. The following remains a proposal, not approval of Chapter 8 setting.

### 07.186 — Municipal Transportation Exchange
Shared arrival for automatic taxi to Exchange (07.131A), pneumatic delivery (07.167), baggage vehicle (07.176), City Center road pedestrian and other walking options (07.179/180/183/184), municipal bus (07.185). Preserve each preceding arrival-specific lead-in; do not duplicate entire shared scene or imply a different vehicle was used.
You stand before the Municipal Transportation Exchange. People emerge from the building and disappear into the surrounding streets. For the first time today, you seem to be surrounded by people who are actually going somewhere.
- FOLLOW THE RESTROOM SIGN → You follow the familiar symbol toward a set of doors. A notice has been attached to them. PUBLIC CONVENIENCES TEMPORARILY CLOSED / We are making your convenience more convenient. You stare at the notice. Of course you are. You return to entrance. One-time, no relief, no fatality.
- CONTINUE TOWARD THE RESIDENTIAL DISTRICT → You find a street sign pointing toward the part of town where you live. You follow it. → 07.189, proposed convergence.
Conditional fare continuity: taxi deferred fare billed to home at agreed 35¢ including surcharge; don't charge again, even if a local taxi journey earlier. If arriving via Route 27 deferred fare, a fare clerk records the charge against residential address before onward departure; no physical receipt/IOU or currency requirement, no actual address stored/displayed. No additional gate, roll or surcharge proposed. Ticket redeemed only at chosen actual departure.

### 07.187 — Residential Collection Point exit
From 07.166 successful delivery, use compatible exterior lead-in without duplicating previous prose.
You step outside into a quiet residential street. You recognize the surrounding area. You turn in the direction of home. For once, the next stage of your journey requires nothing more complicated than putting one foot in front of the other.
- WALK TOWARD HOME → 07.189.

### 07.188 — Central Parcel Office exit
From 07.168 successful self-collection (BOTH or SHOW staff pass), not voluntary return-to-sender.
You step outside the distribution building. Delivery vehicles pass through the loading yard. Across the road, a familiar street sign points toward the residential district. You decide that you would rather walk the remaining distance than risk being delivered anywhere else.
- FOLLOW THE SIGN TOWARD HOME → 07.189.

### 07.189 — Shared chapter ending
You begin to recognize the streets.
Somewhere beyond the next few blocks is your house.
Your furniture.
Your belongings.
Your toilet.
You have never thought of your own home as a particularly remarkable technological achievement.
Today, it seems like paradise.
You keep walking.
Transition using established paper-form chapter transition presentation (verify exact existing contract during graph assembly; no newly introduced inventory form). Keep route-specific origin and state flags, inventory and prior items carried forward. No direct arrival at house or bathroom relief.

## Chapter 8 setting — proposed, owner decision pending
Recommended working title THE NEIGHBORHOOD OF TOMORROW. Actual residential district surrounding protagonist's real home, not another exhibition or Chapter 1 demonstration house. Objective get into actual home; themes municipal improvements, automated residential services, neighborhood regulations, domestic security and ordinary inconveniences inflated by bureaucracy. Alternative civic administration/municipal services district before residential access. Do not treat recommendation as approved until owner confirms or continues accepting final batch; adapt 07.186–07.189 if owner chooses otherwise. Do not write Chapter 8 narrative or title lock independently.

## Current continuation (supersedes prior continuation)
189 numbered review checkpoints; all major transportation branches reviewed by owner continuation, final 07.186–07.189 and Chapter 8 setting pending owner review. Eight fatality concepts, five proposed new collectibles; no completed graph or validated node counts. Next: owner decision on final endings and Chapter 8 location; then reconcile opening/route connections, choice availability, persistent one-shot flags, dice/modifiers and reachability, inventory/consumption and collectible register, fatality consistency, Chapter 6 handoff and Chapter 8 transition, existing engine/storyboard schema and conventions before assembling draft Chapter 7 storyboard and preparing draft PR. No artwork production, gameplay integration, main merge or public deployment.

## Narrative freeze — owner continuation after final batch
The owner said "continue" after review of 07.186–07.189 and the recommended residential-neighborhood setting. Per the collaboration convention, the final batch is accepted and the location decision is settled: Chapter 8 starts in the protagonist's actual residential neighborhood, working title **The Neighborhood of Tomorrow**. No Chapter 8 story beyond this handoff is authorized here. 189 review checkpoints, eight fatality concepts, five new collectibles. The checkpoint remains the creative ledger, not the assembled graph. See CH7_RECONCILIATION.md for the implementation decisions and mechanics inventory. No artwork production, game integration, main merge or public deployment.

Assembly progress: reconciliation contract and mechanics QA complete; first unregistered source fragments implement checkpoints 07.151–07.189 (Pneumatic Express, Baggage Transportation, exterior, Route 27 and all endings). See CH7_RECONCILIATION.md. Remaining graph authoring 07.01–150, then full chapter QA/registration/draft PR; no partial chapter in manifest.

## Storyboard assembly complete — registered narrative review draft
All 189 approved review checkpoints are represented in the Chapter 7 graph at `story/chapters/chapter-07.draft.json`. The assembly source fragments, deterministic generator, source coverage map and audits are in `tools/storyboard/ch7-assembly/` and `docs/chapter-07/CH7_GRAPH_COVERAGE.json`. Generated chapter: 454 nodes, 892 choices (883 nonterminal cards and nine terminal restart cards), 33 item-action aliases, 50 individual hidden d6 checks including alias instances, eight fatal terminals and one shared surviving terminal reached via three actual arrival sites. No disconnected checkpoint/target. Registration remains storyboard-only: `development.notForGameplay: true`. Prior chapters, engine, production asset bytes and game integration records are unchanged.

Review audit: structural forward/reverse reachability across all 454 nodes, all 883 nonterminal cards and 33 item aliases state-witnessed through the assembled graph, 300 die-face instance tests, 33 targeted scenario tests / 488 steps / 31 rolled checks, plus the 25-family/36-method mechanics audit (356 count fixtures, 420 raw-roll expectations). Four incoming Chapter 6 route variants can each reach the shared living ending without any inventory. All five Chapter 7 acquisitions have a single genuine Chapter 7 walk-through with existing-item fixture. Prior-chapter joint acquisition of the initial synthetic rich inventory is not established by this chapter-local audit; no live game/browser integration is claimed. The review branch may contain deferred artwork demand records only, no produced or selected artwork.

Implementation decisions: prose expanded where the checkpoint contained summaries rather than a complete transcript; incidental dialogue/result nodes are distinct for state and choice handling. Taxi save-ticket returns to the specific preceding conversation; local/early trip and later Exchange trip each commit their own payment and share a single navigation incident. Emergency selector handle remains unavailable after an earlier attempt; no car or monorail repeat journey, no removed monorail repeat request, no exterior service door, no pneumatic estimate-weight choice. Deterministic risk cues in storyboard notes do not add fake dice or new engine fields. Chapter 8 remains unregistered; actual Chapter 6→7 and 7→8 gameplay handoffs/production artwork are deferred to later integration work.

## Consolidated storyboard review candidate
Owner requested bringing graph density in line with previous chapters. The prior 454-node count is the expanded authoring graph, not the current registered review draft. The compact graph has **181 nodes / 619 choice cards / 63 scene references** (formerly 454 / 892 / 76). All 189 approved checkpoints, 33 item aliases, 50 hidden d6 checks, eight fatalities, five collectibles and surviving routes remain. Folded response-only screens now use existing immediate choice/outcome result fields; approved source fragments are unmodified, and important travel/reveal/hazard beats remain independent. The path/effect/prose equivalence audit passes all 893 compact transition outcomes tested from reachable chapter-local witnesses; see CH7_RECONCILIATION.md and CH7_CONSOLIDATION_MAP.json. No artwork or gameplay integration, main merge, public deployment or Chapter 8 development.
