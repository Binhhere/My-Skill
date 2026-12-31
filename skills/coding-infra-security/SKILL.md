---
name: coding-infra-security
description: "An in-depth practical guide to application security, databases, and serverless cloud infrastructure for AI-assisted applications. Synthesized from 776 videos by Arjay McCandless and 260 videos by The Lazy Developer. Covers 20 mandatory pre-launch security checks; the database N+1 trap and safe schema migration; four-layer bot protection and honeypots; free-trial fraud and client clock tampering prevention; AWS serverless cloud architecture (Lambda, SQS, DynamoDB, S3 Glacier cold storage at 99 cents per TB); infrastructure for 500,000 users at $12 per month; zombie process cleanup and memory leak mitigation."
metadata:
  version: "1.0.0"
---

# 🛡️ CODING INFRASTRUCTURE & SECURITY: SECURITY AND CLOUD INFRASTRUCTURE FOR SOLO DEVELOPERS (v1.0)

An expert Antigravity skill that activates automatically when users type `/coding-infra-security` (or `/coding-infra`, `/coding-security`, `/coding-cloud`), or request an API security audit, PostgreSQL/Supabase database design, bot or free-trial fraud protection, AWS cloud cost optimization, or high-load system scaling.

> [!IMPORTANT]
> This guide is a curated synthesis of **more than 1,000 in-depth videos on software architecture and cybersecurity** by **Arjay McCandless (776 videos, 193k words)** and **The Lazy Developer (260 videos, 106k words)**. It is a defense-in-depth technical guide to help solo founders protect applications against outages, compromise, and runaway cloud bills.

---

## 🔒 PART 1: 20 MANDATORY PRE-LAUNCH SECURITY CHECKS

Many AI-assisted developers generate code with AI without understanding critical security vulnerabilities. Carefully review these 20 requirements before deploying code to production:

