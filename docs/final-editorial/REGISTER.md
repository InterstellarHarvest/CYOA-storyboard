# Out of Order · Final editorial polish

30 December 2026 · Nate owns wording and creative decisions. Review documents only. Claude handles implementation and browser regression. Final Release PMO accepts the reconciled package. Do not activate, publish, merge, deploy, change artwork or remove DRAFT PLAYABLE PREVIEW.

## Baseline

Storyboard cdc281f6ec6e58d0927509841bb89bc8958af78a, game 7996ae8d6c1ae221e2bd0a665ea8b28594e55e0e, game story/canon.lock.json pin fa13b6e2a8a315a0915fd75d422d6d09ba74f7e9. Preview 32f44aeb1bb0. Source order from story/storyboard-manifest.json, active Chapter 3 reboot only. See storyboard docs/105 and docs/107, game docs/45 and docs/72, game/js/rules.js and story-flow.js. Runtime text comes from the storyboard projection. Never edit generated data.

Release authority [c8b4394e](https://github.com/InterstellarHarvest/out-of-order/tree/c8b4394ef28a9b3c6dabd1828121daa82dda4320/docs/final-release) controls over older recommendations in REVIEW-01, REVIEW-02, REVIEW-03, REVIEW-04, REVIEW-05, REVIEW-05B, REVIEW-06, PRESENTATION-01, QA-02. FR11 stays open for comprehension testing without coaching. FR21 keep checks hidden. Protect the six-second opening and both approved endings including C's dispute gate and silent hold, D's acceptance route, final lines and absence of any follow-up.

## Coverage

Batch | Chapter | Nodes | Popup nodes | Checks | Direct fatal checks
---|---|---:|---:|---:|---:
A | story/chapters/prologue-00.draft.json | 29 | 0 | 0 | 0
A | story/chapters/chapter-01.draft.json | 36 | 1 | 3 | 2
B | story/chapters/chapter-02.draft.json | 99 | 5 | 25 | 4
B | story/chapters/chapter-03.reboot-candidate.json | 34 | 0 | 2 | 0
C | story/chapters/chapter-04.wip.json | 120 | 4 | 7 | 4
C | story/chapters/chapter-05.draft.json | 181 | 12 | 24 | 13
D | story/chapters/chapter-06.draft.json | 174 | 7 | 14 | 8
D | story/chapters/chapter-07.draft.json | 181 | 8 | 39 | 14
E | story/chapters/chapter-08.draft.json | 60 | 4 | 7 | 4
E | story/chapters/chapter-09.draft.json | 40 | 1 | 3 | 1
All | 10 chapters | 954 | 42 | 124 | 50

A approved in BATCH-A.md at a6a12a30. Nate accepted ED001–ED006 in full. B reviewed in BATCH-B.md at a88fc5ba. Nate approved ED007–ED014 at c1d86073. See INVENTORY-B.json at 43fdcfd3 and COVERAGE.csv at dce0fd02. C reviewed in BATCH-C.md at fb747b99. Nate approved ED015–022 in full (52584d9f, 80dbc566). See CHANGES-C.json (9721445c), AUDIT-C.json (a9882c3b) and COVERAGE.csv (60baff4b). D reviewed in BATCH-D.md (1c9b0f86), CHANGES-D.json (4a28dc3a), AUDIT-D.json (f0232d5d) and COVERAGE.csv (9a7ada11). Nate approved ED023–030 in full (fff6b3f9, d402355a). E reviewed in BATCH-E.md (e40267f4), CHANGES-E.json (362615d8), AUDIT-E.json (24da0c48) and COVERAGE.csv (9ca42e39). Nate approved ED031–038 in full (77e364f1, db2fc6c8). All 954 nodes source reviewed. F reconciled all 52 item definitions, cross-chapter callbacks, case files, fatalities, accepted copy and handoff. The table counts card definitions. Each counts once if either immediate outcome targets a deathPopup node. Independent inventory checks add 23 definitions and four direct fatal checks. See CHECKS-F.json.

## Approved release work carried forward

These rows preserve the release register's source findings and ownership. Queued for editorial specification by batch. Do not seek renewed approval. New ED rows remain proposals until Nate rules. The batch files are the decision register for individual ED records.

ID | Severity | Evidence | Direction | Decision | Owner | Origin
---|---|---|---|---|---|---
| FR08 Prologue | Subjective discoverability / P2 | street_expo offers one explicit action. Inspecting effects_box_full opens four objects. expo_container_check removes a sealed box immediately. | Two routes confirmed. Add the approved click clue in prose. Preserve deliberate loss. | Approved by Nate 2026-12-30 | Claude Code | Queued · Reviewed 5c7978b1 |
| FR12 Ch1 storage | Confirmed inventory narration error, high / P1 | Accept storage with only badge/key. orientation_storage claims removal, neither lost, no drawer. | Conditional empty-pocket text. Verify none, donation, deposit and all four eligible items. | Approved by Nate 2026-12-30 | Claude Code | Queued · Reproduced 5c7978b1 |
| FR13 Ch1 recovery | Confirmed repeated cue, medium / P2 | Refuse, retrieve plant, return to comfort_offer. Drawer-closing line repeats with plant still held. | Use ordinary offer after reclaim. Verify no second loss or drawer, retain original first theft. | Approved by Nate 2026-12-30 | Claude Code | Queued · Reproduced 5c7978b1 |
| FR14 Ch1 plant | Wording, low / P2 | foyer_attempt says NAMED before the action sets plant_named. | Make naming part of the verb. Test card fit, actual possession and Chapter 2 callback. | Approved by Nate 2026-12-30 | Claude Code | Queued · Reviewed 5c7978b1 |
| FR15 Ch1 service | Confirmed copy defect, low / P2 | service_breach reads passage-and in canonical and generated text. | Remove malformed join. Verify both escape routes, typography and generated projection. | Approved by Nate 2026-12-30 | Claude Code | Queued · Source verified 5c7978b1 |
| FR16 Ch2 dates | Canon conflict / P1 | Public label and item show 1977 live. Maintenance 1969 and customs 1981 in source. Six text occurrences. All three kit and three inspect PNGs checked, no readable dates. | Use LONG OVERDUE and EXPIRED DECADES AGO. Verify all six texts and Notes. | Approved by Nate 2026-12-30 | Claude Code | Queued · Confirmed 5d551ade |
| FR17 Ch2 exposure | State wording / P2 | Clean Director path warns of an existing infection. Inventory outcomes also assume symptoms. | Conditional neutral copy. Check clean, spore, thorn and combined, kit versus inventory. | Approved by Nate 2026-12-30 | Claude Code | Queued · Review 5d551ade |
| FR18 Ch3 greeting | Chronology / P2 | Reception afternoon precedes Pavilion morning. | Use a time-neutral welcome. Verify live greeting. | Approved by Nate 2026-12-30 | Claude Code | Queued · Observed 5d551ade |
| FR19 Ch3 backstage | Continuity / P2 | Several attempts at this bathroom assumed even on first refusal. | Recall the attendant's ruling. Check all backstage entrances. | Approved by Nate 2026-12-30 | Claude Code | Queued · Observed 5d551ade |
| FR20 Ch3 endings | Presentation / P2 | Five of seven exits add chapter completion labels before printer. | Retire generic prefix, preserve four comic captions. Verify seven handoffs. | Approved by Nate 2026-12-30 | Claude Code | Queued · Review 5d551ade |
| FR23 Ch4 shells | Confirmed sequence error / P1 | Complaint or instructions can offer AGAIN before the first attempt. Appeal allows first attempt after assessment and repeats entrance. | Gate attempts by state, correct re-entry. Check alternate orders and old saves. | Approved by Nate 2026-12-30 | Claude Code | Reproduced 68b0c32e |
| FR24 Ch4 chair | Pacing / P2 | Lot 31 close-up takes four CONTINUE presses before deciding. | Shorten ribbon description. Check Focus pages, retrieval states and art timing. | Approved by Nate 2026-12-30 | Claude Code | Reviewed 68b0c32e |
| FR25 Ch5 hat | Wording / P2 | Different document offered with only the Lot 53 ticket. | BACK TO YOUR PAPERWORK. Verify one and multiple sheets, no extra attempt. | Approved by Nate 2026-12-30 | Claude Code | Reproduced 68b0c32e |
| FR26 Ch5 gate | Deliberate rule, proposed expansion / P2 | Skipped bin leads to disabled spoon hint and two lethal gambles. Prior approval limits named return to observed spoon. | Allow one generic first search after post inspection. Keep known-spoon return. Verify all bin states and retry. | Approved by Nate 2026-12-30 | Claude Code | Reproduced 68b0c32e |
| FR27 Ch4–8 end copy | Presentation / P2 | 13 generic lines in compiled text. Hotel Notes, towpath and Chapter 8 front door display confirmed. | Extend FR20 approach. Verify every transition and Notes. | Approved by Nate 2026-12-30 | Claude Code | Reviewed 68b0c32e |
| FR28 Ch6 revisits | Pacing / P2 | Cabinet repeats on fitting. Repaired WC repeats sign turn in source. | Shorten revisits. Verify first reveal, argument and return routes. | Approved by Nate 2026-12-30 | Claude Code | Queued · Review 5dca36bc |
| FR29 Ch7 car door | Continuity / P2 | Seat label reveals toilet when bypassing salesman. | Neutral labels until reveal. Check both seats and discovery routes. | Approved by Nate 2026-12-30 | Claude Code | Queued · Review 5dca36bc |
| FR30 Ch7 selector | Feedback / P2 | MANUAL works but repeats missing handle and door opening. | Acknowledge setting. Verify all modes, leave unchanged and tool failures. | Approved by Nate 2026-12-30 | Claude Code | Queued · Review 5dca36bc |
| FR31 Ch7 conversations | Repetition / P2 | Sales pitch, address and Exchange confirmation replayed live. | Shorten returns. Check payment orders, ticket, cancellation and local route. | Approved by Nate 2026-12-30 | Claude Code | Queued · Review 5dca36bc |
| FR32 Ch7 taxi access | Navigation / P2 | Salesman points to taxis but leaving returns to approach. | Offer direct follow-through. Retain walking, feedback and single ride. | Approved by Nate 2026-12-30 | Claude Code | Queued · Review 5dca36bc |
| FR33 Ch6 clicker | Choice clarity / P1 | Timing the tray boards it and can kill. Dinner and dash also commit. See FR21. | Name the physical action on all three cards. Check inventory use, failure and retry. | Approved by Nate 2026-12-30 | Claude Code | Queued · Source 537fa589 |
| FR34 Ch6 pudding | Voice / P2 | Pudding and display toilet fatalities both use C's last line. | End pudding on the recording. Keep display toilet echo. Verify fatal narration and popup, preserve endings. | Approved by Nate 2026-12-30 | Claude Code | Queued · Source 537fa589 |
| FR35 Ch7 revisits | Pacing / P2 | Capsule preparation and monorail inspection return to unconditional arrival text. | Check in browser, trim repeats only. Verify cancellation, STOP, exit and resume. | Approved by Nate 2026-12-30 | Claude Code | Queued · Source 537fa589 |
| FR36 Ch8 street | Discoverability / P2 | The terminal appears as a choice without a narrative cue before the irreversible bypass. | Let the cabinet welcome the player prematurely. Verify all approaches, unchanged eligibility. | Approved by Nate 2026-12-30 | Claude Code | Queued · Live 1634dfd5 |
| FR37 Ch8 bridge | Continuity / P2 | Second use claimed after cabinet, car and bridge. | Remove ordinal. Check car and no-car routes through home. | Approved by Nate 2026-12-30 | Claude Code | Queued · Live 1634dfd5 |
| FR38 Ch8 newspaper | Continuity / P2 | Hand warning assumes the optional headline was read. | Neutral last sentence. Check direct and headline-first routes including retreat. | Approved by Nate 2026-12-30 | Claude Code | Queued · Source 1634dfd5 |
| FR39 Ch8–9 returns | Pacing / P2 | Neighbor, arrival record, collector, lamp and bath clock repeat first-visit text. | Trim returns only. Verify answers, statuses, warnings and remaining actions. | Approved by Nate 2026-12-30 | Claude Code | Queued · Live 1634dfd5 |
| FR40 Ch9 lid | Continuity / P2 | Capsule assumes a previous lid lift even via direct cupboard. | Drop again. Check direct, bath-first and lid-first routes. | Approved by Nate 2026-12-30 | Claude Code | Queued · Route and source 1634dfd5 |
| FR61 Ch7 car | Copy continuity / P2 | ch7_automobile calls red car cream-colored. | Use red in canonical opening. Verify both entry routes and generated copy. Preserve art. | Approved by Nate 2026-12-30 | Claude Code | Source fb870f63 |
| FR74 Ch4 fatality text | N1 reported overlap / P1 | FOLDED FOR CONVENIENCE and FINAL OCCUPANCY text overlaps controls. | Shorten just these canonical bodies after approval. Keep typography and button positions. Check all 42 in both engines. | Both bodies approved by Nate 2026-12-30 | Claude in later content batch | Queued · fit verification required |

## FR74 locked bodies

FOLDED FOR CONVENIENCE

Lot Sixty-One has been reduced to its transport dimensions. The unit is somewhat heavier than specified. The auction clerk amends the manifest: CONTENTS INCLUDED.

FINAL OCCUPANCY

Lot Fifty-Three is damaged beyond repair. Your restroom visit is recorded as COMPLETED. The auctioneer reports excellent customer satisfaction.

Keep titles, illustrations, typography and controls. Verify both in Chromium and Firefox, including final line clearance and control bounds, then compare all 42.

## Workflow

P0 blocks release, P1 important before release, P2 recommended, P3 optional, Deferred for later. Keep all changes on editorial/final-release-polish-20261230 as documentation. Record wording, conditions, tests and decisions in the batch files. Use Git history for each decision revision. No live changes or integration authorization.

## Final editorial handoff · December 30, 2026

Nate approved ED039–046 in full at a7580a97, with no exceptions. All 46 editorial decisions and 30 release corrections are approved for Claude's review-branch work. The implementation and verification columns in DECISIONS.csv are for the downstream report. No game content has been activated. Keep artwork and technical branches separate.

| Deliverable | File | Revision |
|---|---|---|
| Decision checklist | DECISIONS.csv | 2928474a |
| 168 spans and dependencies across 134 nodes and three item definitions | MANIFEST.json plus BATCH-A through BATCH-F | a4b712d2 |
| Node and conditional coverage | COVERAGE.csv and VARIANTS-F.json | 9ca42e39 and ca9d6509 |
| Possession and callback tests | INVENTORY-F.md and INVENTORY-F.json | a8dd5f0d and ac5ec30e |
| Popup wording and risk paths | FATALITIES-F.md and CHECKS-F.json | c83ca7d4 and a8f5fa58 |
| Final decisions and deferred review | BATCH-F.md and CHANGES-F.json | ab4996bf and a7580a97 |
| Claude Code brief and regression checklist | CLAUDE-HANDOFF.md | 59c0eb50 |

Read this directory at a single commit. Earlier references record the review history. Current approvals supersede earlier proposal labels. ED022 is approved in CHANGES-C.json at 8cfb801e and BATCH-C.md at 609c7f8e. The sole Chapter 8 FR27 removal appears in both C and E specifications and is counted once in the manifest.

## Acceptance boundary

Review work is ready for Claude Code. The Final Release PMO should reconcile both implementation branches against the decision checklist, require browser evidence, and resolve any collision with concurrent work before authorizing release actions. FR11 remains an uncoached comprehension check. FR21 preserves hidden checks. Neither adds a new prose decision. No browser certification, merge, deployment or release is claimed.
