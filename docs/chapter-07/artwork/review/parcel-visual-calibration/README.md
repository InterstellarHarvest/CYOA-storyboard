# Chapter 7 — Central Parcel Office visual calibration

Owner rejected the tiny clerk, weak/cramped signage and noisy cars in F09/I03. Revised only those two pending candidates. All v01 sources, assets and receipts are preserved in the previous review directory; other candidates and all historical approvals remain untouched.

- [Two revised images — 2× sheet](CH7_F09_I03_REVISED_2x.png)
- [Before/after comparison — 2× sheet](CH7_F09_I03_BEFORE_AFTER_2x.png)
- [Updated four-frame destination review — 2× sheet](CH7_F08_F09_I03_REVIEW_REVISED_2x.png)
- [F09 revised native 314×206](F09_central_parcel_office_v02_clerk_signs_314x206.png) · [exact 4×](F09_central_parcel_office_v02_clerk_signs_4x.png)
- [I03 revised native 314×206](I03_central_parcel_street_v02_vehicles_signs_314x206.png) · [exact 4×](I03_central_parcel_street_v02_vehicles_signs_4x.png)
- [Verification receipt](CH7_F09_I03_CALIBRATION_RECEIPT.json)

## Revisions

- F09: moved the one narrative-mode parcel clerk closer to the foreground, waist-up with a distinct face and clearly readable clipboard. Reduced noisy material details and removed the unnecessary PRESS pedestal. Preserved the industrial belts, sorting arms, boxes, open capsule, established upholstery/restraint and green acknowledgement indicator.
- I03: narrative 07.188 explicitly states that delivery vehicles pass through the distribution yard, so retain two necessary vehicles: a large simple side-profile panel van and one simple box truck. Clean shapes, less chrome/edge noise, no additional cars. Do not render unnecessary vehicles in future scenes.
- Both title plaques: larger, clearer face; deliberately bold native display font with uniform two-pixel stroke weight, compact narrow I, tracked letters, and clear spacing between lines. Physical slope is handled by stepping entire native glyph baselines on I03, never blurring or rotating tiny text. Small labels retain regular one-pixel stems; no faux text.
- Exact 314×206 opaque RGB and 1256×824 nearest-neighbor previews; 84 base palette colors plus small ink/acknowledgement ramps. Verified local lettering and material masks, not a regenerated state overlay.
- No gameplay/state activation, narrative, canonical selection, deployment, merge or inferred owner approval.

## Standing art QA update

Keep necessary in-scene human figures large enough to read at native main-scene resolution: prioritize face, gesture and relevant prop over tiny full-body sprites. Use larger simple vehicle silhouettes when narrative requires them; omit incidental vehicles when they add noise or are unnecessary. Plan physical sign size/slope before adding type, and use deliberately uniform bold titles rather than weak or cramped regular lettering.
