# Batch B · Biology Park and The People's Pavilion

30 December 2026. Canon cdc281f6ec6e58d0927509841bb89bc8958af78a, compiled preview 32f44aeb1bb0. Nate approved ED001–ED006 at a6a12a30. Inventory at 43fdcfd3. Release authority c8b4394e, REVIEW-03 and REGISTER. See also storyboard docs/107, docs/109 and game/js/rules.js. No executable changes. Storyboard file keys below are relative to the repository root.

## Approved release copy · queued for Claude

### FR16 P1 and FR17 P2 · Chapter 2

Source `story/chapters/chapter-02.draft.json` and `story/items.draft.json`. All three kits use these exact changes.

- `public_kit_read_focus.text` replace “ANTIDOTE FOR EXPERIMENTAL BOTANICAL EXPOSURE. EXPIRATION: 1977.” with “ANTIDOTE FOR EXPERIMENTAL BOTANICAL EXPOSURE. EXPIRATION STATUS: LONG OVERDUE.” In `botanical_antidote_public.description[1].text` replace “EXPIRED 1977.” with “EXPIRED DECADES AGO.”
- `maintenance_kit_read_focus.text` replace “ANTIDOTE FOR EXPERIMENTAL BOTANICAL EXPOSURE. EXPIRATION: 1969.” with “ANTIDOTE FOR EXPERIMENTAL BOTANICAL EXPOSURE. EXPIRATION STATUS: LONG OVERDUE.” In `botanical_antidote_maintenance.description[1].text` replace “EXPIRED 1969.” with “EXPIRED DECADES AGO.”
- `customs_kit_read_focus.text` replace “ANTIDOTE FOR EXPERIMENTAL BOTANICAL EXPOSURE. EXPIRATION: 1981.” with “ANTIDOTE FOR EXPERIMENTAL BOTANICAL EXPOSURE. EXPIRATION STATUS: LONG OVERDUE.” In `botanical_antidote_customs.description[1].text` replace “EXPIRED 1981.” with “EXPIRED DECADES AGO.”

Keep the opening label lift and “The medicine is decades out of date.” In each read focus replace “The quality of this supply is uncertain; the infection may be too well established for it to work.” with “If anything has taken root, it may be too well established for the medicine to work.”

At public_exit_staging, maintenance_exit_staging and customs_exit use the corresponding inventory USE action. Current pass and failure respectively

> The injector clicks and empties. The unsettling biological sensations fade. An indicator confirms complete reversal of botanical contamination.

> The expired medicine has no effect. The troubling biological signs remain exactly as they were.

For a clean player before dosing, both branches instead read

> The injector clicks. You feel exactly as you did before, only punctured.

Keep original infected outcomes. Capture pre-dose status using supported story conditions before clearing flags. In stepCore, entry and outcome effects precede result selection. An after-only test would mislabel successful cures. Do not change the engine, save schema, checks, modifiers or consumption. Verify clean and cured separately. Direct use from each *_kit_focus and *_kit_read_focus has no authored result today. Verify visible feedback before adding any new result surface. Preserve existing distinction between label read in scene and pocket READ. Check Notes, label wrapping, inspect art, close, Escape and resume.

### FR18–20 P2 · Chapter 3

Source `story/chapters/chapter-03.reboot-candidate.json`. Prose only. No changes to flags, timer, printer or banner.

- FR18 attendant_greeting.text[0] “Good morning! Welcome to the People's Pavilion.” becomes “Welcome to the People's Pavilion!” on all arrivals.
- FR19 backstage_exit.text “Then you remember what happened the last several times you tried to get into that bathroom.” becomes “Then you remember that, according to the man at the door, you've already been.” All eight inputs share the refusal. Keep the plain door, sandwich and final walk.
- FR20 remove the separate final paragraph “CHAPTER 3 COMPLETE.” at backstage_exit. Retain the previous sentence. Other final paragraphs change as follows.

