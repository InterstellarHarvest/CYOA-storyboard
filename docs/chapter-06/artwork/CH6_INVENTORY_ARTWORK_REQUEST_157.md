# Chapter 6 inventory enhancement: artwork request (docs/157)

**To:** Artwork PMO. **From:** the Chapter 6 inventory continuity enhancement (storyboard docs/157, game docs/115).
**Date:** 2026-12-11. **Status:** complete. All nine owner-approved 2026-12-12 (v02 voucher slot, v01 otherwise), registered at `0d98b91` and installed by the game (docs/157 section 4). Integration register: [`CH6_INVENTORY_ARTWORK_REGISTER_157.json`](CH6_INVENTORY_ARTWORK_REGISTER_157.json).

The owner approved four new Chapter 6 collectibles. Each needs an inventory slot image and an inspection image (8 images). One scene-state change is genuinely needed: the restored pressure cabinet without its handle (1 image). Nothing else changes, and **no approved artwork may be regenerated, redrawn or re-encoded**.

Until an owner-approved selection is registered, the game shows its labelled runtime DEV PLACEHOLDER (drawn at runtime; nothing is written into `art/`). The game PR cannot merge until these nine images are approved, registered and installed.

## 1. Technical contract (same as every approved item)

| Image | Size | Pixels | Shown as |
|---|---|---|---|
| Inventory slot | **96×96** | RGBA, transparent background, **hard alpha (0 or 255 only)**, no anti-aliased fringe, no hidden colour under alpha 0, no frame | 1× in the six-slot inventory strip; 3× on the inspection placeholder until the inspect image exists |
| Inspection | **565×451** | opaque RGB, separately drawn (never an enlarged slot icon) | 1× in the inspector |
| Focus state variant | **564×278** | opaque RGB | exactly 1×, nearest-neighbour |

**Style references** (approved Chapter 5 items, the closest precedent): `assets/selected/art/items/security_park/ch5_foam_release_cartridge_{slot,inspect}.png`, `park_teaspoon_{slot,inspect}.png`. One object, dark pixel outline, centred on a flat warm light-grey ground in the inspection; the slot is the same object as a transparent outlined icon. Mid-century palette of the Chapter 6 catering exposition: cream, teal, rust-red, orange.

**Exact-pixel reference crops** from the approved Chapter 6 art (1× and 6× nearest-neighbour; cut, never redrawn): [`review/inventory-157/`](review/inventory-157/).

## 2. The four items

### 2.1 `ch6_educational_wooden_ball` — EDUCATIONAL WOODEN BALL
*A COLORED WOODEN BALL FROM THE DIGESTIVE-CYCLE EXHIBITION. SUCCESSFULLY COMPLETED THE DIGESTIVE CYCLE.*
- A small **painted red wooden sphere** with subtle wear: a few chips where pale bare wood shows through.
- Match the rust-red balls in the approved cutaway-toilet bucket (C08 v02 Focus; `REF_demonstration_bucket_balls_*`).
- Not: a rubber ball, a marble, a bucket, a toilet, text.
- Files: `art/items/catering/ch6_educational_wooden_ball_slot.png`, `..._inspect.png`.

### 2.2 `ch6_concentrated_emergency_dinner` — CONCENTRATED EMERGENCY DINNER
*ONE COMPLETE DINNER IN A REMARKABLY SMALL PACKAGE. FOR EMERGENCY USE. SERVING SUGGESTION NOT TO SCALE.*
- A small **cream-coloured sealed ration package** (crimped foil pouch or small carton) with restrained **teal and red mid-century commercial typography**.
- Inspection: front panel readable, for example EMERGENCY DINNER in teal lettering, a small red accent band, and a tiny serving-suggestion vignette of a full dinner plate captioned SERVING SUGGESTION NOT TO SCALE.
- It must read as **packaged food**, clearly distinct from the pale expanding display cube of the six-second dinner (C01 scene / C06a Focus): no cube on a plate, no foam, no enclosure, no nozzle.
- Files: `art/items/catering/ch6_concentrated_emergency_dinner_slot.png`, `..._inspect.png`.

### 2.3 `ch6_detachable_selector_handle` — DETACHABLE SELECTOR HANDLE
*A REMOVABLE METAL CONTROL HANDLE FROM THE CAFETERIA'S WATER-PRESSURE CABINET. APPARENTLY DESIGNED TO PREVENT UNAUTHORIZED ADJUSTMENTS.*
- **Exactly the handle of the approved E06 v02 cabinet art** (`REF_handle_installed_*`, `REF_handle_on_catch_shelf_*`): an **open rust-orange ring grip** with a short **flat dark teal-grey key blade** that fits the cabinet's square socket.
- Same shape, colours and proportions. Do not invent a lever, knob, T-handle, chrome finish or any other shape or colour.
- Files: `art/items/catering/ch6_detachable_selector_handle_slot.png`, `..._inspect.png`.

