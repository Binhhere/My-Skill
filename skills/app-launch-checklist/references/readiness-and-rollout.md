# Readiness and Rollout

Use this reference to make a launch decision and choose the release sequence.

## Readiness gates

Adapt the gates to the launch stage.

### Product and reliability

- The critical user journey works in the release build.
- No known critical issue causes user harm, data loss, broken payment, security exposure, or unrecoverable account state.
- Important empty, loading, error, offline, and recovery states are handled.
- Required migrations, configuration, secrets, and environment values are verified.

### Learning and operations

- Activation and critical failures can be observed.
- Feedback and support have an owner and response path.
- Logs, crash reporting, or monitoring exist at a level appropriate to the risk.
- Rollback, feature-disable, or incident response is understood where needed.
- Cost and usage risks have appropriate controls.

### Trust and compliance

- Privacy, consent, data handling, permissions, and account lifecycle are reviewed.
- Billing, trials, restore, cancellation, and entitlement behavior are tested when applicable.
- Store and public claims match the actual product.
- Current platform requirements have been verified.

### Acquisition surfaces

- The destination users will see is complete enough to establish credibility and explain the product.
- Links, attribution, download/signup CTAs, and email delivery are tested.
- Waitlist users have a clear, consent-respecting launch communication path.

## Go/no-go logic

Use `GO` when the critical journey is reliable, material risks are controlled, launch learning can be measured, and the chosen audience matches current confidence.

Use `GO WITH CONDITIONS` when remaining issues are bounded, observable, reversible, and have explicit owners or rollout limits.

Use `HOLD` when a known issue threatens safety, data, security, billing, policy approval, the core promise, or the team's ability to respond.

Use `INSUFFICIENT EVIDENCE` when the build or required systems cannot be inspected, analytics are unverified, or beta behavior does not yet answer the launch question.

Do not convert a low-confidence product into a `GO` solely because a deadline exists. Reduce the audience or launch stage when that is the smallest safe option.

## Rollout sequence

Choose channels and sequence based on product, audience, and operational capacity. Options include:

- internal or invited users;
- a small waitlist cohort;
- the full consented waitlist;
- owned social and newsletter audiences;
- partners, creators, or customer advocates;
- relevant communities and forums;
- store featuring or editorial opportunities;
- launch platforms such as Product Hunt when audience fit exists;
- paid acquisition after the funnel and economics can be observed.

Do not use every channel by default. Prepare source tracking and a support plan for the expected volume.

## Launch communication

For each channel, define:

- audience;
- message and promise;
- CTA and destination;
- timing and owner;
- tracking method;
- expected volume;
- response/support capacity;
- follow-up or suppression rules.

Avoid coordinated spam, irrelevant community posts, fabricated social proof, and requests that violate community or platform rules.

## Post-launch review

Set review windows based on risk and product cadence. Early reviews commonly inspect:

- availability, crashes, errors, and performance;
- signup and activation funnel;
- billing and entitlement failures;
- support volume and repeated confusion;
- acquisition quality by source;
- repeat use and retention when enough time has elapsed;
- unexpected costs or abuse;
- store reviews and policy communication.

Separate urgent fixes from product learning. Do not rewrite the roadmap from the first few loud responses. Record what was learned, what changed, and the next launch hypothesis.