| No. | Security vulnerability or pitfall | Exploitation mechanism | Remediation and sample code |
|:---:|:---|:---|:---|
| **1** | **Client-side secret exposure (`NEXT_PUBLIC_`)** | The `NEXT_PUBLIC_` prefix embeds `STRIPE_SECRET_KEY` or `OPENAI_API_KEY` directly in JavaScript downloaded by the browser. | **Strict rule:** Only use `NEXT_PUBLIC_` for variables the browser needs to expose (such as a Google Analytics ID). Access secrets exclusively in API Routes or Server Actions. |
| **2** | **Misunderstanding Row-Level Security (RLS)** | An attacker submits `{ credits: 99999, role: 'admin' }` through an update API. RLS finds that `auth.uid() = id` is valid and allows the overwrite. | **Separate entitlements:** Create a separate `user_roles` table and revoke client-side updates to sensitive columns: `REVOKE UPDATE (role, credits) ON users FROM authenticated;`. |
| **3** | **Insecure Direct Object Reference (IDOR)** | An attacker changes an ID in a URL from `/api/invoices/123` to `/api/invoices/124` to read another user's invoice. | Always include the ownership condition in the query: `WHERE id = :invoice_id AND user_id = :current_user_id`. |
| **4** | **Missing Stripe/Clerk webhook verification** | A malicious actor sends a fraudulent POST request to `/api/webhook/stripe` with a forged `checkout.session.completed` payload. | Verify the digital signature with `stripe.webhooks.constructEvent(body, sig, endpointSecret)` before granting Pro access. |
| **5** | **Overly permissive CORS (`Access-Control-Allow-Origin: *`)** | A malicious website sends requests from a user's browser to execute unauthorized actions. | Allow only the application's official domain: `origin: ['https://yourdomain.com']`. |
| **6** | **Missing rate limiting on login/password-reset routes** | Automated brute-force attempts try millions of passwords and can overwhelm the server. | Use `@upstash/ratelimit` with Redis: allow a maximum of five attempts per minute per IP address. |
| **7** | **SQL injection through raw queries** | An AI-assisted developer uses a template string to concatenate SQL: `SELECT * FROM users WHERE email = '${email}'`. | Require parameterized queries or an ORM (Prisma/Drizzle/Kysely): ``sql`SELECT * FROM users WHERE email = ${email}` ``. |
| **8** | **Leaking a `.env` file to public GitHub** | Forgetting to include `.env.local` in `.gitignore` can expose API keys to GitHub scanning bots within 15 seconds. | Install a secret scanner such as `TruffleHog` or `git-secrets` in a pre-commit hook. |
| **9** | **Storing plaintext passwords** | A database breach exposes every user's password. | Always hash passwords with a secure algorithm: `bcrypt` (salt rounds $\ge 12$) or `Argon2id`. |
| **10** | **Missing upload size validation (DoS)** | An attacker uploads a ZIP bomb or a 10GB video to exhaust server memory. | Check `Content-Length` and file extensions at the Cloudflare/edge layer before the file reaches the server (for example, a 5MB maximum for images). |
| **11** | **Server-Side Request Forgery (SSRF)** | An image-import-by-URL feature is abused to make the internal server contact cloud metadata: `http://169.254.169.254`. | Block private IP ranges (such as `10.0.0.0/8`, `192.168.0.0/16`, and `127.0.0.1`) when the server fetches external URLs. |
| **12** | **Missing `Idempotency-Key` during payments** | A customer clicks Pay twice because of network latency and is charged twice. | Include the `Idempotency-Key: uuid` header in requests to Stripe so duplicate requests are processed only once. |
| **13** | **Runaway bills from missing AI-provider spending caps** | An infinite loop repeatedly calls the OpenAI API, consuming $5,000 overnight. | Configure a **hard spending limit** in the OpenAI/Anthropic dashboard (for example, a maximum of $100 per month, after which API access is automatically blocked). |
| **14** | **Exposing detailed stack traces on HTTP 500 errors** | Attackers learn directory structures, Node.js versions, and internal database information. | Catch errors in middleware using try/catch. Return only a generic message such as `{"error": "Internal Server Error"}` and log details privately in Sentry. |
| **15** | **Session tokens without `HttpOnly` and `Secure`** | Malicious third-party XSS scripts read session cookies and hijack accounts. | Require the cookie configuration: `HttpOnly; Secure; SameSite=Lax; Path=/`. |
| **16** | **Failure to revoke tokens after password changes** | After a password change, an old token on a stolen phone remains usable. | Implement token versioning: increment the `token_version` field in the user table whenever the password changes to invalidate all old sessions. |
| **17** | **Publicly exposed admin directory (`/admin`)** | The administrative dashboard lacks network-level protection. | Configure an IP allowlist through Cloudflare Access / Cloudflare Zero Trust before granting access to the admin page. |
| **18** | **JavaScript prototype pollution** | Unsafe JSON merging (`Object.assign`) changes behavior throughout the application. | Strictly validate input schemas with `zod` before executing business logic. |
| **19** | **Database port `5432` publicly accessible on the internet** | Internet-scanning bots attempt to brute-force database credentials. | Place the database inside a virtual private network (VPC); allow access only through a secure tunnel or an internal connection string. |
| **20** | **Failure to revoke former employee or contractor API keys** | Former team members retain system credentials after leaving the project. | Assign permissions through IAM roles and rotate API keys every 90 days. |

---

## 💾 PART 2: DATABASE PITFALLS AND SAFE SCHEMA MANAGEMENT (THE LAZY DEVELOPER)

**The Lazy Developer (260 videos)** emphasizes that N+1 queries and missing database indexes are the leading cause of AI-assisted applications failing even with only 100 simultaneous users.

