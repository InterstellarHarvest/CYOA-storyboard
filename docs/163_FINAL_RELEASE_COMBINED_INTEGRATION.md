# 163 · Final release: the combined storyboard candidate

For the Final Release PMO and anyone maintaining the story data. Status: review branch `integration/final-release-combined-20261231`, from `main` `cdc281f6ec6e58d0927509841bb89bc8958af78a`. Not merged, not published. `main` and the public site are unchanged.

This branch joins the two approved storyboard workstreams and the two corrections the owner approved on 2026-12-31. It adds no decision of its own.

## 1. What was merged, in this order

| Step | Branch | Commit | Record |
|---|---|---|---|
| 1 | `integration/final-release-art-20261230` | `ee9be301bc752c8f5920118842b9924e3333c768` | docs/162_FINAL_RELEASE_ARTWORK_INTEGRATION.md: 19 artwork corrections |
| 2 | `agent/final-release-hat-20261231` | `3174b4b3` | The same document, "Correction, 2026-12-31": the hat caught with USE BOATHOOK (FR62 extension) |
| 3 | `review/editorial-storyboard-20261230` | `af8604dfaf0f0f7c1a26ad9a2924c0ed8cc974e8` | docs/162_FINAL_EDITORIAL_REVISION.md: 76 editorial decisions |
| 4 | `agent/final-release-antidote-20261231` | `65d0ab802c71d9d8e643404fb23feb73391f8c39` | The same document, section 3a: the antidote used straight from the kit (FR17 extension) |
| 5 | this branch | the commit that adds this document | Reconciliation, below |

Each is a merge commit, so every original commit is still there. The submitted branches are unchanged. Both documents numbered 162 are kept under their own names.

## 2. Where the two workstreams met

Only two story files are changed by both:

| File | Artwork | Editorial |
|---|---|---|
| `story/chapters/chapter-03.reboot-candidate.json` | One pose key at `attendant_honest` (FR48) | Wording (FR18 to FR20) |
| `story/death-presentations.export.json` | The REST ASSURED picture's source (FR44) | Three popup bodies |

Git merged both files without a conflict; the changes are on different lines. `export-death-presentations.mjs --check` confirms the merged export is exactly what the story and catalog produce.

Three QA scripts did conflict (`qa-ch3-reboot-candidate.mjs`, `qa-smoke.mjs`, `qa-ch8.mjs`), all on the same point: each branch proved that undoing its own change to Chapter 3 gives the locked narrative `36a72dc`. Both proofs are kept, chained.

## 3. The order of the records

Every approved revision here is recorded so that it can be undone exactly, and the earlier chapter proofs run on the text and pictures they were approved for. With two revisions on one file the order has to be stated:

1. **The editorial revision is on top.** `docs/editorial/EDITORIAL_REVISION_162.json` was rebuilt with the same manifest and package, on the tree as the artwork and the hat correction leave it (`e9df6350`) instead of on `main`. Undoing it gives that tree's files, byte for byte.
2. **The artwork correction is under it.** Undoing FR48's pose key in the file step 1 gives produces `36a72dc`, as before. `ch3NarrativeAsBound` in `tools/sync/lib.mjs` now does the two in that order.

What the rebuild changed in the editorial record: its base commit, and the before and after blobs of the two files in section 2. The 149 nodes, 221 line ranges, 76 decisions and every hunk of the other ten files are identical to the antidote branch's record. No earlier pin was removed or loosened: Chapter 3 is still proved to be `36a72dc` plus exactly the two recorded revisions, and the artwork record still names the file it left (`d8f594ce`).

## 4. Checks on this tree

All 23 steps of the storyboard review workflow before its browser steps pass, with `qa-ch3-reboot-candidate.mjs` and the Artwork Lab's static check. Among them:

| Check | Result |
|---|---|
| `check-canon.mjs` | OK: 10 chapters, 954 nodes |
| `editorial-record.mjs` | PASS: 12 files, 149 nodes, 221 line ranges, 76 approved decisions |
| `final-release-art.mjs --check` | OK: 14 replacements, 3 added records, 6 conditional images, 1 pose key |
| `ch6`, `ch7`, `ch8`, `ch9-art-integration.mjs --check` | Each committed installation equals a fresh build |
| `qa-ch7-artwork.mjs` | 3,156 passed, with the left hat proved for all three ways of catching it |
| `export-death-presentations.mjs --check` | 42 fatal popup records export exactly from the story |
| `qa-ch8.mjs`, `qa-ch9.mjs`, `qa-ch9-narrative.mjs`, `qa-smoke.mjs` | Pass |

The browser steps and the game's results are in game docs/124.

## 5. What the game does with it

The game pulls `story/` from the commit of this branch named in game docs/124, with `sync.js pull`, and installs the two conditional-art proposals. `story/game-integration.json` still names the artwork review build; it is rewritten by the game's `sync.js publish` only after a merge.

## 6. After approval

Not done, and not authorized by this work: merging to `main`, publishing the site, the game's `sync.js publish`, and the post-merge steps listed in the two documents numbered 162 (they apply once, to this combined branch).

## 7. Rollback

Nothing is merged. Deleting this branch removes it; the four source branches and `main` are untouched.
