# Chapter 7 — c05-suspension review

**Candidates pending Nate’s visual approval.** Earlier approvals and all historical artwork bytes retained.

[Native review](C05_suspension_review_1x.png) · [2× review](C05_suspension_review_2x.png) · [Exact receipt](CH7_C05_SUSPENSION_RECEIPT.json)

| State | Native | Exact 4× | Changed pixels |
|---|---|---|---:|
| C05a: lowered, pothole road | [314×206](C05a_suspension_lowered_v01_314x206.png) | [4×](C05a_suspension_lowered_v01_4x.png) | 486 |
| C05b: left bench raised | [314×206](C05b_suspension_left_raised_v01_314x206.png) | [4×](C05b_suspension_left_raised_v01_4x.png) | 9928 |
| C05c: right bench raised | [314×206](C05c_suspension_right_raised_v01_314x206.png) | [4×](C05c_suspension_right_raised_v01_4x.png) | 7938 |
| C05d: both benches raised | [314×206](C05d_suspension_both_raised_v01_314x206.png) | [4×](C05d_suspension_both_raised_v01_4x.png) | 17380 |

Built-in ImageGen supplied the saved local edits. Nearest-neighbor sampling, remapping to the approved source palette, and explicit allowed/delta masks preserve every pixel outside the intended changes. No new colors. Native previews are exact NN4×. Source generations and masks retained permanently. No narrative, canonical artwork, gameplay activation, merge or deployment.

Each raised bench has exactly two hydraulic cylinders. The saved initial three-support draft is superseded by the corrected draft. Four states cover lowered, left raised, right raised and both raised. The right control plate uses exact approved 20×21 pixels translated upward 13px with the seat. Its chrome-bordered teal end-face mounting remains fixed. Existing road-state palette has 103 colors.

Independent left/right/pothole masks allow later review of seat-state combinations. No runtime predicates are installed. Closed cushion is the neutral candidate; reconcile exposed fixture/disabled/curtain combinations against reachable graph states before binding. Return to exhibit reuses the approved stationary C02 master, without persistent raised benches or potholes.

Recovery note: scratch reset removed the two unpublished local commits. The saved ImageGen originals and exact masks reconstructed all eight native candidates, matching the original changed-pixel counts. The replacement recovery commit supersedes the unpublished `6ea8559` and `a07a23f` IDs.

[Continuation checkpoint](CONTINUATION_CHECKPOINT.md) · [Generation prompts](PROMPTS.md)
