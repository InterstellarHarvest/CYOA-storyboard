# Chapter 9 gameplay integration branch (game docs/119)

**Branch:** `integration/ch09-gameplay-20261229`, from `main` `ef2e7cd0` (PR #104, the published Chapter 9 artwork). Draft PR; do not merge until the owner approves the game review. Precedents: docs/158 (Chapter 7) and docs/159 (Chapter 8). The game (`InterstellarHarvest/out-of-order`, branch `agent/ch09-gameplay-integration-20261229`, game docs/119) pins **`9a4186e5`**, the last commit here that changes `story/`. Later commits change QA and documents only.

**Authorization:** owner, 2026-12-29: the Chapter 9 narrative, all 12 images, the SIGNED FOR popup, and gameplay integration on review branches in both repositories. **Not authorized:** merge, Pages publication, public game deployment.

Chapter 9 is the final chapter. With it the game runs from the Prologue to one of two surviving endings.

## 1. Commits

| Commit | Change |
|---|---|
| `fce67abe` | **Activation.** `ch8_front_door`'s one BEGIN AGAIN becomes one `continue_to_chapter_09_ch8_front_door` CONTINUE; its narration is unchanged. Chapter 9 `notForGameplay` false. The three owner rulings and two importer-contract corrections of section 3. Death export 41 → 42; the earlier entries are byte-identical. `Ch9_home_sweet_home` joins the art layout map. New tool: `tools/sync/ch9-art-integration.mjs`. |
| `8280b7cf` | QA only: `tools/storyboard/qa-ch9.mjs`, two steps in `storyboard-review.yml`, the earlier suites' pins moved to the activated state, and the viewer's inspector shows a node's hold. |
| `3ae56f95` | docs/161, this document. |
| `9a4186e5` | **Sign paragraph** (section 3). **The game pins this commit.** |
| the commit after it | QA for the sign paragraph, and this record. |

## 2. Artwork

Storyboard PR #104 already registered the 12 approved images as `approved` records with no production path, and approved the popup. This branch keeps those records exactly as published. `ch9-art-integration.mjs` proves each one: the review source, the registered preview and the SHA-256 its notes name first are the same bytes, at native size, opaque. `CH9_INSTALLATION_MANIFEST_20261229.json` lists source and destination for all 12.

- **A01 v02**, the hall, also stays on screen for ending C.
- **A02 v01**, the flooded bathroom, returns for ending D.
- **B02 v02** is the static upright cylinder. No motion is installed; the review GIF stays in the review folder.
- **C01 v02** is the cleared bathroom.
- **The front door** is Chapter 8's E03 record, used directly. No copy was registered.
- **No enlargement is registered.** Every earlier approved record and image is unchanged.

## 3. Recorded corrections

`docs/chapter-09/integration/CH9_ACTIVATION_161.json` records every change to a chapter file and to the catalog. `tools/sync/lib.mjs` undoes them and rebuilds, byte for byte:
- the Chapter 9 narrative the artwork was bound for (`e46b2baf`);
- the Chapter 8 file of storyboard `main` (and from it the approved Chapter 8 narrative, `53f53f68`).

**Three owner rulings, 2026-12-29** (asked by the Gameplay PMO before any prose changed):

| Ruling | Change |
|---|---|
| The cylinder stands upright, as the approved B02 v02 and B03 pictures show it. | Two words in each of two lines. `ch9_capsule`: "lodges **upright in** the bowl". `ch9_capsule_focus`: "It is caught **upright in** the white porcelain." Both said "across". Nothing else in either line. |
| Ending C presents its six seconds of silence as a real six-second hold. | `ch9_ending_private` gains `"hold": { "after": "Six seconds pass.", "ms": 6000 }`. After that line has been typed the screen stays still for six seconds, then "No bells. No instructions. Nobody applauds." is typed on. No word changes. `hold` is a new runtime node field in `story/sync-contract.json`. |
| The fatal node keeps the drained bathroom with the cylinder behind its text and popup. | The capsule state's `selection.at` gains `chapter-09:ch9_f01`. Its record had no state there, so the flooded bathroom would have returned after the bath had drained. No pixel or path changes. |

**Two importer-contract corrections**, found by the first validating game build. Neither changes a word, condition, effect, target or roll:

| Node | Change |
|---|---|
| `ch9_refill_focus` | The USE FLATHEAD SCREWDRIVER gesture shared its card's check id. It gets its own, `ch9_refill_screw_turn_use`, in the Chapter 8 form. Only one of the two can be rolled, because both set `ch9_refill_screw_attempted` first. |
| `ch9_home_claim_offer` | REDEEM YOUR CLAIM TICKET had its one conditional result line (the unfolded paper hat) beside its check. The same line now sits inside both outcomes, where a checked choice carries its results, so it is shown exactly when it was. |

**One sign paragraph**, in the form of the owner's Chapter 8 typography ruling (docs/159 section 6: a standalone sign is its own paragraph). The three status lines of the household notice (`ch9_hall_notice`) ended without a blank line, so the last one ran into the narration after it. Two line breaks were added at the end of that sign. No word, capital, punctuation mark or line break inside it changed. It was the only one of the chapter's 32 signs not already set apart, and `qa-ch9.mjs` now checks all of them.

**Published before this branch** by PR #104 and listed in the record so the undo still reaches the bound narrative: the popup status `draft` → `owner-approved`, and the note on `ch9_f01`.

The game draws the curly quotation marks of WRITE “ALREADY WET.” and WRITE “PERSONAL.” as straight ones, through its glyph fallback. The canonical text keeps them.

All three Chapter 9 endings keep BEGIN AGAIN. There is no Chapter 10.

## 4. Ending eligibility

Nothing here changes the approved rule, and `qa-ch9.mjs` pins it:

- SUSPEND AUTOMATIC SERVICES PENDING CORRECTION needs `ch8_arrival_disputed` and nothing else. It is the only way into ending C.
- ACCEPT THE RECORDED ARRIVAL has no condition and is the only way into ending D.
- In the whole story only `chapter-08:ch8_arrival_correction` sets that flag. Nothing in Chapter 9 sets or clears it.
- Ending C is the approved five lines. Ending D ends "You no longer have a place of employment." Neither has a popup.

## 5. Verification (local; Node 20.20.2, macOS, Chromium + Firefox)

Every step of `.github/workflows/storyboard-review.yml` (29) passed locally at `8280b7cf` on 2026-12-29. The static steps were run again at the sign paragraph; the browser suites read no Chapter 9 paragraphing.

| Suite | Result |
|---|---|
| `qa-ch9.mjs` (new) | activation 248, rulings 161, endings 11, artwork 175 passed, 0 failed (rulings now include every sign, under every combination of conditional lines) |
| `ch9-art-integration.mjs --check` | OK: the committed installation equals a fresh build |
| `qa-ch9-narrative.mjs` | pass: 22 scenarios, 68,040 states, 3,776 good, 7,552 bad and 848 fatal endings, all 40 nodes, four refill routes |
| `qa-ch8.mjs` | activation 17, artwork 361, graph 212, signs 124 |
| `export-death-presentations --check` | 42 entries |
| Chapter 5, 6 and 7 suites, `ch6` / `ch7` / `ch8-art-integration --check`, check-canon, qa-sync, the Chapter 3 guards, qa-smoke, the art-lab static check | pass |
| qa-browser, qa-timeline, qa-ch5-browser | 32/32, 136/136, 28/28 |
| qa-ch6-artwork-browser, qa-artwork-preview | 22/22, 64/64 |
| art-lab pages-site, art-lab browser | 70, 106 |

## 6. Merge order (after the owner's approval; game docs/119)

1. Merge this PR normally (never squash or rebase). Its `main` publishes the storyboard to Pages.
2. Re-pin the game to the merge commit with `sync.js pull --rev <merge>`. The content hash must not change. Run the content QA, then merge the game PR normally. **Merging the game deploys the public game.**
3. Reconcile, as for Chapters 5–8, in separately tracked PRs:
   - `ch9-art-integration.mjs --apply` after `sync.js publish --storyboard` from the merged game commit: `assetPath` = `suggestedFilename` for the 12 records, previews moved out of `pending-integration/`, the death record's `selectedSource`, then the death export;
   - re-pin the game and drop `pendingArtBindings`.
4. Each merge to this repository's `main` publishes its Pages site, so each needs the owner's authorization.

## 7. Merge and integration-status reconciliation (2026-12-29)

**Authorization:** on 2026-12-29 the owner approved merging PR #105 and game PR #58, publishing the storyboard, deploying Chapter 9 to the public game, and this reconciliation in both repositories. The owner accepted every implementation decision of this record. The game's DRAFT PLAYABLE PREVIEW banner stays as it is; final release preparation is a separate phase.

- **PR #105** was merged normally as storyboard `main` **`d2776eef7552d324ced51dccc6af7058e1f8c122`** (parents `ef2e7cd0` + `7d87ce8d`). Pages run 52661373946 published it. The live story files and all 12 Chapter 9 images match the merge commit byte for byte, in Chromium and Firefox.
- **Game PR #58** was re-pinned to `d2776ee` (revision stamps only; content `32f44aeb1bb0` unchanged) and merged normally as game `main` **`272fc6a4a38eab6905a3f0e609ee01707851b8be`** (parents `7961a19` + `838f1d0`). All 15 CI jobs passed on `838f1d0` (run 52662075096), and the merge has the same tree.

Reconciliation branch `integration/ch09-art-reconciliation-20261229` (from `d2776ee`; Chapter 7 and 8 precedents, docs/158 section 6 and docs/159 section 7):

| Commit | What |
|---|---|
| step A | `assetPath` = `suggestedFilename` for exactly the 12 Chapter 9 records, each verified byte for byte against the merged game's installed file (`ch9-art-integration.mjs --apply --game`). The previews move out of `pending-integration/`: 12 R100 renames. The fatal popup's `selectedSource` is the merged game file. |
| deaths | The death export is regenerated; only the Chapter 9 entry changes. |
| publish | Written by the game's `sync.js publish` from merged game `main` `272fc6a`: the 12 approved records become `integrated` and no other record changes. `story/game-integration.json` names `272fc6a`, storyboard `d2776ee`, content `32f44aeb1bb0`: 624 images. |
| death status | The Chapter 9 export status becomes `integrated`. |
| follow-ups | The report is now published from the game's `main`, not from a review branch. So the 19 Chapter 6 to 8 death records' `selectedSource.branch` becomes `main` (their own tools, `--apply`), the death export follows, and the Chapter 6 inventory register's `integratedByGame` becomes `272fc6a`. Each of those files is in the report at its SHA-256. |

No PNG, chapter file or layout changed. The two bathroom states keep their node lists, the five Focus A records their nodes, and the front door stays Chapter 8's record. `qa-ch9` needed no change, because it already accepts exactly two states: approved with no path, or integrated as the game report proves.

**Verification** at the head of the branch (local, every static step of `storyboard-review.yml`, 22/22; the seven browser suites run in this PR's CI):

| Suite | Result |
|---|---|
| check-canon | OK (game build `272fc6a`, storyboard `d2776ee`, 624 images; 595 integrated, 28 approved, 31 reused) |
| `qa-ch9` | activation 248, rulings 161, endings 11, artwork 175 |
| `ch9-art-integration --check`, `ch8`, `ch7`, `ch6-art-integration --check` | OK |
| `qa-ch8`, `qa-ch7-artwork`, `qa-ch6-artwork`, `qa-ch6-inventory`, Chapter 5 suites | pass |
| qa-sync, the Chapter 3 guards, qa-smoke | pass |
| death export | 42 entries |

**After this merge:** the game reconciliation PR re-pins to the merge commit, drops `pendingArtBindings` and marks `art/home.provenance.json` RECONCILED (game docs/119 section 13). That redeploys the public game with the same story and images.

## 8. Closeout (2026-12-30)

- **This repository:** reconciliation PR #106 merged normally as `main` **`fa13b6e2a8a315a0915fd75d422d6d09ba74f7e9`** (parents `d2776ee` + `d387ca5`); its CI passed, and Pages run 52672418175 published it. This section is a documents-only change on top; it publishes nothing.
- **Game:** reconciliation PR #59 merged as game `main` `7c857d18fd2dc973dbf57e3f91c5dab9e6b8c96c` (CI run 52683154934, 15 of 15 jobs) and was deployed by Pages run 52699829068. It pins `fa13b6e2`, has no pending art binding, and its content is still `32f44aeb1bb0`.
- **Live storyboard, checked against `fa13b6e2`** in Chromium and Firefox: 39 of 39 checked files identical; ten chapters; all 40 Chapter 9 nodes with decoded artwork; the 12 Chapter 9 records `integrated`, their 12 previews hashing to the approved files; both bathroom states; the six-second hold shown on ending C; the SIGNED FOR popup approved with its illustration; the front door (`f650100f…`) unchanged; no error or failed request.
- **Live game:** every published file identical to `7c857d18`; the Chapter 9 browser suite 476/476 in each browser on the public site; saves written by the previous public build load in every chapter (game docs/119 section 14).
- **Kept:** the artwork, narrative and integration branches on the remote, and every approval record.

Chapters from the Prologue to Chapter 9 are published here and playable in the public game. Final release preparation is a separate phase and has not started.
