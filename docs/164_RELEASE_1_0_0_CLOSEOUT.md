# Out of Order 1.0.0: the released game and this storyboard

1 January 2027. An administrative record. No story, choice, item, condition, artwork, binding, chapter status or ending is changed by it.

## The released game

| | |
|---|---|
| Play | https://interstellarharvest.github.io/out-of-order/ |
| Release | [1.0.0](https://github.com/InterstellarHarvest/out-of-order/releases/tag/1.0.0), channel `approved` |
| Game commit | [`be865cc6ec41514bbf3fd76d0783cba0d4cc1f20`](https://github.com/InterstellarHarvest/out-of-order/commit/be865cc6ec41514bbf3fd76d0783cba0d4cc1f20) |
| Content hash | `bda2d36be529b3ca3419ee620abb1e00cffbaec694c7f59e98514beaf5de35b2` |
| Content version | 198847799 |
| Made from this storyboard at | `d4c8fd5f938e726aa4def0cd2321de10de8ea4c7`, the merge of pull request 108 |

## What this closeout changes

- `story/game-integration.json` and the image sources in `story/artwork-preview.json` name the released build. They named a review build of 30 December 2026. Both were written by the game's `tools/story-sync/sync.js publish`, run on the released commit. All 627 images have the same bytes, paths and statuses as before.
- The Chapter 6 inventory register names the same build in `integratedByGame`.
- The README no longer calls the game private, and links to it.

## The pin stays

The game stays pinned to `d4c8fd5f`. This closeout moves the storyboard's `main` past that commit, and that is expected. None of the files the game reads is changed: the manifest, the ten chapters, the items, the artwork records, the layout, the death popups and the sync contract are the same bytes as at `d4c8fd5f`. Do not re-pin the game for this commit.

A later change of the story starts here as usual ([docs/105](105_CANONICAL_SYNC_PIPELINE.md)), and reaches players only through a new version of the game.
