# Chapter 8 gameplay integration branch (game docs/117)

**Branch:** `integration/ch08-gameplay-20261227`, from `main` `eb54bafb` (the published Chapter 8 narrative baseline). Draft PR; do not merge until the owner approves the game review. Precedents: docs/156 (Chapter 6) and docs/158 (Chapter 7). The game (`InterstellarHarvest/out-of-order`, branch `agent/ch08-gameplay-integration-20261227`, game docs/117) pins **`20586a41`**, the last commit here that changes `story/`. Later commits change docs only.

**Authorization:** owner, 2026-12-27 (`docs/chapter-08/artwork/integration-handoff/OWNER_APPROVAL_RECEIPT.json`, final approval `58ccbbf1`, art source `80d03010`): the Chapter 8 narrative, batches A through F of the artwork including the revised C02 v02 and B04a, all four popup messages, and gameplay integration on review branches only. **Not authorized:** merge, Pages publication, public game deployment, Chapter 9.

**Review outcome:** Chapter 8 PMO review complete, 2026-12-27: approved subject to one final typography correction (section 6), applied here.

This branch changes no Chapter 8 wording, choice, check, item or image. Section 6 adds blank lines around its signs.

## 1. Commits

| Commit | Change |
|---|---|
| `e3a52b16` | Merges the owner-approved art branch `art/ch08-neighborhood-review-20261225` at `58ccbbf1`. |
| `19aa3af9` | Registers the approved selection (`CH8_APPROVED_ART_BINDINGS.json`) as 38 canonical records: 17 scenes, 11 Focus A, 3 items with 2 views each, 4 fatality aftermaths. Adds B04a, the emptied bottle return, as a conditional Focus A reference with its proposal. All `approved`, no production path. New tool: `tools/sync/ch8-art-integration.mjs`. |
| `6803174d` | **Activation.** `ch7_final_exit`'s one BEGIN AGAIN becomes one `continue_to_chapter_08_ch7_final_exit` CONTINUE; its narration is unchanged. Chapter 8 `notForGameplay` false. The four popup statuses `draft` → `owner-approved`. Death export 37 → 41; the earlier entries are byte-identical. |
| `0c133ab4` | QA only: `tools/storyboard/qa-ch8.mjs`, two steps in `storyboard-review.yml`, and the viewer suites' pins moved to the activated state. |
| `5eff335a` | docs/159, this document. |
| `20586a41` | **Sign paragraphs** (section 6), with their undo record and QA. **The game pins this commit.** |

## 2. Artwork

- **C02 is v02 only.** The superseded v01 service footway is not registered.
- **B04a** replaces the bottle-return close-up while `ch8_service_token_taken` is true. The rule reads the flag, not the item, so it also holds after the token is spent.
- **The arrival street** is Chapter 7's `transportation/residential_street` record, used directly. No copy was registered.
- **E03**, the front door, is the approved exterior continuity reference for Chapter 9. It is registered unchanged.
- **No enlargement is registered.** The 39 review previews stay in the review folder.
- **Every earlier approved record and image is unchanged.**

## 3. Recorded corrections (the earlier proofs keep holding)

`docs/chapter-08/integration/CH8_ACTIVATION_159.json` records every change to a chapter file. `tools/sync/lib.mjs` undoes them and rebuilds, byte for byte:
- the Chapter 8 narrative the artwork was bound for (`53f53f68`);
- the Chapter 7 file of storyboard `main` (`ede3b942`).

The four Chapter 8 fatal endings and the front door keep BEGIN AGAIN. There is no Chapter 9.

## 4. Verification (local; Node 20.20.2, macOS, Chromium + Firefox)

Every step of `.github/workflows/storyboard-review.yml` (26) passed locally at `20586a41` on 2026-12-27, as they had at `0c133ab4`. This document changes no input.

| Suite | Result |
|---|---|
| `qa-ch8.mjs` (new) | activation 17, artwork 361, graph 212, signs 124 passed, 0 failed: 3,263 states, 154 cards and gestures, every node and both outcomes of every check |
| `ch8-art-integration.mjs --check` | OK: the committed installation equals a fresh build |
| `export-death-presentations --check` | 41 entries |
| Chapter 5, 6 and 7 suites, check-canon, qa-sync, the Chapter 3 guards, qa-smoke | pass |
| Viewer, timeline and art-lab browser suites | pass |

## 5. Merge order (after the owner's approval; game docs/117 section 11)

1. Merge this PR normally (never squash or rebase).
2. Re-pin the game to the merge commit with `sync.js pull --rev <merge>`. The content hash must not change. Run the content QA, then merge the game PR normally. **Merging the game deploys the public game.**
3. Reconcile, as for Chapters 5–7, in separately tracked PRs:
   - step A: `assetPath` = `suggestedFilename` for the 38 records, previews moved out of `pending-integration/`;
   - the four death records' `selectedSource`, then the death export;
   - `sync.js publish --storyboard` from the merged game commit, which marks the records `integrated`;
   - re-pin the game and drop `pendingArtBindings`.
