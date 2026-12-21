# Chapter 7 — Batch B2 portrait and inventory review (v03 I05 revision)

**Status: owner-approved, binding pending (2026-12-17).** Review-only, notForGameplay. B1 and B2 environment approvals remain untouched. Six native candidate assets, one 1× portrait composite and two exact 4× slot previews. No narrative, manifest or game changes.

## P02 — elderly gentleman (hatless)

Native 564×278 portrait composite, shown at the actual game size. Stable elderly visitor on the Leisurely sidewalk, with B1 locked car colors carried into the conversation backplate.

![P02 composite](P02_leisurely_gentleman_composite_v02_564x278.png)

[Opaque background](P02a_leisurely_gentleman_bg_v02_564x278.png) · [Transparent foreground](P02b_leisurely_gentleman_fg_v02_564x278.png)

## I04 — brown fedora

Brown felt, charcoal band and source-matched crease and brim. Slot at 4× review scale; inspection at native 1×.

![Fedora exact 4x slot](I04a_brown_fedora_slot_v01_4x.png)

![Fedora inspection](I04b_brown_fedora_inspect_v02_565x451.png)

[96×96 slot](I04a_brown_fedora_slot_v01_96x96.png)

## I05 — pocket periscope

Olive/brass rectangular body with opposing dark optical housings and the same foot as the lost-property prop. Slot at 4× review scale; inspection at native 1×.

![Periscope exact 4x slot](I05a_pocket_periscope_slot_v01_4x.png)

![Periscope inspection v03](I05b_pocket_periscope_inspect_v03_565x451.png)

Revised following owner feedback: a three-quarter elevated perspective, recessed optical glass, knurled rings and metal fasteners. The slot icon remains unchanged. [Revision receipt](CH7_I05_PERISCOPE_INSPECTION_REVIEW_v03.json).

[96×96 slot](I05a_pocket_periscope_slot_v01_96x96.png)

## QA and scope

All six runtime-format candidate files have exact required dimensions and formats; native portrait and slot alpha values are strictly 0/255. The opaque composite is the exact result of compositing the two native layers. Both 4× slot previews are exact nearest-neighbor. Native paint correction on the new backplate changed exactly 408 pixels; [delta mask](qa/P02a_bg_car_color_delta_mask_v02_564x278.png) and [uncorrected new backplate](qa/P02a_leisurely_gentleman_bg_v01_564x278.png) are QA-only, not review candidates. [Receipt and hashes](CH7_BATCH_B2_PORTRAIT_ITEMS_REVIEW_v02.json).

Nate approved the package after reviewing the v03 periscope inspection. [Owner approval receipt](CH7_BATCH_B2_PORTRAIT_ITEMS_APPROVAL.json). B2 artwork review complete; Batch C next.
