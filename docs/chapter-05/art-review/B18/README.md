# Out of Order / Chapter 5 / B18 — movement and intrusion demonstrations

**Status: Nate visually approved the B18 walkway V02 and intrusion yard V01 on 2026-11-29.**
This batch follows Nate's approval of the B17 V02 gate art on that date.
B18 remains review-branch art only; neither scene is registered as active game art.

## Review in native resolution first

1. [Current B18 scenes beside approved B17/B16/B09/B03 art, all at true native 314×206](b18_active_vs_approved_ch5_true_native.png).
2. [Anti-loitering moving walkway V02 — true native 1× and exact 4×](anti_loitering_walkway_v02_native_and_4x_review.png).
3. [Intrusion-response yard V01 — true native 1× and exact 4×](intrusion_yard_v01_native_and_4x_review.png).

## Scene and story mapping

| Current candidate | Story art key | Visible content |
| --- | --- | --- |
| [`anti_loitering_walkway_design_v02_314x206.png`](anti_loitering_walkway_design_v02_314x206.png) | `security_park/anti_loitering_walkway` | A backwards-moving public conveyer walkway beyond the service depot, with a large **PLEASE KEEP MOVING** notice, fixed service rail, reachable-looking **red emergency pull-loop**, padded guide bars and hooded removal chute at the near end. Park path continues into the distance. No protagonist or guard is painted into the background. |
| [`intrusion_yard_design_v01_314x206.png`](intrusion_yard_design_v01_314x206.png) | `security_park/intrusion_yard` | An **INTRUSION RESPONSE** demonstration lane behind a low railing. A wooden burglar mannequin with a slipped painted mask stands on its wheeled platform inside the white crossing line. A reset green mechanical arm with a cream pad faces the mannequin, and a tall catching net waits opposite. The route continues around the outside. No animated strike or bystanders are baked in. |

These are **main background designs**, not fatality/aftermath vignettes or
character portraits. They deliberately have different silhouettes and camera
setups: a deep receding conveyor and chute versus a compact test lane with a
mannequin, arm and net.

## Art constraints and reproducibility

- Current candidate dimensions: **314×206 opaque RGB**; enlargements are
  **1256×824, exact nearest-neighbor** with no smooth interpolation.
- Walkway V02 uses **25 distinct approved Chapter 5 RGB colors**. Intrusion
  V01 uses **24**. Base swatches come from previously approved B03 pond,
  B07 boathouse and B09 property-return images, with no applied dithering.
  The emergency stop-loop retains previously approved **B10 red** pixels,
  avoiding its accidental desaturation during palette reduction.
- A two-pass native-grid cleanup merges tiny *near-tone* islands but does not
  repaint semantic edges or blur the game-resolution grid. The source
  compositions were ImageGen-authored and deliberately reduced for review;
  these are **source-derived design candidates**, not independently
  hand-authored native-grid masters.
- Walkway V01 remains for audit only: its sign omitted the word **PLEASE**.
  The targeted V02 artwork edit restores the exact story wording while
  leaving the route, red loop and chute layout intact.
  [V01 native-grid comparison (superseded)](b18_v01_vs_approved_ch5_true_native.png).
- `prepare_review.py` reconstructs 1× images, 4× files and comparison proofs.
  It rejects accidental overwrites that would change an existing file's pixels.
  Reproduction requires checked-out B03/B07/B09/B10/B16/B17 approval-reference
  directories passed as its six command-line arguments.

## Approval and upload boundary

Nate has granted standing approval for **art-review branch uploads**. This
draft branch is for inspection only. Do not merge, select, publish, register
either scene in `story/artwork.draft.json`, or integrate with the private game
without explicit further instructions. Previously approved B03/B07/B09/B10/
B16/B17 assets remain untouched. A fatality is an independent native-size
aftermath vignette; portrait backgrounds use a different, more detailed
564×278 treatment.
