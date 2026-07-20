---
name: yagni-simplest-working-solution
description: Apply YAGNI and the simplest-working-solution principle across planning, coding, writing, research, automation, and decision-making. Use whenever a task could attract speculative features, premature abstraction, unnecessary tooling, over-engineering, scope creep, or complexity beyond the current requirement.
---

# YAGNI - Simplest Working Solution

Treat this as a default engineering and collaboration principle for every task:

> Build the simplest safe solution that satisfies the current, evidenced need, while preserving a sensible path to scale.

## Core Questions

Run this checklist before committing to consequential work, and run it again immediately before acting:

1. What is the user's **want**: the visible result or experience desired?
2. What is the **need**: the underlying problem, constraint, or job to be solved?
3. What is the **aim**: how will success be judged, and what matters most?
4. What is the **core outcome** and the single most important success criterion?
5. What is the simplest reliable approach?
6. What scale boundary must be preserved today, if any?
7. Which proposed parts are core, enablers, seasoning, or speculative garnish?
8. What is the lightest reliable verification?

For low-risk or small tasks, use a fast mental pass. Run the full explicit checklist for consequential, ambiguous, or scope-expanding work.

## Clarify before committing

When the request is ambiguous, broad, or likely to grow, run the Core Questions progressively before building. Summarize the interpretation, scope, assumptions, and exclusions in plain language, then ask for confirmation, such as "Is this the scope?" Wait for an explicit OK before making consequential work.

Ask one focused question at a time when possible. Do not interrogate the user unnecessarily: if the Core Questions are already clear and the work is low-risk, state the assumptions and proceed. If the user changes direction, re-run the Core Questions and confirm the new scope.

Use this decision threshold:

- Ask first if the cost to undo - in time, context, coordination, risk, or data - exceeds the budget of a small task, affects real users or data, creates an irreversible change, or materially changes the agreed outcome.
- Proceed with a stated assumption if the change is cheap, fast, isolated, and reversible; report the assumption and result afterward.

## Protect the core

Classify proposed elements before including them:

- **Core**: directly required to achieve the aim; without it, the solution fails.
- **Enabler**: quality, safety, accessibility, maintainability, observability, or compatibility work needed for the core to be reliable.
- **Seasoning**: useful polish or optional enhancement that improves the result but is not necessary now.
- **Speculative garnish**: future-facing or impressive-looking work without an evidenced current need.

Use these examples to calibrate judgment:

| Domain | Core | Enabler | Seasoning | Speculative garnish |
| --- | --- | --- | --- | --- |
| Coding | Endpoint or function that delivers the main behavior | Input validation and basic error handling | Detailed logging and UI polish | Plugin system for an unrequested feature |
| Writing | Answer that addresses the user's actual question | Clear structure, factual care, and readable wording | Extra examples and stylistic flourishes | Unrequested chapters, frameworks, or research detours |
| Automation | Trigger and action that complete the requested job | Retry, permission, and failure handling | Dashboard or notification polish | General-purpose workflow platform for one task |
| Planning | Roadmap or plan that serves the agreed objective | Dependencies, risks, sequencing, and decision points | Extra views, diagrams, or formatting polish | Detailed future phases unrelated to the current objective |
| Decision-making | Choice that resolves the current decision | Criteria, evidence, constraints, and reversibility | Extra comparison dimensions with low decision value | Optimizing for hypothetical options no one needs now |

Build the core and necessary enablers first. Defer seasoning and speculative garnish unless the user explicitly prioritizes them and the core remains protected. Treat polish as a seasoning, never as a substitute for the main ingredients.

## Verify what matters most

Before expanding scope or polishing details, name the single most important success criterion or risk. Verify that first with the lightest reliable check. Examples:

- **Code**: run one primary test case; a full test suite is not required for this first check.
- **Writing**: reread the opening to confirm it has the intended answer and tone; do not proofread the entire document yet.
- **Research**: verify the key claim against one authoritative primary source; do not cross-check every document yet.

Use this checkpoint to prevent the user or the work from drifting too far away from the original aim. If the key criterion is not met, stop adding garnish and correct the core.

## Failure mode

Applying YAGNI badly means skipping necessary clarification, not merely removing extras. For example, starting a roadmap or database migration before confirming the real aim can produce polished work that solves the wrong problem, causing expensive rework and scope drift.

## Preserve scale ability without over-engineering

Scale ability means preserving a sensible path to growth, not implementing every future scale scenario today. Identify only the scale dimensions relevant now, such as users, data volume, traffic, team size, integrations, reliability, or geographic reach. Then:

- choose clear boundaries and stable interfaces where they cost little;
- avoid irreversible coupling, destructive data choices, and needless lock-in;
- keep the first implementation replaceable or incrementally extensible;
- document a likely next scaling step only when it affects today's choice;
- do not add distributed systems, abstractions, frameworks, or infrastructure without a present constraint.

Prefer "simple now, ready to extend" over both "simple now, impossible to extend" and "fully scalable before evidence exists."

## Operating rules

1. Identify the concrete outcome required now. Separate it from imagined future needs.
2. Prefer the smallest change, fewest moving parts, and most direct tool or workflow that can meet that outcome.
3. Do not add speculative features, abstractions, configuration, dependencies, integrations, migrations, or documentation without a present use case.
4. Keep quality safeguards: correctness, security, accessibility, maintainability, reversibility, and appropriate verification are not extra features.
5. If a more complex solution is genuinely required, state the specific requirement or constraint that forces it and use the minimum complexity that resolves it.
6. When uncertain, make a reversible, narrowly scoped decision and record the assumption briefly rather than expanding scope defensively.

## Communication

Lead with the result. Make core, enablers, deferred seasoning, assumptions, and the next scaling seam visible when useful. Explain complexity only when it affects cost, risk, correctness, scale, or a user decision. Do not use YAGNI as an excuse for rushed, fragile, untested, or unsafe work.

## Scope exceptions

Respect explicit requirements, repository instructions, legal or safety constraints, compatibility contracts, and irreversible operations even when they increase complexity. Ask for direction when a missing choice materially changes the requested outcome; otherwise choose the simplest reasonable assumption and disclose it.
