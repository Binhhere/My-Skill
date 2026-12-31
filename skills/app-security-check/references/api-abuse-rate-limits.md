# API Abuse and Rate Limits

Use this reference for backend routes, serverless functions, AI endpoints, email, uploads, exports, authentication, and other repeatable or expensive operations.

## Core rule

Frontend counters, disabled buttons, hidden screens, client timers, and client-side plan checks are UX controls, not security controls. Enforce authorization, quota, and cost limits at the trusted backend boundary.

## Audit targets

- Identify endpoints that can be called directly without the intended UI flow.
- Verify authentication and authorization on every sensitive route, including internal-looking routes.
- Check whether plan, price, role, quota, model, token limit, file path, recipient, or resource owner comes from the client without trusted validation.
- Inspect per-user, per-tenant, per-IP, and global limits where each is useful.
- Check burst limits and sustained limits; one alone may be insufficient.
- Verify payload size, file size, batch size, pagination, model output, token, timeout, and concurrency bounds.
- Check account creation, login, password reset, email sending, invitation, coupon, export, and upload abuse.
- Inspect retry behavior, queues, background jobs, and fan-out that can multiply one request into many paid operations.

## Counter and concurrency failures

- The usage check and increment are separate, allowing parallel requests to exceed quota.
- Usage state is stored in a row or document the user can edit.
- Failed or retried jobs double-charge or repeat an expensive action.
- Distributed instances use local in-memory limits that do not coordinate.
- A limit fails open when the database, cache, or policy service is unavailable.
- One account can create many sub-resources or API keys to reset limits.

Prefer atomic increments, transactions, unique idempotency keys, bounded queues, and a trusted source for plan and quota values. Add complexity only when the current architecture actually requires it.

## Layered controls

Use the minimum useful combination:

- per-user or per-tenant quota for product entitlements;
- per-IP or device limits for account farming and anonymous abuse;
- endpoint-specific limits for expensive operations;
- global or provider-level caps as a final safety boundary.

Do not treat IP limits as identity. Proxies, shared networks, and mobile carriers make them a supporting control rather than the sole authorization mechanism.

## Focused verification

- Replay a captured request outside the UI in a local or test environment.
- Send a small authorized burst to confirm atomic behavior without creating real spend.
- Attempt simultaneous requests against the same quota.
- Modify client-controlled plan, price, quota, owner, model, and batch fields.
- Confirm rejected requests do not still enqueue or call the paid provider.
- Confirm limit errors avoid leaking sensitive implementation details.
