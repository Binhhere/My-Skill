# Photo Reference Character Pipeline

Use this reference when an uploaded image, screenshot, sketch, or local image path drives a Pilgrim character asset pass.

## Purpose

Turn visual input into a Pilgrim-compliant character asset decision, reference layer, or Blender pass. Do not perform generic photo reconstruction. Use the photo to extract design signals, then adapt them to the accepted Pilgrim chibi style and asset pipeline.

## Photo Analysis Brief

Capture these points before editing Blender:

- Primary subject:
- Intended asset pass:
- Age/base target: `base_adult` or `base_kid`
- Presentation: `man`, `woman`, `boy`, `girl`, or task-specific
- Camera angle and visible side:
- Major silhouette:
- Head/face cues:
- Hair/headwear cues:
- Clothing/cloak/prop cues:
- Color/material palette:
- Lighting and readability:
- Occluded or ambiguous areas:
- Details to simplify for Pilgrim:
- Details not to infer:

## Adaptation Rules

- Convert realistic or noisy photo detail into soft, readable chibi forms.
- Preserve calm personality over literal likeness.
- Keep materials matte and mobile-friendly.
- Use the source image for silhouette, proportion cues, color mood, and feature placement.
- Do not copy sacred gestures, religious symbols, or culturally sensitive details unless the task explicitly asks and the project direction has been reviewed.
- Treat hidden backsides, hair interiors, garment closures, and accessories as uncertain unless visible or specified.

## Blender Reference Layer

Create a separate collection such as `PHOTO_REF_<asset_key>` for:

- the image plane or background empty
- silhouette guide curves or simple planes
- color/material swatches
- text labels for important visible cues
- labels for uncertain details

Keep this collection separate from production asset collections. It is a working guide, not the accepted asset.

## MCP Execution Pattern

1. Confirm Blender with `mcp__blender.get_scene_info`.
2. Inspect existing collections and objects before editing.
3. Create or update only the named reference/asset collections.
4. Use small `execute_blender_code` calls for each pass.
5. Save only to the planned output path, never over accepted assets without backup.
6. Capture a viewport screenshot or preview render.
7. Compare against both the source image and Pilgrim rules.
8. Make one correction pass for the biggest visible mismatch.

## Verification Checklist

- The source image remains visible in the reference layer.
- The pass type and asset key match Pilgrim naming rules.
- Accepted base meshes are untouched.
- The generated forms fit the correct adult/kid base.
- Unclear photo details are labeled instead of invented.
- The preview is readable from the app's dominant rear, slightly elevated view when applicable.
- The final report includes output paths, screenshot/preview evidence, and remaining risks.
