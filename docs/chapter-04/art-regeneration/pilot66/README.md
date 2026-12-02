# Pilot 66 — flooded Restroom: Eddie / towel-basket scale correction v02

**OWNER-REQUESTED FIX, UNSELECTED NEW REVIEW CANDIDATE (2026-12-01).**
Nate noticed that the passenger looked tiny and the floating towel basket
read like a wooden sign in the six-image Pilot 65 comparison. This targeted
v02 corrects **only the flood action**, not the already approved muted room,
plumber, dry/contained/active/crane states, or storyline.

**Subsequent owner disposition (2026-12-01):** Nate responded **“its ok,
lets continue”** to the v02 comparison. This accepts the scale/basket
correction as an ongoing **working review direction**, not final native-grid
production-art signoff. [Pilot 67](../pilot67/README.md) continues with six
new unselected action-state concepts.

## Compare

- [True 1×: prior small Eddie, v02 enlargement, standing Eddie scale reference](restroom_flood_eddie_scale_v02_1x_comparison.png)
- [Exact nearest 4× source vs v02 actor/basket](restroom_flood_eddie_scale_v02_exact4x_detail_review.png)
- [Candidate at native 314×206](restroom_flood_eddie_basket_scale_v02_1x.png)
- [Exact nearest-neighbor 1256×824](restroom_flood_eddie_basket_scale_v02_exact4x.png)

Original Pilot 08 removable single-Eddie/basket layer: **49×54 pixels**,
alpha bbox `(187,142,236,196)`. Native nearest-neighbor scale **1.22×**:
**60×66 pixels**, resulting alpha bbox `(182,130,242,196)`, maintaining
the original bottom waterline rather than moving the passenger toward the
viewer. A few additional connected 1× wicker/hull curves and restrained
contact/wake strokes make the enlarged object read as a basket rather than
a flat sign. The original sprite and all previous v08/P62/P65 frames are
preserved byte-for-byte for comparison.

Precisely **2,117 true native pixels** change relative to the Pilot 65
source frame; the half-open change bbox is `(179,130,248,202)`, completely
inside the authorized flood actor/basket ROI `(177,128,249,204)`. Every
pixel outside that ROI, including the entire room, still matches the prior
flood candidate byte-for-byte. The old actor and basket were removed using
their historical separate registered overlays, then the larger **single**
passenger/basket layer was composited over the same flood. No duplicate
Eddie, permanent character or new plumbing is introduced.

Rebuild and verify from repository root:

```bash
python docs/chapter-04/art-regeneration/pilot66/build_flood_eddie_scale_v02.py
```

The reproducible builder SHA-256-locks seven exact source images/overlays,
checks binary alpha, verifies **314×206 opaque RGB**, preserves only the
prior **57-color palette** (no extra colors), enforces the exact local change
box, writes exact nearest 4× and checks pixel-perfect round-trip.

This is a necessary **source-derived scale and silhouette correction**, not
independent fully hand-crafted native-grid production art. The nearest
enlargement, facial anatomy, wicker structure, story-state registration and
water interaction still need owner visual review and later final art craft.
No integration, selected art, story, registry, private game, publication or
PR merge is authorized. The Boiler pair remains the only **2/16 final
visual-art signoffs, with 0/16 replacements integrated**.
