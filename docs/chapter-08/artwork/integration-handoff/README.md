# Chapter 8 — There Goes the Neighborhood

Nate approved all artwork and popup copy on December 27, 2026. Gameplay integration may proceed on review branches in InterstellarHarvest/CYOA-storyboard and InterstellarHarvest/out-of-order. This handoff does not activate gameplay. Merge and deployment require separate approval.

[Owner receipt](OWNER_APPROVAL_RECEIPT.json) · [Approved source bindings](CH8_APPROVED_ART_BINDINGS.json) · [Review index](../CH8_ARTWORK_REVIEW.md) · [Register](../CH8_ARTWORK_PRODUCTION_REGISTER.json)

## Integration sequence

1. Read the bindings at this handoff revision. Copy native files from storyboard commit `80d03010d1e7ba8e96b6902e08ee78059e062f59` using the repository-relative source paths and SHA-256 values. Follow [the canonical pipeline](../../../105_CANONICAL_SYNC_PIPELINE.md). Keep all existing Chapter 1–7 and prologue assets unchanged.
2. Resolve the 60 node entries through the scene, focus and ending-art keys. Reuse Chapter 7 I04 for arrival. Select C02 **v02** only. For bottle return select B04a when `ch8_service_token_taken` is true, including after spending the token. Otherwise select B04. Preserve the empty refund cup until F02. Do not overwrite the base image with the alternate.
3. Bind the three inventory pairs. Exercise the two token recovery routes, one-use bridge crossing, bulletin collection and consumption, and washer exchange. Confirm the Chapter 6 selector handle and Chapter 7 pocket periscope still work. Test Chapter 7 carryover, the unlit lamp and rubber-band paths, and the final doorstep.
4. Use F01–F04 with the exact titles, descriptions and BEGIN AGAIN wording in the receipt. Keep narrative source unchanged during artwork transfer. The published graph still marks these draft and is excluded from gameplay. Reconcile flags, popup status and exports together during review integration. Do not publish a death export while the chapter is excluded.
5. Verify gameplay and storyboard bindings on review branches and report any discrepancies before merge. E03 is the approved exterior for the Chapter 9 opening. The Chapter 8 endpoint remains outside with the door shut. No interior, entry method or new Chapter 9 art has been approved here.

## Validation at approval

All 38 briefs resolve to 39 native PNGs including B04a. All 78 registered PNGs matched their SHA-256 values and remote Git blobs. Decoded RGBA comparisons confirmed exact 4× replication for regular previews and 2× for fatalities. The three 96×96 icons have binary alpha. The remaining files are opaque. All graph scene, focus and ending-art references resolved. Gameplay tests remain part of integration.
