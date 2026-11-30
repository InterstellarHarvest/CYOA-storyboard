# B29 — three held scenes, restrained color correction (REVIEW ONLY)

**Status: B29 V01 COLOR APPROVED by Nate on 2026-11-30** (reply: “better continue”). Nate first noted that B28 scenes 05–07 seemed a little dull; the subsequent native V01 correction was shown at 1× and exact 4× and approved. This approval covers the three color-only native revisions, **not** a game merge or runtime integration.

## Proof sheets

- [All three: true 314×206 1×, original versus color-only V01](b29_three_scene_colors_native_1x.png)
- [All three: exact 1256×824 4× nearest-neighbor, original versus color-only V01](b29_three_scene_colors_exact_4x.png)

| Scene | Original owner-approved source | New color-only review candidate |
| --- | --- | --- |
| B17 dispatch gate | `dispatch_gate_design_v02_314x206.png` | [`dispatch_gate_b29_color_v01_314x206.png`](dispatch_gate_b29_color_v01_314x206.png) |
| B19 intrusion underside | `intrusion_underside_design_v01_314x206.png` | [`intrusion_underside_b29_color_v01_314x206.png`](intrusion_underside_b29_color_v01_314x206.png) |
| B21 canal towpath | `canal_towpath_design_v01_314x206.png` | [`canal_towpath_b29_color_v01_314x206.png`](canal_towpath_b29_color_v01_314x206.png) |

## Exact-pixel method and evidence

The first exploratory ImageGen color edits clarified the chroma direction, but changed framing and environmental detail at higher resolution. **They are deliberately rejected as native game assets**; none was downsampled into the actual variants.

The deliverable variants are rendered *from the exact original native 314×206 RGB blobs* with a shared, explicitly enumerated **24→24 one-to-one RGB palette lookup**. Only existing swatch values change; pixel coordinates, shapes, edges, detail distribution and scene contents remain identical. This is a small change: maximum absolute component difference is **14/255** across all 24 swatches. There is no spatial dither, blur, resizing, new object or interpolated color.

The lift is intentionally selective:

- sky and water are a little richer blue/teal;
- foliage greens and restrained warning yellow gain a modest amount of color;
- sunlit wood/stone/cream receive a mild warm lift;
- the intrusion underside retains its important deep shadows.

All three originals draw from the *same* 24-tone native palette (dispatch gate uses 23 of the swatches); the three candidates likewise draw from the *same* new 24-tone palette to avoid internal scene-to-scene drift. The original colors are preserved in the B17/B19/B21 review branches. [Palette mapping, source commits and byte hashes](palette-provenance.json) and [`render_palette_revision.py`](render_palette_revision.py) make this comparison reproducible.

## Checks and boundaries

- **PASS:** three true 314×206 opaque RGB PNGs; 23 (dispatch) or 24 (underside, towpath) swatches, never exceeding the shared 24-color palette.
- **PASS:** 24 distinct original colors mapped one-to-one to 24 distinct revised colors, with maximum component shift 14.
- **PASS:** all native pixel positions and 1× edge shapes retained; 4× proofs use nearest-neighbor only.
- **PASS:** the B27 storyboard registry remains unchanged; no existing owner-approved file overwritten.
- **Owner color approval recorded:** V01 is the active B29 choice for subsequent selection proposals. Selection/runtime mapping and the separate Chapter 2/native-authorship production gate remain distinct actions.

This branch does **not** imply the six distinct scene display choices from B28 have been authorized, nor does it make the boathouse aftermath a fatality vignette. See [B28 draft PR #79](https://github.com/InterstellarHarvest/CYOA-storyboard/pull/79) and [B27 selection draft PR #78](https://github.com/InterstellarHarvest/CYOA-storyboard/pull/78).

Regenerate in an art-review checkout with the fetched B17/B19/B21 refs:

```bash
python docs/chapter-05/art-review/B29/render_palette_revision.py
```