### 2.4 `ch6_complimentary_dinner_voucher` — COMPLIMENTARY DINNER VOUCHER
*ENTITLES THE BEARER TO ONE COMPLIMENTARY DINNER AT PARTICIPATING EXPOSITION FACILITIES. SUBJECT TO AVAILABILITY OF DINNER.*
- A small **cream printed voucher** with a decorative mid-century border (teal or red), a clear **COMPLIMENTARY DINNER** heading, and a **serial number**.
- Inspection: flat and readable; one line ENTITLES THE BEARER TO ONE COMPLIMENTARY DINNER, small print SUBJECT TO AVAILABILITY OF DINNER, a serial such as No. 0001. A machine-printed ticket in the banquet reception machine's cream and teal palette.
- Files: `art/items/catering/ch6_complimentary_dinner_voucher_slot.png`, `..._inspect.png`.

## 3. The one scene-state change: pressure cabinet, handle removed

**Why.** After the player keeps the handle, the restored cabinet's Focus still shows the approved E06 v02 *handwasher priority* frame, which has the handle in its socket. The text now says the socket is empty, so the picture contradicts it.

**Do not regenerate the cabinet.** Make a **targeted edit of the approved frame**:

- **Start from** `tools/prologue-art-lab/assets/approved/conditional-production-references/chapter-06/industrial_scullery/pressure_cabinet_handwasher_priority.png` (E06 v02 handwasher priority, SHA-256 `e91bb23397996fcc8d7df2632306b3f50147c06f59481d6f8d99557b94374d0d`).
- **Change only the handle**:
  - remove the rust-orange ring and the teal-grey key;
  - show the empty square socket exactly as in the handle-missing default `assets/selected/art/focus/catering/industrial_scullery/pressure_cabinet.png` (SHA-256 `cf070e0e…aadcb`; `REF_socket_empty_handle_missing_*`).
- **Keep everything else exactly as the handwasher-priority frame**:
  - gauges at **STANDBY** (dishwasher) and **NORMAL** (handwasher);
  - the **indicator lamps**: HANDWASHER lamp teal-lit, DISHWASHER lamp grey. Where the ring used to cover the lower lamp, the lit teal lamp must now show whole. Note the default frame's lamps are the other way round: do not copy them from it;
  - the catch shelf empty; all labels, pipes, tiles and rivets.
- **Acceptance (mechanical):** every pixel outside the box x 285–375, y 115–195 is identical to the handwasher-priority frame. Inside the box, only the handle is removed and the socket and lamps are as described.
- **Proposed record:** register id `pressure_cabinet_handle_removed` (E06 v02, handle removed). Review file `docs/chapter-06/artwork/review/E06_pressure_cabinet_handle_removed_v01_564x278.png`.
- **Binding, applied when approved** (the Chapter 6 binding plan and the game's `art/catering.conditional-art.json`):
  - new `pressure_cabinet_handle_removed` at `ch6_pressure_cabinet`, if `{ "flag": "ch6_selector_handle_taken" }`;
  - `pressure_cabinet_handwasher_priority` narrowed to `{ "flag": "ch6_handwasher_restored", "notFlag": "ch6_selector_handle_taken" }`.

## 4. Checked and not needed

| Place | Why no new art |
|---|---|
| Scullery camera (E03 standby) and maintenance landing (E05 standby) | The cabinet is shown closed. No handle is visible once the pressure is restored. |
| Cutaway-toilet Focus (C08) and digestive scene (C07) | The bucket holds many balls; taking one changes nothing visible. |
| Six-second dinner (C01 scene, C06a Focus, presenter conversation C09) | The package is handed over in conversation and never shown on the stand. |
| Banquet reception machine (F03 Focus and its registered states) | The ticket is narrated as it emerges. The registered screens stay as approved. |

## 5. Delivery and approval

1. Put the candidates under `docs/chapter-06/artwork/review/inventory-157/` (review PNGs at native size; no masters or source files in git).
2. The owner selects. Selection is approval.
3. Register each selection with `node tools/sync/register-art.mjs`. The records become `approved` with their SHA-256.
4. The cabinet variant goes in as a conditional Focus reference with the binding above (the Chapter 4 and Chapter 6 precedent).
5. The game installs the files byte for byte and leaves the DEV PLACEHOLDER (fixture) profile. Then the enhancement PRs can be reviewed for merge.
