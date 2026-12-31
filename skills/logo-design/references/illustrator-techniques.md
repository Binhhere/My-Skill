# Illustrator Techniques for Logo Work

Use this reference only for Adobe Illustrator-specific construction, refinement, QA, or export. Menu names and shortcuts may vary by version, operating system, and custom settings.

## Start from an established concept

Place approved sketches as locked guides. Do not begin with random circles, Shape Builder experiments, or decorative effects before the concept and silhouette are understood.

## Grid refinement

- Use grids mainly after research and concept development.
- Circular or oval guides can support organic forms; straight and angular guides can support geometric forms. Treat this as a heuristic.
- Use spacing units such as `1x` for internal whitespace, repeated widths, and symbol-to-type relationships.
- Check repeated angles and alignments, then apply optical correction when mathematical equality looks wrong.
- A construction diagram is useful only when it reflects the actual final logic.

## Useful operations

- **Shape Builder**: combine or remove overlapping regions after checking for unintended gaps.
- **Pathfinder**: use for deterministic boolean operations; inspect the resulting paths.
- **Offset Path**: create controlled parallel contours, overlap separations, or clear-space shapes; clean leftovers before delivery.
- **Reflect/Mirror**: maintain symmetry while editing one side.
- **Scissors and Pen**: create controlled segments and verify endpoints and joins.
- **Direct Selection and Smooth**: refine curves without adding excessive anchor points.
- **Puppet Warp**: use cautiously for expressive lettering; clean distortion and preserve readability.
- **Outline Mode**: find hidden fragments, overlaps, and path misalignment.
- **Actions**: automate repeated scale tests or exports when they expose quality issues rather than merely produce more files.
- **Artboard fit**: create accurate export bounds and include clear space only when specified.
- **Multiple document windows**: inspect close geometry, small-scale recognition, and context simultaneously.

## Snapping and construction settings

- Use Smart Guides or a deliberate grid rather than every default snap.
- Disable pixel alignment when it distorts print-oriented vector geometry.
- Reduce snapping tolerance when precise positioning is required.
- Enable or inspect gap handling when Shape Builder fails to detect regions.

## Color management

Use named global swatches for approved brand colors. Maintain clearly labeled RGB, CMYK, spot, and accessibility-approved digital values when required. Do not assume converted modes, tints, or screen previews reproduce identically in production.

## QA and export

Before handoff:

- remove hidden experiments, duplicate paths, unused layers, and construction leftovers;
- preserve an editable master;
- expand or outline only when the deliverable requires it;
- verify transparent areas and background assumptions;
- check named layers, groups, artboards, color modes, and export boundaries;
- inspect the exported files rather than trusting the export dialog;
- export only formats and variants the project needs.
