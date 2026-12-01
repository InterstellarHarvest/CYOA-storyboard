# Pilot 70 — NPCs redone from scratch, deliberately low detail

**Status:** six conditional-action art candidates for owner review on the
Chapter 4 art-review branch. **Not** approved native masters, replacements in
the game, a Chapter 4 story change, or permission to merge the PR.

Nate's feedback was that the Pilot 68/69 NPCs looked too detailed and
pixelated. This pass generated six entirely new pixel-character source groups,
discarded the old generated people, and registered the new sprites onto the
same six SHA-checked approved empty Chapter 4 plates.

The constraints intentionally prioritize legibility over character detail:

- Each distinct new actor/actor-with-object cutout is quantized to **no more
  than nine flat colors**, with **no dithering** or antialiasing.
- Human faces are simplified to a tiny, readable silhouette with minimal
  eyes/noses; clothing is broad color blocks, without fabric grain.
- The action exists only on a **314×206 binary-alpha conditional layer**;
  approved empty plate files are unchanged.
- Every resulting pixel is from the approved room's palette: **40 colors**
  (64 in the Ballroom). All ×4 exports are exact nearest-neighbor, without
  interpolation.
- Existing large props are deliberately reused from Pilot 69 where they fit
  better: the sofa/decorations trolley, the vintage truck/cake crate, and the
  wedding cake trolley. The Loading Lane's truck/staircase, Loading Dock
  piano/chandelier crate/lifts, Ballroom, and Upper Salvage stall/rails are
  present on the approved base plates.

## Six compositions

1. **Service Alley sofa procession:** two new simple porters carrying the
   retained sofa, third new worker with retained decorations trolley.
2. **Service Alley reversing delivery:** retained vintage delivery truck
   (including its tiny visible driver) and cake shipping crate; one new
   low-detail florist with large flowers.
3. **Loading Lane staircase crew:** two new simple workers guiding the existing
   staircase and truck; GRAND BELLEVUE and RESTROOMS signs preserved.
4. **Loading Dock cake trolley:** new simple pointing foreman and pusher, with
   the retained cake trolley; chandelier crate, lifts, and piano preserved.
5. **Ballroom organizer/florist:** two new low-detail characters with the
   organizer's three clipboards and florist's big white flowers, no guests.
6. **Upper Salvage clipboard clerk:** one new simple clerk, occluded behind
   the original rails; suspended empty stall on the approved plate preserved.

## Review and regeneration

- `pilot70_six_lowdetail_1x_review.png`: six plate-vs-action pairs at native
  resolution, to judge scene integration and relative scale.
- `pilot70_six_lowdetail_exact4x_review.png`: six paired crops at exact ×4,
  to inspect the simplified silhouette and individual pixel clusters.
- `*_lowdetail_v05_rgba.png`: registered binary-alpha conditional sprite
  layers; `*_1x.png` and `*_exact4x.png`: full conditional renders.
- `sources/*_source_quarter.png`: compact one-quarter nearest samples of six
  newly generated, transparent sprite-group concepts. These are **new** P70
  inputs, not cropped Pilot 68/69 character art.
- `build_low_detail_npcs.py`: deterministic native-resolution registration,
  per-actor palette reduction, exact plate palette mapping, compositing,
  occlusion, and export assertions. Run from any directory with Pillow:

  `python docs/chapter-04/art-regeneration/pilot70/build_low_detail_npcs.py`

The review decision remains open. Further cleanup should be based on owner
eyes at 1× plus exact ×4; no final integration or canonical edits follow from
this pilot alone.
