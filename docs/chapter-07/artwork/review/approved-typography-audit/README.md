# Chapter 7 — approved artwork typography audit

**Date:** 2026-12-18. **Snapshot:** `d58dae26b1668efe3c209ffc7e170ecd03fd3878`.

Owner requested a retrospective review for the doubled I/T stems found in the earlier pending monorail lettering. The current register and explicit approval receipts govern scope; no approval is inferred from “continue.” This is a typography audit, not a new artwork approval or integration.

## Result

**No confirmed spelling, malformed-letter, or inconsistent I/T stem defects requiring replacement were found in the historically selected artwork.** All approved PNGs and register selections remain untouched. The corrected pending E lettering is separately documented in [typography calibration](../typography-calibration/README.md).

Reviewed all **52 register-selected native files** (46 approved, six approved-to-proceed), including 37 main images, five portrait layers/proofs, and ten item views. Also inspected P01's additional registered composite proof (53 images inspected in total). Compared native artwork and game-scale nearest-neighbor lettering crops; read visible text against established signage and item readText. Verified native dimensions, SHA-256 and Git blob IDs for every selected file. All 42 recorded 4× previews match their respective native pixels exactly. The ten other selected files are native-size portraits, portrait proof and item inspections, with no separate 4× preview prescribed.

| Family | Wording or treatment checked | Result |
|---|---|---|
| A01 | WORLD OF TRANSPORTATION | Consistent intentionally bold headline. |
| A02, P01 | DEPARTURES, TRANSPORTATION EXHIBITION, INFORMATION; board placeholder rows | Legible; slim sign I/T strokes regular. Graphic departure rows intentionally have no letters. P01 composite and native layers consistent; crossword and badge graphics not intended as readable text. |
| A04 demo / actual | CITY CENTER: PLEASE INQUIRE; PLEASE WAIT; WAITING; THANK YOU; NO INFORMATION AVAILABLE | Correct; thin uniform display lettering. |
| A05 four states | INFORMATION SOURCE, DEMO, ACTUAL | Correct at native and 4×; compact 3×5 lettering. Same label pixels across four states. |
| B01 two states | WALKING WITHOUT WALKING; LEISURELY, BUSINESS, EXECUTIVE; ECONOMY MODE | Correct; bold headline intentionally heavier than individual category labels. |
| B03–B06 | B03 no sign text; PREPARE TO DISEMBARK; COMMIT FULLY WHEN BOARDING; 3 SECONDS | Legible; intentional bold titles, uniform narrow sign text. |
| B07 open and locked | PEDESTRIAN VELOCITY CONTROL; LEISURELY, BUSINESS, EXECUTIVE; PLEASE DO NOT IMPROVE THE EQUIPMENT | Correct. Locked plaque intentionally bold, with consistently heavier strokes, not the anomalous 4×7 I/T. |
| B08 | MANUAL TRANSPORTATION DEMONSTRATION AREA | Regular single-pixel strokes and correct wording. |
| B09–B10 five views | PEDESTRIAN EXIT; LOST PROPERTY | Correct; small exit sign's I/T stems are single pixel. Lost Property variants agree on exit wording. |
| C01 two states | AUTOMOBILE OF TOMORROW | Correct; intentional bold display title. |
| C02 seven states, C03 reveal | READY, HAPPY; EXIT when visible | Correct; small EXIT uses a narrow single-pixel stem, not the defective 4×7 double stem. Control plate lamps/speaker grille deliberately graphic. |
| E04 three states | PASSENGER COMFORT SYSTEM; DO NOT ADJUST. | Correct; no doubled I/T stems. Lettering regions identical in the three pressure states. |
| P02 layers and proof | No required lettering | No defect. |
| I01/I02 slot and inspection | COMPLIMENTARY SINGLE-JOURNEY TICKET, ROUTE 27 BUS TIMETABLE and exact registered readText for both | All inspection wording correct, including disclaimers and relocation notice. Bold slab-serif document type is intentional. Slot marks are deliberately non-letter graphical summaries. |
| I03–I05 slot and inspection | Screwdriver, fedora, periscope | No required lettering or suspect pseudo-text. |

### Distinctions and limitations

- A05's compact labels and C02's small exit lettering remain intentionally small; at exact 4× they are legible. They do not exhibit the doubled stem fault, so a blanket font replacement would unnecessarily disturb approved art.
- The visual review was not a formal OCR or exhaustive type-design analysis. Text intended to be read was checked; graphic rows, clock ticks, speaker perforations, slot marks, and tiny crossword graphics are not unintentional pseudo-text.
- C/D and most E candidates remain pending visual review according to the register (only E04 is approved in E); this retrospective audit does not convert them to approved.
- New review artwork must continue using uniform single-native-pixel strokes for small signage, the regularized 4×7 font when appropriate, exact in-world wording, and native plus exact-4× visual inspection. Larger titles may use consistently bold strokes.

[Full native asset inventory and verification](CH7_APPROVED_TYPOGRAPHY_INVENTORY.json).

No narrative, artwork bytes, register selections, canonical paths, gameplay, merge, or deployment changes. Next production work remains F01, Pneumatic Parcel Transportation, as recorded in the [typography checkpoint](../typography-calibration/CONTINUATION_CHECKPOINT.md).
