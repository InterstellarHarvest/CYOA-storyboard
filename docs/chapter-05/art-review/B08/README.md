# Out of Order / Chapter 5 / B08 — bin, internal gate, and death vignette

**Status:** Nate approved all three active B08 design candidates on 2026-11-29,
including the vignette correction. Still not proven production-native-grid artwork;
not selected in the canonical registry, merged, published, or integrated into the
private game. Prepared against Chapter 5 narrative branch
`story/ch5-later-section-assembly-20261127` at `c8c4e0f`.

**Color follow-up (2026-11-29):** Nate noticed color loss in the approved burnt-bin
death. The previously approved `nothing_to_hide_vignette_design_v01_314x206.png`
is **unaltered**. The new `nothing_to_hide_vignette_design_v03_314x206.png`
was **approved by Nate on 2026-11-29** in his “yes, continue” response.
It supersedes muted v01 for design review only; earlier approval/art pixels remain archived. The v02 reduction is preserved as an intermediate test.

### B08 death color review — actual gameplay display scale

1. [Earlier approved v01 versus newly approved v03 at both native 314×206 and exact **in-game 2× / 628×412**](nothing_to_hide_v01_vs_v03_native_and_gameplay_2x.png).
2. [Approved v03 at native 1× and exact 4× detail inspection](nothing_to_hide_vignette_v03_1x_4x_review.png).

ImageGen color-edited the original source composition to give the bin a clearer
green finish, the shoes warm chestnut leather, and the ash a neutral gray. The
source-derived v03 native reduction retains four leather colors and two neutral
ash colors, alongside 26 undithered environmental colors, preventing the small
shoes and ash from collapsing into olive/gray. It remains **32 colors, opaque
RGB, 314×206**, with byte-exact nearest-neighbor 2× and 4× copies.

## Review first

1. [All three active B08 images at native 1× beside approved B07 and selected Chapter 2](b08_active_vignette_native_b07_ch2_comparison.png).
2. [The death vignette next to three selected Chapter 4 death vignettes, native 1×](b08_death_vignette_vs_approved_ch4_native.png).
3. [Death vignette versus selected Chapter 4 *Pressed and Steamed*, exact 4×](b08_death_vignette_vs_ch4_pressed_exact4x.png).
4. [Bin / before, native 1× plus exact 4×](bin_recess_v03_1x_4x_review.png).
5. [Internal gate, native 1× plus exact 4×](internal_gate_v03_1x_4x_review.png).
6. [Nothing to Hide death vignette, native 1× plus exact 4×](nothing_to_hide_vignette_v01_1x_4x_review.png).

## Scene-to-narrative mapping

| Review image | Canonical key | Story use / visual gate |
| --- | --- | --- |
| `bin_recess_design_v03_314x206.png` | `scenes:security_park/incinerator_bin` | `ch5_bin_recess`, inspection, spoon pickup, return. A mundane waist-high bin in an empty shrub-screened path recess, no visible surveillance gear, fire or death foreshadowing. The scanner, furnace, internal labels and teaspoon are text-led inspection revelations. |
| `internal_gate_design_v03_314x206.png` | `scenes:security_park/internal_gate` | `ch5_gate_approach`, control post, timing, cover/screw, climb and failure lead-ins. One OPEN waist-high swing gate in a taller fence, green welcome light, three indicators, one broad screw, dry twig at threshold. No NPC or credential scanner. This is NOT the later service exit gate. |
| `nothing_to_hide_vignette_design_v01_314x206.png` | `deathScreens:security_park/nothing_to_hide` | `ch5_bin_fatal_nothing_to_hide`: **vignette**, not a second full bin environment. Centered bin and ash, exactly two unoccupied shoes IN ash beside it, one small wisp of smoke. No body, face, nudity, gore, flames, or death title baked into art. |

## Owner direction and refinement history

The approved B07 32-color medium-detail treatment and selected Chapter 2 craftsmanship
are scene-art comparators. B08 environment v01 was overly busy and leaf-speckled; v02
was too flat; **v03** is the intermediate candidate that restores measured shape
detail without high-frequency dithering. Earlier sources and reductions are retained.

The first `nothing_to_hide` study incorrectly showed a full repeat of the bin
environment with a very small, hard-to-read ash/shoe patch. Nate then reiterated
that death screens are **vignettes** and requested comparison with earlier approved
fatalities. The active `nothing_to_hide_vignette_v01` was generated with selected
Chapter 4 `pressed_and_steamed` and `folded_for_convenience` as controlling
composition references: a sparse, centrally framed aftermath still life with a
simple wall and paving. The rejected scenic death study is historical only.

## Technical/provenance gate

- Active images are **314×206 opaque RGB**, exactly **32 colors** each.
- Their review enlargement previews are **1256×824 exact 4× nearest-neighbor**
  with byte-exact pixel replication. Fatality images actually display **at 2×
  (628×412)** inside the 1360×640 death popup; 4× is for art inspection only.
- Source compositions and the death-vignette correction were generated with ImageGen.
  `prepare_review.py` point-samples and quantizes them without dithering. This is
  **source-derived** game-grid work, not independently hand-authored native-pixel
  craftsmanship under docs/129.
- Chapter 0–4 selected assets, B00–B07 owner-reviewed PNGs, story records and item
  states have not been changed. No new art records are approved by this review.

## Keep asset types distinct in future batches

This B08 review's 32-color outdoor environment treatment is **not** a universal
Chapter 5 art spec. Main scenes and death vignettes have native **314×206 opaque
RGB** canvases, with death images composed as clear, tightly framed aftermath
still lifes. **Portrait dialogue backgrounds** instead use **564×278 opaque RGB**
and should carry tighter, richer viewpoint/material detail. **Separate portrait
foreground figures** use their own **564×278 RGBA** canvas with strictly binary
(0/255) alpha; do not collapse the figure and background into a main-scene image.
Focus A uses **565×451**. Every type gets a native-resolution check and exact
4× nearest-neighbor review. Compare portrait art to previously approved portrait
backgrounds and foregrounds, not only to 314×206 main scenes.

**Next action:** preserve exact B08 v03 owner-approved design bytes in this draft review PR.
The separate native-craft/selection/registration gate remains open.
