# Data Authorization and Tenant Isolation

Use this reference for SQL databases, Supabase, Firebase, document stores, object storage, and application-level authorization.

## Audit targets

- Enumerate tables, collections, views, functions, RPCs, and storage buckets reachable by clients.
- Confirm row, document, and object authorization for read, create, update, and delete separately.
- Test anonymous, user A, user B, admin, and service-role access. Do not infer write safety from read safety.
- Verify ownership on the server or in policy. Do not trust a client-supplied `user_id`, `tenant_id`, owner, role, or organization ID.
- Check default grants and newly created objects, not only the best-known tables.
- Inspect views, security-definer functions, RPCs, triggers, and admin endpoints that may bypass ordinary policies.
- Verify storage list, read, upload, overwrite, move, and delete behavior, including predictable paths and signed URLs.

## Privileged fields and mass assignment

Treat these as server-controlled unless the product explicitly requires otherwise:

- subscription or premium status;
- role, admin, moderation, or entitlement flags;
- credit balances, usage counters, quota, and rate-limit settings;
- payment state, price, plan, ownership, tenant membership, and approval state.

A policy such as "users may update their own row" is insufficient when that row contains privileged fields. Check whether the update path permits arbitrary columns, JSON keys, nested objects, or over-posted request properties.

Prefer one of these minimal patterns:

- allowlist editable columns in the backend or policy;
- separate profile data from privileged system state;
- expose a narrowly scoped function that validates allowed changes;
- permit privileged updates only through a trusted backend or verified webhook.

## RLS and security-rule failure patterns

- RLS or rules are disabled, incomplete, or missing on a new table or bucket.
- A broad authenticated-user rule replaces ownership checks.
- `USING` is correct but `WITH CHECK` permits ownership reassignment or unsafe inserts.
- Update or delete policies are broader than select policies.
- A join, view, function, or metadata endpoint leaks cross-tenant data.
- Admin or service credentials are reachable from the client.
- Rules depend on mutable profile fields that users can change themselves.
- Rules validate one document but not referenced or nested data.
- Public or signed URLs remain valid longer or more broadly than intended.

## Focused verification matrix

For each sensitive resource, record the expected result for:

| Actor | Own resource | Other user's resource | Privileged fields |
|---|---|---|---|
| Anonymous | deny unless intentionally public | deny | deny |
| User A | least privilege | deny | deny |
| User B | least privilege | deny | deny |
| Admin or trusted service | explicit required access | explicit required access | explicit required access |

Test direct API or database requests, not only UI behavior.
