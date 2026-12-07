# Chapter 6 — At Your Service
## Narrative architecture v03 (2026-12-05)

Owner continuity correction: the public toilets remain usable, with their own independent pipes. The big dishwasher repeatedly draws too much water/pressure for the automatic handwashing station. Mandatory post-use handwashing, not toilet malfunction, closes the bathroom until resolved. No workaround allows successful relief.

Owner scope correction: remove the commercial kitchen, staff restroom, and private dining room, including their dependent story beats, checks, characters and art demands. The public-facing demonstration kitchen remains a distinct exhibition set piece; do not reintroduce the removed spaces under other names.

Owner approved Concept A: International Exhibition of Food and Automatic Catering. Working title At Your Service; final title approval not separately assumed. This is a development document, not a registered playable chapter. No changes to Chapters 0–5 or game projection. Base storyboard main 290721f4de57695a0f134e3aba63b3becfd98f8e; coordinated Chapter 5 title PRs #89/#38 are independent.

## Dramatic contract
The World's Largest Cafeteria promises EVERY HUMAN APPETITE SATISFIED. The player needs a toilet, not lunch. The public-facing operation starts pleasant and ordinary; machinery becomes progressively less accommodating. Staff can be genuinely kind. Humor is physical and conversational, not primarily form-filling. Nobody obtains bathroom relief. Second person, present tense; dialogue NPC unquoted, player spoken cards quoted in UI, actions red. No forced inventory clearing. Six visible slots, scrolling. Hidden d6 only for meaningful risks; no numeric roll shown. Fatal artwork never shows the player's face.

## Arrivals
Read ch5_exit_route and, only for service_road, ch5_exit_approach. Preserve all state. No writes or items on arrival. Do not alter prior BEGIN AGAIN choices.
- service_pedestrian_gate: You briefly consider going back to congratulate whoever installed that perfectly ordinary gate. You decide against it.
- dispatch_gate: The trolley turns into a delivery yard. You continue along the footway.
- canal_towpath: Stone steps lead up between buildings; plates clatter overhead.
- service_road/walked: Walking continues to strike you as a remarkably effective means of transportation.
- service_road/launched: You brush yourself off. There is a small stone in your shoe. Under the circumstances, you are delighted that it is only in your shoe.
- Fallback for direct storyboard review: neutral approach, no invented past events.

## Geography and route architecture
Exterior plaza joins a public cafeteria, exhibition promenade, and delivery/service entrance. Public dining area connects to rear restroom passage, table service restaurant, and exhibition. Exhibition connects to the public demonstration kitchen and backstage passage. The delivery entrance connects to the dish-return area, industrial scullery and distribution court. The scullery also connects to the banquet hall. Banquet hall and loading bays connect public and service routes later. Do not require every visitor to see every zone. Do not offer an early terminal exit; exterior backtracking stays in the chapter.

| Beat family | Location and objective | Branch/return consequence |
|---|---|---|
| 01 Arrival | See restroom on sign at cafeteria facade | Public, exterior inspection, or delivery entrance |
| 02 Tray | Tray follows visitor on trolley; supervisor intervenes | Accept tray, refuse, return tray, or ask for directions; distinct tray-service states |
| 03 Public W.C. | Real restroom, short line visibly progressing | Mandatory handwasher loses pressure; working toilets closed by hygiene rule; no relief; dish-return and exhibit alternatives |
| 04 Dining | Replenishing plate and trapped diner | Help by stopping replenishment, distract service, or bypass; diner gives useful directions if helped |
| 05 Beverage | Free samples; representative genuinely misreads urgency | Decline, accept without drinking, or redirect sample delivery; don't force ingestion |
| 06 Food expo | Concentrated expandable food and demonstration of nutrition without waste | Look/ask/test; warned expansion risk, alternate backstage route |
| 07 Demonstration kitchen | Public food exhibit with a cooking demonstration | Watch, question the presenter, or continue backstage; no mandatory earlier item. Distinct from the removed commercial kitchen. |
| 08 Dish return | Used trays and dishes enter the scullery | Follow a public return lane or the service passage; optional staff-pass recognition, never mandatory |
| 09 Scullery | Dish return and industrial washing lines | Visible cycle, bypass on service walkway, timing check or item-assisted route |
| 10 Banquet | Huge hall setting a meal for an event with no guests; public and service paths intersect | Resolve serving cycle, divert trays, or take perimeter route |
| 12 Dispatch | Food parcels and delivery loading yard | Reach alternate public walkway, staff passage, exhibit-side exit, or dispatch road based on actual route |

