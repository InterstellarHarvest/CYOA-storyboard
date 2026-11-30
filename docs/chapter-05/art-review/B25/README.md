# Out of Order / Chapter 5 / B25 — six missing fatality vignettes

**Status: Nate approved all six active B25 fatality vignette candidates on 2026-11-30 (lake pair V04; four others V01). VISUAL APPROVAL ONLY; not selected or integrated.** No narrative rewrite, asset selection, merge, Chapter 5 registry edit, or private-game integration. All art is based on the owner-reviewed Chapter 5 handoff (`docs/chapter-05/CH5_FULL_ASSEMBLY_AND_ARTWORK_HANDOFF_71.md`, story commit `c8c4e0f`) and the approved B08/B11/B23 close-cropped death vignettes. B24's five inventory item pairs have already been separately approved; they are not part of this batch.

## Review in this order

1. [**Six native 314×206 vignettes together — active v04 sheet**](b25_all_six_fatalities_true_native_review_v04.png)
2. [**All six at actual death-popup gameplay scale 628×412 (exact 2×)**](b25_all_six_actual_gameplay_2x_review_v04.png)
3. [**All six beside approved B08 bin, B11 fence/foam, B23 OFF TARGET — native 1×**](b25_vs_approved_ch5_deaths_true_native_review_v04.png)

| Fatality art key (in `security_park/`) | Node | Active candidate | Inspection 4× (not gameplay) | Narrative check |
| --- | --- | --- | --- | --- |
| `squeaky_clean` | `ch5_rest_fatal_squeaky_clean` | [native v01](squeaky_clean_vignette_design_v01_314x206.png) | [1×/4×](squeaky_clean_native_and_exact4x_review_v01.png) | Spotless tiled brick restroom, lingering mist, thin water to floor drain, one sodden shoe; no figure. |
| `read_only` | `ch5_robot_read_only` | [native v01](read_only_vignette_design_v01_314x206.png) | [1×/4×](read_only_native_and_exact4x_review_v01.png) | Ordinary-height, genderless tracked robot continues along path holding fully clothed limp protagonist; face completely occluded. No attempted tiny switch lettering. |
| `clear_the_deck` | `ch5_lake_fatal_clear_the_deck` | [native **v04**](clear_the_deck_vignette_design_v04_314x206.png) | [1×/4×](clear_the_deck_native_and_exact4x_review_v04.png) | Reconstructed coherent three-quarter hull and shattered bow, water entering; intact far-bank boathouse, bird safe on roof. |
| `bycatch` | `ch5_lake_fatal_bycatch` | [native **v04**](bycatch_vignette_design_v04_314x206.png) | [1×/4×](bycatch_native_and_exact4x_review_v04.png) | Security boat stern, partly submerged taut net, single lost leather shoe caught on edge; no body. |
| `under_cover` | `ch5_boathouse_fatal_under_cover` | [native v01](under_cover_vignette_design_v01_314x206.png) | [1×/4×](under_cover_native_and_exact4x_review_v01.png) | Fully lowered boat and cradle, shoe/clothing trapped beneath; yellow handling strip visible. Not the B07 toilet-collapse aftermath background. |
| `padded_for_your_protection` | `ch5_grounds_fatal_padded` | [native v01](padded_for_your_protection_vignette_design_v01_314x206.png) | [1×/4×](padded_for_your_protection_native_and_exact4x_review_v01.png) | Padded arm and capture net after impact; one shoe and caught coat corner; no body. |

## Revision and style rationale

- All six are **tight fatality/aftermath vignettes**, **not** wide interactive main backgrounds. They intentionally share material palette and some props with the approved Chapter 5 scenes, not identical staging.
- The first native comparison showed the lake scenes (`clear_the_deck`, `bycatch`) too saturated and busy relative to B08/B11/B23 approved deaths. V02 muted them too strongly. Nate then found the colors washed out **and the CLEAR THE DECK boat perspective incorrect**. V03 reconstructed that boat as a single coherent tapered hull with a water-filled damaged foredeck; BYCATCH retained its original net/stern/shoe geometry. V04 is an additional targeted color balance from those V03 sources: richer daylight blue/green than V02, less electric cyan and neon foliage than V03. **V04 is active for both lake deaths**. All earlier source/design/zoom revisions remain preserved in this directory.
- `read_only` is the story-specified exception to otherwise empty death aftermaths: its limp clothed figure is fully face-hidden in the robot's arms. Its silhouette and armored treads distinguish it from the shoe-only fatalities.
- These are **ImageGen-derived source compositions** resampled with nearest-neighbor and quantized at native size. This produces technically valid constrained review art but is **not evidence of manual native-grid pixel craftsmanship**. Selection and final polish remain separate decisions.
- Artwork has no title, dialogue, inspection lettering, popup frame, text or UI baked in. In particular, the tiny READ ONLY switch is omitted because it could not remain legible at native resolution; narration/inspection owns that information.

## QA / provenance

Run `prepare_review.py` with absolute paths to `--b08-dir`, `--b11-dir`, `--b23-dir` containing approved native-reference images. It asserts:

- All **six active native images are exactly 314×206 opaque RGB**, 34 colors each and **no quantization dither**.
- The **628×412 2× versions** are pixel-exact nearest-neighbor gameplay previews; **1256×824 4×** are inspection-only, never a claim about the popup scale.
- Image source files, active native files, zooms and contact sheets are kept in this B25 review directory. All v01–v03 lake revisions are preserved, not overwritten.

The branch is a **draft review package only**, based directly on Chapter 5's story baseline, not B24 or another art branch. Approval of a preview does not by itself select an asset or authorize merging/integrating it.

## Owner approval record — 2026-11-30

Nate reviewed the corrected B25 V04 native/gameplay sheets and replied **“all good, contoinue”**. This approves the two revised lake death vignettes at **V04** and retains approval of the four unchanged **V01** candidates. Earlier lake V01–V03 revisions remain historical and are **not** the selected visual versions. Keep the review PR draft and unmerged. This approval is for visual design and does not authorize runtime art registry updates, story changes, private-game integration, or production-master claims.
