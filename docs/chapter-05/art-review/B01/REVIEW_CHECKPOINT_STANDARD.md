# Chapter 5 artwork — recurring visual approval checkpoint

Follow Nate's established Chapter 1–4 Codex batch-review pattern. Keep each
checkpoint compact and visual; continue routine work without asking.

For **every asset** in a small batch, present:

1. **Actual native 1×** image; label asset key, pixel dimensions, color mode,
   and candidate/version status.
2. **Exactly 4× nearest-neighbor** enlargement, without interpolation; show
   the unchanged PNG as the source for approval.
3. **Equal-scale side-by-side** with the closest **approved Chapter 2
   Biology Park asset of the same type and visual setting**, at native and 4×
   when useful. Chapter 2 is the controlling Chapter 5 style benchmark. Do
   not use Chapter 4 as an art-style reference; Nate considers several of
   those scenes potentially off-standard. Other chapters are continuity
   evidence only when directly relevant, not the art-direction target.
4. Earlier candidate versus latest candidate at 1× and/or 4×; unchanged
   approved assets must remain byte-identical. For portraits, include
   transparent NPC foreground, separate background, and final aligned
   composite, matching the asset brief.
5. A one-sentence style/continuity verdict; corrections needed; clear
   **unselected/selected** and **unintegrated/integrated** labels. Keep creative
   approval distinct from technical QA and gameplay integration.

Locked image sizes (unless an explicit source brief overrides):

| Type | Native pixel contract | Presentation |
| --- | --- | --- |
| Main scene / fatality | 314×206 opaque RGB | 1× plus 1256×824 exact 4× |
| NPC portrait foreground | 564×278 RGBA, binary alpha | isolated 1×, 4×, and composited scene |
| Dialogue background | 564×278 opaque RGB | 1× plus 2256×1112 exact 4× |
| Inventory slot icon | 96×96 RGBA | 1× plus 384×384 exact 4× |
| Item inspection / Focus A | 565×451 RGB (unless specified alpha) | 1× plus 2260×1804 exact 4× |

Check readability at native 1× **and** after 4× integer enlargement. Do not
claim pixel-art craftsmanship from dimensions or palette reduction alone;
compare outlines, selective detail, material-specific color ramps, and
cluster scale with approved samples. Save a visually reviewable image sheet
in the draft PR and put its link at the top of the PR body. Keep only exact
owner-approved bytes for subsequent selection and registration.
