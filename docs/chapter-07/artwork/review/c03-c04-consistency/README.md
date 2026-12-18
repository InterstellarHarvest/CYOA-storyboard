# Chapter 7 — c03-c04-consistency review

**Candidates pending Nate’s visual approval.** Earlier approvals and all historical artwork bytes retained.

[Native review](C03e_C04_review_1x.png) · [2× review](C03e_C04_review_2x.png) · [Exact receipt](CH7_C03E_C04_CONSISTENCY_RECEIPT.json)

| State | Native | Exact 4× | Changed pixels |
|---|---|---|---:|
| C03e: underseat, lamps inactive | [314×206](C03e_underseat_mechanism_v02_end_panel_314x206.png) | [4×](C03e_underseat_mechanism_v02_end_panel_4x.png) | 531 |
| C04a: automatic sanitation | [314×206](C04a_automatic_sanitation_v02_end_panel_314x206.png) | [4×](C04a_automatic_sanitation_v02_end_panel_4x.png) | 667 |
| C04b: purge warning | [314×206](C04b_purge_warning_v02_end_panel_314x206.png) | [4×](C04b_purge_warning_v02_end_panel_4x.png) | 346 |
| C04c: obstruction removal | [314×206](C04c_purge_obstruction_v02_end_panel_314x206.png) | [4×](C04c_purge_obstruction_v02_end_panel_4x.png) | 205 |

Built-in ImageGen supplied the saved local edits. Nearest-neighbor sampling, remapping to the approved source palette, and explicit allowed/delta masks preserve every pixel outside the intended changes. No new colors. Native previews are exact NN4×. Source generations and masks retained permanently. No narrative, canonical artwork, gameplay activation, merge or deployment.

C03e removes the extra slot and leaves both jewels inactive. C04 sanitation is red with articulated brush/spray. Purge is amber with rigid dry nozzles, then identical mounts/control plus high-pressure jets. The exact existing PURGE selector delta is reused without implying approval. C03e has 93 colors, wide master 96. Approved window masks are disjoint; curtain-closed state conceals apparatus entirely.

Recovery note: scratch reset removed the two unpublished local commits. The saved ImageGen originals and exact masks reconstructed all eight native candidates, matching the original changed-pixel counts. The replacement recovery commit supersedes the unpublished `6ea8559` and `a07a23f` IDs.

[Continuation checkpoint](CONTINUATION_CHECKPOINT.md) · [Generation prompts](PROMPTS.md)