- locomotion_fail “CHAPTER 3 COMPLETE - PERFECTLY SAFE.” becomes “PERFECTLY SAFE.”
- paper_problem_end “CHAPTER 3 COMPLETE - PAPER EMERGENCY.” becomes “PAPER EMERGENCY.”
- door_dash_fail “CHAPTER 3 COMPLETE - PLEASE LEAVE.” becomes “PLEASE LEAVE.”
- door_reverse_end “CHAPTER 3 COMPLETE - NEW FACILITY RECORD.” becomes “NEW FACILITY RECORD.”

Leave presenter_help_end and attendant_honest_end untouched. Test all seven flags through hotel_entry_dispatch. FR21 hidden checks stand. FR22 remains Claude's separate accelerated dialogue overflow investigation.

## ED007–ED014 · approved by Nate on 30 December 2026 as written at a88fc5ba, queued for Claude

### ED007 · P1 · 2/end_public

`story/chapters/chapter-02.draft.json` → `nodes.end_public.text`

Current

> The legal cultivation order is cancelled. Whether the growth inside you has agreed to the same arrangement is less certain. You reach the Exposition concourse.

Approved replacement

> The legal cultivation order is cancelled. You reach the Exposition concourse.

Conditional prose. Only appeal_biological with neither infection active at exit, including successful cures. Keep the original growth line if either remains. Check all four prior states, untreated and both dose outcomes.

### ED008 · P2 · 2/maintenance_exit_staging

`story/chapters/chapter-02.draft.json` → `nodes.maintenance_exit_staging.text`

Current

> It is not the public first-aid box.

Delete this sentence.

Prose and conditional selection. Delete the comparison on all maintenance arrivals. The public box is on a mutually exclusive route. Use the handled variants below on direct returns.

When direct treatment returns with the corresponding *_kit_handled true, replace the initial staging paragraph. The current text reintroduces the sealed containers. Closing to pocket uses back and normally does not replay the scene.

- public_exit_staging “A personnel exit leads back toward the main Exposition. Beside the steel door hangs a closed first-aid box with a botanical exposure pictogram. The seal on its hinged lid looks old.” becomes “The personnel exit leads back to the main Exposition.”
- maintenance_exit_staging “The maintenance exit is an unadorned steel door. Next to it sits an industrial decontamination locker, long neglected but still sealed. It is not the public first-aid box.” becomes “The steel maintenance door leads out of Biology Park.”
- customs_exit “Agricultural Customs has cleared your departure. Beside the shipment gate stands an inspection alcove with a small botanical-exposure treatment dispenser. You are free to pass, but the dispenser is optional.” becomes “Agricultural Customs has cleared your departure. The shipment gate is open.”

Test direct use before and after label reading on all three routes. Keep unhandled first visits, pickup eligibility and inventory results separate.

### ED009 · P1 · 2/gardener_choices

`story/chapters/chapter-02.draft.json` → `nodes.gardener_choices.text`

Current

> The machine presents a soil bin, a feeder full of seedlings, and a small inspection window. Its planting arms already measure the room.

Approved replacement

> The machine presents a soil hopper, a feeder full of seedlings, and a small inspection window. The packing arms make a practice stroke. The floor shakes.

Prose. All entries. Establish what the rider is climbing into and what the arms do, without announcing a roll. Keep the hatch and inspection unchanged. Check existing art and both hopper outcomes.

### ED010 · P2 · 2/gardener_review

`story/chapters/chapter-02.draft.json` → `nodes.gardener_review.text`

Current

> The machine seems delighted by both numbers.

Approved replacement

> The machine seems delighted by both.

Mechanical. The display supplies only one number. Preserve the machine’s pride in the warning. Check both following choices.

### ED011 · P2 · 2/spore_garden

`story/chapters/chapter-02.draft.json` → `nodes.spore_garden.text`

Current

> A dead ventilation fan wears a sign: RESPIRATORY EXPOSURE ADVISORY.

Approved replacement

> A motionless ventilation fan wears a sign: RESPIRATORY EXPOSURE ADVISORY.

Prose. An idle fan can start. Keep the existing cloud and walkway choices and verify the tower remembers diverted spores.

### ED012 · P2 · 3/photo_verification

`story/chapters/chapter-03.reboot-candidate.json` → `nodes.photo_verification.text`

Current

> Three empty chairs surround a fourth containing only your lap and torso. Your head is outside the frame.