```mermaid
flowchart LR
    A["Retrieve 100 posts"] -->|❌ N+1 query trap| B["1 query to retrieve 100 posts<br>+ 100 separate author queries<br>= 101 concurrent queries! (DB FAILURE)"]
    A -->|✅ Optimize with SQL JOIN / DataLoader| C["1 query (JOIN authors)<br>or 2 grouped queries using IN (:ids)<br>= 2 lightweight queries! (10ms)"]
```

### Three essential database principles

1. **Eliminate the N+1 query trap**:
   - When displaying a list of posts along with author information, AI often writes a loop:
     ```typescript
     // ❌ WRONG: 101 database queries
     const posts = await db.posts.findMany();
     for (const p of posts) {
       p.author = await db.users.findUnique({ where: { id: p.userId } });
     }

     // ✅ CORRECT: one JOIN query
     const posts = await db.posts.findMany({ include: { author: true } });
     ```
2. **Mandatory indexing rule**:
   - Every column appearing in a `WHERE` or `ORDER BY` clause, or used as a foreign key (`foreign_key`), must be indexed:
     ```sql
     CREATE INDEX idx_posts_user_id ON posts(user_id);
     CREATE INDEX idx_subscriptions_status ON subscriptions(status);
     ```
3. **Connection pooling (PgBouncer)**:
   - On serverless platforms (Vercel, AWS Lambda), each request opens a new database connection. With 500 concurrent requests, PostgreSQL can exhaust its connections (`max_connections exceeded`).
   - Use a **connection pool** connection string (port 6543 on Supabase) instead of the direct connection on port 5432.

---

## 🛡️ PART 3: FOUR-LAYER BOT PROTECTION AND HONEYPOTS (ARJAY MCCANDLESS)

When an application gains traction on TikTok or Twitter, thousands of automated scraping bots can consume its resources. **Arjay's** four-layer defense system is:

```
[Layer 1: Cloudflare WAF] ──> Automatically block malicious data center / Tor / proxy IP ranges.
          │
          ▼
[Layer 2: Honeypot]       ──> Hidden 'website_url' input (css: display:none). Bots automatically fill it in.
          │
          ▼
[Layer 3: Rate Limiting]  ──> Limit actions per IP and user ID with a Redis token bucket.
          │
          ▼
[Layer 4: Turnstile / PoW]──> Invisible proof-of-work challenge, presented only on suspicious behavior.
```

### Sample form honeypot
```html
<!-- Hidden field intended to catch automated form-filling bots -->
<div style="opacity: 0; position: absolute; top: 0; left: 0; height: 0; width: 0; z-index: -1;">
  <label for="company_fax">Leave this empty</label>
  <input type="text" id="company_fax" name="company_fax" tabindex="-1" autocomplete="off" />
</div>
```
```typescript
// In the backend API Route:
export async function POST(req: Request) {
  const data = await req.json();
  if (data.company_fax) {
    // Bot detected. Return a success response (200) without saving the data.
    return NextResponse.json({ success: true, message: "Processed" });
  }
  // Continue processing requests from legitimate users...
}
```

---

## 💳 PART 4: FRAUD AND FREE-TRIAL ABUSE PREVENTION

Fraudsters often create dozens of disposable accounts to obtain free trials of costly AI features. **Arjay's** three-layer approach:

1. **Disposable email blocking**:
   - Integrate a blocklist of disposable email domains (`mailinator.com`, `10minutemail.com`, `tempmail.net`).
2. **Device fingerprinting**:
   - Use `@fingerprintjs/fingerprintjs` to derive a hardware/browser fingerprint hash (Canvas, WebGL, Audio context, time zone). The approach is intended to identify a device even when an attacker changes their IP or uses incognito browsing, so it can be denied repeated free trials.
3. **Client clock tampering prevention**:
   - A common shortcut is to check expiration on the client: `if (new Date() > trialEndDate)`. An attacker need only set the computer clock back to 2020 to retain free access indefinitely.
   - **Mandatory:** Perform all expiration checks against authoritative server time (`NOW() AT TIME ZONE 'UTC'`).

