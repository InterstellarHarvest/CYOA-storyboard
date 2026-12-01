# Pilot 73 — High-reuse Chapter 4 main-scene family preflight

**Review-only, not final art selection and not integration.** This packet
consolidates eight current working images from three high-reuse environments:
Lobby, Restroom (empty/contained/active/flood/crane) and Service Passage
(empty/porter-chair). It follows the Pilot 72 grounded NPC staging pass,
which Nate acknowledged with “ok contnue” as permission to continue the
working review, not explicit final-art or integration signoff.

## What to inspect

- [`pilot73_eight_state_native_1x_review.png`](pilot73_eight_state_native_1x_review.png)
  — all eight latest candidates at **true 314×206 native size**, plus the
  approved Chapter 2 lower-irrigation and Chapter 5 B10 visual benchmarks.
- [`pilot73_native_exact4x_six_detail_crops.png`](pilot73_native_exact4x_six_detail_crops.png)
  — exact nearest 4× local details: Lobby lectern, two Restroom workers,
  active water, wicker basket and flood wake, four-cable crane, Service
  Passage porter/chair grip. No smooth zoom or new pixel painting.
- [`pilot73_high_reuse_state_receipt.json`](pilot73_high_reuse_state_receipt.json)
  — source SHA-256 locks, action-mask metadata, transition pixel counts and
  a read-only proposal for all twelve Restroom story beats.

## Consolidated working candidates

| Environment/state | Current review candidate | Notes |
| --- | --- | --- |
| Lobby | Pilot 64 podium contact over Pilot 25 layout | Still needs **final production-art visual signoff** |
| Restroom empty | Pilot 06 v04 muted 40c room | Never use the rejected oversaturated treatment |
| Restroom contained | Pilot 65 actor-contact version of Pilot 10 v08 | Distinct older kneeling plumber and one young standing Eddie; no jet |
| Restroom active | Pilot 65 actor + Pilot 62 jet touch | Same two workers; jet is the only contained-to-active change |
| Restroom flood | Pilot 66 enlarged single Eddie/basket | One Eddie on curved wicker basket; plumber at sinks; flooded floor |
| Restroom crane | Pilot 65 four-cable anchor + Pilot 61 hoist | Same two workers; one cubicle suspended, toilet below, four cables |
| Service Passage empty | Pilot 62 native STAFF sign over Pilot 54 v02 | Reusable 48-color background, no actor |
| Service Passage porter/chair | Pilot 65 contact on same Pilot 62 empty room | Existing porter scale and actor bbox `(54,84,131,160)` retained |

All eight are **unchanged existing images**. No new person, prop, palette,
architecture, story beat or source-source drift is introduced in Pilot 73.
The newest Pilot 72 service-alley, loading, ballroom and salvage action states
remain separate review candidates; the two final-approved Pilot 59 Boiler
images also remain entirely untouched.

## Five explicitly removable action layers

The builder creates four **Restroom exact-base delta** overlays:

- `restroom_contained_exact_base_delta_v01_rgba.png`
- `restroom_active_exact_base_delta_v01_rgba.png`
- `restroom_flood_exact_base_delta_v01_rgba.png`
- `restroom_crane_exact_base_delta_v01_rgba.png`

Each is binary-alpha RGBA, native 314×206. Compositing it once over the
byte-locked Pilot 06 v04 empty room reconstructs its corresponding later
state **exactly**, without changed pixels elsewhere. The active jet changes
**158 pixels** relative to contained, only in bbox `(86,125,132,159)`; the
crane changes **2,360 pixels**, only `(265,5,311,90)`. The flood action is
larger by design, covering water, actor relocation and basket interaction.

**Important distinction:** these are *exact-base difference masks*, not
independent semantic silhouettes safe for arbitrary future room redraws.
The action must replace the previous state against its pinned empty room,
not be cumulatively composited over another action. If the base changes,
these overlays must be regenerated and visually checked rather than pasted
uncritically.

The fifth overlay, `passage_porter_semantic_action_v01_rgba.png`, uses the
original Pilot 25 **semantic actor alpha**, not a simple RGB difference mask.
Its pixel colors are taken from Pilot 65's latest unselected review action.
It reconstructs that exact scene over the Pilot 62 empty passage and does
not modify one pixel outside the original actor silhouette.

## Story-state contract still open

The immutable `story/chapters/chapter-04.wip.json` has **120 nodes**, exactly
**12** referencing the Restroom scene. The receipt preserves a **proposed**
association of these nodes with contained/active/flood/crane/fatal art.
The four important within-node transitions are:

1. Plumber dialogue: contained → active at the jet.
2. Stall claim: contained → crane when four cables engage.
3. Wheel return: active → contained, with leak persistence unresolved.
4. Key-master inspection: active → contained after isolation, with timing
   still unresolved around its separate Focus A image.

There is no automatic engine contract for those switches in this art-only
branch. The separate fatal image is not a Restroom action state, and the
empty room may never be visible as a standalone narrative beat. No scene
registry, storyboard JSON, private game, selected asset or chapter transition
has been altered. Mapping and selection are for later authorized integration.

## Technical tests and signoff boundaries

Run from repository root:

```sh
python docs/chapter-04/art-regeneration/pilot73/build_high_reuse_family_preflight.py
```

The script verifies SHA-256 of every source; 314×206 opaque RGB; native palette
counts; exact nearest-neighbor 4× round-trip; binary-alpha scene layers;
pixel-perfect state reconstruction; state-only active and crane transitions;
exact Service Passage actor-region isolation; and the twelve-node story set.

Only **two** Chapter 4 environment images—Pilot 59 Boiler Room and Access—
have explicit owner **final visual production-art signoff**. All eight high-reuse
working images here and Pilot 72 NPCs need their own visual production
selection before any promotion. **0/16 replacement environments integrated.**
Draft PR #60 stays open and unmerged.
