# Chapter 5 / B05 — Park Map and Lake Landing design review

**Status:** two new source-derived, hard-edge **design candidates**. Nate accepted the two compositions subject to cleaning the lake landing's `TRY ME` sign. The v02 sign cleanup below changes only the board face and is awaiting Nate's review. Neither scene is a final native-grid pixel-art master, nor is either selected or registered. Branch based on storyboard Chapter 5 narrative PR #48; preserve all earlier approvals. The 33-master static-reuse plan is documented on draft PR #49.

## Review the images

- [Compact native 1× — B05 vs cleaner B04 vs selected Chapter 2](b05_compact_native_b04_ch2_comparison.png)
- [Both B05 scenes at exact 4× beside selected Chapter 2](b05_exact_4x_vs_ch2.png)
- Park map: [native 1×](park_map_clean_design_v01_314x206.png) · [exact 4×](park_map_clean_design_v01_4x.png) · [1×/4× sheet](park_map_1x_4x_review.png)
- Lake landing, cleaned sign v02: [native 1×](lake_landing_clean_design_v02_314x206.png) · [exact 4×](lake_landing_clean_design_v02_4x.png) · [1×/4× sheet](lake_landing_1x_4x_review.png)
- [**TRY ME sign before/after, with native 1× and 6× pixel details**](lake_landing_sign_v01_v02_comparison.png); original v01 [preserved](lake_landing_clean_design_v01_314x206.png)

## Story, geography and reuse

| Canonical key | Source narrative | Neutral establishing image must convey |
| --- | --- | --- |
| `scenes:security_park/park_map` | `ch5_park_map`, review 52 | Fixed park map. The bright blue route runs from HERE through exhibition stands to the **near-bank** landing; far-bank boathouse has bathroom pictogram; separate thin service route leads toward PROPERTY RETURN. No robot in static scene, because it enters/leaves in narration. |
| `scenes:security_park/lake_landing` | `ch5_lake_landing`, reviews 26, 52 | One unattended **powered** boat tethered on visitor's near shore; woodland path curves away around lake; distant timber boathouse/restroom icon is on **opposite** shore. No bridge, bird, security label, workers or second boat. |

The approved reuse plan also assigns `security_park/lake_shore_path` to the **same byte-identical** eventual landing master via carried scene, with no extra variant. Park map has no secondary scene alias. The larger keeper pond (B03) is **not** this boating lake. The onboard mid-lake boat requires a **separate** subsequent scene (`lake_security_boat`); do not reuse this bank-side image as an onboard viewpoint.

## Style and process, including the limits

ImageGen produced the two new full-size reference illustrations from the Chapter 5 B04 clean direction and approved Chapter 2 pixel-art references:

- `park_map_source.png`: input references B04 `behind_stands_clean_v02_314x206.png` and Chapter 2 `control_tower.png`.
- `lake_landing_source.png`: input references B04 `demonstration_yard_clean_scaled_v03_314x206.png` and Chapter 2 `sensor_gallery.png`.

Both sources are **1548×1016 RGB**. `prepare_review.py` reproduces the 314×206 RGB palette-normalized 40-color design previews by point-sampling without color dithering; their 1256×824 displays are **byte-exact nearest-neighbor** enlargements. The contact sheets use copies of B04 clean candidates from draft PR #54 at `cef69c1037ff38adc5d19758a816ef6dc7b51306`, and selected Chapter 2 canonical art, but do not modify either.

**Owner sign-cleanup correction:** ImageGen edit output `lake_landing_sign_edit_raw_v02.png` simplifies the wooden `TRY ME` board to clean broad letters and a single uncluttered boat pictogram (no unnecessary water squiggles). `lake_landing_sign_cleanup_source_v02.png` composites only the sign's wooden front panel back into the unchanged v01 source. At native resolution, only that panel is remapped using v01's **existing** 40-color palette and pasted into v01; every outside pixel is verified identical. This preserves the original full-scene composition exactly and adds no extra palette colors. The sign is edited artwork, not independent full native-grid reconstruction.

The source art deliberately uses hard step-like shapes, coherent foliage clusters, simple texture and few colors. Nevertheless **source reduction plus quantization is not native-grid craftsmanship** under docs/129. This review asks only whether the two compositions, the lighter lakeside mood and their low-dither style merit a separate native-paint production pass. Do **not** register their current image bytes merely because dimensions, colors and scaling validate.

| Native candidate | SHA-256 | Format |
| --- | --- | --- |
| `park_map_clean_design_v01_314x206.png` | `53ed84a913c56580fae87cbf4e60587f14515e010decb60ebd71115b4506e341` | 314×206 opaque RGB, 40 colors |
| `lake_landing_clean_design_v01_314x206.png` | `f589fd0e790e9915ba1e55b0a6c0a5c94609490067ed00eb97b8d16c32209a3c` | 314×206 opaque RGB, 40 colors |
| `lake_landing_clean_design_v02_314x206.png` | `0edea7b5a84c26d95f271662f9edf0a9803504a579c42c6b9531c57eb6c866bf` | 314×206 opaque RGB, 40 colors; only sign face changed |

Do not select, register, integrate or merge this batch without an exact-art approval and the Chapter 2 craft gate. No `assets/selected`, artwork registry, Chapter 5 story fields, prior chapter bytes, or private-game repo are changed by B05.
