---
name: pilgrim-gated-workflow
description: "Use for Pilgrim/Prayer tasks that need a lightweight gated workflow before or after execution: shaping vague ideas, writing mini-specs, routing roles, reviewing scope drift, gathering QA evidence, or preparing safe ship gates for docs, Flutter, Supabase, launch, and Blender asset work."
---

# Pilgrim Gated Workflow

## Overview

Use this as the front door for Pilgrim work when the task could drift, needs role routing, or should not be called done without evidence. It adapts the useful `gstack` workflow patterns into a small Pilgrim-specific loop; it is not a full gstack install.

## Required First Reads

When the current workspace is `Prayer` or the user mentions Pilgrim, read these before making recommendations or edits:

- `AGENTS.md`
- `docs/decisions/DECISIONS.md`
- `docs/technical/IMPLEMENTATION_WAVES.md`
- `docs/agents/ROLE_CHEATSHEET.md`
- Any files directly named by the user or affected by the task

For Blender character or environment work, also use the matching Pilgrim Blender skill before execution:

- `pilgrim-blender-character-artist`
- `pilgrim-environment-prop-artist`

## Mode Selection

Pick one mode explicitly at the start of the response or work session.

| User situation | Mode | Expected output |
|---|---|---|
| "I have an idea / should we do this?" | `scope-brief` | Premise check, 1-3 questions only if needed, alternatives, recommendation, non-goals, next assignment. No implementation unless asked. |
| "Turn this into a concrete prompt/spec" | `mini-spec` | Verified current state, goal, in-scope files, out-of-scope items, role routing, acceptance criteria, evidence plan. |
| "Check this before/after implementation" | `review-gate` | Findings first, scope drift check, risks, missing tests/evidence, fix-now items versus ask-user items. |
| "Does it work?" | `qa-evidence` | Commands, screenshots, render previews, logs, failures, and evidence-backed status. |
| "Ready to commit/push/ship" | `ship-gate` | Git status, scoped diff review, validation, scoped staging only, commit/push only when safe. |

## Core Loop

1. State the selected mode.
2. Read the required source-of-truth files.
3. Write a short "Verified Current State" based only on repo files, commands, or current artifacts.
4. State "Out of Scope / Stop Conditions" before implementation when scope risk exists.
5. Route to the smallest useful role set from `ROLE_CHEATSHEET.md`.
6. Define acceptance criteria and the evidence needed to call the task done.
7. Execute only if the user asked for execution and no stop condition is hit.
8. Verify with the narrowest meaningful checks.
9. End with status, changed files, validation, and any remaining blockers.

## Pilgrim Guardrails

Respect these as hard gates:

- Launch v1 is Solo Journey MVP only.
- Start route is `Assisi to Rome - The Road of St. Francis, 1209`.
- Prayer conversion stays `1 minute = 0.4 km`.
- Premium must not make prayer progress faster.
- Do not request GPS permission; profile/localization location is manual.
- UI tone stays calm, respectful, and non-gamified.
- Do not change product scope, database schema beyond the current wave, folder architecture, religious wording, prayer conversion, premium rules, or privacy/legal behavior without explicit user approval.

For Blender work:

- Keep base assets clean and modular.
- Do not overwrite accepted `.blend` files without backup.
- Avoid destructive base mesh changes unless explicitly approved.
- Save preview renders and verification notes for accepted passes.

For dirty git worktrees:

- Never use `git add .`.
- Stage only files in scope.
- Leave unrelated user changes untouched.

## Mode Details

### `scope-brief`

Use when the user is still deciding what to build. Ask no more than three questions, and only when the answer cannot be discovered locally. Return:

- Problem / opportunity
- Constraints from Pilgrim docs
- 2-3 viable options
- Recommended next move
- Explicit non-goals
- A concrete next assignment for Codex

### `mini-spec`

Use before implementation or an art pass. Return:

- Verified current state
- Goal
- Files/assets likely in scope
- Out of scope
- Role routing
- Acceptance criteria
- Verification plan
- Step order

### `review-gate`

Use before merging, after a diff, or when the user asks "is this okay?". Lead with findings, not summary. Check:

- Scope drift against AGENTS and decisions
- Broken behavior or missing acceptance criteria
- Missing tests, screenshots, previews, or notes
- Risky edits to sacred wording, privacy, schema, premium, or route scope
- Whether the fix can be made immediately or needs user approval

### `qa-evidence`

Use when proof matters. Evidence may include:

- `dart format`, `flutter analyze`, `flutter test`, targeted tests, or markdown checks
- Browser screenshots and console logs for web views
- Blender preview renders, script output, and verification notes
- Store/listing screenshots or policy checklist evidence

Do not claim success without naming the evidence.

### `ship-gate`

Use at the end of a scoped task. Required checks:

- `git status`
- Review only scoped diffs
- Run the narrowest meaningful validation
- Stage only files in scope
- Commit and push only when safe for the current working tree
- If validation cannot run, say why and leave a clear handoff

## Reference

If the task is about comparing or reusing `gstack` ideas, read `references/gstack-patterns.md`.
