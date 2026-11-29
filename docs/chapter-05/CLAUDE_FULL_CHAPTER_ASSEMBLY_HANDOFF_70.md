# Claude Code handoff — assemble the complete approved Chapter 5

Prepared 2026-11-28 (America/New_York) for Nate / Out of Order.
Owner instruction: “lets do it, or make claude do it, whichever is more efficient”.

## Execute the work

You are the implementation owner for full Chapter 5 assembly in the PUBLIC storyboard repository. Implement, test, commit and push the completed review candidate. Do not return only a plan or ask Nate to reapprove already recorded story decisions. Resolve routine node organisation, identifiers, conditions, effects and layout yourself within the approved narrative. Report a genuine unresolved story/schema conflict with concrete evidence if one blocks implementation.

This handoff is prepared for Nate to start in Claude Code. It is not evidence that a Claude session has already run.

## Repository, branch and immutable starting point

- Canonical repository: https://github.com/InterstellarHarvest/CYOA-storyboard
- Existing draft PR: https://github.com/InterstellarHarvest/CYOA-storyboard/pull/48
- Existing branch: `story/ch5-later-section-assembly-20261127`
- Handoff preparation base: **`69ec6e0fca4e2be60e75227d238699843b3c9cbc`**. This handoff commit and a PR metadata update may follow it; fetch the live branch and preserve those additions.
- Base/main when PR was checked: `428a3d63412f470bbd9bbb5c0f772c511661ba32`.
- Wider earlier Ch5 source preserved from `story/ch5-concept-review-20261125` at `2f0f3e124ce7054ab8ce6720848043109f67605e`.

Start by inspecting local status, applicable AGENTS.md and any active task ownership. Reuse a clean existing worktree for this branch or create an isolated one; preserve unrelated changes. Fetch without force-pushing/resetting another worker’s work. Extend PR #48 rather than creating competing content/registration branches. Do not copy the old concept branch’s Chapters 1–4 or registries over current main.

The private game is `InterstellarHarvest/out-of-order`. Do not edit its generated story, engine, art paths, build pin or integration report for this task. Read current importer/presentation rules there only if needed to resolve actual compatibility.

## Read in this order

1. `docs/105_CANONICAL_SYNC_PIPELINE.md`, applicable repository instructions, `story/sync-contract.json`.
2. **`docs/chapter-05/WHOLE_NARRATIVE_COVERAGE_AND_EXIT_AUDIT_69.md`** — the current approval/coverage index. It records the latest service-walk approval, all route clusters, 21 check families, 12 death presentations, four nonfatal terminal entries, five new items, supersessions and exact remaining work.
3. `docs/chapter-05/LATER_PARK_ASSEMBLY_51.md` and `LATER_PARK_NARRATIVE_REVIEW_51.md`. The first now links review 69. They describe only a 36-node subsection.
4. All earlier and later records under `docs/chapter-05/` needed for the full approved prose. Read the actual scene text, not just the audit summary; later explicit owner rulings control. Reviews 52–68 supply connections and the continuing outdoor grounds after the depot.
5. `story/review/chapter-05-later-park/later-park.section.json`, `items.additions.json`, `artwork.additions.json`, `preserved-records.json`, `audit-results.json` and `tools/storyboard/qa-ch5-later-section.py`.
6. Current canonical `story/chapters/chapter-04.wip.json`, active Prologue/Ch1/Ch2/Ch3 item/flag acquisition paths, `story/items.draft.json`, `story/artwork.draft.json`, manifest/layout, viewer and current QA/workflow files.
7. `docs/chapter-05/CH5_ELECTRIC_SHRUB_ARTWORK_ADDENDUM.md`, `docs/129_PERMANENT_PIXEL_ART_PRODUCTION_STANDARD_20261122.md`, and current art-type contracts for artwork-demand preparation only.

The 51 earlier source files match their preservation manifest byte-for-byte at the preparation base. Keep them unchanged as history. New consolidation/readable-source notes may supersede them without rewriting them.

## What already exists versus what you must build

Existing structured subsection:
- 36 nodes, 48 choices, 3 checks, 2 fatal presentations, 2 depot exits.
- Covers later fence/foam/control-hut/depot, not opening → keeper/dog/robot/lake/bin/property or the newest grounds.
- `development.notForGameplay=true`.
- Item sidecar defines only the one-charge cartridge.
- Artwork sidecar is a partial unproduced placeholder set.
- No Chapter 5 in the public manifest yet.
- No full Chapter 5 runtime/state test exists.

The whole narrative is written across the preserved and additive records. Do not replace the earlier body with the short subsection or ship only the post-depot extension.

