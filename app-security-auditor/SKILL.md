---
name: app-security-auditor
description: Audit application repositories and deployed configurations for exploitable authorization failures, broken tenant isolation, unsafe RLS or security rules, user-editable privileged fields, missing server-side rate limits, exposed secrets, direct client calls to sensitive providers, and unbounded cost-abuse paths. Use when asked whether an app is secure, to review security before shipping, investigate abuse or unexpected cloud bills, threat-model AI/Supabase/Firebase/cloud-backed apps, or produce evidence-backed security findings and remediation guidance. Default to audit-only; do not modify code or configuration unless explicitly requested.
---

# App Security Auditor

Audit the real repository and provider configuration, not an imagined architecture. Think like an attacker and a cost abuser while staying within authorized, non-destructive testing boundaries.

## Composition and repository rules

1. Read `AGENTS.md` and relevant project documentation before inspecting or changing anything.
2. Follow repository-specific instructions over this skill when they conflict.
3. For Pilgrim or Prayer work, use `pilgrim-gated-workflow` as the front door and this skill as the specialist security audit.
4. Apply `yagni-simplest-working-solution` to remediation: prefer the smallest safe fix that closes the verified path without speculative redesign.
5. Use `planning-phase-docs` only when the user explicitly requests a formal implementation plan or the remediation genuinely requires coordinated planning.

## Operating rules

- Default to audit-only. Do not edit files, rotate keys, change policies, deploy, or mutate production data unless the user explicitly asks.
- Lead with findings and evidence. Do not replace repository inspection with a generic checklist.
- Separate `verified`, `likely`, and `unknown`. Never claim the app is safe when relevant code or deployed configuration was unavailable.
- Treat frontend code, mobile binaries, client environment variables, request payloads, hidden UI, and CORS as attacker-controlled or observable.
- Verify authorization at the data and backend boundaries, not only in the interface.
- Look for both confidentiality failures and financial abuse paths.
- Redact secrets and personal data from output. Report locations and key identifiers without reproducing sensitive values.
- Prefer current official provider documentation when behavior depends on changing platform defaults, but trust the deployed configuration over assumptions.

## Audit workflow

### 1. Establish scope and current state

Inspect the smallest set of sources needed to understand the app:

- repository instructions and architecture docs;
- authentication and authorization code;
- API routes, server functions, jobs, and webhooks;
- database migrations, schemas, RLS policies, grants, rules, functions, and storage policies;
- client configuration and environment-variable usage;
- AI, payment, email, storage, and other metered service integrations;
- deployment, infrastructure, billing, quota, and monitoring configuration when available.

State what was inspected and what remains inaccessible.

### 2. Map trust boundaries and abuse value

Identify:

- actors: anonymous user, normal user, another tenant, premium user, admin, service account, webhook sender, and compromised client;
- client-controlled values: IDs, roles, prices, plan names, quotas, ownership fields, file paths, model parameters, and callback data;
- privileged state: subscription, role, credits, rate limits, billing status, ownership, moderation state, and admin flags;
- sensitive or expensive operations: AI generation, email, uploads, exports, database scans, storage bandwidth, payment changes, and batch jobs.

Prioritize paths that expose another user's data, grant privilege, reveal secrets, or create unbounded spend.

### 3. Audit the high-risk categories

Read only the references needed for the technologies and attack surface found:

- Data isolation, RLS, security rules, mass assignment, and storage access: `references/data-authorization.md`
- Backend enforcement, rate limits, concurrency, and endpoint abuse: `references/api-abuse-rate-limits.md`
- Secrets, client/server boundaries, third-party calls, webhooks, and least privilege: `references/secrets-trust-boundaries.md`
- Quotas, budgets, kill switches, and metered-service abuse: `references/cost-controls.md`
- Severity calibration and report format: `references/reporting-severity.md`

Do not stop after confirming that a policy is syntactically valid. Test whether the permitted fields and operations can still be abused.

### 4. Validate safely

Use the narrowest reliable evidence:

- trace code paths and configuration;
- inspect generated SQL, policies, grants, and deployment files;
- run existing targeted tests;
- add temporary local or test-environment probes only when authorized;
- use provider MCPs or CLIs in read-only mode when available;
- compare anonymous, user A, user B, admin, and service-role behavior where practical.

Do not perform destructive exploitation, high-volume load, real billing abuse, credential exfiltration, or production mutation. If safe validation is impossible, mark the finding as unverified and explain the missing evidence.

### 5. Report before changing

Return findings before proposing broad changes. For each finding include:

- severity and confidence;
- exact evidence: file and line, policy, route, configuration, or command result;
- realistic attack or abuse path;
- affected data, privilege, or cost surface;
- smallest safe remediation;
- a focused verification step.

Also report coverage gaps and provider configuration that could not be inspected.

## Fix mode

Enter fix mode only when explicitly requested.

1. Fix verified findings in severity order.
2. Preserve existing product behavior unless that behavior is the vulnerability.
3. Avoid unrelated refactors, new frameworks, generalized security platforms, or speculative hardening.
4. Add or update the narrowest meaningful regression test.
5. Re-run the focused audit path and report changed files, validation evidence, and remaining risks.
6. Ask before broad schema redesign, authentication migration, provider replacement, or changes that affect real users, billing, privacy, or production data.

## Minimum completion bar

Do not call an audit complete unless the response contains:

- inspected scope;
- evidence-backed findings or a clear statement that none were found in the inspected scope;
- unknowns and access gaps;
- prioritized next actions;
- an explicit reminder that absence of findings is not proof of complete security when coverage is partial.
