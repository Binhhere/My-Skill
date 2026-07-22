---
name: frontend-package-chooser
description: Choose a focused frontend dependency for a specific capability such as accessible primitives, command menus, toasts, OTP input, animation, charts, drag and drop, virtualization, state, styling variants, syntax highlighting, or theme switching. Use only when the user explicitly asks what library/package to use or invokes this skill. Inspect the existing project before recommending or installing anything.
---

# Frontend Library Selection

Choose the smallest maintained dependency that fits the actual project and task.

## Workflow

1. Identify the capability the user needs, the framework, platform, bundle/performance constraints, accessibility needs, and whether the project already has an equivalent.
2. Inspect the manifest, lockfile, component library, and existing conventions before recommending a change.
3. Read `references/selection-map.md` for the focused shortlist. For an animation-library request, also read `references/animation-library-choice.md`.
4. Recommend one primary option with its reason, integration boundary, and compatibility risk. Mention an existing equivalent before proposing churn.
5. Verify the selected package's official documentation and current maintenance status before installation or implementation. The shortlist is a starting point, not proof that a version or API remains current.
6. Install or wire it only if the user requested implementation. Otherwise, keep the result advisory.

## Rules

- Do not hand-roll an accessibility-sensitive primitive, drag system, virtualizer, or OTP input when a maintained project-compatible library is appropriate.
- Do not replace a working equivalent dependency unless the user asks or there is an evidenced technical need.
- Do not recommend a library outside the shortlist without saying why the shortlist does not fit.
- Do not install dependencies merely because a capability is fashionable.
- For broad UX or visual direction, use `$frontend-ui-and-ux-design`; for motion judgment, use `$web-and-app-animation`.
