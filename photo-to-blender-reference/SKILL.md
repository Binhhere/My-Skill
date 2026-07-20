---
name: photo-to-blender-reference
description: "Analyze an uploaded photo or local image path, then use Blender MCP to create a Blender reference scene from it: image plane/backdrop, camera-matched reference board, visual analysis notes, primitive blockout, annotations, material/color swatches, lighting, saved .blend file, and viewport screenshot. Use when the user asks to turn a photo into a Blender reference, model guide, 3D blockout, prop/environment reference, or create this in Blender from an image."
---

# Photo To Blender Reference

## Overview

Use this skill to turn a user-provided photo into a practical Blender reference scene. If no photo is attached or no local image path is provided, ask the user to upload a photo or provide a path before continuing.

This skill creates a reference/blockout for modeling, not guaranteed photogrammetry or exact 3D reconstruction.

## Workflow

1. Confirm image input.
   - If the prompt has no image attachment and no local image path, ask for a photo upload.
   - If multiple images are provided, ask which image is the primary reference unless the user already says to combine them.
   - If the image may contain private or sensitive content, keep processing local unless the user explicitly approves any external/cloud generation.

2. Inspect the photo.
   - Use visual inspection to identify subject, perspective, major shapes, silhouette, colors/materials, lighting, scale cues, occluded areas, and uncertain details.
   - Write a short build brief before touching Blender.
   - Read `references/photo-analysis-template.md` when the image is complex or the output needs a structured brief.

3. Verify Blender MCP.
   - Prefer `mcp__blender.get_scene_info` as the first connection check.
   - Use `mcp__blender.execute_blender_code` for scene setup and geometry creation.
   - Use `mcp__blender.get_viewport_screenshot` for verification.
   - Use `mcp__blender_rfingadam.blender_save_as` when available for saving.
   - If the MCP server is unavailable, tell the user to open Blender, enable the Blender MCP add-on, and start the MCP server from the BlenderMCP sidebar before retrying.
   - Read `references/blender-mcp-workflow.md` before creating or saving the Blender scene.

4. Create the reference scene.
   - Add a named collection for the reference.
   - Preserve existing scene content unless the user explicitly asks for a clean scene.
   - Import the photo as an image plane or use it as a background/reference board.
   - Add a camera and lights that make the reference readable.
   - Add primitive blockout geometry matching the main visible forms.
   - Add color/material swatches from the photo.
   - Add text or grease-pencil annotations for visible features and uncertain areas.
   - Keep generated objects non-destructive and clearly named.

5. Save and verify.
   - Save to a clear path such as `outputs/blender-references/<slug>/<slug>.blend` unless the repo or user gives a better path.
   - Capture a viewport screenshot.
   - Compare the screenshot against the source photo for silhouette, scale relationships, camera framing, lighting direction, and color balance.
   - Make at least one correction pass before reporting completion.
   - Report the `.blend` path, screenshot status, key objects created, and open uncertainties.

## Output Standard

Every completed run should produce:

- a saved `.blend` file
- a viewport screenshot or clear note if screenshot capture failed
- a concise build summary
- a list of image assumptions and uncertain details
- next modeling steps if the user wants a higher-fidelity asset

## Blender MCP Notes

If Blender MCP is unavailable, do not fake completion. Tell the user to open Blender with the MCP add-on/server available, then retry. On this machine, local Codex config has both `blender` and `blender_rfingadam` MCP entries; prefer the available tool namespace surfaced in the current session.

Avoid cloud AI texture/model generation unless the user explicitly asks for it and accepts that prompts or generated assets may leave the local machine.
