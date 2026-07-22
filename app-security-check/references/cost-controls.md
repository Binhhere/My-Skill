# Cost-Abuse and Cloud Controls

Use this reference for AI, database, storage, bandwidth, email, serverless, queues, and any metered provider.

## Map cost-amplifying paths

For every paid operation, identify:

- who can trigger it;
- how often it can run;
- the maximum work per request;
- whether one request fans out into retries, jobs, recipients, files, database reads, or model calls;
- which trusted value determines the plan, model, size, duration, or quota;
- what stops spend when another control fails.

Do not limit the audit to AI. Database reads and writes, storage egress, image or video processing, email, logging, and background jobs can also create large bills.

## Control layers

Prefer several small boundaries rather than relying on one:

1. Authenticate and authorize the action.
2. Enforce per-user or per-tenant entitlement and quota on the backend.
3. Bound request size, model, token or output length, file size, batch size, timeout, and concurrency.
4. Add endpoint and global rate limits.
5. Restrict provider keys and service quotas.
6. Configure budgets, anomaly alerts, and an operational kill switch.

A billing budget may be an alert rather than a hard spending cap. Verify the actual provider behavior before describing it as a guaranteed shutdown.

## Audit targets

- Missing or client-editable quota and usage state.
- Unlimited model selection, output size, image count, resolution, recipients, exports, or uploads.
- Retry storms, recursive jobs, duplicate webhooks, or queue fan-out.
- Anonymous or low-friction account creation that resets product limits.
- Unbounded database scans, pagination, bandwidth, signed downloads, or storage growth.
- Provider keys with access to unrelated expensive services.
- Alerts without an owner, escalation path, or practical shutdown mechanism.
- No distinction between ordinary traffic spikes and abusive behavior.

## Evidence and safe tests

- Inspect provider quota, budget, and alert configuration when accessible.
- Confirm application limits before the paid provider call, not after it.
- Verify denied requests cannot still enqueue work.
- Use local mocks, provider test modes, or tiny bounded calls; do not intentionally create material spend.
- Record unknown provider settings as a coverage gap rather than assuming defaults.

## Minimal remediation order

1. Close direct unauthenticated or unauthorized cost paths.
2. Move quota state to a trusted, atomic server-controlled source.
3. Bound the maximum cost of one request.
4. Add layered rate and concurrency limits.
5. Restrict credentials and provider quotas.
6. Add alerts and a tested kill-switch procedure.
