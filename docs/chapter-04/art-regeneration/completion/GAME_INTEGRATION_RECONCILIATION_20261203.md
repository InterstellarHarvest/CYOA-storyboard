# Chapter 4 redesign + continuity — game integration reconciliation (2026-12-03)

This is the stage that the [storyboard integration receipt](STORYBOARD_INTEGRATION_RECEIPT_20261201.md) and the [continuity handoff](continuity_20261202/OWNER_APPROVAL_AND_HANDOFF.md) defer until "an actual merged game build is verified".

**The game build:**
- `InterstellarHarvest/out-of-order` main `d1088349fd69edf1f7e8f91018d463def7dd2e4c`.
- It is the normal merge of game PR #33 (issue #32), with parents `f8bb064` + `3f65ea1`. Its tree is identical to the PR head that passed PR CI run 47213968332 (content + Chromium and Firefox browser suites).
- It consumes storyboard `5f6c255` (the PR #85 merge), Prologue–Chapter 4, with content `9da6439f87df`. Chapter 5 is not consumed.

The game record is game `docs/108_CHAPTER_04_MAIN_SCENE_ART_REDESIGN_INTEGRATION.md`, sections 1–12.

## What this changes

`tools/story-sync/sync.js publish` ran from that merged commit and was committed unedited. It changed:

| Record set | Status | Why |
|---|---|---|
| 24 bound redesign states (`scenes:grand_bellevue/<scene>#states:redesign_20261201_*`) | approved → **integrated** | The game build shows each at its node-selected nodes, byte-identical to the receipt |
| 4 quiet aliases (`refreshment_table`, `wedding_entry`, `bridal_corridor`, `freight_lift` `#states:continuity_20261202_quiet`) | approved → **integrated** | Node-selected at the six approved nodes, byte reuses of approved redesign frames |
| 6 unbound redesign bases (restroom, ballroom, loading dock, loading lane, service alley, upper salvage) | stay **approved** | `selection: null`; no authored node shows them. The receipt forbids labelling them integrated |
| 6 continuity frames (`lobby_doors_removed`, `lot61_open`, `lot61_packed`, `boiler_relieved`, `boiler_inspection_hold`, `boiler_staff_access`) | stay **approved** | `selection: null`. The game shows them through its own beat-timed references, listed under `references` in `story/game-integration.json`, not as node-selected states |

Other changes:
- `story/game-integration.json` now names game `d1088349fd69`, storyboard `5f6c255`, content `9da6439f87df`: 241 images and 23 references. The previous report named `446a795`.
- `story/artwork-preview.json` updates provenance only.
  - 213 existing previews now cite the build.
  - The 28 newly integrated previews cite their exact game file.
  - No preview file, SHA-256, size or key changed, and the art's storyboard origin remains in `story/artwork.draft.json` and the receipts.

No PNG, narration, choice, reference, portrait, death record, Chapter 5 record or unconsumed record changed. No artwork was produced.

## Verification

| Check | Result |
|---|---|
| Game PR #33 CI 47213968332 (head `3f65ea1`, tree = main `d108834`) | content + Chromium/Firefox browsers: success |
| Game main push QA 47229853484 (`d108834`) | content: success (browsers skipped on main pushes by policy, docs/105) |
| Game, at merged main: `import.js --verify`, `sync.js verify --online`, `sync.js status` | up to date, content `9da6439f87df`; story/ = canonical `5f6c255` (re-projected); in sync with storyboard main |
| Game, at merged main: `validate_ch04_redesign.js`, `validate_assets.js` | 529/529, 62/62 |
| `check-canon` | OK (233 integrated, 26 reused, 94 approved); game build `d1088349fd69` consumed `5f6c255` (241 images) |
| `qa-ch5-later-section`, `qa-ch5-chapter` | pass (13335 assertions) |
| `qa-sync`, both Chapter 3 integration-state suites, `qa-smoke`, death export `--check`, prologue `qa-static` | pass |
| `qa-browser` | 26/26 |
| `qa-timeline` | 136/136 |
| `qa-ch5-browser` | 28/28 |
| `qa-artwork-preview` | 64/64 |
| Prologue art-lab Pages site, art-lab browser | 70/70, 106/106 |

The storyboard results are every `storyboard-review.yml` step, run locally (macOS, Node 20.20.2, Chromium + Firefox).

## Next (game side, after this merges)

1. Re-pin the game to this PR's merge commit.
2. Flip the game QA expectations that are pinned to "never integrated before a game report" (`validate_story_import.js` `REDESIGN_STATUS`, `validate_ch04_redesign.js`).

That is the #27 precedent (game PR #30).