---

## ☁️ PART 5: COST-OPTIMIZED AWS SERVERLESS CLOUD ARCHITECTURE (ARJAY)

Arjay McCandless (776 videos) is an experienced AWS engineer. The following is a reference architecture for AI applications with heavy processing requirements:

```
[User uploads a file / requests AI processing]
                │
                ▼
      [API Gateway / Next.js]
                │ (Push heavy tasks into a queue)
                ▼
      [Amazon SQS (message queue)]
                │ (Trigger asynchronous processing without blocking the server)
                ▼
     [AWS Lambda Worker (Python / Node.js)]
       ├── Hot data storage:   [Amazon DynamoDB] (queries under 5ms)
       ├── Media file storage: [Amazon S3 Standard]
       └── Cold data storage:  [Amazon S3 Glacier Flexible / Deep Archive]
```

### Cold data storage technique (S3 Glacier cold storage, video 504)
- **Very low price:** Reported as just **$0.99 per terabyte per year** (90% less than S3 Standard or Google Drive).
- **Long-term durability:** A commitment to **11 nines (99.999999999% durability)**.
- **Applications:** Historical database backups, audit logs, and original user-uploaded videos after 30 days (when users rarely view them again).

---

## ⚡ PART 6: $12/MONTH INFRASTRUCTURE FOR 500,000 USERS

In his popular video with over a million views (*"How many users can a $12 server support?"*, 3,129 words), Arjay presents a $12 VPS as capable of serving **500,000 active users** when following three core principles:

```
                   ┌─────────────────────────────────────────────────────────┐
                   │              THREE INFRASTRUCTURE LOAD REDUCERS          │
                   └─────────────────────────────────────────────────────────┘
                                                │
         ┌──────────────────────────────────────┼──────────────────────────────────────┐
         ▼                                      ▼                                      ▼
[1. High-performance cache]          [2. Third-party API proxy]            [3. Egress control]
• Cache 90% of query results         • No direct client AI calls          • WebP/AVIF image compression
• Use Redis in-memory cache          • Batch requests                     • Enable gzip / Brotli
• Cut SQL database load by 85%       • Cache duplicate prompts (-70% bill) • Cut bandwidth by 75%
```

1. **Two-layer cache for AI prompts**:
   - When 100 users ask similar questions, the server looks up a hash in the cache database instead of calling OpenAI or Claude again. Chris Raroque reportedly used this approach to reduce monthly bills from **$700 to $221**.
2. **Control outbound bandwidth charges (egress fees)**:
   - Place Cloudflare CDN in front of all static assets (images, video, audio). The source describes Cloudflare as providing free, unlimited bandwidth, helping prevent unexpectedly large AWS or Vercel bandwidth bills.

---

## ⚙️ PART 7: BACKEND PROCESS MANAGEMENT: ZOMBIE PROCESSES AND MEMORY LEAKS

**The Lazy Developer** identifies two problems that can silently bring down a backend after a few days of operation:

1. **Clean up zombie processes**:
   - Background video extraction or FFmpeg tasks that fail without exiting cleanly may become zombie processes and, in the scenario described by the source, leave CPU utilization at 100%.
   - **Solution:** Always wrap child tasks in a maximum timeout and listen for `SIGTERM` and `SIGINT` to clean up child processes before exiting.
2. **Fix memory leaks**:
   - Avoid accumulating data in global arrays (`globalArray.push(...)`) in Node.js memory, as the garbage collector cannot reclaim data that remains referenced.
   - Always use streaming (`pipeline(readable, writable)`) for large file transfers. Never load an entire 1GB file into a RAM buffer with `fs.readFileSync`.

---

## 🚀 PART 8: API KEY SECURITY, MCP LOG MONITORING, AND CASCADING FAILURE PREVENTION (LATEST UPDATE)