Public route: 01–02–03–04–10–late exit; can cross to beverage or dish return. Exhibition route: 01–05–06–07–10 or backstage–late exit. Service route: 01–08–09–12, with links through banquet hall. These are architecture families, not canonical node IDs. The big dishwasher draws pressure from the automatic handwasher, not the independently supplied toilets. The hygiene rule closes the restroom until the handwasher works; the player may investigate the cause. Revisits do not replay the queue or imply the toilets are broken. Any later repair requires an authored consequence that preserves the no-relief rule. No narrative implies the character cannot simply abandon any optional meal. A failed restroom opportunity provides a new lead or useful observation rather than another queue. Exact timing and mechanical causality must be authored before integration.

## Principal NPCs
- Catering Supervisor: polite, earnest, hates waste, sincerely believes following a visitor with lunch is excellent service. May become ally when asked to stop a specific malfunction.
- Beverage Representative: aggressive generosity, measures success in samples distributed, not whether consumed. Can be redirected.
- Diner: understated, exhausted by automatic refills, wants to leave; not another security official. Optional help changes later directions.
- Additional staff only if individual role earns a scene. Prefer announcements over new portraits.

## Proposed state ledger (new names provisional)
| Flag | Values / source | Later read |
|---|---|---|
| ch6_tray_status | absent/default, accepted, following, returned, diverted | supervisor and serving arms; no duplicate tray rewards |
| ch6_public_wc_seen | true once player sees actual line | contextual directions only |
| ch6_water_fault_known | true on explanation or working-toilet/failed-handwasher demonstration | scullery and return dialogue; not a restore switch |
| ch6_diner_helped | true once replenishment stopped | optional directions, one-time payoff |
| ch6_sample_status | refused, accepted, redirected | beverage callbacks; no forced drinking |
| ch6_service_access | public_return, staff_pass, service_entry | recognition only, not global permission |
| ch6_serving_diverted | true once actual serving line diverted | banquet route consequences |
| ch6_exit_route | public_walkway, exhibition_side, staff_passage, dispatch_road | one terminal write, preserve all older flags |
Use real canonical conditional/effect syntax. Keep state only if later read. Track item consumption once, preserve prior conditions, never assume optional credentials. Arrival flags are read-only. No Chapter 7 destination specified.

## Candidate item uses
Canon IDs verified in prior intake: red_stapler (optional jam or reach, if used as a consumable clearly telegraph loss; otherwise retrieve it), rubber_band_ball (redirect shape scanner, recover or explicit loss), pavilion_temporary_staff_pass (optional staff recognition), acting_director_badge (vegetable argument, not magic access), park_teaspoon (recessed catch), effects_box_empty (takeaway tray diversion), timing_clicker (+1 explicit timing variant). No item mandatory; do not contradict earlier placement, sacrifice or property return. New pickup candidates: grease pencil or numbered meal token only if meaningful later, no duplicate rewards.

## Candidate checks and deaths (not quotas)
- Serving floor maneuver: visible cycle, ordinary safe route available; failure nonfatal meal collision.
- Concentrated meal demonstration: inspect visible warning; optional unsafe test, fatal SERVES ONE if fully engulfed by expanding sample (fictional exhibit device; do not imply normal food does this).
- Scullery timing: risky crossing, +1 with timing_clicker; fatal NOT DISHWASHER SAFE if caught, safe service walkway alternative.
- Packaging line: optional dangerous shortcut; fatal MAY CONTAIN TRACES OF VISITOR if packaging mechanism catches player.
- Cold storage and banquet checks only if distinct and needed; do not pad death count.
Each check has explicit pass/fail destinations and visible risk marker per actual schema. No die on ordinary speech or trivial movement. Fatal titles and popup prose to be drafted with cause established before commitment.

## Nonfatal exits
Late, distinct exits: public walkway via banquet/public dining, exhibition-side exit via demonstration backstage, staff passage via scullery, dispatch road via delivery yard. The player continues seeking a bathroom. No new destination canon. Ensure itemless baseline reaches at least one survivor on each major route without requiring all zones.

## Opening prose draft (not JSON, labels illustrative)
### ch6_arrival
Conditional first passage above, then:
The smell reaches you before the building does.

Roast chicken. Fresh bread. Coffee.

You round the corner.

An enormous cream-colored building stretches across the next courtyard. Above its entrance, several revolving letters announce:

