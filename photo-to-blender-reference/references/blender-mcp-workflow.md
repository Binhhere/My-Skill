# Blender MCP Workflow

Use this workflow when creating the Blender reference scene.

## Connection Check

1. Call `mcp__blender.get_scene_info`.
2. If it fails, ask the user to open Blender with the MCP server/add-on running.
   - In Blender, the common add-on path is `View3D > Sidebar > BlenderMCP`; press `N` if the sidebar is hidden, then use `Start MCP Server`.
   - On this machine, Codex is configured for the default BlenderMCP socket server on `localhost:9876` and an RFingAdam MCP server on port `9877`; do not install or replace add-ons unless connection checks keep failing.
3. If both `mcp__blender` and `mcp__blender_rfingadam` are available, use:
   - `mcp__blender.execute_blender_code` for Python scene edits
   - `mcp__blender.get_viewport_screenshot` for visual verification
   - `mcp__blender_rfingadam.blender_save_as` for saving, when convenient

## Scene Structure

Create predictable names:

- Collection: `PHOTO_REF_<slug>`
- Image plane: `REF_IMAGE_<slug>`
- Camera: `CAM_REF_<slug>`
- Key light: `KEY_REF_<slug>`
- Blockout objects: `BO_<feature>_<slug>`
- Swatches: `MAT_SWATCH_<material>_<slug>`
- Labels: `LABEL_<feature>_<slug>`

## Python Scene Setup Pattern

Use small `execute_blender_code` calls rather than one huge script. A typical sequence:

1. Clear or isolate only the skill-created collection, not the entire scene unless the user asked for a clean scene.
2. Create collection and import image plane.
3. Create camera and lighting.
4. Create primitive blockout geometry.
5. Add materials and labels.
6. Save and screenshot.

## Reference Image Import Pattern

Use Blender Python to create an image plane:

```python
import bpy, os
image_path = r"ABSOLUTE_IMAGE_PATH"
img = bpy.data.images.load(image_path, check_existing=True)
mat = bpy.data.materials.new("MAT_REF_IMAGE")
mat.use_nodes = True
bsdf = mat.node_tree.nodes.get("Principled BSDF")
tex = mat.node_tree.nodes.new("ShaderNodeTexImage")
tex.image = img
mat.node_tree.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
mesh = bpy.data.meshes.new("REF_IMAGE_MESH")
obj = bpy.data.objects.new("REF_IMAGE_subject", mesh)
# create a rectangular plane with aspect ratio from img.size
```

Adapt the exact mesh dimensions to the image aspect ratio and desired scene scale.

## Modeling Standard

- Use primitives and bevels for blockout unless the user asks for high fidelity.
- Keep blockout objects separate and named.
- Do not invent hidden back-side details; add labels for uncertainty.
- Add material swatches from visible colors instead of overfitting textures.
- Preserve any existing scene content unless the user asks to replace it.

## Verification

After saving:

1. Call `get_scene_info` and confirm the named collection and major objects exist.
2. Call `get_viewport_screenshot`.
3. Compare the screenshot to the source photo for silhouette, proportion, perspective, lighting direction, and color palette.
4. Make one correction pass for the biggest visible mismatch, then capture a final screenshot.
5. If the screenshot is blank or the reference image is not visible, fix camera/framing and screenshot again.
6. Report exact paths and remaining uncertainties.
