# Chapter 5 — B16 refreshments-side restroom + dispatch yard (review only)

**Status: NEW B16 PROPOSALS — awaiting Nate's visual approval.**
Earlier B14 and B15 scenes are visually approved on their independent draft
PRs. This batch modifies no narrative, production art registry, selected art,
private game code, or earlier-approved files. No merging or integration.

## Proposed B16 main scenes

| Story scene | Native artwork | Native + exact 4× review sheet |
| --- | --- | --- |
| `security_park/foam_rear_restroom` | [`foam_rear_restroom_design_v03_314x206.png`](foam_rear_restroom_design_v03_314x206.png) | [`foam_rear_restroom_v03_native_and_4x_review.png`](foam_rear_restroom_v03_native_and_4x_review.png) |
| `security_park/dispatch_yard` | [`dispatch_yard_design_v01_314x206.png`](dispatch_yard_design_v01_314x206.png) | [`dispatch_yard_v01_native_and_4x_review.png`](dispatch_yard_v01_native_and_4x_review.png) |

The six-way visual QA board is
[`b16_v03_vs_approved_ch5_true_native.png`](b16_v03_vs_approved_ch5_true_native.png):
B16 restroom + dispatch alongside B15 exterior/control and B07 WC/B10 depot,
**all at true 314×206**, not resized to disguise density differences.

## Palette, scale and provenance

- Both final PNGs are **opaque RGB, exactly 314×206 logical pixels**, with
  **no more than 40 colors** and no spatial dithering.
- The standard 40-color palette consists entirely of actual RGB pixels
  sampled from approved B03 `keeper_pond_clean_v02`, B07
  `boathouse_storage_design_v03`, and B09 `property_return_design_v02`.
  See [`b16_exact_approved_ch5_palette.png`](b16_exact_approved_ch5_palette.png).
- **Restroom V03** additionally takes one light cool-blue shadow swatch
  `(176, 197, 223)` from the approved B10 `foam_lawn_design_v02` for 14
  tiny bubble-edge pixels, replacing a two-pixel redundant sky swatch so the
  total remains **40 real approved Ch5 colors**. The restroom still shows a
  nearly usable porcelain toilet, with small first foam intrusions in its
  bowl and floor drain. Earlier V01 and V02 experiments are archived, not the
  candidate for approval.
- **Dispatch V01** uses only the standard 40-color reference palette, with
  one readable yellow route line and naturally subdued greens.
- Each review zoom is **1256×824** and contains exactly the same native
  pixels enlarged **4× by nearest-neighbor**, with no smoothing or secondary
  redraw. `prepare_review.py` reconstructs and asserts these dimensions,
  colors and exact enlarge bytes from the approved reference inputs.
- Original ImageGen source files are `*_source_v01.png` and targeted edit
  `foam_rear_restroom_source_v02.png`; none of these source-size renders is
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
and draft pull requests. B16 is **not yet selected**, and this staging does
not authorize merging, promoting `story/artwork.draft.json` statuses,
integrating into `InterstellarHarvest/out-of-order`, or publishing. Death
screens remain separate vignettes; independently authored NPC portrait
backgrounds remain 564×278 rather than this 314×206 main-scene format.
