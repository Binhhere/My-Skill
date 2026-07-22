---
name: test-first-development
description: "Implement a feature or bug fix one observable behavior at a time with test-first red-green-refactor cycles. Use when the user asks for TDD, test-first development, red-green-refactor, a durable regression test, or integration tests that should survive refactoring."
---

# Test-First Development

Use one vertical behavior slice at a time: one failing test, the smallest implementation that makes it pass, then a small refactor. Do not write a batch of imagined tests before learning from the first one.

## Before the first test

Inspect the project’s test setup, existing conventions, relevant public interface, and the behavior the user actually needs. If the behavior is not clear enough to name an observable outcome, clarify or use `$feature-planning-docs` first.

## Red-green-refactor loop

For each behavior:

1. Write the smallest test that demonstrates one externally observable outcome at the appropriate seam.
2. Run it and verify that it fails for the expected reason.
3. Write only the code needed to make that test pass.
4. Run the focused test again.
5. Refactor only while the test remains green: remove duplication, deepen a pass-through module, simplify the interface, or move behavior to where the relevant data lives.
6. Repeat for the next behavior.

## Test rules

- Test through public behavior, not private implementation details.
- Use the narrowest test level that can prove the real behavior; use integration tests when the failure crosses a real boundary.
- Name the behavior and arrange data in the project’s domain language.
- Keep test setup small. When setup dominates, improve the seam or test helper instead of duplicating scaffolding.
- Do not mock behavior that the test needs to verify. Use a fake or adapter only where the real dependency would make the test slow, nondeterministic, or unavailable.
- A test that never failed has not proved it can catch the target behavior.

## Completion

Run the focused tests and the smallest relevant wider suite. Report the behavior covered, commands run, any intentional gaps, and refactoring that was deferred. For an existing difficult failure, use `$debug-hard-bugs` to obtain a tight red repro before fixing it.
