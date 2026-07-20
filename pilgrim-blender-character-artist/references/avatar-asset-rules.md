# Pilgrim Avatar Asset Rules

## Source Of Truth

- Workspace: `C:\Users\PC\Desktop\Prayer`
- Root agent instructions: `AGENTS.md`
- Head workflow: `docs\asset_build_protocol.md`
- Locked visual references: `art\pilgrim_chibi\locked_reference`
- Adult base: `outputs\base_adult.blend`
- Kid base: `outputs\base_kid.blend`
- Working Blender scripts/previews: `art\pilgrim_chibi\blender`

## Body System

- Use only two default body bases: `base_adult` and `base_kid`.
- `man`, `woman`, `boy`, and `girl` are styling presentations attached to the relevant base.
- Keep `base_adult.blend` and `base_kid.blend` clean unless a separate base migration is explicitly approved.
- Fit hair, headwear, cloaks, and hand props to the matching adult/kid proportions.

## Pass Structure

1. `HEADFORM`: duplicated/deformed head mesh, facial plane, lower-face taper, cheek transition, chin softness, ears/socket if appropriate.
2. `HEAD_NOHAIR` or `FACE_FEATURES`: eyes, brows, nose, mouth, and expression on accepted HEADFORM.
3. `HAIR` or `HEADWEAR`: modular hair/headwear fitted to accepted head.
4. `HEADPRESET`: assembled accepted head plus hair/headwear for preview/use, without destroying modular sources.

HEADFORM excludes eyes, eyebrows, nose, mouth, beard/stubble, hair, headwear, clothes, and accessories.

## Naming

- Headform: `AVT_HEADFORM_{AGE}_{PRESENTATION}_{FORM_FAMILY}_v{VERSION}`
- Head no-hair: `AVT_HEAD_{AGE}_{PRESENTATION}_{FACE_FAMILY}_NOHAIR01_{VARIANT}_v{VERSION}`
- Hair: `AVT_HAIR_{AGE}_{PRESENTATION}_{HAIR_FAMILY}_{VARIANT}_v{VERSION}`
- Head preset: `AVT_HEADPRESET_{AGE}_{PRESENTATION}_{FACE_FAMILY}_{HAIR_FAMILY}_{VARIANT}_v{VERSION}`

Examples:

- `AVT_HEADFORM_KID_BOY_SOFT01_v001`
- `AVT_HEAD_KID_BOY_SOFT01_NOHAIR01_A_v001`
- `AVT_HAIR_KID_BOY_MESSYSHORT01_A_v001`
- `AVT_HEADPRESET_KID_BOY_SOFT01_MESSYSHORT01_A_v001`

## Preflight Checklist

- Confirm source base and source object names from the real `.blend`.
- Confirm face-forward axis, inward recess axis, left/right axis, and vertical axis.
- Confirm neck socket and attachment assumptions.
- Confirm output `.blend`, preview folder, and verification note path.
- Confirm what must remain untouched.
- Confirm collection name and pass scope.
- Confirm whether the task is planning-only or execution-approved.

## Modeling Rules

- Duplicate source meshes when possible.
- Do not modify accepted base meshes.
- Do not use destructive Boolean Union or Voxel Remesh unless explicitly approved.
- If a facial plane is needed, create it as deformation on the duplicated head mesh.
- Do not create a renderable pasted face-plane object.
- Use accepted HEADFORM assets as the starting point for later face/head variants.
- Do not repeat spherical-head deformation from scratch for every face/hair variant.
- Keep objects editable, named, and organized in clear collections.
- Render preview PNGs after accepted or meaningful passes.
- Save verification notes when there are acceptance criteria.

## Build Report Checklist

For each accepted headform/head pass, report:

- source objects
- axis choices
- socket
- head dimensions
- face plane ratios
- recess target and measured recess
- compensation factor, if subdivision compensation is used
- lower-face taper, cheek transition, and chin strength when applicable
- intentionally absent components for HEADFORM passes
- whether values are measured, parameter-derived, or estimated

## Review Gates

- Logic/feasibility review before execution.
- Blender preview review after execution.
- Human visual acceptance before next pass.
- No face feature pass until HEADFORM is accepted.
- No hair pass until face/head is accepted.

## Current Known Head Task

The canonical next head execution task is:

`AVT_HEADFORM_KID_BOY_SOFT01_v001`

The paused `AVT_HEAD_KID_BOY_SOFT01_NOHAIR01_A_v001` experiment is not the canonical first layer.
