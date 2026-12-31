# Instrumentation, Feedback, and Retention

Use this reference to ensure a launch can produce actionable learning rather than only downloads or signups.

## Product analytics

Instrument the smallest event set that answers launch decisions.

At minimum, define where applicable:

- acquisition or invitation source;
- signup or account creation;
- onboarding completion;
- activation event;
- core action completion;
- critical error or failed workflow;
- return or repeat-value event;
- upgrade, purchase, trial, or cancellation event;
- account deletion or opt-out where relevant.

For each event, document:

- exact trigger;
- required properties;
- user or anonymous identity behavior;
- expected volume;
- decision the event supports;
- privacy and retention constraints.

Validate events in the real build before launch. An installed SDK is not evidence that analytics is usable.

## Activation and retention

Define activation as the earliest observable moment when the user receives meaningful product value, not merely signup or screen view.

Choose a return window based on the natural product cadence. A daily habit app, monthly finance tool, and one-time utility should not share the same retention threshold.

Review cohorts and paths rather than only aggregate counts. Look for:

- where users abandon the critical journey;
- whether activated users return;
- whether return behavior depends on manual support;
- whether acquisition sources differ in quality;
- whether crashes, latency, paywalls, permissions, or unclear UX explain churn.

## Feedback intake

Provide at least one obvious feedback/support path appropriate to the launch stage.

Options include:

- direct founder or support email;
- in-app feedback form;
- structured beta survey;
- support chat;
- public or private feature-request board;
- scheduled interviews.

Use a voting board when the audience is large enough for aggregation and users benefit from seeing existing requests. Use a simpler channel for small or sensitive betas.

Triage requests by:

- user problem and desired outcome;
- frequency and affected segment;
- strategic fit;
- behavioral evidence;
- severity or blocking impact;
- effort, dependencies, and risk.

Do not let vote count alone determine the roadmap. Merge duplicates and separate requests from underlying problems.

## Lifecycle communication

Separate:

- transactional messages required to operate the account;
- onboarding and product education;
- inactivity or feedback requests;
- release and launch announcements;
- marketing campaigns.

Add lifecycle automation only when there is a defined trigger, user value, and measurement plan. Useful early sequences may include:

- welcome and next-step guidance;
- reminder after incomplete activation;
- education about a relevant but undiscovered capability;
- feedback request after inactivity or failure;
- launch notification for consented waitlist users.

Guard against over-messaging. Define eligibility, timing, suppression, frequency, unsubscribe behavior, and failure handling. Prefer a minimal reliable sequence over a complex automation graph created before real user behavior exists.
