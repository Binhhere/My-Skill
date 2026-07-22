---
name: debug-hard-bugs
description: "Diagnose a hard, intermittent, cross-file, or performance bug through a tight reproducible feedback loop, ranked hypotheses, targeted probes, and a regression test. Use when a bug resists a first look, fails intermittently, regressed between known states, is slow, throws, or produces wrong output."
---

# Debug Hard Bugs

Do not form a code-reading theory first. First build one fast, agent-runnable check that can fail on the exact user-visible symptom.

## 1. Establish the loop

Inspect the relevant code, current failure evidence, and existing tests. Build the narrowest viable loop in this order:

1. focused unit, integration, or end-to-end test;
2. CLI or HTTP request with a fixture and precise assertion;
3. replay of a captured request, trace, log, or event;
4. minimal harness around the affected code path;
5. repeated/property/fuzz loop for intermittent failures;
6. old-versus-new comparison or `git bisect` harness for a regression.

The loop is ready only when it has been run and is:

- specific to the reported symptom, not merely “does not crash”;
- repeatable enough to make progress;
- fast enough to run frequently;
- unattended, unless a user action is truly unavoidable.

If no safe loop can be built, state what was tried and request the smallest missing artifact, access, or explicit permission for temporary instrumentation. Do not guess a fix.

## 2. Reproduce and minimise

Run the loop until it demonstrates the actual failure. Remove inputs, state, configuration, and steps one at a time until every remaining part is needed. Preserve the original scenario as the final verification path.

## 3. Test hypotheses deliberately

Write three to five ranked, falsifiable hypotheses. For each, state what observation would support or rule it out. Use a debugger or one targeted probe per hypothesis; do not add broad logging.

Tag temporary logs/probes uniquely, keep production mutation out of scope unless explicitly authorized, and measure a performance problem before attempting a performance fix.

## 4. Fix at the right seam

Turn the minimised repro into a regression test through the public interface or real integration seam that allowed the bug. If there is no adequate seam, report that as an architectural finding instead of writing a misleading test.

Implement the smallest fix, run the regression test, then re-run the original loop.

## 5. Finish cleanly

Before declaring success:

- the original symptom no longer reproduces;
- the regression test passes, or the missing seam is documented;
- temporary probes, logs, and harnesses are removed or intentionally retained;
- the cause, fix, and remaining uncertainty are stated clearly.

For a structural cause involving tangled callers, pass-through layers, or no viable test seam, use `$code-map-and-change-review` for evidence-backed refactor planning. For a straightforward test-first implementation, use `$test-first-development`.
