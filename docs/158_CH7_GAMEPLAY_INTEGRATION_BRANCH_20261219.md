# Chapter 7 gameplay integration branch (game docs/116)

**Branch:** `integration/ch07-gameplay-20261219`, from `main` `dea106f` (the PR #96 merge: Chapter 7 storyboard). Draft PR #97; do not merge until the owner approves the game review. Precedents: the Chapter 4–6 integration branches (docs/154–156). The game (`InterstellarHarvest/out-of-order`, branch `agent/ch07-gameplay-integration-20261219`, draft PR #49, game docs/116) pins **`fb7c632`**, the last commit here that changes `story/`. The later commits change QA and docs only. After merge, the game is re-pinned to the merge commit.

**Authorization:** owner, 2026-12-19 (`30793533`, art branch `art/ch07-going-nowhere-review-20261216`): the Chapter 7 narrative, the artwork, its final revisions and all eight fatality popups are owner-approved. Gameplay integration is authorized on review branches only, following the Chapter 6 precedent. **Not authorized:** merge, Pages publication or public game deployment.

This branch changes no Chapter 7 narrative text, choice, check, item or image. It changes the Chapter 6 departures, chapter metadata, the popup status, and the three owner-ruled corrections in section 2.

## 1. Commits

| Commit | Change |
|---|---|
| `22a74661` | Pins the owner-approved artwork source: the review PNGs of `30793533` (art branch), byte for byte. |
| `fadf145c` | Registers the owner-approved selection as canonical records: 166 records, 161 distinct files, five owner-resolved reuses. Adds the conditional-art proposal: 69 references and their states. |
| `2e0ce74a` | **Activation.** Each of Chapter 6's four surviving departures replaces its one BEGIN AGAIN with one `continue_to_chapter_07_<node>` CONTINUE (`chapter: chapter-07`). Narration and each node's `ch6_exit_route` effect are unchanged. Chapter 7 `notForGameplay` false. The eight popups `owner-approved`. Death export 29 → 37; the earlier entries are byte-identical. |
| `6f3ded32` | Per-scene alias references: the cabin window, cups and curtain patches are drawn on four cabin scenes from one fixed camera, so each cross-scene use is an alias (same file and bytes, base = the scene that draws it). No binding, rectangle or image change. |
| `4ba79014` | Owner ruling 2 (section 2). |
| `17831548` | Drops one conditional state that can never hold: `verify_priority_upright`. A priority (URGENT) consignment is never upright, because THIS WAY UP is the same single label. The game walk reported it never shown. No image change; the priority consignment shows its inverted travelling frame. **For the owner's information.** |
| `c3253086` | Owner ruling 5 (section 2). |
| `fb7c6324` | The five owner-resolved reuses are recorded `reused`, as Chapters 4–5 record reuses (concourse → information desk; promenade → sidewalks and its economy state; the exchange's pneumatic-receiving state → pneumatic receiving; residential collection point → pneumatic receiving's residential state). **The game pins this commit.** |
| `8e5d741c`, `8a8101ba` | QA only: `qa-smoke` counts the three Chapter 7 scene reuses; `qa-ch6-artwork-browser` draws the Chapter 6 departures as chapter exits into Chapter 7. |
| this document | docs/158; `storyboard-review.yml` now runs the three Chapter 7 suites (section 4), as Chapter 6's were added in `edff89fc`. |

## 2. Owner rulings (2026-12-19/20)

1. **Glyph fallbacks** (game only): the taxi fare sign's `¢` draws as `c`, the spoken `*SIGH*`'s `*` as `-`.
2. **SHOW gestures.** The seven SHOW SINGLE-JOURNEY TICKET entries on dialogue nodes had no line and no kind: `ch7_taxi_driver`, `_home`, `_city`, `_fares`, `_pay`, `_other`, `ch7_mono_booth`. Each is now explicitly `kind: action`, the Chapter 6 silent-gesture convention. Recorded in `CH7_ACTIVATION_158.json` `entryCorrections`.
3. **Never-obtainable items** (game importer): the 16 earlier item names the arrival belongings tally tests, which no consumed chapter gives, are built name-only.
4. **Result cues stay unbound:** five approved references show only inside a choice's folded result, which the runtime cannot time yet. They are installed and verified, and stay out of the proposal's states. Follow-up: result-beat art support.
5. **Dead copy removed:** the step card at `ch7_mono_door` had an unreachable copy of the boathook success line (gated by `ch7_mono_escape_hook`, which the step card never sets). The line is removed from the step card only; the boathook card and USE BOATHOOK keep it. Recorded in `runRemovals`.

## 3. Recorded corrections (the earlier proofs keep holding)

`docs/chapter-07/integration/CH7_ACTIVATION_158.json`:
- **`chapter07`:** two chapter-metadata corrections, eight popup-status corrections, seven entry corrections (ruling 2) and one run removal (ruling 5). `tools/sync/lib.mjs` `ch7NarrativeAsBound` undoes them in place and rebuilds, byte for byte, the narrative the artwork was bound for (`CH7_CANONICAL_BINDINGS_20261219.json` `narrativeBlob`).
- **`chapter06`:** the four hand-off corrections and the metadata note. Undoing them rebuilds the Chapter 6 file of storyboard `main` (the `narrativeAfter` of `CH6_INVENTORY_ENHANCEMENT_157.json`), so the Chapter 6 art pin and the inventory proofs keep holding.
- **`keptBeginAgain`:** the seven Chapter 6 and eight Chapter 7 fatal endings, and Chapter 7's surviving exit, keep BEGIN AGAIN. There is no Chapter 8.

## 4. Verification (local; Node 20.20.2, macOS, Chromium + Firefox)

Every step of `.github/workflows/storyboard-review.yml` passed locally at `8a8101b` (2026-12-20); this document changes no input. The three Chapter 7 suites now in the workflow, run 2026-12-20:

| Suite | Result |
|---|---|
| `ch7-assembly/qa-graph.mjs` | pass: 9 endings, 883 card witnesses, 33 alias witnesses, 300 die tests; nothing missing or unwitnessed (6 s) |
| `ch7-art-integration.mjs --check` | OK: the committed installation equals a fresh build (166 records, 69 proposal references, 133 conditional state entries) (2 s) |
| `qa-ch7-artwork.mjs` | 3,131 passed, 0 failed (166 records, 53 conditional references, 42 state pairs proved disjoint, 498 region composites) (14 s) |
| `export-death-presentations --check` | 37 entries |
| check-canon, the Chapter 5 and 6 suites, qa-sync, the Chapter 3 guards, qa-smoke, art-lab static | pass |
| qa-browser, qa-timeline, qa-ch5-browser, qa-ch6-artwork-browser, qa-artwork-preview, art-lab pages-site and browser | pass |

## 5. Merge order (after the owner's approval; game docs/116 section 13)

1. Merge this PR normally (never squash or rebase).
2. Re-pin the game to the merge commit with `sync.js pull --rev <merge>`. The content hash must not change. Run the content QA, then merge the game PR normally.
3. Reconciliation, as for Chapters 4–6:
   - step A: `assetPath` = `suggestedFilename` for the 161 file records, with the reuses pointing at their target;
   - the death export;
   - `sync.js publish --storyboard` from the merged game commit;
   - re-pin the game and drop `pendingArtBindings`.
4. Pages publication only with the owner's separate authorization.
