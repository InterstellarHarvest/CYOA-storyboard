# Chapter 9 — Narrative production register

Working title: Home, Sweet Home (proposal). Status: initial creative direction / 09.01–09.02 opening pending owner feedback. No approved Chapter 9 graph or ending. Branch `narrative/ch09-finale-review-20261228` from verified storyboard main.

| Scope | Concept | Status |
| --- | --- | --- |
| 09.01–09.02 | Actual front door, ordinary entry | Proposed in checkpoint; direct E03 closed exterior reuse; no item or roll |
| Hall | Domestic arrival and notice already delivered | Candidate; no occupant identity, no identity gate |
| Living room | Familiar belongings, employment/household status | Candidate |
| Kitchen | Everyday food and account/utility problem | Candidate |
| Utility cupboard | Manual remedies and safe no-item alternate | Candidate |
| Bathroom | Ordinary toilet, last obstacle from household services | Candidate |
| Resolution | Success vs unexplained completion/denial vs ellipsis vs surviving frustration | Owner decision required; not finalized |
| Fatalities | Clothes press, utility pressure test, alternate space-saving furniture | Candidate only; choose distinct justified optional incidents, no quota |

## Continuity / state
All held inventory, marks and inherited flags preserved on entry, no effects. Initial audit: CH9_CONTINUITY_AUDIT.md. No current inventory count inferred from stale Ch7 tally. Do not claim old Chapter 3 items are actually obtainable in active reboot or player currently has anything. No actual household role, occupant or family determined. Ch8 forwarding is request only; never duplicate, restore, or invent delivery using the request flag. Check actual possession and explicit item marks in drafted interactions. Every optional USE/SHOW requires an independent zero-item, zero-roll surviving completion route. Track consumption, retention and shared attempts across cards and USE/SHOW.

## Visual / scope
Reuse existing approved E03 `neighborhood/own_front_door` exactly; no new art generated or selected. Potential four to five interior main scenes, limited focus close-ups only where a useful device/mechanism is visible, state variants only when necessary; no NPC portrait commissioned. Current size contracts in docs/105 and Ch8 handoff. No death imagery or popup copy approved. No canonical chapter graph, manifest, catalog, earlier chapter, engine, activation or deployment changes in this initial planning checkpoint.

## Validation
Both repository heads confirmed at handoff and current report content hash prefix matches. Required handoff files read (fallback CH8_ARTWORK_PMO_HANDOFF.md in chapter directory). Chapter 7 large graph reconstructed from line ranges and parsed; parent chapter JSONs parsed. A proposal only: graph/QA validation will begin with first coherent authored batch. Keep actual graph synchronized with approved decisions, never finalize terminal/merge/deploy before Nate authorizes.

## First editable batch — 2026-12-28
- Nate OK'd proposed ordinary entry and chapter structure; exact opening authored, pending continued review. Hall/notice proposed, not separately approved. 09.01–09.04 (`story/chapters/chapter-09.draft.json`), five nodes, six choice cards, no fatal/check/item changes, one read-only flag `ch9_hall_notice_read`. Doorstep reuses E03; candidate `home/entrance_hall` reused for interior/threshold, no catalog registration or artwork. Read notice or bypass; both reach the temporary editorial boundary at bathroom door, not the finale. Contract and structural target audit pass. No manifest registration, earlier chapter link or runtime changes. Next: bathroom approach, establish concrete reason to investigate utility services, and design safe no-item route before drafting optional incidents.

## 2026-12-29 — welcome bath draft

| Beat | Draft and dependencies |
| --- | --- |
| 09.04–05a | Open door, wet bathroom, optional lid. New proposed home/bathroom scene. |
| 09.06–06a | Examine taps and pull plug. Actual park_boathook via card or USE saves soaking sleeve, retained. ch9_hook_used and ch9_plug_tried. |
| 09.07–07a | home/utility_cupboard, optional roll sets ch9_roll_read. Conditional ch8_arrival_record_seen and ch9_hall_notice_read. |
| 09.08–08a | home/service_clock Focus A. ch9_finished_tried closes FINISHED. Free refusal always available. |
| 09.09–09a | ch9_bath_route wet or personal for free, manual consumes one held ch8_local_service_token on confirmation and sets ch9_token_spent. Cancel preserves inventory and allows reconsideration. Both card and USE supported. |
| 09.10 | ch9_bath_stopped, temporary review stop ch9_drain. No fatality or dice warranted by these household controls. Later voluntary hazards remain open. |

