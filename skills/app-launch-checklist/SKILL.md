---
name: app-launch-checklist
description: Audit, plan, and prepare an application launch across demand capture, waitlists, beta testing, product analytics, feedback intake, lifecycle email, App Store or Play Store presentation, launch landing pages, go/no-go readiness, staged rollout, and post-launch learning. Use when asked whether an app is ready to launch, what must exist before release, how to run a beta or waitlist, how to instrument launch learning, how to prepare store and web launch surfaces, or how to create an evidence-based launch checklist. Do not use for deep paid-acquisition strategy or unrelated implementation work unless explicitly requested.
---

# App Launch Readiness

## Operating stance

Treat launch as an evidence-based product transition, not a ceremonial date or a fixed checklist copied between apps.

- Inspect the repository, product docs, current build, analytics, support paths, and release constraints before recommending work.
- Separate `BLOCKER`, `REQUIRED FOR THIS LAUNCH`, `RECOMMENDED`, and `OPTIONAL` items.
- Prefer the smallest launch system that can produce reliable learning. Do not add tools or services merely because a reference workflow names them.
- Do not block a private beta on public-launch polish that is not needed for the beta goal.
- Do not declare an app ready from feature completion alone. Require evidence that the critical journey works and that user behavior can be observed.
- Do not use a universal retention percentage or arbitrary number of beta days. Define product-specific activation and return behavior.
- Verify current platform policies and listing requirements from official Apple or Google sources before shipping. Do not encode remembered ranking boosts or policy details as facts.

For Pilgrim or Prayer work, use `pilgrim-gated-workflow` as the front door and apply this skill for launch-specific readiness. Pair with `frontend-ui-and-ux-design` for visual execution and landing/store presentation, and with `mobile-subscription-paywalls` for subscription offer and paywall behavior.

## Select a mode

| Situation | Mode | Output |
|---|---|---|
| "What do we need before launch?" | `launch-plan` | Minimal launch system, sequence, owners, evidence, and non-goals |
| "Is the app ready to launch?" | `readiness-audit` | Findings-first readiness report with blockers and evidence gaps |
| "Should we leave beta?" | `beta-go-no-go` | Activation/retention evidence, critical issues, confidence, and decision |
| "Review the App Store page or landing page" | `launch-surface-review` | Store/landing findings, hierarchy, asset gaps, and conversion risks |
| "How should we release it?" | `rollout-plan` | Audience sequence, channels, instrumentation, support, and review windows |

## Core workflow

### 1. Establish the launch target

Identify:

- product and platform;
- launch type: waitlist, private alpha, closed beta, public beta, store release, web release, or major update;
- target users and core promise;
- critical user journey and activation event;
- monetization, policy, privacy, support, and operational constraints;
- what the launch is expected to learn or achieve.

Do not treat every launch stage as a public launch.

### 2. Inspect the current state

Check only evidence that exists:

- working build and critical flows;
- known bugs and release blockers;
- waitlist or audience source;
- analytics events and dashboards;
- feedback and support intake;
- lifecycle or transactional communication;
- store listing and landing page assets;
- billing, privacy, consent, and account deletion where applicable;
- release, rollback, monitoring, and ownership.

State what could not be verified.

### 3. Evaluate the launch system

Read the relevant references:

- Demand capture and beta design: `references/waitlist-and-beta.md`
- Analytics, feedback, and lifecycle communication: `references/instrumentation-feedback-retention.md`
- Store listing and landing page: `references/store-listing-and-landing.md`
- Go/no-go and rollout: `references/readiness-and-rollout.md`

Classify each area as:

- `READY`
- `PARTIAL`
- `MISSING`
- `NOT APPLICABLE`
- `UNVERIFIED`

### 4. Make the smallest useful recommendation

Prioritize work that:

1. prevents user harm, data loss, policy failure, or unrecoverable launch incidents;
2. makes the critical journey reliable;
3. allows behavior and failures to be observed;
4. creates a clear feedback/support path;
5. improves the first impression at the actual acquisition surface;
6. expands launch reach only after the above are adequate.

Avoid speculative launch infrastructure, premature automation, and broad marketing plans that exceed the requested launch stage.

### 5. Produce an evidence-based decision

For a go/no-go assessment, use one of:

- `GO`
- `GO WITH CONDITIONS`
- `HOLD`
- `INSUFFICIENT EVIDENCE`

Name the evidence supporting the decision and the exact conditions required to change it.

## Output contract

For planning or audits, return:

1. **Verified current state**
2. **Launch target and success signal**
3. **Readiness findings**, ordered by severity or dependency
4. **Evidence and source location** for each finding
5. **Smallest next actions**, with owner or system when known
6. **Go/no-go recommendation**
7. **Unknowns and items requiring current platform verification**

Do not return a generic checklist without adapting it to the product and launch stage.

## Guardrails

- Do not mistake waitlist size for validated demand; inspect signup quality and acquisition source.
- Do not treat feature-request upvotes as roadmap authority. Combine them with user value, strategy, behavior, effort, and risk.
- Do not require a public feedback board when a small beta can be served by a simpler channel.
- Do not install analytics without defining the decisions its events must support.
- Do not send lifecycle email without consent, suppression, unsubscribe, deliverability, and privacy considerations appropriate to the product and region.
- Do not misrepresent product behavior in screenshots, copy, testimonials, ratings, pricing, or availability.
- Do not recommend a large launch merely for visibility. Prefer staged rollout when uncertainty or operational risk is high.
- Do not claim launch success without reviewing post-launch behavior, incidents, support, and retention evidence.
