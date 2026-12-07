# Chapter 5 final title — owner approval (2026-12-05)

**Owner decision:** The final canonical title is **For Your Protection**, replacing the provisional display label *Park Security*. *A Little Privacy* remains an historical working title, not an alternative active label.

## Exact canonical scope

- `story/chapters/chapter-05.draft.json`: chapter-level `title` becomes `For Your Protection`; `development.titleStatus` records Nate's explicit approval and preserves the old title history.
- `story/storyboard-manifest.json`: the dropdown chapter label becomes `Chapter 5 — For Your Protection`.
- The narrative **already** contains the sign `FOR YOUR PROTECTION.`; its words are unchanged.
- **No** node, choice, condition, flag, item, check, dialogue, ending, scene, death presentation, artwork, image SHA-256, asset path, or chapter route is modified.

## Coordinated game change (separate draft review)

Update the game's canonical projection with `node tools/story-sync/sync.js pull --rev <this-review-head>` and regenerate `game/content/story.generated.js` using the established importer, plus any generated review starts and QA pins affected by the changed chapter-title source hash.

The game's Form 27B-6 printer already derives title rows from canonical chapter metadata via `registerRows()` / `printable()`; it should print `FOR YOUR PROTECTION` on the *second sheet* with the existing automatic two-line handling. The printer art, logic, runtime timing and transition conditions are unchanged. Verify the rendered title using the real-browser Chapter 4 → 5 test, and update the old `PARK SECURITY` assertion.

**Do not directly edit** generated files or `story/canon.lock.json` by hand. A title change is expected to change the generated content hash/version and therefore may require regenerated review-start fixtures. Preserve save migration: this is an editorial title update, not a story route change.

## Merge gate

This PR is **draft only**. No merge or Pages deployment is authorized. Once the game draft is ready and checks pass, the intended order is storyboard title PR → game re-pin to the storyboard merge commit → game PR (normal merge commits). Do not deploy the public game.