16 nodes, 27 cards including temporary restart, two USE entries. Targeted graph traversal with four starting inventories covered 540 distinct node/state combinations including 200 terminal combinations, all nodes and three outcomes. Checked contract fields, item IDs, boathook retention and token consumption. No runtime or browser QA. No artwork registered.

## 2026-12-29 — pneumatic post draft

| Beat | Draft and dependencies |
| --- | --- |
| 09.11–12 | Drained wet-floor bathroom and Exposition document capsule. Proposed main view variant and Focus home/property_capsule. Timing clicker retained; ch9_capsule_timed one-shot. |
| 09.12a / 09-F01 | Voluntary reach after warning. Hidden d6 need 4, +1 timing, ch9_capsule_attempted. Pass clears cylinder; fail proposed SIGNED FOR popup, no protagonist face/gore. |
| 09.13–13a | Same service clock and utility cupboard, separate post indicator focus home/service_clock_post only if visually needed. Free redirect to household parcel hatch or return document; ch9_capsule_route and ch9_capsule_cleared. No need for extra action art. |
| 09.14–15 | Optional document reading and SHOW actual valid forwarded property claim. Eligibility based on original deposit and forwarding, prior Ch5 resolution, actual ticket. Explicit accept/keep. On redemption only, take ticket, clear folded-ticket hat state if applicable, set ch9_home_claim_resolved; d6 need 3. No fatal claim outcome. |
| 09.16a/b | Intact or broken delivery through ordinary parcel hatch. Shared exact inventory rules as Ch5, exclude retained and any actually held original; one grant only. Broken bits if not currently held, or leave. ch9_home_parcel_result, ch9_home_parcel_collected. |
| 09.17–18 | All surviving routes converge at familiar bathroom door. Editorial stop, not game ending. |

28 nodes, 47 cards including temporary/fatal restart cards, 4 USE/SHOW mappings, two new hidden d6 checks, one proposed death popup. Targeted simulation checked 16 starting scenarios, 17,010 reachable node/state combinations and 4,736 terminal state combinations (including 656 optional fatal states), with both check branches. All nodes/targets/contract fields/item refs valid, unique check IDs; every reachable state has a path to a terminal, every starting scenario a surviving route. Tested actual claim/gating, no duplicate grants, lost retained articles never restored, cancel preserves ticket, empty inventory success and earlier tool/token states. This is graph/condition validation, not runtime/browser QA. No additional art registered, no activation.


## 2026-12-29 — final refill incident (draft), 09.18–09.24

| Beat | Draft and dependencies |
| --- | --- |
| 09.18–19 | Open bathroom again; ordinary cistern empty, leaking automatic fill attachment isolated. Clear bowl, house tap independent. |
| 09.20 | New proposed Focus A `home/cistern_refill_attachment`. Conditional USE and equivalent cards for standard Ch8 washer (consumed), Ch6 selector handle (retained), Ch7 screwdriver (retained; hidden d6 need 4, one attempt, nonfatal). Always offer kitchen bypass. |
| 09.21a/b | Successful seal repair or one manual mechanical refill; preserve earlier flags and distinguish `ch9_refill_route=repaired/handle/screwdriver`. |
| 09.22 | Proposed `home/kitchen`, familiar ordinary details and normal working tap, no new household circumstances or human NPC. Actual dinner item conditional text only. |
| 09.22a/b | Optional explicit plant placement on sill (actual held `desk_plant` taken; `ch9_plant_home` true, original name/watering flags retained) or one-time Bulletin headline revisit (`ch9_bulletin_revisited`, retained). Both skip freely. |
| 09.23–24 | Local jug scenery, `ch9_refill_route=jug`, all four routes meet at `ch9_cistern_ready`, full cistern and clear bowl. Temporary editorial stop; no player relief or final resolution. |

