---
name: frontend-design-review-and-checks
description: "Direct high-stakes frontend design work from discovery and visual direction through implementation, critique, quality verification, design-system documentation, responsive adaptation, and production hardening. Use when a web or app interface needs more than ordinary UX guidance: a disciplined design direction, rigorous critique, anti-pattern scan, durable PRODUCT.md/DESIGN.md context, or a final evidence-based craft pass. Complements frontend-ui-and-ux-design; use web-and-app-animation for substantial motion and frontend-package-chooser only for explicit dependency choices."
---

# Interface Craft

Use this for the design-work operating system: establish what is true, decide the intended experience, make only the scoped change, and verify the rendered result with evidence. It is a Codex-native fusion of the installed device-aware UX and motion skills with `pbakaus/impeccable`'s design-direction, critique, and detector workflow.

`<skill-dir>` below means this skill's absolute folder: `C:\Users\PC\.codex\skills\frontend-design-review-and-checks`. Run its scripts with the active project as the working directory. They write only project-local `PRODUCT.md`, `DESIGN.md`, and `.impeccable/` artifacts when their specific command calls for it.

## Route the work deliberately

| Need | Owner | Read before acting |
| --- | --- | --- |
| New surface, redesign, or deep visual direction | Interface Craft | `reference/new-work.md`, then `reference/craft-floor.md` immediately before UI edits |
| Define a feature before implementation | Interface Craft | `reference/shape.md`; stop after the confirmed brief |
| Broad product UI, responsive/device decisions, IA, states, or accessibility | Frontend UX Design | Invoke `$frontend-ui-and-ux-design` first; return here for direction contracts, documentation, or craft verification |
| Motion, gestures, or a motion audit | Animation Design Engineering | Invoke `$web-and-app-animation`; `reference/animate.md` is only the local design-intent bridge |
| Explicit UI-library/dependency choice | Frontend Library Selection | Invoke `$frontend-package-chooser` |
| Rigorous design review | Interface Craft | `reference/critique.md`, then a narrow detector run |
| Technical UI audit / final refinement | Interface Craft | `reference/audit.md` or `reference/polish.md` |
| Extract or document a durable system | Interface Craft | `reference/document.md` or `reference/extract.md` |
| Copy, onboarding, responsive adaptation, type, color, layout, performance, or resilience | Interface Craft plus specialist route as needed | matching `reference/*.md` playbook |

This skill is intentionally a companion, not a replacement: `$frontend-ui-and-ux-design` remains the source of truth for desktop, handheld, and adaptive behavior. Its device classification must be included in every substantial Interface Craft plan and review.

## Core workflow

1. Inspect the target, existing visual truth (tokens, theme, components, CSS, assets), project instructions, and device context. Do not treat missing documentation as permission to redesign.
2. Decide whether the request is an extension, refinement, whole new surface, or replacement world. Preserve explicit brand, product facts, behavior, accessibility, and scope boundaries.
3. For an open new or replacement surface, follow `reference/new-work.md`: establish the visitor mode (`Persuade`, `Operate`, `Read`, or `Experience`), product-specific proof, visual direction, and a short direction contract before code. Do not invent commercial or factual claims.
4. For substantial work, create or update `PRODUCT.md` and `DESIGN.md` only through the relevant `init`, `document`, or `extract` playbook. These are durable project artifacts, not boilerplate to manufacture on a narrow fix.
5. Read `reference/craft-floor.md` immediately before editing UI. Its checks are defaults, never absolute bans: an explicit brief or well-grounded design system can justify an exception.
6. Implement the smallest coherent change that fulfills the confirmed direction. Keep working behavior, semantics, keyboard paths, reduced motion, real content ranges, localization, and narrow scope intact.
7. Verify in the rendered interface where possible, at relevant desktop and handheld sizes. Run the bundled detector narrowly after UI edits; treat findings as evidence to evaluate, not taste laws. Explain intentional exceptions rather than blindly suppressing them.

## Detector and automation boundaries

The copied Apache-2.0 detector is functional and self-contained. Run it from the project root only on relevant files or directories:

```powershell
node "<skill-dir>\scripts\detect.mjs" --json src\components\Checkout.tsx
node "<skill-dir>\scripts\detect.mjs" --json --scope type,layout src\
```

- A detector finding is a prompt to inspect the rendered result and the project's visual authority. It is not an automatic rewrite mandate.
- Do not scan a whole large repository by default. Start with the changed surface; expand only when evidence requires it.
- Never install or enable the source package's Codex hooks as a side effect. Hooks, live-browser iteration, project config changes, and persistent detector ignores are opt-in project operations and require an explicit user request. If requested, read `reference/hooks.md` or `reference/live.md` first and explain exactly what project files and processes will change.
- Do not start a development server or browser session merely to satisfy a checklist. Use the active project's normal command and stop any server started solely for this task unless the user asks to keep it.

## Critique contract

For a critique, keep human design judgment independent from mechanical scan results until both are complete. When the current session exposes no sub-agent capability, say that the critique is single-context rather than pretending it was independently assessed. Report: target/device classification, design specificity, strengths, priority issues with evidence, states/accessibility/device risks, detector findings and false positives, and the smallest next plan.

## Direction guardrails

- The brief, real product truth, and established identity outrank generic anti-pattern lists.
- Refinement preserves; redesign replaces the old visual world while retaining product truth and required behavior. Never drift halfway between them.
- A distinctive result must arise from the product's mechanism, audience, evidence, and actual materials, not a fashionable default, generic cards, fake metrics, or decorative effects compensating for missing content.
- Use image generation only when raster-native visual material will materially improve the committed concept. Keep interface text, controls, semantics, and states in code.
- End with evidence, not a bare "looks good": rendered checks, representative widths, changed states, and any detector finding deliberately accepted.

## Attribution

This skill contains adapted Apache-2.0 material from [pbakaus/impeccable](https://github.com/pbakaus/impeccable), including its detector and detailed command playbooks. See `LICENSE`. The adaptation removes automatic provider-hook installation, makes the detector advisory, and routes device UX, motion, and dependency choices to the stronger installed specialist skills.
