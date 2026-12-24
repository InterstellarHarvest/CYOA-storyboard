# Chapter 8 — There Goes the Neighborhood (working title): narrative checkpoint
Owner: Nate. Date: 2026-12-24. Review branch: `narrative/ch08-neighborhood-review-20261224`.
Base storyboard main: `b9d4a8e65bf99a760166d7c3a1d592c4b3588c5f`. Verified game main: `b7a1d00fbff8f4d27a8871b54aa9adb609c08916`.

## Owner-approved direction
- 2026-12-24: Chapter 8 is the penultimate chapter, in the player's actual residential neighborhood. Chapter 9 is the final chapter, centered on the player's actual home.
- The player wants to get home. Chapter 8 should feel like the practical reality of the promised future, not another exhibition.
- The house and successful toilet use are not reached at the opening of Chapter 8. Preserve the unresolved bathroom gag. Proposed Chapter 8 ending: arrival at the player's own front door; Chapter 9 begins there. Exact ending, title, and narrative mechanisms remain proposals.
- Narrative only: no artwork generation, engine modifications, game activation, merge or deployment.
- Collaborate incident by incident, continuing between major owner decisions. Never label a proposal as approved.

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
2. Nearby neighbor(s) and homes: an ordinary social encounter; private technology and neighborhood regulations intrude. Optional shortcut, help, or conversation rather than mandatory NPC dialogue.
3. Local shops and everyday services: not demo booths. Opportunity for a brief personal-stakes thread reflecting dismissal or changed account status, if the player encounters it.
4. A residential service disruption affects the last block; several sensible ways to get past it without mandatory inventory or dice. Concrete, distinct dilemmas instead of repeated permission desks.
5. Final surviving routes reach the front of the actual home. Reserve entry/interior, resolution of the day's story and any final toilet payoff for Chapter 9. Endpoint remains provisional.

## Draft review 08.01–08.07
All text/choices below are proposed for collaborative review, not registered JSON. Editorial boundaries are not runtime endings. Dialogue speech is unquoted; player-spoken choice text is quoted. Narration is second-person present. IDs are reserved proposals, not registered nodes. Artwork needs are in CH8_NARRATIVE_PRODUCTION_REGISTER.md.

### 08.01 — Familiar pavement (`ch8_arrival`)
Mode: Narrative B. Objective: GET HOME.
Scene: `neighborhood/residential_street` (proposed; Chapter 7 street is a visual continuity reference, not yet an approved Ch8 reuse).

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

Your pavement ends at a shallow trench. There is a pedestrian crossing behind you. Beside the works, a familiar neighbor's garden gate stands ajar. A municipal worker sits beside the machine.

Choices:
- **SPEAK TO THE MUNICIPAL WORKER.** → 08.03
- **EXAMINE THE PAVEMENT RECONDITIONER.** → 08.04
- **GO BACK TO THE CROSSING.** → 08.05 (safe)
- **APPROACH THE NEIGHBOR'S GATE.** → 08.06 (optional neighbor route)

### 08.03 — Municipal worker (`ch8_pavement_worker`)
Mode: Dialogue, human municipal worker portrait (proposed).

Good evening. Mind the edge.

[You look at the stack of immaculate paving slabs.]

They're coming up beautifully, aren't they?

Choices:
- **"WHEN ARE YOU PUTTING THEM BACK?"** → 08.03a
- **"HOW AM I SUPPOSED TO GET PAST?"** → 08.03b
- **LEAVE HIM TO HIS WORK.** → 08.02

08.03a response (dialogue):
Oh, we only take them up. The replacement crew puts them back.

[He looks at his clipboard.]

We have to finish before they can start.

Return to 08.03 inquiry choices (one-shot response recommended; allow leaving).
08.03b response (dialogue):
There's a crossing just behind you. Or you could ask next door if they'll let you through the garden.

[He gestures towards the little gate.]

Sorry about the inconvenience.

Choices: GO BACK TO THE CROSSING → 08.05; APPROACH THE NEIGHBOR'S GATE → 08.06; LEAVE HIM TO HIS WORK → 08.02.
No mandatory identification; no invented access rules. No check.

### 08.04 — Reconditioner (`ch8_pavement_machine`)
Mode: Focus A (proposed 564×278 opaque; verify current engine contract at art handoff).
Scene: `neighborhood/pavement_works`; Focus: `ch8_pavement_reconditioner`.

The machine's little metal teeth lift each slab onto a conveyor. A brush passes over it. Water spurts from two nozzles.

The clean slab rolls out onto the truck.

Three brass panels identify the stages.

REMOVE.
CLEAN.
STACK.

There is no fourth stage.

Choices: STEP BACK → 08.02; GO BACK TO THE CROSSING → 08.05; APPROACH THE NEIGHBOR'S GATE → 08.06.

Inspection is optional environmental payoff and gives the same practical route options. No mandatory tool puzzle or automatic accident. More substantial hazards will occur later.

### 08.05 — A perfectly ordinary crossing (`ch8_crossing`)
Mode: Narrative B. Scene: `neighborhood/pedestrian_crossing`.

You walk back to the crossing, wait for the signal, and cross the street.

Nothing unusual happens.

You find this rather encouraging.

On the other side, you turn toward the shops.

**CONTINUE TOWARD THE SHOPS.** → pending 08.07 neighborhood shops approach (safe route).

### 08.06 — Familiar neighbor (`ch8_neighbor_gate`)
Mode: Dialogue, human neighbor portrait (proposed). Scene: `neighborhood/neighbor_garden`.

Oh, hello! Mind your step. They've taken the pavement away again.

[She sets down a little watering can.]

You look as though you've had a day.

Choices for next development:
- **"CAN I CUT THROUGH YOUR GARDEN?"**
- **"I'VE LOST MY JOB."**
- **"HAVE YOU GOT A BATHROOM I COULD USE?"** (optional; consider whether player would rather just go home, no actual use).
- **"NEVER MIND. I'LL GO AROUND."** → 08.05.
Neighbor knows player as a neighbor, not by a newly invented name, family identity or job details. Help/conversation route should be optional and converge toward shops; don't force intimate biography. Exact responses and garden incident follow owner review.

### 08.07 — Shops approach (pending)
Convergence target only; no authored node. Continue neighborhood exploration after resolving 08.06.

## Open decisions and continuation
- Working title, exact layout, neighbor name, neighborhood regulatory systems and home-front ending subject to owner review.
- Next: resolve 08.06 conversation/shortcut, then local shops and residential services in sensible review batches. Consider a practical optional SHOW of prior dismissal paperwork or optional USE of an ordinary tool; do not require a particular item.
- Track fatalities only when narratively earned; no arbitrary fatality count and none in the opening. All surviving branches advance; hidden d6 only for risky attempts, with explicit pass/fail and persistent attempt flags when appropriate.
- When enough incidents are accepted, assemble review JSON and test routes, flags and canonical sync. Until then, checkpoint text is the review draft, not an active chapter; no manifest changes.
