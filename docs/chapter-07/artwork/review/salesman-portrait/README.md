# Chapter 7 — Salesman layered portrait

**Candidate pending Nate's visual approval.** Native 564×278 background and hard-alpha foreground for `ch7_car_salesman:default`; one default pose for initial pitch and feedback. He stands beside the vehicle inside the exhibition hall, never inside the passenger compartment.

![Native composite](P03_salesman_composite_v01_564x278.png)

[Opaque background](P03a_salesman_bg_v01_564x278.png) · [Transparent foreground](P03b_salesman_fg_v01_564x278.png) · [Native composite](P03_salesman_composite_v01_564x278.png) · [Exact 2×](P03_salesman_composite_v01_2x.png) · [Exact 4×](P03_salesman_composite_v01_4x.png) · [Receipt](CH7_SALESMAN_PORTRAIT_RECEIPT.json)

C01 governs the coral-red car, cream roof, chrome trim, platform, teal wall, cream arches and curved glass canopy. The closer portrait backplate contains no NPC or driver. Salesman clothing follows the small C01 olive-suited figure: cream shirt, dark tie, brown hair with gray temples. The held remote supports the existing door/platform action without adding narrative. Approved B2 gentleman and Chapter6 supervisor supply natural adult portrait proportions and detail craft; the new face is independent.

Built-in ImageGen produced independent background and transparent foreground. Native nearest-neighbor sampling uses independent adaptive material palettes: 128 background colors and 122 visible foreground colors. No fixed global palette is imposed on his face. No dithering or interpolation. Foreground alpha is exactly 0/255, all hidden RGB is zero, and the right portion is fully transparent. Native composite is proven equal to the two layers. Each layer and composite has exact NN2×/4× exports; light/dark edge checks are in `qa/`.

Review only. No approval inferred from “continue.” Existing selected records and every historical approved image remain unchanged. No narrative, canonical artwork binding, gameplay activation, merge or deployment.

[Build and QA](build_review.py) · [Full prompts](PROMPTS.md) · [Continuation checkpoint](CONTINUATION_CHECKPOINT.md)
