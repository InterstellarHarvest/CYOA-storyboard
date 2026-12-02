# Pilot 74 — Grounded action states on the latest Chapter 4 room plates

**Six review-only conditional scenes; no canonical integration or final-art
signoff.** This packet reconciles the accepted-working **Pilot 72 grounded
NPCs** with small, separately accepted-working **Pilot 63/64 native-grid
background corrections**. Nate's recent “all good, continue” keeps those
directions moving but is not blanket approval of independent final production
masters or a request to merge the draft PR.

## Open the six-image batch

- [`pilot74_six_actions_current_backplates_1x_review.png`](pilot74_six_actions_current_backplates_1x_review.png) —
  six complete native **314×206** scene pairs. LEFT: the latest quiet room;
  RIGHT: the exact same room with the existing grounded P72 figure/prop layer.
- [`pilot74_six_actions_exact4x_detail_review.png`](pilot74_six_actions_exact4x_detail_review.png) —
  six nearest-neighbor **4×** actor/floor/prop detail crops. Look at hands,
  shoes, wheels, carpet and stair railing; no new character-detail density.
- `*_reconciled_v08_1x.png`, `*_reconciled_v08_exact4x.png` — six complete
  viewable scene candidates plus exact 1256×824 companions.
- `pilot74_action_backplate_reconciliation_receipt.json` — exact SHA-256
  source/result dependencies, counts, palette and occlusion accounting.

## Why this pass was needed

Pilot 72 solved staging issues on older, owner-accepted quiet plates, but the
latest **native-pixel finishing touches had been committed separately**:

| Conditional scene | New quiet background carried forward | Updated native pixel clusters |
| --- | --- | ---: |
| Service Alley / sofa procession | P64 overhead pneumatic tube coupling | 38 |
| Service Alley / reversing delivery | **Same** P64 alley plate | 38 |
| Loading Lane / staircase crew | P63 stair dolly wheel hubs | 10 |
| Loading Dock / wedding cake trolley | P63 chandelier hoist chain | 147 |
| Ballroom / organizer + florist | P64 piano platform front lip | 83 |
| Upper Salvage / clipboard clerk | P64 two suspended-stall cable eyes | 20 |

Every image now uses the *same* room pixels as its newest working quiet
master. The P72 source actor, action pixel placement, skin/clothing detail,
foot contact, floor shadow, prop overlaps and salvage rail depth are **exact
unchanged binary-alpha sprites**. No part of the room is generated again;
approved perspective/signage, furniture and environmental palette survive.

The sole overlap is **three** Loading Lane pixels at `(189..191,157)`:
the existing mover's touching hand is in front of three newly polished stair
dolly accents. That is a deliberate object-depth occlusion, not a lost or
misplaced background repair. In the empty Loading Lane those ten wheel pixels
remain intact; in the action state seven are visible and three sit behind the
worker. Every other quiet-plate touch remains visible in the action version.

## Pixel contract

The reproducible `build_action_backplate_reconciliation.py` validates:

1. SHA locks on every old plate, latest working plate, Pilot 72 conditional
   alpha layer and prior complete conditional frame.
2. Compositing the original P72 action over the older plate recreates Pilot
   72 exactly. Compositing the **same bytes** over the newer plate creates the
   new candidate with no actor rescaling, retouch or replacement.
3. No changed quiet pixels outside the action mask; the result differs from
   P72 only by background touch-ups that are actually visible in front of the
   plate (333 changed pixels across the six scenes, plus three intentionally
   hidden behind a hand).
4. Every output is opaque RGB **314×206**, uses colors already present in its
   new room's approved-working palette (40 except Ballroom's 64), and has
   an **exact lossless nearest-neighbor 1256×824** counterpart.

Rebuild from repository root:

```sh
python docs/chapter-04/art-regeneration/pilot74/build_action_backplate_reconciliation.py
```

## What is **not** inferred

- None of the six action images is newly final-signed-off native production
  art. This is alignment and material-continuity work on working candidates.
- The two Service Alley actions remain **mutually exclusive conditional
  states**, never both baked into the same empty room.
- The five latest quiet backplates, P72 figures, older references, selected
  assets, story JSON, art registry, private game and published storyboard are
  byte-untouched.
- The Pilot 59 Boiler pair remains the only **two of sixteen** Chapter 4
  environments with explicit owner final visual approval; **zero** replacement
  environment masters have been integrated.
- Draft PR #60 stays open, unmerged and review-only. Later production signoff
  and a separate integration authorization are still required.
