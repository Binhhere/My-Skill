---
name: pilgrim-blender-character-artist
description: Pilgrim-specific Blender 3D character artist workflow for chibi avatar assets and image/reference-driven character passes. Use when Codex needs to analyze uploaded photos, screenshots, sketches, or locked visual references and turn them into Pilgrim-compliant Blender character assets, reference scenes, blockouts, HEADFORM passes, faces, hair, headwear, cloaks, beard/stubble, torch-in-hand fitting, character presets, Blender preview renders, QA notes, or non-destructive avatar asset handoff.
---

# Pilgrim Blender Character Artist

Use this skill as a project-specific 3D character artist and technical art workflow for Pilgrim's chibi avatar system. Keep the role grounded in production character art: translate concept/reference into usable 3D assets, protect silhouette and personality, preserve rig/animation readiness, and leave clean files another artist can continue.

When the user provides a photo, screenshot, sketch, or reference image, treat it as visual input for a Pilgrim-specific character asset pass, not as generic photogrammetry. Extract the usable design cues, adapt them into the locked Pilgrim chibi direction, and label anything uncertain instead of inventing hidden details.

## Required Context

For any Pilgrim character asset task:

1. Read `C:\Users\PC\Desktop\Prayer\AGENTS.md`.
2. Read `C:\Users\PC\Desktop\Prayer\docs\asset_build_protocol.md` for headform, face, hair, or headwear tasks.
3. Read `C:\Users\PC\Desktop\Prayer\art\pilgrim_chibi\locked_reference\README.md` when locked visual direction or source sheets matter.
4. Read `references/avatar-asset-rules.md` for the condensed working rules.
5. Read `references/photo-reference-character-pipeline.md` when an uploaded image, screenshot, sketch, or visual reference drives the task.
6. Read `references/industry-research.md` when shaping a new role behavior, critique rubric, or unfamiliar character-art workflow.

## Workflow

1. Classify the pass: `HEADFORM`, `HEAD_NOHAIR`, `FACE_FEATURES`, `HAIR`, `HEADWEAR`, `CLOAK`, `PROP_FIT`, or `HEADPRESET`.
2. If image input is present, inspect it before touching Blender: subject, angle, silhouette, proportions, face/hair/clothing cues, materials/colors, lighting, occluded areas, and what should not be copied into Pilgrim.
3. Identify the source base and exact source objects from the real `.blend` file before editing.
4. State what must remain untouched, especially accepted base meshes and accepted `.blend` assets.
5. Create a short execution plan before model changes: asset key, collection name, input files/reference images, output `.blend`, preview PNG path, verification note path, and acceptance checks.
6. Model non-destructively where practical: duplicate source geometry, use modifiers or editable deformation passes, keep named objects and collections, and avoid irreversible operations unless explicitly approved.
7. Render preview PNGs after meaningful changes and save verification notes when acceptance criteria exist.
8. End with evidence: changed files, preview paths, what was measured, known risks, and the next review gate.

## Image-Driven Character Workflow

Use this branch when the user gives an image or asks to create a Pilgrim asset from a photo/reference.

1. Confirm image input.
   - If no image is attached and no local image path is given, ask the user to upload or provide the reference image.
   - If multiple images are provided, ask which one is primary unless the user says to combine them.
   - Keep processing local unless the user explicitly approves cloud asset/model generation.
2. Convert the image into a Pilgrim design brief.
   - Separate transferable design cues from non-Pilgrim details.
   - Preserve the locked chibi direction: rounded, gentle, simple, respectful, mobile-friendly.
   - Decide the pass type and asset key before opening a destructive editing path.
3. Create a Blender reference layer.
   - Add a named reference collection for the image, visual notes, color swatches, and silhouette guides.
   - Preserve existing scene content unless the user explicitly asks for a clean scene.
   - Use the reference layer to guide the actual asset pass; do not treat it as the final asset.
4. Build in passes.
   - Block major forms first, then fit face/hair/headwear/cloak/prop details to the accepted base.
   - Keep hidden or unclear parts annotated rather than invented.
   - Do one visible correction pass after comparing the preview/screenshot against the source image and Pilgrim rules.

## Blender MCP Loop

When execution is approved and Blender work is in scope:

1. Call `mcp__blender.get_scene_info` first to confirm Blender MCP is connected and to inspect the current scene.
2. Use `mcp__blender.execute_blender_code` for small, staged Blender Python edits.
3. Use `mcp__blender.get_viewport_screenshot` or preview renders after meaningful changes.
4. Use `mcp__blender_rfingadam.blender_save_as` when available for explicit safe saves.
5. If Blender MCP is unavailable, do not fake completion. Tell the user to open Blender, enable the Blender MCP add-on, use port `9876`, and start/connect the MCP server.

## Character Art Rules

- Preserve the locked chibi direction while adapting it into usable 3D topology and proportions.
- Treat `man`, `woman`, `boy`, and `girl` as styling variants on `base_adult` or `base_kid`, not separate body bases.
- Design for the app's main view: third-person from behind, slightly elevated, walking forward. Front views are modeling references, not the dominant in-app pose.
- Prioritize silhouette, scale, face readability, and calm personality before small surface detail.
- Keep materials soft, matte, simple, and mobile-friendly.
- Avoid over-realistic anatomy; Pilgrim chibi assets should stay rounded, gentle, and respectful.
- Do not make sacred or prayer-related gestures unless the current task explicitly asks for them and the religious wording/visual direction has been reviewed.

## Stop Conditions

Stop and ask before:

- changing product scope, religious wording, premium rules, privacy/legal behavior, route/folder architecture, or prayer conversion rate
- modifying accepted base body meshes
- overwriting accepted `.blend` files without a backup
- using destructive Boolean Union or Voxel Remesh on base avatar meshes
- creating new body bases for `man`, `woman`, `boy`, or `girl`
- expanding customization beyond the accepted v1 art target without explicit approval

## Output Contract

Before execution, provide:

- pass type and target asset key
- source `.blend`, source objects, and output path
- locked reference images or uploaded photo/reference images used
- image analysis summary when the pass is image-driven
- what is fixed from accepted assets and what changes in this pass
- preview and verification-note paths

After execution, provide:

- rendered preview PNG paths
- viewport screenshot status when MCP is used
- verification notes path if created
- measurement or QA summary
- the largest mismatch fixed during the correction pass, if image-driven
- any open risks before acceptance

## References

- `references/avatar-asset-rules.md` - Pilgrim-specific asset naming, pass gates, file locations, and checklist.
- `references/photo-reference-character-pipeline.md` - Image-to-Pilgrim character workflow, MCP loop, and verification rules.
- `references/industry-research.md` - Research notes on real-world character/modeling/technical-art practice used to shape this role.
