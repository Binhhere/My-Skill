---
name: web-and-app-animation
description: "Design, implement, audit, plan, or review high-craft web and app motion: transitions, springs, gestures, drag/swipe/sheets, popovers, toasts, layout changes, reduced motion, motion performance, and fluid Apple-style interactions. Use when asked to build or improve interface animation, find worthwhile motion opportunities, audit a codebase's motion, write execution plans, or review motion code. Choose the appropriate mode and keep motion purposeful, frequency-aware, interruptible, accessible, and performant."
---

# Animation Design Engineering

Treat motion as interaction behavior, not decoration. Build the smallest motion system that makes the interface clearer, more responsive, and more physically coherent.

## Select a mode

| User need | Mode | Read |
| --- | --- | --- |
| Build or improve a specific interaction | Build | `references/standards.md`; read `fluid-gestures.md` for drag, swipe, sheet, or Apple-like work |
| Ask what should animate | Opportunity finding | `references/audit-and-planning.md` |
| Audit a codebase and plan improvements | Audit and planning | `references/audit-and-planning.md` and `standards.md` |
| Review a motion diff or implementation | Review | `standards.md` and the review format below |
| Need fluid physical gesture behavior | Fluid gestures | `fluid-gestures.md` and `standards.md` |

Use `$animation-name-finder` only when the user needs a term rather than a design or engineering decision.

## Core decision gate

Before proposing or implementing motion, answer in order:

1. **Frequency**: how often will users see it? Keyboard and 100+-times-per-day actions get no animation. Frequent actions get only near-imperceptible feedback. Occasional surfaces may use standard transition. Rare or explanatory moments may use restrained delight.
2. **Purpose**: name feedback, spatial consistency, state indication, preventing a jarring change, explanation, or rare delight. If no purpose applies, remove the motion.
3. **Approach**: use CSS transitions or `@starting-style` for simple predetermined state changes; use springs for dynamic, gesture-driven, or interruptible movement; use WAAPI when programmatic control needs compositor-friendly execution.
4. **Accessibility and performance**: define reduced-motion behavior, hover/pointer gating, and an implementation that avoids unnecessary layout/paint work before coding.

## Build mode

1. Inspect the stack, existing motion library, tokens, primitives, target devices, and product personality.
2. Extend existing curves, durations, and component conventions. Do not invent a parallel motion system.
3. Read the relevant standards. Use fluid-gesture guidance for direct manipulation or material/translucency work.
4. Implement one purposeful interaction at a time. Preserve usable static, keyboard, and reduced-motion paths.
5. Test the actual interaction repeatedly, in slow motion, with reduced motion enabled, and on real touch hardware for gestures.

### Build rules

- Give pressable controls immediate pointer-down feedback when appropriate.
- Use trigger-aware origins for popovers, menus, and tooltips; centered modals are the exception.
- Start surfaces from a visible scale plus opacity, never from `scale(0)`.
- Prefer interruptible transitions or springs for rapidly reversible UI.
- Animate `transform` and `opacity` by default. Do not use `transition: all`.
- Do not add decorative motion to dense, frequent, keyboard-driven, or safety-critical UI.
- Use motion that matches the product: crisp and brief for operational tools, more expressive only where the surface and frequency support it.

## Opportunity-finding mode

Remain read-only. Recon the product, its motion conventions, its frequency map, and all existing motion before suggesting anything. Sweep for feedback gaps, teleporting state, missing spatial stories, group entrances, gesture seams, and rare delight moments.

Pass each candidate through the core decision gate. Report at most seven high-conviction opportunities, then list two to five rejected candidates and why they failed. Include `file:line`, purpose, frequency, exact proposed properties/timing, reduced-motion behavior, and hover gating where relevant. A result of "nothing should animate" is valid.

## Audit and planning mode

Remain read-only unless the user separately asks for implementation. First map the framework, libraries, tokens, component primitives, motion locations, product personality, and frequency of each surface.

Audit the categories in `references/audit-and-planning.md`: purpose/frequency, easing/duration, physicality/origin, interruptibility, performance, accessibility, cohesion/tokens, and missed opportunities. Re-read every cited line before reporting it. Respect documented tradeoffs.

Present findings ordered by leverage. Then stop for selection unless the user explicitly requested plans or a noninteractive outcome. For selected findings, write one self-contained plan per change in the project's `plans/` or `animation-plans/` directory. Include exact current snippets, target values, repo conventions, scope boundaries, commands, and a visual feel-check.

## Review mode

Review only motion-related changes. Default to flagging, but cite evidence and respect documented intentional tradeoffs.

Return:

| Before | After | Why |
| --- | --- | --- |
| `transition: all 300ms` | Specify `transform` and `opacity` with an appropriate curve and duration | Unbounded transitions can animate costly or unintended properties |

Then give a verdict ordered by impact: feel-breaking regressions, unnecessary motion, performance, interruptibility/timing, physicality/cohesion, and accessibility. Explicitly say **Block** when a high-frequency/keyboard action animates, a UI transition uses `ease-in` or `scale(0)`, or an avoidable layout-heavy animation is present; otherwise say **Approve** when no material motion problems remain.

## Verification

Always verify the relevant combination:

- repeat rapid toggles, close/reopen, and interruption;
- inspect origin, enter/exit paths, and coordinated opacity/transform in slow motion or DevTools;
- test hover behavior on touch and pointer-capable devices;
- test reduced motion without removing essential feedback;
- profile or inspect busy-page performance when motion is continuous or gesture-driven;
- test drag, swipe, sheet, and drawer behavior on real hardware when possible.
