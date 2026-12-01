# Pilot 65 — conditional-action registered six-image native touch packet

**UNSELECTED / GROUP REVIEW PENDING.** Following Nate's **“All good.
Continue.”** on all six Pilot 64 directions, this batch makes narrowly
located true-1× contact changes on six *already established* conditional
states. No state change, new actors, layout change or integration is inferred.

**Subsequent owner correction (2026-12-01):** Nate flagged the *flood* rider
as too tiny, with his towel basket reading like a floating wooden sign.
The 62-pixel flood touch below therefore remains an archived comparison;
[Pilot 66](../pilot66/README.md) introduces a larger single-Eddie/basket
**v02 unselected correction**. No Pilot 65 group-wide final art approval is
inferred from this feedback.

## Review both scales as one packet

- [Six full source-vs-touch frames at actual 314×206 1×](pilot65_six_conditional_1x_source_vs_native_review.png)
- [All six localized 4× nearest-neighbor details](pilot65_six_conditional_exact4x_contact_review.png)
- Every `*_1x.png` candidate has an exact **1256×824** `*_exact4x.png` pair.

| New source-derived 1× candidate | Locked prior direction | True changed pixels / half-open bbox |
| --- | --- | --- |
| `restroom_contained_actor_contact_v01_1x.png` | P10 v08 contained, 57c; older kneeling plumber + **one** young standing Eddie | **53 px** `(65,131,112,175)` — existing arm, trouser, boot/shoe contact and silhouette *interior* only. No water jet. |
| `restroom_active_actor_contact_v01_1x.png` | P62 approved working active touch, 57c | **53 px** `(65,131,112,175)` — **exact same actor-pixel changes as contained**, with P62 jet mask preserved bit-for-bit. |
| `restroom_flood_basket_contact_v01_1x.png` | P62 approved working flood touch, 57c | **62 px** `(185,179,244,201)` — single Eddie's planted boots, existing basket reed and a few restrained water contact strokes. **No second Eddie.** |
| `restroom_crane_anchor_contact_v01_1x.png` | P61 v09 approved working four-cable crane, 57c | **73 px** `(65,44,307,175)` — the common 53 actor pixels **plus** existing four lower cable attachment eyes. One hoisted enclosure; toilet remains downstairs; no fifth cable. |
| `passage_porter_contact_v01_1x.png` | P62 approved passage action on P54 background + P25 porter, 98c composite | **46 px** `(58,128,129,158)` — existing porter grip, suit and cart/boot contact, clipped to locked opaque actor alpha. No changed pixels outside actor mask. |
| `corridor_flood_placard_contact_v01_1x.png` | P62 approved flood direction, 40c | **110 px** `(175,190,243,200)` — existing floating placard underside and muted water contact. STAFF signage, attendant, dry state and architecture remain untouched. |

This packet addresses **state continuity**, not independent full-image
pixel-art authorship. It does not represent final production signoff. The
Restroom's twelve-node conditional integration, water persistence, contained
identity read, four-cable crane choice and remaining dialogue/Focus A staging
are separate production questions.

## Source-locked, reproducible checks

From repository root:

```bash
python docs/chapter-04/art-regeneration/pilot65/build_conditional_state_native_contacts.py
python docs/chapter-04/art-regeneration/audit_review_grid.py
```

The Pilot 65 builder SHA-256-locks all six prior RGB source candidates plus
the approved Restroom empty reference, empty Service Passage and registered
porter/chair RGBA; asserts **314×206 opaque RGB**; uses **only existing
per-source palette colors**; checks every changed coordinate lies within a
declared action region; and verifies every exact-nearest-neighbor 4× output
round-trips perfectly.

Most importantly:

- Contained, active and crane inherit **identical worker edits**, and
  active-minus-contained retains the prior exact water-jet difference mask.
- Crane-only new pixels remain in the approved top-right rig box; empty-room
  geometry and the fixed toilet are unchanged.
- All porter action pixels **outside the existing 0/255 actor alpha mask**
  equal the already approved Pilot 62 empty Service Passage, with the old
  actor's silhouette/placement/bbox preserved.
- Restroom flood retains one Eddie and the previous basket scene; Public
  Corridor flood retains its original sign/actor and 40-color palette.
- The existing 21-pair cross-environment audit remains a separate baseline,
  and exact 4× is **technical QA, not proof of final pixel-art craft**.

**Open gates:** finish all native masters at full-scene quality, refine actor
anatomy/props at 1×, separately approve each action state, complete node
mapping in later authorized integration, and obtain final production-art
signoff for each applicable image. Boiler Room and Access Pilot 59 are still
the only **2/16 final visual signoffs; 0/16 replacement environments
integrated**. Nothing in this review packet touches `assets/selected`,
story JSON, registry, private game, publication or PR merge. PR #60 stays draft.
