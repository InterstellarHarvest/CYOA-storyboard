# B31 — Chapter 5 boathouse payoff: final narrative/art presentation beat

**Status: storyboard review draft.** This is a small follow-on to [B30 selected-scene PR #81](https://github.com/InterstellarHarvest/CYOA-storyboard/pull/81). It resolves the one known selected-art timing gap without changing any approved image bytes, inventing new outcomes, or integrating the private game.

## Intended storyboard sequence

| Display card | Scene artwork | Authored action / state |
| --- | --- | --- |
| `ch5_boathouse_far_landing` | Approved B07 **intact** restroom | Player stands on the solid landing, sees the toilet |
| `ch5_boathouse_toilet_collapse` | Same **intact** restroom | Stored boat starts, overshoots, breaks through partition and knocks toilet; floorboards start to fail |
| **`ch5_boathouse_collapse_aftermath`** (new) | Approved B07 **damaged** opaque `collapse_aftermath` replacement | Floor tears, toilet drops into lake, final bubble, park recording, rear-exit choice; existing two flags set on entry |
| `ch5_boathouse_rear_walk` | Approved collection-bay background | Existing rear path and onward property-station route |

The two selected restroom PNGs are shown below for composition continuity; these are **the same B07 approved native pixels**, not regeneration or an inferred 4× master.

| Intact | After impact |
| --- | --- |
| ![Approved intact B07 cubicle](../../../../assets/selected/pending-integration/scenes/security_park/boathouse_restroom.png) | ![Approved B07 collapse aftermath](../../../../assets/selected/pending-integration/scenes/security_park/boathouse_restroom/states/collapse_aftermath.png) |

The original `ch5_boathouse_toilet_collapse.text` array is preserved **verbatim in reading order** when the two cards are rejoined with the original paragraph break. The regression check compares their reconstructed JSON to the exact prior SHA-256 (`22569f5187deef803d47a56721d1f17bb74ed831e9ee8cbe7b885224ef2e033b`). The extra **CONTINUE** is the only new choice; no checked card, dice threshold, choice branch, injury, death, inventory action, dialogue line or ending changes. The existing `ch5_boathouse_toilet_destroyed` and `ch5_boathouse_rear_exit` flags now commit on entry to the aftermath card, not before the visual damage occurs. The direct boat-dispatch route still never observes the toilet collapse.

`story/artwork.draft.json` binds `scenes:security_park/boathouse_restroom#states:collapse_aftermath` by `selection.at: ["chapter-05:ch5_boathouse_collapse_aftermath"]`, consistent with the storyboard's existing scene-state convention. **Runtime `assetPath` stays null.** The old intact scene remains the base on all earlier nodes. The after-state is not a 13th death or a fatality popup; the 12 existing death vignettes still display at native 314×206 × **2×**, scenes at exact **4×**.

## Verification

From the repository root:

```sh
node docs/chapter-05/art-selection/B31/qa-boathouse-timing.mjs
node tools/sync/check-canon.mjs
node tools/storyboard/qa-ch5-chapter.mjs
```

- Timing/prose/preview-hash and complete selected-art audit: **PASS**, 83 records / 66 distinct SHA-256-verified native PNGs; every one of the 56 story scene identifiers and all 12 death art identifiers has an approved preview, with no runtime path invented.
- Canonical storyboard check: **PASS**, 6 chapters / 499 nodes / 871 routes / 380 catalog art records / 303 previews.
- Chapter 5 exhaustive audit: **PASS**, 13,335 assertions; now 181 nodes, 300 choices (+4 contextual USE/SHOW entries); unchanged 24 hidden-check commitments in 21 families, 12 fatal presentations, four nonfatal endings, unchanged 51 preserved records and all eight starting-state profiles.
- Diff scope: Chapter 5 story node text/links/flag timing, the one scene-state selector/notes, timeline grouping, source-to-node mapping and this B31 verification documentation only. **No PNG changes or Chapter 1–4 edits**.

The real-browser browser QA needs its Playwright browser executables in a capable CI environment; it is not substituted by the JSON QA.

## Still required to say *production-final*

1. **Pixel-craft gate 129:** The approved B00–B30 file selections are frozen, but their source provenance contains high-resolution-image reductions. The separate standard requires intentional native-grid reconstruction and Chapter 2 comparison. Exact hashes, restricted palettes and mechanical QA do **not** constitute that proof. Remastering would change approved pixels and require a consolidated owner visual review; no waiver or native authorship is assumed here.
2. **Game display and engine acceptance:** The private game must import the 83 approved art records into production paths, interpret the B31 `selection.at` replacement at node entry, display normal scenes at exact 4×, fatality vignettes at 2×, and portrait and inventory assets at their own sizes. Verify the six-visible-slot behavior and the disabled-item-reason presentation requirement (game issue #29). None is implemented in this public storyboard branch.
3. **Final chapter title and release:** `Park Security` is provisional. Do not invent a settled title, set `notForGameplay:false`, mark assets `integrated`, merge the PR stack or publish the private game before the owner and gameplay release gate.

This B31 change closes the known **storyboard narrative/image-timing** gap; it does not pretend to close independent craftsmanship and game-integration work. Review/merge the stacked proposals only after those gates are expressly resolved.
