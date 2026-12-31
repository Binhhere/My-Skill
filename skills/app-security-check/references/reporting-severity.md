# Reporting and Severity

Use evidence and exploitability, not category names alone, to assign severity.

## Severity guide

- **Critical**: Direct cross-tenant or broad data access, administrative or billing privilege takeover, exposed high-privilege secret, or an unauthenticated path to material unbounded spend.
- **High**: Practical authorization bypass, premium or quota manipulation, sensitive data exposure, or repeatable expensive abuse requiring a normal account or limited conditions.
- **Medium**: Conditional weakness, missing defense in depth, bounded abuse, or a flaw whose impact depends on another failure.
- **Low**: Hardening issue with limited direct impact, weak observability, or a small information leak.

Lower confidence rather than severity when impact would be severe but evidence is incomplete. State both.

## Finding status

Use one of:

- `verified`: confirmed by code, configuration, or safe reproduction;
- `likely`: strong evidence, but one runtime or provider condition remains unverified;
- `unknown`: relevant surface could not be inspected;
- `not observed`: no issue found in the inspected scope; this is not proof of absence elsewhere.

## Default report structure

### Audit verdict

Give a concise answer to the user's question. State the highest verified severity and whether coverage was complete enough for a meaningful conclusion.

### Scope and coverage

List inspected repository areas, runtime or provider configuration, tests run, and unavailable surfaces.

### Findings

Order by severity, then confidence. For each finding use:

- **ID and title**
- **Severity / status / confidence**
- **Evidence**: exact file and line, policy, route, configuration, or command result
- **Attack path**: realistic steps an attacker or abusive user would take
- **Impact**: data, privilege, service integrity, or cost
- **Minimal remediation**: smallest safe change
- **Verification**: focused regression check

### Unknowns and coverage gaps

Name inaccessible database policies, deployed environment variables, provider quotas, billing controls, or production-only behavior. Explain how to verify each gap.

### Prioritized next actions

Separate:

1. fix now;
2. verify next;
3. optional hardening.

Do not bury critical findings in a long generic checklist. Do not describe an app as secure solely because automated tools or an LLM found no issue.