Build ONE complete canonical chapter candidate, preferably `story/chapters/chapter-05.draft.json`, using supported schema conventions. Keep a clear prose-record-to-node mapping so a reviewer can verify coverage. Do not set a target node count or drop routes to fit a budget.

## Approved structure

Preserve the complete route matrix in review 69:

Opening secluded wired shrubs and singed squirrels → pavilion/hat/representative/cabinet alternatives → original old-man/cleaning restroom and keeper/service routes → dog or Public Protector alternatives → lake/boathouse or map/service track; long-way lake path → bin/internal gate. These routes and the keeper’s runoff path join ONE optional property station. Beyond it, the later junction offers fence, direct foam, or depot bypass.

Fence-side toilet/local controls/trapped clock worker → foam lawn → local hut shutdown/rear foamed toilet → late depot; early depot bypass remains valid. Depot offers service gate, dispatch clue/gate, or CONTINUE THROUGH THE SECURITY GROUNDS.

Onward grounds: backwards anti-loitering walkway → upper/lower intrusion-response display → outdoor marker-cart lawn → incident reception/gravel approach → quiet garden → boundary towpath option or evacuation apron → checked launch or safe maintenance-walk departure.

Do not require all exhibits on one playthrough. Do not add exhibits, NPCs, quests, retrospective returns or Chapter 6 story. Every committed action needs its approved resolved result; no editorial stop/end node masquerading as a scene.

Use a provisional neutral Chapter 5 display label if needed; **A Little Privacy is a working title, not an approved final name**. Do not claim title approval.

## Terminal and check invariants

Use review 69’s complete tables as the exact acceptance baseline:
- **4 nonfatal terminal entries:** service pedestrian gate; dispatch gate; canal towpath; service road.
- Service road has both launched and walked arrival provenance. That is not a fifth terminal destination.
- **12 distinct fatal presentations:** DON’T WHIZ ON THE ELECTRIC FENCE!; SQUEAKY CLEAN; READ ONLY; CLEAR THE DECK; BYCATCH; NOTHING TO HIDE; CLOSED TO THE PUBLIC; UNDER COVER; PERIMETER COMPLETE; PLEASE REMAIN DISPERSED; PADDED FOR YOUR PROTECTION; OFF TARGET.
- **21 hidden-d6 check families.** Three explicit alternate commitments grant +1: retained timing clicker for escort timing, consumed stapler for robot escape, actual passenger adjustment for launch. These are variants, not extra sequential rolls.
- 3 deterministic fatalities (shrub, active wash shutter, incinerator bin) have no d6/risk marker.
- Failed internal-gate timing/climb share one death/art; fence squeeze/climb share one death/art; base/bonus robot and launch failures share their respective presentation.
- All 4 surviving terminal entries preserve actual inventory and earlier conditions and still fail to achieve bathroom relief.
- Endings remain terminal review outcomes, with no route to an unregistered Chapter 6. Do not add fake Chapter 6 nodes to satisfy validation.
- The old keeper immediate chapter exit is rejected; the keeper now directs to the property station. Robot map, boat crossing, boat dispatch, internal gate, property claim and quiet garden are not chapter exits.

Read the table instead of remembering odds from stale proposals. In particular fence run is guaranteed; only squeeze/climb use raw3–6 success. No STEEL LOCKING PIN reward survives review 51’s later mechanics.

## Inventory/state requirements

Add the five new item definitions, contextual READ/SHOW/USE and unproduced item-art demands:
`park_maintenance_cloth`, `park_teaspoon`, `park_boathook`, `broken_property_bits`, `ch5_foam_release_cartridge`.

- Cloth: only explicit taking at keeper; useful on original restroom sensor and boat camera; recover it explicitly at dock. Directions/hatch answer do not grant it.
- Spoon: explicit safe one-time external-tray pickup; opens internal-gate cover and is retained.
- Boathook: explicit optional cabinet pickup; safely hooks nearby walkway emergency loop and is retained.
- Broken bits: one useless damaged-parcel item; no working component/core/repair promise/mandatory later use.
- Cartridge: optional before all depot routes; one actual charge spent/removed on lower intrusion hatch. No refill/duplicate/empty applicator award. Earlier carry-forward metadata saying it has no use is stale.
- Explicit stapler camera jam/robot use removes the stapler once. Merely holding it never grants a bonus.
- Dog diversion removes the ball permanently. Fence lever uses one outer band from an actually held ball, preserving ball and unknown centre.
- Hat is a reversible presentation of one original eligible paper, not another inventory item. Preserve signatures/read marks; share memory attempt across papers; no reroll by switching.
- SHOW/cover preserve selected paper/photo/cloth identity and folded state. FEED permanently destroys the exact selected paper; retained screen copy is not a physical replacement.
- Property redemption requires actual unredeemed `property_claim_ticket` + `stored_all`/`stored_three` record; consume ticket on commitment; one parcel roll raw3–6 intact/raw1–2 broken. Store committed result before collection, and store pickup once, so save/re-entry cannot reroll/duplicate.
- Intact stored_all returns clicker/plant/stapler/ball; stored_three excludes actual `retained_item`. A retained object consumed later was never deposited and must never reappear. Preserve existing held belongings on either parcel result.
- Actual Staff Pass now legitimately comes from active Chapter 3; the earliest no-acquisition warning is obsolete. Still require possession.
- Preserve infection/wetness/fee/relationships/document marks and all earlier machine/route states. No invisible item-weight/capacity penalty: 6 slots are visible, scrolling handles additional items.
- Scene props are not awards: temporary dog lead, caught leaf, retrieved direction sign, jacket, local brass gate key, bench/mat/sandbag, boat/carriage/cart/tape. Return brass key at its specified hook.
- Do not add retired service wedge, locking pin, demonstration flag, stolen watch, actual thief or invented papers.

