# Gstack Patterns Adapted For Pilgrim

Reviewed source: `garrytan/gstack` main at commit `11de390be1be6849eb9a15f91ff4922dd16c589a` (`v1.58.5.0`, 2026-06-25).

## What To Keep

1. `office-hours` -> `scope-brief`
   - Strong for early ambiguity.
   - Keep the idea of forcing clarity, alternatives, and a concrete next assignment.
   - For Pilgrim, soften the startup-investor tone and keep religious/product constraints visible.

2. `spec` -> `mini-spec`
   - Strong for converting vague intent into executable work.
   - Keep verified current state, explicit boundaries, acceptance criteria, and test/evidence plan.
   - Do not ask questions that can be answered by reading local docs or code.

3. `review` -> `review-gate`
   - Strong for catching scope drift, regressions, and unsupported claims.
   - Lead with findings and evidence. Separate fix-now issues from approval-needed issues.

4. `qa` -> `qa-evidence`
   - Strong for visual/manual verification and screenshots.
   - Adapt to Flutter, local browser checks, Blender render previews, and verification notes.

5. `ship` -> `ship-gate`
   - Strong for final freshness checks before commit/push.
   - For Pilgrim, combine with AGENTS.md: status, format/analyze/tests when relevant, scoped staging, commit, push.

## What Not To Import

- Do not install the whole gstack role/skill set for Pilgrim.
- Do not use startup/CEO language as Pilgrim product doctrine.
- Do not add telemetry, checkpoint routing, or large multi-agent ceremony unless the user asks.
- Do not let workflow automation override Pilgrim stop conditions.

## Pilgrim-Specific Adaptation

The useful pattern is not "more agents"; it is a small gate before work:

`scope-brief -> mini-spec -> build/art pass -> review-gate -> qa-evidence -> ship-gate`

Use the gate only as much as the task needs. Tiny edits can go straight to `ship-gate`; ambiguous art or product work should start with `scope-brief` or `mini-spec`.