THE WORLD'S LARGEST CAFETERIA

Beneath them, in considerably smaller lettering:

AN INTERNATIONAL EXHIBITION OF FOOD AND AUTOMATIC CATERING

A freestanding sign lists the available facilities.

BREAKFAST · LUNCHEON · DINNER

REFRESHMENTS · LIGHT SNACKS

PUBLIC RESTROOMS

You stop reading.

Actions: ENTER THE CAFETERIA. / LOOK FOR AN EXTERIOR RESTROOM ENTRANCE. / EXAMINE THE DELIVERY ENTRANCE.

### ch6_cafeteria_tray
The doors open.

A stainless-steel tray slides out of a slot beside you.

You step around it.

A second tray appears.

You step around that one, too.

A small bell rings.

Recorded announcement: PLEASE TAKE A TRAY.

You look beyond the serving counters.

At the far end of the cafeteria, above a short passage, is a familiar little symbol.

Actions: TAKE A TRAY. / WALK TOWARD THE RESTROOM. / PUSH THE TRAY BACK INTO THE SLOT.

### ch6_tray_follow
You walk past the entrance counter.

Behind you, a small wheeled trolley emerges from beneath the tray dispenser.

It catches up.

You walk a little faster.

So does the trolley.

A mechanical arm places a bread roll on the tray.

Another arm adds a pat of butter.

By the time you reach the middle of the cafeteria, you have acquired a bowl of soup.

A woman in a pale green uniform steps into your path.

CONTINUE.

### ch6_supervisor
Catering Supervisor:
Excuse me! You appear to have forgotten your lunch.

Spoken: "I DON'T WANT LUNCH." / "I JUST NEED TO USE THE BATHROOM." / "THAT ISN'T MY SOUP."

Bathroom response:
Of course. Straight through, just past the desserts.

Wonderful.

I'll have your lunch brought over.

Spoken: "PLEASE DON'T." / Action: HEAD FOR THE RESTROOM.

### ch6_public_wc_line
There it is.

A door. A little brass handle. A perfectly conventional sign.

A man steps out, drying his hands on his trousers.

You join the line. There are only two people ahead of you.

For the first time today, you find yourself approving of a queue.

Somewhere behind the serving counters, a pipe knocks.

Then it knocks again.

From inside the restroom comes a short mechanical whine, followed by a bell.

Recorded announcement: INSUFFICIENT WATER PRESSURE. HANDWASHING SUSPENDED.

An attendant emerges from the restroom. He looks over at the dish-return belt.

Oh, not again.

He puts a folding CLOSED sign across the doorway.

The two people ahead of you leave.

You are now first in line.

Actions: ASK WHAT HAPPENED. / SAY YOU DON'T NEED TO WASH YOUR HANDS. / LOOK INSIDE THE RESTROOM. / FOLLOW THE WAITER TOWARD THE DISH RETURN.

See BATCH_02_PUBLIC_RESTROOM.md and the Chapter 6 story JSON for the full authored branches and owner correction.

## Art-demand outline (no images generated)
Reuse scene backgrounds: exterior, public cafeteria, restroom passage, refill restaurant, beverage hall, food demonstration, public demonstration kitchen, backstage passage, dish return, scullery, banquet hall, dispatch yard. Candidate focus: sign, tray slot, replenishment lever, sample warning, dishwasher cycle, delivery label. Three principal portraits; only additional roles where dialogue earns it. State variants only when physical changes matter. Fatal artwork separate, no face shown. Dimensions follow established contract. Final register only after narrative lock.

## QA and integration gates
Full authoring before manifest registration. Use chapter-06.draft.json, stable IDs, development.notForGameplay true; check exact schema and sync filtering before any integration. Keep draft isolated from game. Audit all five arrivals and direct review fallback, all paths with/without optional items, all checks, no repeat rewards, no unintended terminal or unreachable node, no successful relief, no forced earlier state loss. Review actual tool suites and run them before reporting results. Draft PR only once complete chapter ready; no merge/deployment without owner approval.


## Batch 07 authored pressure-fault consequence
Handwasher priority genuinely restores normal pressure and pauses the big dishwasher. The automatic auxiliary service redirects dirty crockery to the restored handwashing station; the public restroom becomes a temporary auxiliary dishwashing area closed to the public. Toilets remain independently supplied. No repeat fault or successful relief. See BATCH_07_NOT_DISHWASHER_SAFE.md for implementation and state rules.
