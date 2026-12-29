# Out of Order — Chapter 9 Artwork PMO handoff
Owner: Nate · 2026-12-29 · Chapter 9 — Home, Sweet Home

## Authority and constraints

Nate approved the narrative finale (two surviving outcomes C and D, exclusive earlier Chapter 8 dispute flag). The complete 40-node narrative, 66 cards, 9 USE/SHOW mappings and 3 hidden d6 checks are registered for storyboard-only review on `narrative/ch09-finale-review-20261228`. Public storyboard publication is **prepared, not merged or deployed**. Wait for authorization and actual published storyboard main before taking over as Artwork PMO; pin that exact SHA and create a dedicated `art/ch09-home-sweet-home-review-20261229` branch. No Chapter 9 gameplay activation or engine modifications. The one fatality's popup and image remain draft pending individual owner approval. Do not treat the two surviving endings as fatal popups.

Read:
- `story/chapters/chapter-09.draft.json`, the Chapter 9 narrative checkpoint, production register and continuity audit.
- `docs/105_CANONICAL_SYNC_PIPELINE.md`, `docs/129_PERMANENT_PIXEL_ART_PRODUCTION_STANDARD_20261122.md`, `docs/160_ART_FOLDERS_BY_CHAPTER.md`.
- Chapter 8 artwork integration handoff, exact E03 exterior approved bindings, and source PNG. The exterior is already integrated: `neighborhood/own_front_door`, `art/scenes/Ch8_there_goes_the_neighborhood/own_street/own_front_door.png`, SHA-256 `f650100fd1b02258d15db04b40edcffb332422afadd386afdb195a387aff4b72`. Reuse directly, no regeneration, redrawing, resampling or changes to earlier artwork.

## Original art direction

The actual home, not another exhibition. Familiar, gently worn domestic interiors with small absurd mid-century service devices. The bathroom is an ordinary bathroom with ordinary toilet throughout, not a showcase toilet. Maintain spatial continuity from the existing exterior: front door open from inside only when narrative warrants, interior brass knob/letter slot, worn floorboard, hallway to ordinary bathroom and nearby service cupboard. No new human portraits, household member imagery or protagonist face/body. No claims about spouse, children or family. Do not establish earlier identity anomalies as true or resolve them through visuals. Keep the domestic service-clock housing, button/slot positions, cup, pipe and indicators consistent between the three Focus A appearances. Readable major signage; small notices and paperwork may be text-led, not faux microtext. Use actual native pixels, restrained palettes, no blur or decorative UI, exact nearest-neighbor presentation.

## Planned brief set (12 new records, no artwork generated)

All listed records in the shared canonical catalog are initially `not-started`, `assetPath:null`. No source selection or preview. Main/state renders opaque 314×206, exact 4× preview; independent Focus A opaque 564×278 at 1×, never stretch main image to Focus A; fatal aftermath opaque 314×206 at native and 2× exact review. No new item slot/inspect artwork; all Chapter 9 items were previously acquired and retain their existing art.