Use supported flag/effect operators, not a new mini-language. If a genuine runtime limitation appears, identify it and implement the smallest compatible solution here; do not silently change gameplay probabilities or extend the private engine.

## Presentation and physical continuity

- Second-person present. Long scenes use explicit CONTINUE where appropriate. Voice-only speakers remain narration using supported `say`/`who`; player is `who: "you"`. Do not invent portraits to show speakers.
- Maintain the existing choice conventions and actual item-gated actions. Missing-item and exhausted actions need REQUIRES / NOT IN INVENTORY / ALREADY ATTEMPTED information under current supported viewer/runtime conventions; do not claim missing engine support was implemented by an annotation.
- Branch choices progress forward; finite local inspect/exhausted-action returns are acceptable. No reward/check farming or repeated completed incidents.
- Original shrubs/representative never cooperatively shut down. Approved later demonstrator may stop his local fence/foam installation after damage; no park-wide shutdown.
- Public Protector: it/its, genderless/nonsexual, ordinary adult height, two arms over tank treads; rolls rather than walks. No giant/gantry/legs.
- One unattended powered boat; no bridge, lakeside workers, rower or second boat. Bird lands on bow after afloat; camera flags it. Small keeper pond is separate from lake.
- Over-water boathouse cubicle: stored cradle overshoots, bow pushes toilet, bolts tear boards, toilet falls into lake; player on solid main landing, then safe rear retreat. Manual ratchet stabilises aisle only.
- Distinguish the four bathroom locations: original automatic-cleaning building; boathouse cubicle; fence-side trapped-worker building; refreshments-side rear foam toilet. Rename subsection-local first_restroom identifiers if needed to avoid collisions.
- Stopped nozzle stays stopped; retracted fence stays retracted; earlier disabled/jammed devices retain state; deposited foam still expands. Different arrivals do not receive unvisited scenes’ knowledge/tools.
- No truck, band, patrol balloon, emergency-assistance-post scene, real theft/watch, indoor surveillance pavilion or Camera 17 lead. Later continuation stays outdoors.

## Manifest, layout, art and review scope

1. Add Chapter 5 to the canonical manifest ON THIS REVIEW BRANCH so it can be reviewed in the normal dropdown once published. Keep `development.notForGameplay=true`; unproduced art is not game-ready.
2. Add only the Ch5 layout/incident groups and required viewer support. Use left-to-right reading with vertically grouped alternatives, visible labels, enough spacing, incident navigation and clear fatal versus nonfatal terminal styling. The short 36-node layout is not the whole timeline.
3. Preserve existing chapter story files, existing layout entries, selected assets/hashes/statuses and game integration evidence. If showing Chapter 4’s three inputs, use established viewer/layout conventions; do not rewrite its narrative/BEGIN AGAIN terminal cards or claim a playable transition was integrated.
4. Add unproduced art briefs for actual scenes, states, items and all 12 deaths to the canonical catalog or the project’s supported brief preparation workflow. Reuse master compositions/state variants where appropriate; no image-per-node assumption. Keep existing selected records untouched.
5. Every fatal must have correct `end`, `deathPopup` title/description/status/artRef and matching `endingArt`; every referenced art key must resolve.
6. Keep `story/death-presentations.export.json` unchanged: the current exporter intentionally skips `development.notForGameplay=true`. Do not remove that guard or promote Ch5 to gameplay-ready to make export count include it.
7. **No image generation by Claude.** Prepare complete Codex artwork handoff and source references. Electric-shrub death is the approved freestanding board-game BOX itself, our shrub incident printed on cover; no external holding arms. See addendum for exact primary reference `libfile_e60eb921b1fc8191ba9d84ccea090b2b`. Preserve WHIZ spelling and face concealment. Native scene/death 314×206 opaque RGB with exact 4×1256×824 preview; verify current art-type contracts before assigning portrait/Focus/inspection dimensions. Do not reinterpret the earlier Focus versus item-inspection distinction from memory.
8. Commit/push the finished candidate to PR #48, update its title/body around full Chapter 5 assembly, and provide concrete review evidence. Keep the PR draft for Nate’s assembled-story review. No merge, Pages publication or private-game integration is required to finish this implementation handoff. Do all review preparation and checks before returning.

