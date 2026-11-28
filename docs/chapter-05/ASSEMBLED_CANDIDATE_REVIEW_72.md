# Chapter 5 — assembled-candidate review / 72

Date: 2026-11-28 (America/New_York).
Reviewed implementation: `69e9ab92e1e1a8b811851ca240be05a7e3ae98bb`, draft [PR #48](https://github.com/InterstellarHarvest/CYOA-storyboard/pull/48).

## Result

No major route-design blocker found in the reviewed assembly. The counts and check thresholds match review 69: 180 nodes, 299 non-restart cards plus 4 item entries, 21 check families / 24 commitment IDs, 12 fatal presentations, and 4 nonfatal terminal entries. The service-road ending correctly distinguishes launch versus walking. Keep the explicit clicker-use card; it fits audit 69 and handoff 70.

The disclosed pavilion, map and physical arrival/transition prose fits the approved outcomes without adding a new exhibit, quest, actor, item or mechanic. This is an implementation/editorial review, not a new owner approval of artwork or a final chapter title. The provisional label remains provisional.

## Small correction made during review

The game rules already echo spoken cards from dialogue nodes before the destination text. Three destination scenes repeated that identical opening player question:
- `ch5_pav_rep_refusal`: SWITCH IT OFF UNTIL I'M INSIDE.
- `ch5_keep_hatch_answer`: DOES THAT REAR HATCH LEAD INSIDE?
- `ch5_keep_way_out`: IS THERE ANOTHER WAY OUT OF THIS PARK?

Removed only those three duplicate text runs. The player still asks each question once through the existing spoken-card echo. All incoming routes use dialogue spoken cards; no narrative-only entrance loses its question. Reply text, choices, conditions, effects, inventory, dice, terminal outcomes and node IDs are unchanged. Node notes explain the echo ownership.

Also corrected handoff 71’s stale connective-prose bullet, which still described the old man’s removed early hat gesture. The actual pavilion scene already correctly omitted that gesture.

## Evidence reviewed

- GitHub confirms [run 46174311805](https://github.com/InterstellarHarvest/CYOA-storyboard/actions/runs/46174311805) succeeded on the exact original implementation SHA. All review-job steps passed, including the Chapter 5 state/browser checks and earlier suites.
- Commit changes do not touch earlier chapter source files, selected PNGs, integration report or death export.
- Compared every pre-existing art-record value with parent `421460da6c87a0c49f80da1c374d48060275ea64`: zero modifications/removals. Art additions are 56 scene records, 2 portraits, 5 item records and 12 death records.
- Existing QA edits preserve earlier chapter assertions while adding Chapter 5 and partitioning its death-art count.
- Inspected the new state-check implementation, incoming profiles and targeted cases; checked its condition/effect/check ordering against the current private-game rules. It is a separate model of the relevant rules, not a private-game execution.
- Checked the parcel’s deposited-versus-retained logic, paper folding/destruction/copy distinction, local shutdown states, optional cartridge gating and explicit use, and the final walked/launch text separation.
- The board-game-box death brief retains the exact supplied primary reference and no-holding-arms requirement.
- CI retains review screenshots in the `storyboard-timeline-screenshots` artifact; they are not confined to Claude’s temporary local directory.

The eight incoming profiles and state-equivalence reduction provide bounded coverage; they do not certify every possible cross-chapter incoming state. The validator does not simulate every possible inspector READ/INSPECT interaction or the game renderer. Disabled-card presentation remains the separate engine issue. Keep these limits explicit.

## Post-correction validation

The correction changes three text runs and notes only. Structural comparison confirms all behavior-bearing node fields are unchanged; counts remain identical. Full PR CI for the correction must pass before the corrected head is described as green. No merge, publication, image generation or private-game mutation occurs in this review.
