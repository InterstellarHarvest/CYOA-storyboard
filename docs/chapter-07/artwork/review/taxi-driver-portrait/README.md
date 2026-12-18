# Chapter 7 — Model C layered conversation portrait

**Candidate pending Nate's visual approval.** Native564×278 opaque cab background, hard-alpha foreground and exact composite for `ch7_taxi_driver:default`. One fixed-smile default pose, based on the D02 identity pilot.

![Native composite](P05_ModelC_composite_v01_564x278.png)

[Background](P05a_ModelC_bg_v01_564x278.png) · [Transparent foreground](P05b_ModelC_fg_v01_564x278.png) · [Native composite](P05_ModelC_composite_v01_564x278.png) · [Exact2×](P05_ModelC_composite_v01_2x.png) · [Exact4×](P05_ModelC_composite_v01_4x.png) · [Receipt](CH7_MODELC_PORTRAIT_RECEIPT.json)

New independent exterior-window portrait camera, preserving the yellow/cream/chrome taxi, dark-teal ordinary cab, mechanical meter, street-directory drum and cream rear bench. Model C retains its ivory synthetic shell and jaw seams, round disc ears, glass eyes, painted brows, molded closed smile, dark-teal cap with blank cream badge, rotating chrome neck, teal uniform, cream collar/dark tie and MODEL C badge. No added emotion or human skin treatment.

Robot, wheel and segmented hands are one transparent assembly, aligned with the driver seat. A cab-window occlusion mask keeps the torso and wheel behind the sill; the chrome edge and yellow door stay background pixels. The unused background steering-column stub was removed by a localized ImageGen correction mapped to the same background palette. The rest of the background is unchanged by that correction.

Independent adaptive material palettes preserve128 background colors and117 visible foreground colors; no global64-color target, dithering or interpolation. Foreground alpha is exactly0/255, hiddenRGB zero. Exact native composite, sill preservation and all layer/composite NN2×/4× exports verified; contrasting edge checks and local masks are included in `qa/`. Full prompts and three source generations are permanent alongside outputs.

The register's intended initial/arrival default reuse remains a later portrait-background resolution check. No alternate arrival narrative or binding has been introduced. D03 main views, driver Focus/service plate and map Focus remain separate work. No new visual acceptance is inferred from “cont.” Existing selected records and all prior artwork bytes remain unchanged. No narrative, canonical art, runtime, gameplay activation, main merge or deployment.

[Build and QA](build_review.py) · [Prompts](PROMPTS.md) · [Continuation checkpoint](CONTINUATION_CHECKPOINT.md)
