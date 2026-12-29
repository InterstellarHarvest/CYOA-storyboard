# Chapter 9 — Home, Sweet Home | Gameplay PMO handoff

Nate approved all 12 new images and the SIGNED FOR popup on 2026-12-29. Artwork review is complete. Gameplay integration, activation, merge and deployment have not occurred. This handoff documents future work. Obtain owner authorization for gameplay work and keep merge and deployment subject to separate approval.

## Start here

- Storyboard repository [InterstellarHarvest/CYOA-storyboard](https://github.com/InterstellarHarvest/CYOA-storyboard), branch `art/ch09-home-sweet-home-review-20261229`. The [closed register](../CH9_ARTWORK_PRODUCTION_REGISTER.md) and all image sources are pinned at `97ed0eedd179cfc0f15bd6bb7e50be9387636a59`. The handoff commit adds these instructions and [CH9_APPROVED_ART_BINDINGS.json](CH9_APPROVED_ART_BINDINGS.json).
- Verified storyboard main `03637a888f7dd0204185fa6ee7cd720c1feae805` and [game main](https://github.com/InterstellarHarvest/out-of-order) `7961a19352aa9f3caa8d99c1126e482de84be733`. Check for drift before creating integration branches. Include the artwork review branch history in the storyboard integration branch.
- Read the Chapter 9 [story](../../../../story/chapters/chapter-09.draft.json), [checkpoint](../../CH9_NARRATIVE_CHECKPOINT.md), [production register](../../CH9_NARRATIVE_PRODUCTION_REGISTER.md), [audit](../../CH9_CONTINUITY_AUDIT.md), [sync pipeline](../../../105_CANONICAL_SYNC_PIPELINE.md) and [folder conventions](../../../160_ART_FOLDERS_BY_CHAPTER.md). Earlier draft and pending labels predate the final approval receipt.

## One continuity decision for the narrative owner

B02 v02 shows the cylinder upright in water. The approved prose in `ch9_capsule` says it “lodges across the bowl” and `ch9_capsule_focus` says it is “caught across the white porcelain.” The original catalog brief also describes the earlier orientation. Flag both lines for Nate before integration. Keep the upright static PNG. Do not substitute v01, implement bobbing or silently rewrite approved text.

## Binding and sync

1. Verify the pinned register and chapter hashes in the JSON. Each asset has a repository-relative sourcePath, SHA-256, Git blob, native dimensions, opaque flag, color count, preview checksums and suggestedFilename. All 12 native files and 13 exact nearest-neighbor previews passed checks. Use only the native PNGs. Keep references, comparisons, previews, superseded art and GIF out of the game.
2. Add `Ch9_home_sweet_home` to the chapters arrays in storyboard `tools/sync/art-layout-map.json` and game `art/layout-map.json` together. Preserve earlier mappings. Register the approved native bytes through the canonical workflow under `assets/selected/<suggestedFilename>`. Keep production paths for verified integration. No new items or portraits.
3. Use byNode for all 40 nodes. Omitted state means base scene. Apply the two bathroom replacements only at their existing selection.at nodes. Keep Focus A independent at 564×278. Main scenes and states are 314×206 at exact 4×. Use the 314×206 aftermath with the existing death presentation. Preserve pixel edges.
4. The chapter still has `development.notForGameplay: true`, the new catalog records remain unselected and the popup still carries draft metadata. On authorized integration branches, reconcile approval metadata and death export, wire the chapter transition and activate only as part of the tested integration. Preserve the approved prose and conditional logic.
5. Run storyboard canonical, chapter, export and browser checks. Pin the exact committed storyboard revision via the game story-sync pull and import workflow. Avoid editing generated story files. Reconcile production paths from the verified game build following doc 105. Recheck the pin, drift and byte identity in both projects.

## Visual routing

| Context | Approved image |
| --- | --- |
| ch9_front_door | Existing Chapter 8 E03. Reuse neighborhood/own_front_door byte-for-byte at its Chapter 8 path. |
| Hall and ending C | A01 v02, closed bathroom door |
| Flooded bathroom and ending D | A02 v01, original flood |
| Utility cupboard | A03 v01 with B01, B04 or D01 clock focus as mapped. Conditional text stays in the story. |
| Capsule, inspection and commitment | B02 v02 static replacement with B03 on inspection |
| Empty cistern through refill and ready | C01 v02 clear replacement with C02 on inspection |
| Kitchen | C03 v01 across all routes |
| ch9_f01 | Catalog scene home/bathroom has no state selector here. Present D02 v01 as endingArt. Avoid a flash of the flooded base during the transition. |

## Acceptance tests

- Replace the current restart-only endpoint at `ch8_front_door` with the transition to `ch9_front_door`. Check fresh play, existing final-door saves, earlier saves and reloads. Preserve inventory, item state, named plant, arrival route, claim history and flags. Exercise the 40 nodes, 66 cards, nine USE/SHOW mappings, three hidden d6 checks and all refill paths.
- At `ch9_final_clock`, only a confirmed `ch8_arrival_disputed` unlocks suspension. Missing or false gives D only. True permits C or D. Seeing the terminal, NOT YET, items, route, refill method and rolls grant no substitute eligibility.
- **C · ch9_ending_private** — Suspend, keep A01 visible after the door closes, allow six seconds of silence and end with “Nobody applauds.” No flush, explicit confirmation, interruption or epilogue.
- **D · ch9_ending_frustrated** — Accept, restore A02 even after the clear state and end with “You no longer have a place of employment.” Both surviving endings retain BEGIN AGAIN without a death popup.
- **Optional fatality · ch9_f01** — Verify the pressure-launch aftermath and restart. Nate separately approved the exact title **SIGNED FOR**, description **Your delivery has reached the correct address.** and button **BEGIN AGAIN**. Keep the popup outside the image.
- Run Chromium and Firefox coverage, including state changes on reload, conditional clock text, restart, prior chapters and art loading. Report branch SHAs, test results, unresolved issues and review links to Nate before any merge or deployment.
