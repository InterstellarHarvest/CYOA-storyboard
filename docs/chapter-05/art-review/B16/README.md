# Chapter 5 — B16 refreshments-side restroom + dispatch yard (review only)

**Status: Nate approved B16 restroom V06 and dispatch V04 on 2026-11-29** ("ok, these are good to go"). This is a visual design approval, not native-grid hand-authorship or canonical selection.
Nate rejected the earlier surface density as "far too detailed and dithered
again". Earlier V01–V03 restroom and V01 dispatch remain as historical
unapproved comparisons; **V06 restroom and V04 dispatch** are the newly
approved designs.
Earlier B14 and B15 scenes are visually approved on their independent draft
PRs. This batch modifies no narrative, production art registry, selected art,
private game code, or earlier-approved files. No merging or integration.

## Approved B16 main scene designs

| Story scene | Native artwork | Native + exact 4× review sheet |
| --- | --- | --- |
| `security_park/foam_rear_restroom` | [`foam_rear_restroom_design_v06_314x206.png`](foam_rear_restroom_design_v06_314x206.png) | [`foam_rear_restroom_v06_native_and_4x_review.png`](foam_rear_restroom_v06_native_and_4x_review.png) |
| `security_park/dispatch_yard` | [`dispatch_yard_design_v04_314x206.png`](dispatch_yard_design_v04_314x206.png) | [`dispatch_yard_v04_native_and_4x_review.png`](dispatch_yard_v04_native_and_4x_review.png) |

The six-way visual QA board is
[`b16_v06_vs_approved_ch5_true_native.png`](b16_v06_vs_approved_ch5_true_native.png):
B16 restroom + dispatch alongside B15 exterior/control, B07 WC and B03 pond,
**all at true 314×206**, not resized to disguise density differences.

## Palette, scale and provenance

- Both final PNGs are **opaque RGB, exactly 314×206 logical pixels**, with
  **24 approved-reference RGB colors** and no spatial dithering.
- The standard 40-color palette consists entirely of actual RGB pixels
  sampled from approved B03 `keeper_pond_clean_v02`, B07
  `boathouse_storage_design_v03`, and B09 `property_return_design_v02`.
  See [`b16_exact_approved_ch5_palette.png`](b16_exact_approved_ch5_palette.png).
- **Restroom V03 (superseded)** additionally took one light cool-blue shadow swatch
  `(176, 197, 223)` from the approved B10 `foam_lawn_design_v02` for 14
  tiny bubble-edge pixels, replacing a two-pixel redundant sky swatch so the
  total remained **40 real approved Ch5 colors**.
- **Restroom V06** and **dispatch V04** are newly redrawn source compositions
  with intentionally larger, contiguous surface areas: fewer tiny brick and
  floor marks, simpler foliage/roof geometry, fewer alternating pixel specks.
  The restroom keeps only the small first foam intrusions in bowl and drain;
  the dispatch scene keeps its yellow route and contrasting worker silhouettes.
  Both use a more widely separated **24-swatch subset** of real B03/B07/B09
  colors **without computational dithering**. An additional native-pixel
  cluster cleanup joins only small islands of similar colors into neighboring
  surfaces, preserving dark contour lines and important foam/worker details.
  This removes dither-like *appearance* too, which palette reduction alone
  did not fix. Lower detail density is a visual redesign, not just a 40-color cap.
- Each review zoom is **1256×824** and contains exactly the same native
  pixels enlarged **4× by nearest-neighbor**, with no smoothing or secondary
  redraw. `prepare_review.py` reconstructs and asserts these dimensions,
  colors and exact enlarge bytes from the approved reference inputs.
- Original ImageGen source files are `*_source_v01.png` and their revision
  sources include `foam_rear_restroom_source_v02.png` (old) and lower-texture
  `foam_rear_restroom_source_v03.png` / `dispatch_yard_source_v02.png`; none is
  presented as native game art.

## Story continuity and distinct NPCs

**Foam restroom** — node `foam_rear_restroom`: a distinct refreshments-side
brick-tiled toilet, not the B07 wooden overwater boathouse cubicle or the B15
trapped-worker frontage. A washbasin, coat hook, drain grate, and usable
toilet are all visible at the moment the first foam bubbles rise; the
subsequent full intrusion is communicated by story text. Do not bake the
approaching demonstrator, protagonist, or other people into this background.

**Dispatch yard** — nodes `dispatch_question`, `dispatch_yard`, and
`dispatch_gate_exit`: roofed sorting/storage area beside approved B10 service
depot; framed and paper-wrapped electrically modified shrubs; a bold yellow
line leads to the distant loading gate; one empty trolley. The two small
background workers are intentionally **visually different people**:

- Tall, narrow middle-aged worker with flat cap and long teal coat leans in
  with a voltage probe at the left-hand shrub.
- Shorter, stocky, gray-haired older packer with apron and rolled sleeves
  wraps another shrub at right, with entirely different pose and handwork.

The too-long **OFFICE OF UNVERIFIED CONDITIONS** return address is intentionally
left to narration; crates show a non-text official metal pictogram, with no
fake tiny letters. The established route is a direct dispatch/loading yard,
not an invented park exit or transport option.

## Approval boundary

Nate's standing permission allows uploads to isolated art-review branches
and draft pull requests. B16 is **visually approved but not yet selected**, and this staging does
not authorize merging, promoting `story/artwork.draft.json` statuses,
integrating into `InterstellarHarvest/out-of-order`, or publishing. Death
screens remain separate vignettes; independently authored NPC portrait
backgrounds remain 564×278 rather than this 314×206 main-scene format.