37 nodes, 62 cards (including temporary/fatal restart), 9 USE/SHOW mappings, 3 hidden d6 checks total, one previously proposed fatality. Targeted structural audit checked all graph targets, canonical item references, card/mapping parity, unique choice check IDs and unchanged pre-09.18 nodes. New-batch state traversal ran 128 starting scenarios at 09.18 (six optional items in every possession combination, both name states), 2,544 reachable node/state combinations, 688 terminal states, all ten nodes in the batch and four refill routes; all reachable states can reach the pre-finale boundary. Verified empty inventory route, failed screwdriver fallback, washer and plant removal only on committed choice, Bulletin/handle/screwdriver/dinner retention, and preservation of inherited flags across all terminal states. This is targeted narrative graph simulation, not engine integration/runtime/browser QA. No art generated/registered. Next decision: Nate picks ultimate resolution A–D in checkpoint, including whether to permit a final personal belongings epilogue. Earlier approval has not determined the ending.


## 2026-12-29 — proposed two-ending review fork (owner-directed outcome types)

| Beat | Draft |
| --- | --- |
| 09.24 | Physically ready cistern remains the convergence point. Last service clock bell and impending common outlet closure. |
| 09.25 | Proposed Focus A service-clock notice/profile acceptance. Existing `ch8_arrival_disputed` enables conditional SUSPEND AUTOMATIC SERVICES PENDING CORRECTION. Confirmed existing flag source at Ch8 `ch8_arrival_correction`; no earlier changes. Accept always leads to D; no dice or collectible gate. |
| 09.26-G | Good C: `ch9_ending_private`, `ch9_ending=private`, `ch9_automatic_services_suspended`. Bathroom door closes, six-second silence, nobody applauds. Outcome of actual use unstated. |
| 09.26-B | Bad D: `ch9_ending_frustrated`, `ch9_ending=frustrated`. Automatic cleaning backs up the shared outlet; final employment-facilities notice. Player survives without relief. |
| 09-F01 | Existing proposed SIGNED FOR fatality unchanged; not counted as a surviving ending. |

40 nodes, 66 cards, 9 USE/SHOW mappings, 3 hidden d6 checks, two surviving terminal outcomes and one proposed fatal terminal. Only 09.24 and the three new finale nodes changed in the graph. Targeted full-draft graph simulation from start: 22 initial state scenarios (68,040 distinct reachable node/state combinations; 3,776 good, 7,552 bad and 848 fatal terminal state combinations); all 40 nodes, all four refill routes, all branches of checks; no errors or deadlocks. The good terminal was never available without the dispute flag, including badge/photo/NOT YET scenarios. Every disputed starting scenario can reach both C and D; every undisputed scenario can reach D; empty inventory is sufficient when eligible for C. Accept always leads to D. Inherited dispute flag unchanged. Narrative condition/graph audit only, not engine/browser integration QA. Nate's C/D direction recorded; exclusive gate and precise wording remain review proposals. No art or earlier chapter changes, no registration or deployment.


## 2026-12-29 — owner-approved finale and completed storyboard publication package

Nate accepted the exact proposed two surviving outcomes and earlier dispute unlock; the existing source at `ch8_arrival_correction` is the only eligibility. The 40-node narrative draft and terminal text are preserved, only approval metadata/ending notes updated. Optional SIGNED FOR remains a draft art/popup review item. No further narrative or ending expansion was added; in particular no post-ending epilogue that undermines C, no invented family, and no optional collectible needed for either ending.

| Area | Prepared scope |
| --- | --- |
| Manifest | Tenth chapter, Chapter 9 — Home, Sweet Home; draft, notForGameplay=true. No earlier graph or runtime link changed. |
| Timeline | Five incidents covering every one of the 40 nodes exactly once. |
| Art | 12 new not-started briefs: 4 main, 2 bathroom states, 5 Focus A, 1 fatality; existing approved E03 directly reused. No new inventory art, portraits, selected assets or PNGs. |
| QA | Existing viewer smoke and browser baseline updated only for Chapter 9, plus dedicated persistent state/contract audit wired into review workflow. |
| Handoff | CH9_ARTWORK_PMO_HANDOFF.md, canonical catalog references and production batches. |

Verified locally on reconstructed text-only checkout: full dependency-free viewer smoke (PASS); dedicated Chapter 9 narrative QA (22 scenarios, 68,040 distinct states, 3,776 good, 7,552 bad, 848 fatal, 40/40 nodes, 4 refill routes, 66 cards, 9 gesture mappings, 3 checks); unchanged death export (41 existing records); browser QA source syntax. No current full-checkout PNG/canonical drift QA or real Chromium/Firefox run; direct Git clone failed TLS certificate verification. Full review CI required before merge. Publication staged but not live. No merge, deploy, game modification or art generation.