| Batch | Record | Native | Visual requirements |
| --- | --- | --- | --- |
| A | scenes:home/entrance_hall | 314×206 | Actual interior entrance hall; worn floorboard, existing letter slot/knob continuity, post on mat, ordinary closed bathroom door, no occupant. Reuse for good ending, with door closed. |
| A | scenes:home/bathroom | 314×206 | Base flooded bathroom: ordinary toilet with lid down, overflowing bath, yellow duck, chipped blue mug and radiator; discreet brass tap collars and supply attachment. Reuse base for bad ending D. |
| A | scenes:home/utility_cupboard | 314×206 | Ironing board, paper roll, service clock, low household parcel hatch, actual cupboard not exhibition. Keep parcel contents text-led; no individualized item-scene variants. |
| B | focus:home/service_clock | 564×278 | Bath diagram and ivory BATH FINISHED / BATH NOT REQUIRED buttons, token slot; face anchored in cupboard. |
| B | scenes:home/bathroom#capsule | 314×206 | Same bathroom camera, drained wet floor, duck beneath radiator, lid lifted, metal document cylinder across bowl. |
| B | focus:home/property_capsule | 564×278 | Document cylinder, pink slip visible in little window, red band, KEEP CLEAR; no hand or body. |
| B | focus:home/service_clock_post | 564×278 | Same clock frame; post-routing indicator and bathroom/parcel hatch diagram. |
| C | scenes:home/bathroom#clear | 314×206 | Same bathroom, now cylinder-free with ordinary cistern and clear bowl. Minor lid and refill actions text-led; no four-route duplicate main scene. |
| C | focus:home/cistern_refill_attachment | 564×278 | Small isolated attachment, glass drip cup, worn seal, slotted manual selector and two service-fitting notches. Not a real repair how-to. |
| C | scenes:home/kitchen | 314×206 | Familiar ordinary kitchen with working tap, jug and cupboard, missing drawer handle and empty spot on windowsill. Plant placement text-led; optional prop variant only if genuinely needed and separately authorized. |
| D | focus:home/service_clock_final | 564×278 | Same clock frame, fixed profile window/indicator. Never bake disputed/undisputed conditional copy or final choices into pixels; shared image. |
| D | deathScreens:home/ch9_signed_for | 314×206 | Distinct pressure-launched document cylinder aftermath, ceiling/upper fixture, unrolled pink slip; optional anonymous shoe. No body/gore/player face or baked popup. |

Bathroom state conditions are node-specific replacement selectors in the canonical catalog. The bad ending must use original flooded master, not clear/capsule, and good ending hallway shows the ordinary bathroom door closed. Exact accepted good text ends "Nobody applauds." Fade/hold presentation later, with no flush, explicit relief or subsequent scene. Exact bad text ends "You no longer have a place of employment." Both are surviving game endpoints, not popup art. SIGNED FOR popup draft: title SIGNED FOR; description "Your delivery has reached the correct address."; button BEGIN AGAIN. Separate approval of artwork and popup copy required before integration.

All suggested filenames follow `art/scenes/Ch9_home_sweet_home/<location>/...`, `art/focus/Ch9_home_sweet_home/<location>/...`, `art/deaths/Ch9_home_sweet_home/...`. New imagery should be prepared only under Chapter 9 review paths, with versioned native PNG + exact preview, source hash, node keys/state selections and owner decision in a production register. Preserve previously approved assets byte-for-byte. Do not generate optional composition variants merely for different choices. No independent inventory art or sprites commissioned.

## Publication and handoff checklist

1. Review branch contains complete narrative and manifest/timeline/catalog preparation. No published Chapter 9 yet; verify actual public dropdown only after separately authorized merge/Pages deployment. Require full canonical drift, narrative and browser suites to pass. This branch's dependency-free smoke, dedicated Chapter 9 QA, death export check passed; real browser and all existing PNG validation await full checkout/CI. Never merge or deploy without Nate's instruction.
2. Artwork PMO reads public approved narrative and starts only after authorized handoff. Work in sensible batches; report any substantive visual/story continuity conflict rather than modifying narrative yourself.
3. At artwork completion, deliver owner approval receipt, exact selected native PNG source paths and SHA-256, actual visual state mapping, production register, full dimensions/palette/transparency QC and popup wording approval. Preserve pending/nonselected alternatives. No game activation, sync/export or merge/deploy in Artwork PMO without separate authorization.
4. Gameplay PMO subsequently handles Ch8 → Ch9 handoff, original state/inventory preservation and actual engine integration of two surviving endings vs one optional fatality, ensuring old saves behave as expected. No runtime link, `notForGameplay` lift, or game change is authorized by this narrative handoff. Verify undisputed users can finish D and disputed users may choose C or D, regardless of inventory/refill path; C remains ambiguous. No original music/audio generation or new art in narrative phase.