4. Merging this repository's `main` publishes its Pages site, so each merge needs the owner's authorization.

## 6. Sign paragraphs (final typography correction, 2026-12-27)

The owner's ruling: give standalone sign text its own paragraph throughout Chapter 8, including the 21 places the review named. Previously a sign ran straight into the narration beside it.

- **What changed:** 53 sign runs in 28 nodes gained a blank line before them, after them, or both. This includes signs in action results and their SHOW / USE duplicates.
- **What did not:** wording, punctuation, capitals, line breaks inside a sign, conditions, choices, effects and every narration run.
- **Left as written:** inline mentions of a sign within a sentence; machine speech in quotation marks (`ch8_pavement_information`); the END CHAPTER 8. line, which matches Chapter 7's.
- **Record:** `docs/chapter-08/integration/CH8_SIGN_PARAGRAPHS_159.json` lists each run before and after. `tools/sync/lib.mjs` undoes it first, then the activation, and rebuilds the approved narrative (`53f53f68`) byte for byte.
- **QA:** `qa-ch8.mjs` checks that all 54 standalone signs are separate paragraphs, whichever conditional text is shown. A deliberately merged sign fails it.

## 7. Merge and integration-status reconciliation (2026-12-27)

**Authorization:** on 2026-12-27 the owner approved merging PR #100 and game PR #55, publishing the storyboard and deploying Chapter 8 to the public game. The reconciliation PRs are prepared for **separate approval**. **Not authorized:** merging this reconciliation, or Chapter 9.

- **PR #100** was merged normally as storyboard `main` **`4e59bec00ab594b3275c7eeb5f0c156dd3a38a82`** (parents `eb54bafb` + `ff6fcfdb`). Pages run 52205691149 published it. The live story files and all 39 Chapter 8 images match the merge commit byte for byte.
- **Game PR #55** was re-pinned to `4e59bec` (revision stamps only; content `4f7d5842133c` unchanged) and merged normally as game `main` **`d109b73e4e6179db25985f2e2aa453bb18a13b1b`** (parents `b7a1d00` + `a756cbe`). All 13 CI jobs passed on `a756cbe`, and the merge has the same tree.

Reconciliation branch `integration/ch08-art-reconciliation-20261227` (from `4e59bec`; Chapter 7 precedent, docs/158 section 6):

| Commit | What |
|---|---|
| `4acf0d6` | **Step A.** `assetPath` = `suggestedFilename` for exactly the 38 Chapter 8 records, each verified byte for byte against the merged game's installed file. The previews move out of `pending-integration/` through `register-art`: 38 R100 renames. |
| `2ba2486` | **Deaths.** The four fatal popups' `selectedSource` is the merged game file (`main`, git blob, SHA-256). The death export is regenerated; only those four entries change. |
| `aff01d1` | **Publish.** Written by the game's `sync.js publish` from merged game `main` `d109b73`: the 38 approved records become `integrated` and no other record changes. `story/game-integration.json` names `d109b73`, storyboard `4e59bec`, content `4f7d5842133c`: 612 images + 96 conditional references. |
| `4479bcd` | **Death export statuses.** The four Chapter 8 statuses become `integrated`. |
| `e59a585` | **Manifest destinations.** `ch8-art-integration.mjs --apply`: the 38 destinations follow the moved previews; `--check` passes. |
| `8c953a4` | **Chapter 6 inventory register.** `integratedByGame` becomes `d109b73`, the build the report now names. Each of the nine demands is in that report at its SHA-256. |

No PNG, chapter file or layout changed. B04a, the emptied bottle return, stays a conditional reference and is not an art record. `qa-ch8` needed no change, because it already accepts exactly two states: approved with no path, or integrated as the game report proves. Three negative controls each fail both `qa-ch8` and check-canon: a wrong SHA-256 in the report, a record missing from the report, and an approved record with a path.

**Verification** at `8c953a4` (local, every `storyboard-review.yml` step, 26/26, Chromium + Firefox):

| Suite | Result |
|---|---|
| check-canon | OK (game build `d109b73`, storyboard `4e59bec`, 612 images; 583 integrated, 28 approved, 31 reused) |
| `qa-ch8` | activation 17, artwork 361, graph 212, signs 124 |
| `ch8-art-integration --check`, `ch7-art-integration --check`, `ch6-art-integration --check` | OK |
| `qa-ch7-artwork`, `qa-ch6-artwork`, `qa-ch6-inventory`, Chapter 5 suites | pass |
| qa-sync, the Chapter 3 guards, qa-smoke | pass |
| death export | 41 entries |
| qa-browser, qa-timeline, qa-ch5-browser | 30/30, 136/136, 28/28 |
| qa-ch6-artwork-browser, qa-artwork-preview | 22/22, 64/64 |
| art-lab pages-site, art-lab browser | 70, 106 |

**After the owner approves:**

1. Merge this PR normally. Its `main` publishes the reconciled storyboard to Pages.
2. Re-pin the game reconciliation PR to the merge commit (game docs/117 section 13), rerun its checks and merge it. That redeploys the public game with the same story and images.
