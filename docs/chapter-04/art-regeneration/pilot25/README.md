# Chapter 4 / Pilot 25: approved Lobby + Service Passage detail pass v02

**Status: UNSELECTED review checkpoint.** This is a conservative, strictly
localized native-pixel refinement of the *previously accepted composition
directions*, not a new image concept and not a final independently authored
master. It supersedes neither owner-approved canonical assets nor Pilot24.

## Scope — approved directions only

- **Lobby:** preserves the accepted camera, wall layout, restroom doors,
  flowers, ducts, brass hotel bell, floor and carpet. Reworks only the
  already-existing auction podium front to resolve Pilot24's flat wood face.
  A bevel/inset, wood grain and gavel are painted on the **314×206 grid**.
  Exactly **709 output pixels** differ from Pilot24 v01; the palette retains
  **at most 64 RGB colors**. Existing main-scene reuse is 29 nodes.
- **Service Passage:** preserves the accepted empty 15-node environment,
  exact actor silhouette, positioning and approved scale against the STAFF
  door. Direct native-pixel edits clarify cap, collar, pushing arm, hand,
  leg/sole planes, chair upholstery and dolly hardware. Exactly **239
  foreground RGBA pixels** change. The foreground's **binary alpha bytes
  remain identical** to Pilot24, including its same bounding box
  `(54, 84, 131, 160)`.
- **Registration:** the empty passage is byte-identical to Pilot24. Every
  empty/action pixel outside the unchanged foreground mask is asserted
  byte-identical. The comparison includes selected Ch2 and approved Ch5 B10
  references, and actual **1× plus nearest-neighbor exact 4×** views.

No third scene, Restroom redesign, color reinterpretation, extra character,
story edit, registry edit, canonical replacement, game edit, merge or
publication was performed. The unapproved saturated Restroom generation
was specifically excluded and does not appear in this pilot.

## Look first

1. `approved_pair_v02_1x_ch2_ch5_comparison.png`: v01/v02 Lobby and
   empty/old/new Service Passage side by side; Ch2 and approved Ch5 craft.
2. `lobby_approved_native_detail_v02_1x_exact4x_review.png`: podium at
   true 1× and exact 4×, with v01 for direct visual judgment.
3. `passage_approved_native_detail_v02_1x_exact4x_review.png`: unchanged
   corridor composition, improved action at 1×/4× beside v01.

To reproduce from repository root, with Pillow installed:

```bash
python docs/chapter-04/art-regeneration/pilot25/refine_approved_pair.py
```

The script reads Pilot24's output, paints only deliberate grid-level clusters,
asserts dimensional/color/alpha/background constraints and writes images only
to this review folder. It never regenerates or silently invents artwork.

## Remaining gate

The source-derived architecture and actor remain **hybrid pixel paintovers**
rather than independently crafted final 314×206 masters. They are safe to
review as accepted-*layout* finish tests; they are **not approved final-image
selections**. Continue detailed production only along Nate's accepted visual
direction and stop for his eyes whenever a new substantive visual choice is
required. Overall Chapter 4 remains **16/16 composition directions assessed,
0/16 final native masters selected/integrated from the redo**.