Approved replacement

> Three empty chairs fill the picture. At the right edge, your shoes are plainly visible. Your head is not.

Description run on SHOW only. Match portrait_print and the item. Preserve the presenter, the zoom and the camera’s verdict. Check portrait in hand before and after.

### ED013 · P2 · 3/authentic_urgency_reply

`story/chapters/chapter-03.reboot-candidate.json` → `nodes.authentic_urgency_reply.text`

Current

> The visitor eventually leaves the audience.

Approved replacement

> The audience now consists of one empty seat.

Description after the presenter’s line. The visitor has already entered the restroom. Leave the participation display and rotating stage intact. Check the previous visitor turn and transcript.

### ED014 · P2 · 3/door_reverse_end

`story/chapters/chapter-03.reboot-candidate.json` → `nodes.door_reverse_end.text`

Current

> The ribbon is not a useful item.

Delete this sentence.

Delete only this sentence. The ribbon remains on the coat and gets mistaken for a staff credential at entry_door_reverse_end. Check caption, hotel handoff and no inventory change.

## Route and fatality audit

- Five Bureau arrivals, Director appointment or audit, hopper and feeder routes, early or late tower, spores and thorns, tram, appeals, courier and sabotage reviewed. Keep the suspension shortcut, silent flower, compliant office, turnstile salute, tape loop and equipment appeal. Exposure priority is thorn before spore. Both can coexist. Failed breakout when infected forces transformation via CONTINUE. Clean failure instead gives a waste hatch. No promised later illness.
- Four direct fatal checks in chapter 2 plus the infected breakout sequence. fatal_sorter / CLASSIFIED AS COMPOST. The feeder takes the stapler even on success. Rollers and compactor establish the forced hatch escape. fatal_hopper / NEW ARRIVAL. ED009 supplies the missing physical cue ahead of the single commitment. fatal_transformation / PERSONAL GROWTH. The planting bed plaque sets up the payoff. fatal_planting / RECLASSIFIED. Failed waste escape returns to the planter. fatal_roots / SITE IMPROVEMENT. The closing duct establishes the buried fixture. Keep all five approved popup titles and bodies for comparative F review. Verify art, fit, controls, retry and checkpoint in browser.
- All five Chapter 2 exits reach the Pavilion. Four normal arrival texts include the crash before ordinary public. The final default is a fallback. The maintenance exit also has a generic fallback after six specific routes. Neither fallback was necessary on ordinary paths.
- Keep the first flush, key available without prior READ, returned photograph, temporary staff appointment, speaker changes, courtesy applause error and the two helpful humans. No death in Chapter 3. Both dash and leap failures survive. The held clicker improves only the leap here. Backstage receives photo_verification_reply, authentic_urgency_reply, locomotion_pass, genuine_surprise, stapler_printer_snarl, record_scanner_result, door_dash_pass and door_courtesy.
- Follow-up for F. Compare end_public's generic same-request line with roller jams and cable recoil, and end_maintenance's collapsing cables with the closing roots. Check whether the illustrator shows the packing arms. No extra wording approved.

## Verification and checkpoint

Source read includes all 133 nodes and 170 top-level text alternatives counting each unconditional node once. Compiled text, choices, objective, effects, USE and SHOW match source. Node rules traversals from the Prologue with seeded checks and reduced route keys plus targeted runs reached all 133 nodes, five fatal nodes, eight backstage inputs and seven hotel entry nodes. Both outcomes witnessed for 27 card checks and three inventory USE checks. No exhaustive save, art or browser claim.

Targeted tests covered 72 combinations of three kits × four pre-dose states × direct, read-then-use or pocket USE × two outcomes. Each dose was gone afterward. Success cleared both flags and failure preserved them. ED007 reproduced in end_public transcript after biological appeal with seed 112 clean and seeds 109, 89 and 86 after curing spore, thorn and dual infection respectively. Verify corrected prose at those boundaries. Hardware layout, Notes, reload and rendered presentation remain Claude checks.

Review the 120 Grand Bellevue nodes and 181 security park nodes, FR23–27 and FR74. Carry forward every retained item and the seven dispatch states. No activation, publication or merge.
