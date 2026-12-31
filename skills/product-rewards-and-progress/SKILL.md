---
name: product-rewards-and-progress
description: Design, critique, and experiment with gamification in non-game digital products, including streaks, points, badges, leaderboards, progress loops, challenges, social competition, variable rewards, mastery feedback, and completion systems. Use for mobile or web product mechanics intended to improve real user behavior, retention, learning, health, productivity, or community participation. Do not use for core video-game design. Pair with frontend-ui-and-ux-design for interface implementation and mobile-subscription-paywalls when monetization is the primary task.
---

# Product Gamification Design

Design motivational systems around meaningful behavior and user progress, not decorative scoreboards or engagement theater.

## Operating principles

- Start with the real behavior or outcome the product should improve.
- Build the game before the scoreboard. Points, badges, and leaderboards are feedback layers, not substitutes for a satisfying activity loop.
- Prefer mechanics that strengthen competence, autonomy, relatedness, completion, or useful social support.
- Optimize for real-world outcomes and durable value, not time-in-app alone.
- Use the smallest coherent mechanic set. More mechanics can increase cognitive load and displace the core task.
- Treat every pattern as a hypothesis. Do not transfer a successful mechanic blindly between products or audiences.
- Preserve user agency. Avoid coercive streaks, fake urgency, shame, manipulative loss framing, or hidden randomized odds.

## Workflow

1. Define the target behavior, user benefit, product benefit, audience, context, and harm constraints.
2. Establish the baseline: current behavior, frequency, quality, retention, and failure mode.
3. Identify the motivational gap:
   - unclear progress;
   - weak sense of competence;
   - task too large or abstract;
   - social isolation;
   - competition feels unwinnable;
   - no anticipation or meaningful feedback;
   - overload from too many mechanics.
4. Read `references/mechanics-and-patterns.md` and select one primary motivational engine.
5. Design the complete loop: trigger, action, feedback, progress, recovery, and exit.
6. Define agency and safety controls before polish.
7. Read `references/experimentation-and-metrics.md`; specify the experiment, metrics, guardrails, and decision rule.
8. Read `references/ethics-and-safety.md` when the feature includes streaks, minors, randomized rewards, competition, spending, health, education, or vulnerable users.
9. Pair with `frontend-ui-and-ux-design` for detailed screens, motion, accessibility, and mobile interaction.
10. Ship only after checking whether the mechanic improves the actual activity rather than merely increasing app management.

## Mechanic selection rules

- Use **completion drive** when the task has a meaningful finite unit and progress can be represented honestly.
- Use **competence feedback** when users can improve at the underlying skill or behavior.
- Use **local or cohort competition** when competition is appropriate and can remain relevant and plausibly winnable.
- Use **social acknowledgement** to reinforce genuine effort, not popularity alone.
- Use **streaks** only when continuity matters, users control the goal, and recovery prevents one miss from erasing identity or progress.
- Use **variable rewards** cautiously for non-purchased, transparent, low-risk rewards. Do not turn product engagement into gambling-like pressure.
- Use **points, badges, and leaderboards** only when each represents meaningful behavior or mastery and changes a useful decision.

## Output contract

For a design or review, provide:

1. **Target behavior and user value**.
2. **Current failure mode**.
3. **Chosen motivational engine** and why it fits.
4. **Core loop** — trigger, action, feedback, progress, recovery, exit.
5. **Mechanics included and intentionally excluded**.
6. **Agency, accessibility, and harm guardrails**.
7. **Experiment plan and metrics**.
8. **UI handoff notes** for `frontend-ui-and-ux-design` when needed.

When auditing an existing system, distinguish useful motivation from badge theater, obligation, cognitive overload, or metric gaming.

## Boundaries

- Do not gamify a project whose product principles explicitly require a non-gamified tone unless the user changes that constraint.
- Do not recommend mechanics solely because another app uses them.
- Do not present historical case-study numbers as universal benchmarks.
- Verify current platform rules, laws, and age-related requirements before shipping regulated or potentially addictive mechanics.
