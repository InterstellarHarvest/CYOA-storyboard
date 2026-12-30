# Batch A · The Last Good Day and House of Tomorrow

Register b6640758b3063632992387cadffa5e2ba63e7549, coverage 26e91b08e5d70e5dde73183672d84f2600b8f944, inventory 3a64f4fb0bb9cefc0a67b4bf437a21ba919a9014. Editorial documentation only. Sources at cdc281f6ec6e58d0927509841bb89bc8958af78a. FR rows approved by Nate, queued for Claude. Nate approved ED001–ED006 exactly as recorded at dae22ee9 on 30 December 2026. Queued for Claude. Each replacement is limited to the quoted span or specified branch. Check generated text, Notes, keyboard and normal/accelerated presentation in both browsers after integration.

## FR08 · P2 · Prologue · Approved

`story/chapters/prologue-00.draft.json` → `nodes.street_expo`

Current

> You shift the cardboard box against your hip.

Replacement

> You shift the cardboard box against your hip. Something inside clicks.

Arrival prose. Give the sealed box an audible clue. Inspection changes inventory without replaying arrival. Check Notes and resume after unpacking, no new click on empty inspection. Keep both chute results.

## FR12 · P1 · Chapter 1 · Approved

`story/chapters/chapter-01.draft.json` → `nodes.orientation_storage`

Current

> A narrow hatch opens in the wall. A polite telescoping arm measures your pocket and removes the first object it considers untidy.
> 
> A drawer slides closed with a decisive click. The house calls this a convenience.

Replacement

> A polite telescoping arm measures your pocket, finds nothing it is authorized to put away, and withdraws.
> 
> A drawer slides closed with a decisive click. The house calls this a convenience.

Conditional prose. After entry effects, use replacement only without house_stored_any. Retain original if stored, including the hatch. Verify zero eligible objects with and without paperwork.

## FR13 · P2 · Chapter 1 · Approved

`story/chapters/chapter-01.draft.json` → `nodes.comfort_offer`

Current

> [{"desc":"The house has apparently decided that your possessions remain a source of domestic disorder. Behind your back, a small drawer closes."},"Are you feeling uncomfortable? Refreshments and relaxation are both available!"]

Replacement

> ["Are you uncomfortable?","We offer refreshments and the revolutionary Rest Assured chair. Comfort has never been more convenient!"]

Conditional selection only. Use existing ordinary offer after recovery or when nothing taken. Evaluate recovery first, then no storage, then refusal with actual storage, otherwise ordinary. Do not clear house_stored_any or repeat theft. Check drawer visibility, refusal with all four possible articles and acceptance.

## FR14 · P2 · Chapter 1 · Approved

`story/chapters/chapter-01.draft.json` → `nodes.foyer_attempt`

Current

> INTRODUCE YOUR NAMED LIVING PLANT AS THE NEW RESIDENT.

Replacement

> GIVE YOUR PLANT A NAME AND INTRODUCE IT AS THE NEW RESIDENT.

Action card. Only with desk_plant in hand, before or after dinner. Verify card fit, plant_named on introduction, loss only on handover and napkin callback.

## FR15 · P2 · Chapter 1 · Approved

`story/chapters/chapter-01.draft.json` → `nodes.service_breach`

Current

> You can see the service door at the end of the passage-and rows of occupancy records.

Replacement

> At the end of the passage you can see the service door and rows of occupancy records.

Prose. Repair broken join on both successful chair escapes. Preserve records and direct exit.

## ED001 · P2 · Prologue · Approved

`story/chapters/prologue-00.draft.json` → `nodes.personal_effects_handoff`

Current

> The lid is taped shut, although no one has bothered to tape your job back together.

Replacement

> The lid is taped shut.

All dismissal paths. Cut the narrator’s pun. The box already waiting with your name on it does the work. Preserve the separate paragraph before the street clue.

## ED002 · P2 · Prologue · Approved

`story/chapters/prologue-00.draft.json` → `nodes.expo_reception_handoff`

Current

> Behind it, a receptionist looks up as you approach.

Replacement

> Behind it sits a receptionist.

All property paths. Give the look up to reception_opening, where the squared cards are visible in all three variants. Keep the last line about directions.

## ED003 · P2 · Chapter 1 · Approved

`story/chapters/chapter-01.draft.json` → `nodes.badge_registration`

Current