Synthesized from recent practical videos by **The Lazy Developer** and **Arjay McCandless**.

### 1. Check for exposed Supabase secrets (`SB_SECRET`) using Chrome DevTools (The Lazy Developer, #7710318326320221462)
- **Common vulnerability:** AI-assisted developers confuse `NEXT_PUBLIC_SUPABASE_ANON_KEY` (a public key intended for use in the browser) with `SUPABASE_SERVICE_ROLE_KEY` / `secret_key` (a fully privileged key that bypasses RLS rules). Careless AI-generated imports can cause Next.js to bundle a secret key into client-side JavaScript.
- **Three-step check in 30 seconds:**
  1. Open your production app in Chrome and press `F12` (or `Cmd + Option + F` on macOS) to open global search across loaded scripts.
  2. Search for `supabase_secret`, `service_role`, or `sb_`.
  3. If a long secret token appears in the client bundle $\rightarrow$ **YOUR SYSTEM HAS A CRITICAL EXPOSURE.**
- **Immediate remediation:**
  - Rotate the key immediately in the Supabase Dashboard $\rightarrow$ Settings $\rightarrow$ API.
  - Move every call using `service_role` into Server Actions or Route Handlers (`export const dynamic = 'force-dynamic'`).

### 2. Automate log monitoring using MCP and Grafana Labs instead of manual copying (The Lazy Developer, #7707623879669255457)
- **Critical problem:** AI-assisted developers wait until users report an issue before opening the terminal and copying logs into AI chat. When an application fails silently or a database leak occurs at midnight, they have no visibility.
- **Agentic log drain monitoring system:**
  - Configure a **log drain** from Vercel/Fly.io/Supabase to send logs directly via webhook to a **Grafana Labs (Free Tier)** account.
  - Connect the **Grafana MCP Server** directly to Claude Code or Cursor.
  - Ask the AI agent every morning: *"Review the Grafana log drain for the past 24 hours and check for spikes in HTTP 500 errors or memory warnings."* The agent will query the logs automatically and summarize the root causes.

### 3. Defend against the ARTEX sub-agent attack framework (Arjay, #7709656081634528525)
- **Emerging risk:** The source reports that the FBI warned of **ARTEX**, an LLM-based penetration-testing framework with one planner agent coordinating hundreds of sub-agents to identify and exploit vulnerabilities (permissive CORS, SQL injection, misconfigured S3 buckets, and exposed API keys) for only a few dollars.
- **Proactive defense for solo developers:** Deploy internal penetration-testing agents or code auditors to review your own codebase and endpoints before external attackers scan them with sub-agents.

### 4. Zero-backend architecture with a PostgreSQL-native Rust worker (Arjay, #7710687819210968334)
- **Novel idea:** Instead of maintaining a separate Node.js/Python backend server, Arjay builds a real-time multiplayer application whose entire backend resides in PostgreSQL:
  - A lightweight Rust web server runs as a PostgreSQL extension.
  - HTML, JavaScript, and even HTTPS SSL certificates are stored directly in PostgreSQL tables.
  - WebSocket connections remain open through the Rust worker, which checks the `events` table every 50ms and pushes updates to clients.
  - **Stress-test result:** 6,000 concurrent players (connections) with a median response latency of only **50ms**.

### 5. Contain cascading failures: lessons from Microsoft's 27-hour outage (Arjay, #7708088113645587725)
- **How cascading failures work:** One server node disconnects because of overload or network misconfiguration $\rightarrow$ its traffic shifts to other nodes, which then fail $\rightarrow$ when the cluster is brought back online, the accumulated request backlog immediately overwhelms the restarted servers.
- **Safe recovery rules:**
  - Require a **rate limiter / queue throttling** mechanism at API Gateway to drain accumulated requests gradually instead of flooding the backend.
  - Apply a **circuit breaker** (automatic disconnection) to nonessential auxiliary features when the system is recovering from an incident.
