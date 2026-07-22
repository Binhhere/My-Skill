---
name: animation-name-finder
description: Name a web or app animation, motion effect, interaction, easing, or performance concept from a user's vague description. Use when the user asks what an effect is called, needs the right term to discuss it with a designer or prompt an agent, or wants close animation terms disambiguated. Do not use to design, audit, or implement motion; use web-and-app-animation for that.
---

# Animation Vocabulary

Translate what the user sees or feels into the most precise useful term.

## Workflow

1. Read for visual behavior and intent, not the user's wording alone.
2. Find the best match in `references/glossary.md`.
3. Lead with one term and a one-sentence explanation.
4. Add at most two close alternatives only when the distinction affects the user's next decision.
5. If no exact term exists, state the closest accepted term and describe the combination plainly. Do not invent jargon.

## Response format

Use this form:

`**Term** - concise definition tied to the described effect.`

When needed:

`Close alternative: **Other term** - why it differs.`

Keep naming answers short. A user asking for a word does not need an implementation plan.

## Boundaries

- Do not prescribe a library, timing value, or implementation unless the user asks after naming the effect.
- Do not treat a visual effect as appropriate merely because it has a name.
- Route design, implementation, opportunity-finding, audits, and reviews to `$web-and-app-animation`.
