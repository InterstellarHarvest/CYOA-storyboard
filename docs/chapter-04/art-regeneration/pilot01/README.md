# Chapter 4 main scene regeneration — paired pilot v01

**Status: UNSELECTED COMPOSITION CONCEPTS. No final native-pixel approval.**

The first pilot deliberately pairs the **Lobby** (architecture/reuse, 29 Chapter 4 nodes)
and **Service Passage** (human/furniture-scale and corridor reuse, 15 nodes). The
Restroom is queued next, after the paired pilot establishes a consistent direction.

## Open these first

- [Paired native-size overview](pilot01_paired_native_overview.png): old vs new vs
  selected Chapter 2 vs latest approved Chapter 5 B08.
- [Lobby 1x + exact-4x comparison](lobby_review_v01_1x_4x.png).
- [Service Passage 1x + exact-4x comparison](service_passage_review_v01_1x_4x.png).
- [Service Passage temporary chair-and-porter action 1x + exact-4x study](service_passage_action_review_v01_1x_4x.png).
- [Lobby full exact-4x diagnostic](lobby_concept_downscaled_exact4x_v01.png) and
  [Service Passage full exact-4x diagnostic](service_passage_concept_downscaled_exact4x_v01.png).

These comparisons show composition and scale feasibility. They are **not** evidence
of hand-authored native pixel clusters; the concepts still have high source color
counts, resampling artifacts and finer detail than Chapter 2/5 production standards.

## Locked reference snapshots

- Chapter 4 approved source: storyboard `main` at
  `428a3d63412f470bbd9bbb5c0f772c511661ba32`,
  `assets/selected/art/scenes/grand_bellevue/{lobby,service_passage}.png`.
- Selected Chapter 2 workmanship references:
  `assets/selected/art/scenes/biology_park/conveniences_bureau.png` and
  `assets/selected/art/scenes/biology_park/lower_irrigation.png`.
- **Equally important visual-direction reference:** Chapter 5 approved B08 at
  `532aa4d8759ebeb06913f03478f8df9d2099f266`, specifically
  `internal_gate_design_v03_314x206.png` and `bin_recess_design_v03_314x206.png`.
  These designs are owner-approved but **not** independently native-grid-crafted
  selected masters; do not misstate that provenance. Copies here preserve exact
  reference PNG bytes. Chapter 5 B09 PR #59 was still awaiting visual approval
  at the start of this pilot. Recheck newer approved Chapter 5 work at **every
  new batch**; do not freeze these references as Chapter 5 continues in parallel.

## Narrative and composition decisions

| Scene | Original defect | Proposed spatial solution | Pending owner judgment |
| --- | --- | --- | --- |
| Lobby | Crowds and peripheral objects blur into low-focus forms; 2,542 colors; weak restroom-door hierarchy | Clear restroom destination, unoccupied podium, flowers and chandelier. Door removal, guests and Lot 61 pod remain temporary/story-led | Does the concept feel sufficiently deep and grand? Is the podium too large or cramped? |
| Service Passage | Huge chair and awkward porter are baked into a scene reused 15 times; transport action has poor proportions | Empty base corridor with a clear moving lane, left stairs, staff route, boiler door and restrained crates. Chair/porter belongs in a limited conditional-state study | Is the boiler door overly prominent? Can chair and porter be staged with coherent human scale in this corridor? |

The **Service Passage action concept v01** is separate from its reusable empty
background. It demonstrates one porter and a human-scale Lot 31 chair on a small
dolly, but its 1× anatomy and clusters still require deliberate native-grid
production. The Lobby similarly needs
a later door-removal and Lot 61 state dependency audit. Concept approval is not
permission to register or substitute an image in any narrative node.

## Source and rendering provenance

- `lobby_concept_source_v01.png`, `service_passage_concept_source_v01.png` and
  `service_passage_action_concept_source_v01.png` are image-generation **layout
  reference concepts**, each 1548×1016 RGB.
- `*_concept_downscaled_1x_v01.png` are **314×206** display-size previews reduced
  with Lanczos solely to evaluate scene readability, not native-grid masters.
- `*_concept_downscaled_exact4x_v01.png` are **1256×824** exact nearest-neighbor
  4× enlargements of those previews.
- `*_review_v01_1x_4x.png` and `pilot01_paired_native_overview.png` are layout
  sheets built without modifying approved or reference source imagery.
- Rebuild sheets using `python3 build_review_sheets.py` with Pillow installed.
- Neither selected Chapter 4 canonical PNG, story JSON, status registry nor game
  repository has been edited. No assets are selected, registered or integrated.

### Byte provenance (SHA-256)

| File | SHA-256 |
| --- | --- |
| Selected `grand_bellevue/lobby.png` | `582bcd51de937e5fe124160a8beb74b4ee469f52eeb6d9d0d38b918cfb0d6be0` |
| Selected `grand_bellevue/service_passage.png` | `a5d416c47786a070c3a6acfdba91e2f7756cea4418f39425fea23511608220f9` |
| Lobby generated concept source | `ad27e7061840dc4ca519683c9952eb5d4dd874320e4c4e014d641052ad8edfe8` |
| Passage generated base concept source | `90807c36ba4871c1936d4756d93475bdbd84276f79b4445bc674655f36fb9593` |
| Passage generated action concept source | `6368314016e335efecddbb84575e7a5687613d06983af95a794081c0e785b44f` |
| Chapter 5 B08 gate reference copy | `cff132b61d72c4d44a67796cd1ca492a5eba180cc982d660611879969f7d0db1` |
| Chapter 5 B08 bin reference copy | `129f3bb2c3756a564057318c6437ca7a80b84a1d4a54f55178be436699156ddc` |

## Gates before replacement

1. Nate approves/revises each **composition** (paired, separately).
2. Make a deliberate native 314×206 RGB pixel redraw; use Chapter 2 density and
   crisp Chapter 5 composition/color treatment as coequal visible targets.
3. Demonstrate 1× silhouettes, exact-4× cluster construction, useful 40–64-ish
   palette, readable signs, material texture, consistent scale and a clear
   service-passage human/chair action variant.
4. Inventory every Lobby door/Lot 61 and Service Passage chair/porter conditional
   state. Avoid superimposing legacy art over redesigned bases.
5. Obtain **explicit final-art approval** and preserve exact bytes, origin and
   checksums before any selected-path replacement/registration. Merge and game
   integration are separate later authorizations.

The intended deliverable of this PR is a **review package**, not a replacement
or publication. The existing approved Chapter 4 art remains the authoritative
gameplay art until explicitly superseded.
