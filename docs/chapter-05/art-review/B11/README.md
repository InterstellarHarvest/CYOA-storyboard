# Out of Order / Chapter 5 / B11 — fence and foam fatality aftermath vignettes

**Status: Nate approved both active B11 death-vignette visual designs on 2026-11-29** ("yes, continue"), including the green-fence/chestnut-shoe v03 correction and unchanged foam v01.
Prepared against Chapter 5 narrative branch
`story/ch5-later-section-assembly-20261127` (`c8c4e0f`), after Nate approved
all three B10 main scenes on 2026-11-29. This branch is a **draft art-review
handoff only**. Nothing is selected, registered, merged, published, or
integrated into the game.

## Review first

1. [Both B11 fatalities at their **actual in-game 2× display (628×412)**](b11_both_fatalities_actual_gameplay_2x.png).
2. [Both active B11 fatality vignettes at native 1× alongside the approved B08
   fatality and selected Chapter 4 fatality precedents](b11_v03_death_vignettes_vs_b08_ch4_native.png).
3. [Perimeter Complete v03 / native 1× and exact 4×](perimeter_complete_v03_1x_4x_review.png).
4. [Please Remain Dispersed / native 1× and exact 4×](please_remain_dispersed_v01_1x_4x_review.png).
5. [Perimeter Complete initial desaturated v01 vs corrected v03 at native 1×,
   alongside approved B10 fence and B08 death](perimeter_complete_v01_vs_v03_native.png).

## Fatality-to-narrative mapping

| Candidate native artwork | Death-screen art key | Narrative cue and close-camera treatment |
| --- | --- | --- |
| `perimeter_complete_design_v03_314x206.png` | `deathScreens:security_park/perimeter_complete` | `fatal_perimeter_complete` — an already-joined, now-complete **sage-green painted steel** fence with a little trapped warm-camel coat fabric at its joint and **one chestnut leather shoe** on pavement. Neither a character nor the whole fenced park is shown. |
| `please_remain_dispersed_design_v01_314x206.png` | `deathScreens:security_park/please_remain_dispersed` | `fatal_please_remain_dispersed` — an immobile white foam mound against a low gray-beige exhibit wall; only a camel coat sleeve, white cuff, and **one** pale hand emerge. No head, face, torso, wounds or gore. |

The narrative titles are *PERIMETER COMPLETE* and *PLEASE REMAIN DISPERSED*,
respectively. Titles, status copy and other UI are **not burned into the art**.

## Composition and type distinctions

- Both B11 images are deliberately **tight, sparse aftermath vignettes**, not
  main-scene establishing shots. Their single-object jokes should register at
  native 1×.
- The approved B08 *Nothing to Hide* death vignette and selected Chapter 4
  *Pressed and Steamed* and *Folded for Convenience* control the close still-life
  scale. The approved B10 rising fence and foam lawn control materials, palette
  and chapter continuity, **not camera width**.
- Nate flagged the initial perimeter fence and shoe as too desaturated.
  `perimeter_complete_source_v02.png` is the composition-locked green-fence
  and chestnut-shoe edit. Native v02 exposed a global median-cut issue that
  washed out the small shoe; **active native v03** preserves four deliberate
  chestnut shades and two fabric highlights against an undithered 34-color
  environment. V01 and v02 reductions remain as non-active history.
- Conversation portrait backgrounds are a **different, more-detailed 564×278
  opaque RGB art type**, separate from **564×278 RGBA** foreground figures.
  The portrait Focus A is **565×451**. Do not homogenize all image types.

## Technical / provenance gates

- Both native candidates are **314×206 opaque RGB and no more than 40
  colors**, with undithered reductions of their larger ImageGen source
  compositions.
- Each 4× PNG is **1256×824 exactly nearest-neighbor**, verified by
  `prepare_review.py` as byte-identical replication of native pixels.
- Actual fatality popup image display is **628×412 (2× nearest-neighbor)**
  within the centered 1360×640 popup. The 4× files are **inspection assets,
  not in-game scale**. The dedicated 2× PNGs and shared B11 gameplay-scale
  comparison are likewise byte-exact nearest-neighbor copies.
- These are source-derived design studies, **not** hand-pixel-authored masters.
- All source PNGs, native candidates, exact 4× PNGs, independent 1×/4× review
  boards and the B08/Chapter 4 comparison are preserved on this review branch.
- Approved earlier chapters, B08–B10 artwork, and story/game files are left
  unchanged; this branch contains B11 art review files only.

**Next:** Preserve the owner-approved B11 design bytes and proceed to the next distinct Chapter 5 asset batch. Do not merge, canonicalize or integrate from the review branch without a further instruction.
