# Secrets and Trust Boundaries

Use this reference for frontend and mobile code, server functions, CI/CD, third-party providers, payment, email, AI, storage, webhooks, and service accounts.

## Client visibility rule

Assume users can inspect browser bundles, mobile binaries, source maps, network requests, headers, local storage, and client environment variables. A value is not secret merely because it is stored in `.env` or hidden from the UI.

Public client identifiers may be acceptable when designed for public use and protected by server-side authorization or provider rules. Secret, administrative, or high-privilege credentials must remain on trusted infrastructure.

## Audit targets

- Search source, history, build configuration, generated bundles, logs, fixtures, and documentation for credentials.
- Trace every AI, payment, email, storage, and administrative provider call to its execution boundary.
- Confirm sensitive calls originate from a backend or trusted function that authenticates the user, authorizes the action, validates inputs, and applies limits.
- Check service-role keys, cloud credentials, database passwords, signing keys, webhook secrets, and provider tokens for least privilege.
- Inspect CI/CD variables, deployment logs, crash reports, analytics, and error responses for accidental disclosure.
- Verify development, staging, and production credentials are separated.
- Check whether leaked or historical credentials were rotated, not merely removed from the latest commit.

## Common boundary failures

- Secret or service-role keys bundled into web or mobile clients.
- Client directly calls AI, email, payment-admin, or unrestricted storage APIs.
- Server trusts client-supplied price, plan, role, recipient, object path, or callback result.
- CORS is treated as authentication or authorization.
- A server route exposes a generic provider proxy with arbitrary model, URL, method, recipient, bucket, or payload.
- Signed upload or download permissions are broader or longer-lived than necessary.
- Logs print tokens, authorization headers, user content, or full provider responses.

## Webhooks and callbacks

- Verify provider signatures using the raw request form required by the provider.
- Reject stale, malformed, or unexpected event types.
- Apply idempotency so replayed events do not duplicate state changes.
- Derive price, plan, account, and entitlement from trusted provider data rather than client redirects.
- Authorize return URLs and callback destinations; do not permit arbitrary redirects or server-side request forgery.

## Remediation principles

- Move sensitive calls behind the smallest trusted backend boundary.
- Restrict keys by service, action, resource, environment, and network when supported.
- Rotate exposed secrets and invalidate derived sessions or tokens when necessary.
- Avoid echoing secret values in reports. Identify the location and remediation without reproducing the credential.
