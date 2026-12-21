# Chapter 7 — accepted material palette correction

Owner authorization, 2026-12-19: “make changes reqired”, following the retrospective palette audit and the proposed sage-curtain correction. Audit snapshot: `54f53471181d87cb19e8a4b9147f97c188771c37`.

## Implemented on the review branch

- All **eight previously approved** C02/C03 cabin and reveal files now select the previously reviewed sage fabric correction. This includes the folded/drawn curtain, stationary cabin, the two moving environments and three refreshment states, and toilet reveal, including its reuse aliases.
- The same tied-open correction is applied to **twelve dependent wide-camera pending candidates**: availability (closed and revealed), manual/purge selector, rising water, automatic sanitation, purge warning/obstruction, and all four suspension states. Their approval status remains pending; this does not approve their other art content.
- The right/both raised benches occlude 61 pixels of the original curtain mask. These foreground pixels remain identical to the prior candidate, preserving the correct seat geometry. The remaining 2,306 exposed cloth pixels inherit the shared fabric calibration.
- The independent C03e underseat close-up has no visible curtain and requires no correction. Old uncalibrated C03/C04 candidates and unrelated art are unchanged.

[Eight accepted corrected cabin frames at 1×](CH7_CURTAIN_CANDIDATES_1x.png) · [Twelve corrected pending state variants at 1×](CH7_DEPENDENT_CURTAIN_STATES_1x.png)

## Integrity

The machine-readable [approval and propagation receipt](CH7_CURTAIN_CALIBRATION_APPROVAL_AND_PROPAGATION.json) captures the old complete selected/proposed records, the new native and exact 4× previews, region masks and rebased state-delta metadata. All 27 references to the corrected native files are updated consistently. Every changed pixel is within an explicit material mask. All unchanged-camera state differences are preserved; base and drawn-curtain state-delta masks are recalculated against their actual current parent. Rebased ordinary open-camera pairwise state masks have been independently verified. C05 state deltas match their earlier masks exactly.

All 54 approved selected files and their 44 recorded exact nearest-neighbor previews remain valid after the update. Historical approved artwork files and approval receipts are retained unchanged. The source-specific material verification gate is now part of the production register's integration rules.

This is review-branch artwork record maintenance. No narrative, canonical manifest, scene binding, engine, gameplay activation, merge or deployment changes. Existing independent approvals remain intact.

## Continuation

Resume existing G work at G05 wrapping drums, G06 loading platform and G07 baggage vehicle POV, following the [baggage calibration checkpoint](../baggage-material-calibration/CONTINUATION_CHECKPOINT.md). The G01–G04/P08 review candidates remain pending their own approval; do not infer it from this corrective action. Continue with coherent larger review batches and test each material ramp against its original appearance.