## Required verification

Add a whole-Ch5 validator (for example `tools/storyboard/qa-ch5-chapter.mjs` or an equivalent repository-consistent implementation), with targeted fixture coverage that exercises actual state rules rather than mirroring node literals. Include it in PR CI.

Minimum evidence:
- All nodes graph-reachable; no missing/invalid targets, accidental nonterminal dead ends or placeholder exits.
- Four nonfatal terminal entries, twelve fatal presentations and twenty-one check families reconciled to review 69; explain any representation-only difference without changing design.
- Every raw d6 value and both base/explicit-bonus variants; single check at commitment, correct threshold, one-shot exhaustion, no second hidden roll.
- No-item, partial-item and returned-item states; real paper source/marks/folding; burned/consumed claim; stored_all versus all four retained_item possibilities of stored_three; intact/broken parcel; resolved/uncollected and collected persistence.
- Exact item consumption and no duplication/restoration, charge spent once, all prior unrelated sentinel state preserved, >6 held items retained.
- Distinct entries/local device states: no restart of stopped equipment; no collapse witness on direct dispatch; no boathook without explicit pickup; no cartridge expenditure on safe gap; no launch result on walked departure.
- All earlier 51 docs byte-identical to preserved manifest.
- Deterministic safe itemless progression through representative distraction/keeper directions/skip station/depot service exit; itemless post-depot chute/gap/statue/horns/maintenance-walk path.
- Timeline/navigation, death/nonfatal classification, item actions/inspector and dropdown work in Chromium and Firefox, with screenshots/evidence for Chapter 5.
- Existing Chapters 0–4 and selected-art regression checks still pass.

The isolated section QA hard-codes 3 checks, 2 deaths, 2 exits and original-inventory retention. Keep it as a scoped subsection preservation test if source remains unchanged; add full-chapter validation separately or deliberately migrate it. Do not globally assert no item loss after introducing approved cartridge/stapler/ball/ticket/paper consumption.

Run repository checks appropriate to touched files, including the current PR workflow:
```sh
node tools/sync/check-canon.mjs
python3 tools/storyboard/qa-ch5-later-section.py
node tools/sync/qa-sync.mjs
node tools/sync/qa-ch3-reference-supersession.mjs
node tools/sync/qa-ch3-integration-state.mjs
node tools/storyboard/qa-smoke.mjs
node tools/storyboard/export-death-presentations.mjs --check
node tools/prologue-art-lab/qa/qa-static.mjs
node tools/storyboard/qa-browser.js
node tools/storyboard/qa-timeline.js --out storyboard-timeline-qa
node tools/storyboard/qa-artwork-preview.js --out storyboard-timeline-qa/artwork-preview
```
Also run the new whole-Ch5 suite and current CI’s remaining relevant lab/browser checks. Use the repository’s installed Playwright setup; review workflow currently pins 1.56.1 with Chromium/Firefox. Update expected chapter counts only where additive registration legitimately changes them, preserving prior chapter assertions. No blind snapshot replacement, weakened guard or unsupported-runtime-field additions just to pass.

Use state equivalence/relevant-context fixtures if exhaustive global flag products explode; report exactly what was covered. Graph traversal alone is not exhaustive state validation. Browser-review success is not private-game success. Earlier CI passed at `b3a8309` for the isolated section only and is not a current full-chapter claim.

## Deliverables and return report

Push:
- Full Ch5 chapter JSON and source-to-node coverage mapping.
- Five item definitions and consolidated unproduced art/death demand records.
- Manifest registration and readable Ch5 timeline.
- Whole-chapter validation/fixtures and CI step.
- Current status/condition ledger and a Codex artwork PMO handoff preserving exact approved references.
- Updated PR #48 description and final commit SHA.

Return a concise report: changed files, node/choice/check/ending counts with clear definitions, tests/CI exact results, review instructions/screenshots, preserved earlier chapter/art evidence, and any actual unresolved issue. Distinguish completed narrative assembly from unproduced artwork and unintegrated gameplay. Do not ask for routine decisions already settled in reviews 01–69.
