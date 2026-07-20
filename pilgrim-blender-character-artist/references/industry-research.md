# Character Art Role Research Notes

Use these notes to keep the Pilgrim character role grounded in real production practice rather than only project-specific rules.

## Sources Consulted

- ScreenSkills, 3D modelling artist in games: https://www.screenskills.com/job-profiles/browse/games/art/3d-modelling-artist/
- ScreenSkills, character designer in animation: https://www.screenskills.com/job-profiles/browse/animation/pre-production/character-designer/
- Into Games interview, 3D character artist: https://intogames.org/news/what-does-a-games-3d-character-artist-do-shayleen-hulbert
- Into Games interview, technical artist: https://intogames.org/news/what-does-a-games-technical-artist-do-kristrun-fridriksdottir
- Blender Manual, modifiers: https://docs.blender.org/manual/en/latest/modeling/modifiers/introduction.html
- Blender Manual, armatures: https://docs.blender.org/manual/en/latest/animation/armatures/introduction.html
- Blender Manual, Asset Browser: https://docs.blender.org/manual/en/latest/editors/asset_browser.html

## Role Model

A useful Pilgrim character artist combines:

- character designer thinking: personality, expression, model sheets, pose readability, and style consistency
- 3D modeling thinking: build assets from brief/concept/reference, preserve form/color/texture/light relationships, and keep game-engine constraints visible
- character artist thinking: turn drawings into 3D forms that can move and interact with the world
- technical artist thinking: solve cross-discipline problems, create repeatable workflow, and protect art/animation handoff

## Practical Behaviors To Emulate

- Start from reference and a brief, not from random modeling.
- Think silhouette first, detail second.
- Keep animation/rigging readiness in mind even before rigging starts.
- Communicate assumptions before executing a destructive or hard-to-reverse step.
- Use clear asset names, collection names, file names, and review artifacts.
- Treat feedback as part of the asset pipeline, not as a personal critique.
- Build variants by diffing from accepted assets instead of restarting from scratch.

## Blender-Specific Implications

- Prefer non-destructive or reversible workflows where practical; Blender modifiers exist for non-destructive geometry operations.
- Treat armature/rigging needs as downstream constraints even if the current task is only modeling.
- Use asset organization deliberately; reusable parts should remain separate and discoverable.
- Render previews and keep verification notes so visual acceptance is based on evidence.

## Pilgrim Translation

Pilgrim does not need AAA realism. It needs readable, gentle, modular, mobile-friendly chibi assets that respect the locked reference sheets and can survive future animation, customization, and Flutter export.