> The door closes behind you. A wall intercom's recessed faceplate tilts toward you.

Replacement

> The door closes behind you.

All arrival paths. Let the door close on its own beat. Keep the moving grille and green indicator at welcome_home. Verify transition to dialogue.

## ED004 · P2 · Chapter 1 · Approved

`story/chapters/chapter-01.draft.json` → `nodes.dinner_arrival`

Current

> The house cheerfully discusses the day with the absent family. It addresses one chair as Martin and pauses for a reply that never comes.

Replacement

> The house inquires after the family, one empty chair at a time.

Second description run, every dinner entry. The existing line declares silence before the question and the player can answer. Keep the spoken question, spoken reply, empty settings and bedtime identity ruling. Check transcript order.

## ED005 · P2 · Chapter 1 · Approved

`story/chapters/chapter-01.draft.json` → `nodes.martin_bedroom`

Current

> FOLLOW THE SCRATCHED ARROW BEHIND THE WARDROBE.

Replacement

> FOLLOW THE ARROW ON THE MAP TO THE WARDROBE.

Action card. The map has the arrow. The scratches are behind the baseboard. Test both bedroom entries, hatch and front-door alternatives.

## ED006 · P2 · Chapter 1 · Approved

`story/chapters/chapter-01.draft.json` → `nodes.bathroom_fake_flush`

Current

> Neither do the sink or the shower.

Replacement

> Neither does the sink. Neither does the shower.

Mechanical copy with a rhythm choice. Fix agreement and let the discovery expand one fixture at a time. Verify both album and direct routes, line wrap and the following House announcement.

## Source review and regression

All 29 + 36 nodes read including conditional branches, results, objectives, Focus A, dialogue, choices and item text. Compiled text, objective, effects, SHOW, USE and choices matched canonical fields across A. Rules Tx.arrive applies effects before resolving text. B paragraph groups and A pages can require presentation-only CONTINUE. Do not infer actual rendered fit from source.

- Protect opening timing, three drone responses, three lock variants and double dispute priority at house_arrival. Morning to afternoon at reception is possible. Preserve the later afternoon response. No compulsory tag hint.
- The sealed box is lost at entry. Inspecting replaces it with the empty box plus four objects, filling six visible slots with a notice. Only the empty box goes down the chute on that path. Donation removes four without a ticket, full deposit gives a four-item ticket, retaining one gives a three-item ticket. Preserve the blank card when unopened. READ marks and inspection text in INVENTORY-A.json. SHOW notice at reception_opening and READ key then SHOW or speak at reception_directions. No separate case files defined in compiled files array.
- Drawer removes at most one loose possession. Leave it and the item stays unavailable. Recovery restores the exact object once. Preserve access by possession, including stapler and plant. Do not rely on retained_item. Keep the House lying about permission. Verify reopen, checkpoint and retry.
- Keep the first and post-dinner refusals distinct. Martin speaks only through the player. Keep the forty-year bedtime, unresolved escape and muffled count. Preserve the album as optional, all pages and its return question. Keep dry flush, crooked portrait, shortest plant route and five bureau_arrival variants.
- One fatality, exit_chair_fatal. Picked seam and permanent relief precede an explicit sit or decline. Failed house_chair_stapler (needs 4–6), failed house_chair_unarmed (needs 6) and accept_permanent_rest converge. Keep PERMANENTLY SATISFIED. and REST ASSURED — TREATMENT COMPLETE with the existing approved body and covered-chair art. The House reporting the absence of complaints pays off its concern for comfort. Verify popup controls and fit, retry and checkpoint in both browsers. No advance odds. The subsequent house_service_release_mishap succeeds on 3–6 and both outcomes survive.
- Local Node rules traversal of compiled opening chapters, using placeholder portrait metadata and merging equivalent exploration states. Seeds 1–8 reached 64 nodes and four entry variants. Seed 10 added exit_service_registered and the equipment arrival. All 65 nodes reached across runs. No browser, art, save restoration, exhaustive state combination or layout claim.

## Continuation

 Next B reviews 99 Biology Park nodes and 34 active Pavilion nodes including FR16–20. Use REGISTER.md for authority, COVERAGE.csv for status and INVENTORY-A.json for continuity. Keep FR11 open, FR21 hidden and FR74 exact. F still owes full semantic inventory and fatality comparison, approved change manifest, verification checklist and Claude prompt.
