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

## Outstanding branches / next creative checkpoint
1. 07.04 passenger transportation signs: establish moving sidewalk/automobile/monorail/taxi/express connections in small steps.
2. Exterior CITY CENTER road branch.
3. Exterior pedestrian exit branch, including relocated Route 27 stop.
4. Restroom temptation, fatalities, surviving departures (no relief; Chapter 8 destination undecided).
5. Revisit ticket/timetable uses and any new connections as developed.
6. Eventually register storyboard-only chapter, art demands, validate all routes and checks, open draft PR; no merge or deployment without owner authorization.

This checkpoint is intentionally not a playable graph. No complete chapter authored; no engine, artwork, manifest or existing chapter files changed.
