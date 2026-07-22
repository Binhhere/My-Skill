---
name: flutter
description: Build, implement, choose, or review Flutter UI transitions and Material motion. Use when a Flutter app needs a card-to-detail transition, screen navigation motion, dialog/menu/modal transition, animated in-place content swap, or a decision about the official Flutter `animations` package. This skill will grow only from reviewed Flutter sources.
---

# Flutter

Use the smallest Flutter primitive that makes the relationship between states clear. Do not add motion merely because a package exists.

## Current route: UI transitions and Material motion

Read `references/navigation-and-motion.md` before changing Flutter transition code or adding the official `animations` package.

1. Inspect `pubspec.yaml`, Flutter/Dart constraints, router or Navigator ownership, existing `PageTransitionsTheme`, and current transition widgets.
2. Identify the relationship between the visible state and its replacement.
3. Choose the matching primitive from the reference. Prefer the projectâ€™s existing primitive when it already expresses the relationship cleanly.
4. Implement one transition, preserving back navigation, state ownership, platform conventions, and static/reduced-motion paths where the app supports them.
5. Verify forward, back, rapid re-entry/interruption, and the target platform. Test the example or app in release/profile mode when motion feel or performance matters.

## Boundaries

- This skill currently covers Flutter UI motion only. Do not claim it covers state management, architecture, build/release, or platform integration until a reviewed source supplies those workflows.
- Use `$web-and-app-animation` for cross-platform motion principles, gesture design, reduced motion, and a wider animation audit. Apply its rules here; this skill owns Flutter implementation choices.
- Do not add `animations` as a global tool or project dependency unless the user asks to implement a transition and the project needs a primitive it lacks.
