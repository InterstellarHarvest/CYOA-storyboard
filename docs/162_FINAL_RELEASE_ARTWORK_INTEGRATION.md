# 162 · Final release artwork: the 19 approved corrections

For the Final Release PMO and anyone maintaining the story data. Status: on review branch `integration/final-release-art-20261230`, not merged.

Nineteen owner-approved artwork corrections are registered here and used by the matching game review branch. Fourteen images are replaced at their existing paths and eight are new. No dialogue, narration, choice, condition on a choice, item, roll or ending changes.

- Approved package: `InterstellarHarvest/out-of-order`, branch `art/final-release-polish-20261230`, commit `896fb9b76186d7cef98809c800de170c4907d0d8`, folder `docs/artwork-polish`
- Storyboard base: `cdc281f6ec6e58d0927509841bb89bc8958af78a`
- Game base: `7996ae8d6c1ae221e2bd0a665ea8b28594e55e0e`
- Machine-readable record: `docs/final-release/FINAL_RELEASE_ART_162.json`
- Conditional images for the game: `docs/final-release/FINAL_RELEASE_CONDITIONAL_ART_162.json`

## What changed

| Item | Where | Change |
|---|---|---|
| FR41 | House, public exit | The named plant stays on its pedestal after you leave it. The approved foyer pedestal is reused |
| FR42, FR43 | House, dining and lounge | Corrected speaker in both conversation views |
| FR44 | House, `REST ASSURED` popup | Corrected picture |
| FR45 | Prologue, personal effects exit | Corrected plaque |
| FR46 | Prologue, bathroom pass | Corrected inventory picture |
| FR47 | Biology Park, groundskeeper | Corrected CLOSED sign |
| FR48 | Pavilion, `attendant_honest` | New `quiet_printer` pose keeps the vest behind the desk. The next scene keeps the full pose |
| FR50 | Grand Bellevue, bridal lavatory | Corrected shells |
| FR51 to FR54 | Security Park | Cabinet, fence mechanism, storage cage and collection bay each get a picture of their own instead of a reused one |
| FR59 | Scullery landing | New picture with an empty catch shelf, shown once the handle is taken and until the handwasher is restored |
| FR60 | Dinner voucher close-up | Stray line removed |
| FR62 | Automobile approach | Corrected base. Three small regions show the waiting ball, the taken periscope and the hat left on the counter |
| FR63 | Car convenience close-up | New Manual and Purge pictures match the selector in the wide view |
| FR64 | Street lighting | New lit picture, only after the rubber band is left holding the lever |
| FR65 | Evening Bulletin sample | Metal lip now legible |

FR49 and FR55 were verification only. FR56 to FR58 are deferred. FR61 is a writing matter and is not part of this work.

## Correction, 2026-12-31: the hat caught with USE BOATHOOK

Owner-approved extension of FR62, on branch `agent/final-release-hat-20261231`.

The fedora on the Business sidewalk can be caught three ways, and each has a dice check of its own:

| Way | Check |
|---|---|
| The REACH FOR THE HAT card | `ch7_hat_retrieval_reach` |
| The USE BOATHOOK card | `ch7_hat_retrieval_boathook` |
| USE on the boathook from the inventory | `ch7_hat_retrieval_boathook_hat` |

The left hat was drawn for the first two only. A player who caught it the third way and left it at Lost Property saw an empty counter, in the close-up (which has been so since Chapter 7 was integrated) and in the new wide view of the automobile approach.

Both pictures now have a third state, `fedora_left_boathook_use`, with the same approved image, the same rectangle and the same nodes as the other two. No image was added, changed or re-encoded.

- Close-up: `docs/chapter-07/artwork/CH7_CANONICAL_BINDINGS_20261219.json`, and from it the proposal `CH7_CONDITIONAL_ART_PROPOSAL_20261219.json` (134 state entries, was 133), rebuilt with `tools/sync/ch7-art-integration.mjs --apply`.
- Wide view: `docs/final-release/FINAL_RELEASE_ART_162.json`, and from it `FINAL_RELEASE_CONDITIONAL_ART_162.json`.
- The hat is still drawn only when it was caught and is no longer carried. A failed attempt, a hat never tried for and a hat carried away draw nothing. The ball and periscope states are untouched.
- `tools/storyboard/qa-ch7-artwork.mjs` now proves it from the story: every check that gives the fedora has its state on both pictures, and no other does. With the earlier records it fails; with these it passes (3,156 checks).
- No narrative, choice, check, item or flag changed. The game installs both proposals as its conditional-art files, so its story content hash changes with them (game docs/121).

## How it is recorded

- Every replaced image is kept, unchanged, under `docs/artwork-history/final-release-2026-12-30/`.
- `tools/sync/final-release-art.mjs --check` proves the catalog, previews and game report hold exactly this set. Its `--apply --package <folder>` rebuilds it from the approved package.
- The Chapter 6, 7 and 8 installation tools still prove the artwork approved with each chapter. They do so on the catalog with these corrections undone, and the recorded undo is itself checked. No earlier pin was removed.
- Chapter 3's text file gains one value, `"pose": "quiet_printer"` at `attendant_honest`. Undoing it gives the previously approved file byte for byte.

## Game build used

`story/game-integration.json` names game commit `8b6cc1ab66cc6d3b226314457eebdfede017d57b` on branch `agent/final-release-art-integration-20261230`, story content `a8830b8ba196`. It was written by the game's own publish command.

## After the game branch merges

These steps need the merged commits and cannot be done on a review branch.

1. Merge the storyboard branch into storyboard `main`.
2. In the game, pull the story from that `main` commit, update the pin named in the chapter validators, run the game's full QA gate in both browsers on the version combined with Batch 1 (owner decision, 2026-12-30: it was not run on the review branch), and merge the game branch.
3. Run `tools/story-sync/sync.js publish` from game `main` into a storyboard checkout, so the report names `main`.
4. Set the `REST ASSURED` record's `selectedSource.branch` to `main`, and the same value in `FINAL_RELEASE_ART_162.json`. Export the death presentations again.
5. Set `integratedByGame` in the Chapter 6 inventory register to the commit the new report names.
6. Run `tools/sync/check-canon.mjs` and the storyboard review checks.
7. Keep the artwork package commit `896fb9b` reachable (keep its branch, or tag it). Both repositories compare their files with it.

## Rollback

Revert this branch's commits. The original images, records and game report are in the base commit above.
