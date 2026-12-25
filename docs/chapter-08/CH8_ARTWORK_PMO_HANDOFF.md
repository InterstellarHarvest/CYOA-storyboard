# Out of Order — Chapter 8 Artwork PMO handoff
Owner: Nate · 2026-12-25 · Chapter 8 — There Goes the Neighborhood

## Authority and constraints
The 60-node narrative draft at review commit `16bef4177759216e246fe008dcb40a29f62784af` is owner-authorized to appear in the public storyboard. Use the **published storyboard main revision** containing this document (pin the actual SHA at takeover) and a dedicated `art/ch08-neighborhood-review-20261225` branch. Narrative is published for production review, not gameplay activation. Chapter 9 is the final chapter and begins outside the player's actual front door.

- Read `story/chapters/chapter-08.draft.json`, `docs/chapter-08/CH8_NARRATIVE_CHECKPOINT.md`, `docs/chapter-08/CH8_NARRATIVE_PRODUCTION_REGISTER.md`, `docs/105_CANONICAL_SYNC_PIPELINE.md`, and `docs/129_PERMANENT_PIXEL_ART_PRODUCTION_STANDARD_20261122.md`. Read the Chapter 7 final approval and artwork bindings to preserve established continuity.
- Use `story/artwork.draft.json` as the canonical list of Chapter 8 art briefs, with new records initially not-started, no selected path/preview, and existing `transportation/residential_street` reused directly. Keep a review/production register with each candidate, exact native dimensions, SHA-256, revision, node binding, approval status, and review path. Never mark an unreviewed candidate approved.
- Create original artwork; no new human NPC sprites are commissioned. The familiar neighbor speaks off-screen. Keep actual residential, domestic retro-futurist character and technological absurdity; not a second exposition, not generic 1950s nostalgia. Preserve the approved Chapter 7 residential street exactly.
- Main scenes 314×206 opaque, exact nearest-neighbor 4× review; Focus A 564×278 opaque separately authored; inventory transparent 96×96 hard binary alpha plus opaque 565×451 inspect; fatal aftermath 314×206 opaque, native and 2× nearest-neighbor review. Avoid enlarged/downsampled faux pixels, excessive detail, blur, wide uncontrolled palettes, flat colors, and dark NPC outlines. Match approved Chapter 5/7 density and Chapter 2 craft; signs readable, balanced I/T line weight, aligned with perspective; tiny inventory marks intentionally nonreadable. No protagonist face, gore, or baked popup text/UI.
- Maintain exact background/device continuity for any necessary action variant. Avoid commissioning state-specific art solely because narrative choices differ: use base scene and text unless an actual visible state is important. Retain all approved historical assets byte-for-byte. Present sensible multi-image batches, fixing all issues across the chapter when an owner identifies a recurring defect. Commit coherent review checkpoints; check context before new batches.
- Only generate/revise Chapter 8 artwork. Do not modify narrative, alter earlier assets, activate gameplay, merge, deploy, or start Chapter 9 art without separate authorization. Ask the owner only for substantive creative decisions, then continue autonomously.

## Planned production coverage
38 new records: 17 main, 11 Focus A, six views of three inventory items, four fatality aftermaths; one existing approved main scene directly reused. No portraits or additional state variants presently required.

Suggested batches (subject to review; order follows narrative, so continuity is established before close-up/fatal variations):

| Batch | Contents | New records |
| --- | --- | ---: |
| A | Pavement works, pedestrian crossing, neighbor gate/garden; reconditioner and irrigation detector focus | 6 |
| B | Local shops, automatic grocer, next block; bottle return and post box focus; local service token slot/inspect | 7 |
| C | Utility crossing, fixed footway, residential lane, arrival terminal; bridge control and indicators focus | 6 |
| D | Newspaper distributor, residential houses, household refuse/repair truck; headline, sample, repair exchange, refuse label focus; bulletin and washer slot/inspect | 11 |
| E | Last houses, street lighting, front-door exterior; lighting control focus. Preserve the home exterior as the Chapter 9 continuity anchor without revealing interior. | 4 |
| F | Four distinct fatality aftermaths: SURFACE RESTORED, DEPOSIT RECEIVED, NO INTERRUPTION TO SERVICES, BREAKING NEWS | 4 |

Keys/status and precise visual needs are in the canonical catalog and production register. Fatality popup wording is draft pending owner review; no game export entry for Chapter 8 while notForGameplay is true. Do not invent additional states or pickups. When reviewing artwork, show native and prescribed runtime scale and provide direct PNG links rather than base64 transfers.

## Completion and handoff
Read the public Chapter 8 dropdown, verify all 60 nodes and the full 38-record brief set. Produce and review batches, track owner approvals, and reconcile every scene/focus/item/death requirement against the narrative. At closure, deliver an approval register, candidate-to-node bindings, native validation, exact source hashes, and an integration handoff. No artwork or gameplay activation until separately authorized. 
