---
name: vibe-code-techstack-radar
description: "Technology Radar, Essential Libraries & Legal Checks for Solo Developers. Synthesized from 1,439 videos by Chris Raroque, Millee.md, Arjay McCandless, The Lazy Developer, and Yates. Covers: a tech stack selection matrix (React vs. native SwiftUI vs. Flutter/React Native, Bun vs. Node.js), a Backend-as-a-Service comparison (Firebase vs. Supabase vs. Convex, including the 74-million-Firestore-reads trap), the essential SDKs to install on day one (PostHog, Sentry, Resend, Clerk), a Python masterclass (dunder magic methods such as __getitem__, data pipelines), and 20 legal checks to avoid app removal (Apple's account deletion requirement 5.1.1(v), GDPR, AI disclaimers, and slopsquatting)."
metadata:
  version: "1.0.0"
---

# 🧭 VIBE CODE TECH STACK RADAR & LEGAL SHIELD (v1.0)

An Antigravity expert skill that activates automatically when the user types `/vibe-code-techstack-radar` (or `/vibe-radar`, `/vibe-techstack`, `/vibe-legal`) or requests advice on technology selection, framework or BaaS comparisons, configuring essential SDKs for a one-person startup, learning advanced programming techniques, or checking legal requirements before submitting an app to the App Store or Google Play.

> [!IMPORTANT]
> This entire handbook distills **Chris Raroque's hands-on experience (134 videos)** on costly mistakes in stack selection, **Millee.md's guidance (92 videos)** on 20 App Store legal standards, and **Arjay McCandless's work (776 videos)** on software engineering best practices. It is a compass to help solo developers choose the right technology from day one.

---

## 🗺️ PART 1: SOLO DEVELOPER TECH STACK SELECTION MATRIX (CHRIS RAROQUE & ARJAY)

For a solo founder, one of the biggest mistakes is choosing unnecessarily complex technology or the wrong platform, delaying the product launch.

### 1. The Mobile App Showdown: Native SwiftUI vs. React Native / Flutter
In video 130 and his series of lessons for solo developers, Chris Raroque shares a practical perspective:

```mermaid
flowchart TD
    Q{"What is your product goal?"} -->|Prioritize the smoothest possible iOS experience, widgets, and the Apple ecosystem| A["CHOOSE NATIVE SWIFTUI"]
    Q{"What is your product goal?"} -->|Require both iOS and Android immediately to cover the market| B["CHOOSE FLUTTER OR REACT NATIVE"]

    A --> PA["Pros: Take full advantage of the latest iOS features, excellent performance, easy widget development.<br>Cons: When users request an Android version, you have to rewrite the app from scratch in Kotlin!"]
    B --> PB["Pros: Write code once for both operating systems, saving 50% of maintenance time.<br>Cons: Slightly heavier, and native bridge bugs can sometimes be difficult to resolve."]
```

- **Chris's advice (paraphrased):** If he could go back to the beginning of the Ellie app, he would choose **Flutter or React Native** from the outset. Although he enjoys SwiftUI, he receives two or three emails every day requesting an Android version, and rewriting the entire app for Android takes too much time for a solo developer.

### 2. The Web Frontend Showdown: React (Vite/SPA) vs. Next.js (SSR)
- **Choose plain React (Vite/SPA):** When the app is an internal tool or a SaaS dashboard behind a login screen (user dashboards, editors, personal tools). Advantages: simple, very fast to deploy, and no hydration issues to worry about.
- **Choose Next.js (server-side rendering):** When the app depends on **SEO, Google indexing, social media link sharing (OpenGraph tags), and sales landing pages**.

### 3. The Backend Runtime Showdown: Bun vs. Node.js vs. Python (Arjay)
- **Bun:** Cold starts three times faster than Node.js, with a built-in TypeScript engine and an extremely fast package manager. Suitable for lightweight microservices or edge functions.
- **Node.js:** The world's most extensive and stable library ecosystem (LTS). Described as an entirely safe choice for production financial and payment systems.
- **Python:** The leading language for AI, data engineering, scraping, and audio/video processing (such as Faster-Whisper, PyTorch, and LangChain).

---

## ⚖️ PART 2: BACKEND-AS-A-SERVICE COMPARISON: FIREBASE VS. SUPABASE VS. CONVEX

**Chris Raroque** and **The Lazy Developer** analyze the strengths and weaknesses of three of the most popular BaaS solutions:

| Evaluation Criterion | **Firebase (Google)** | **Supabase (Open Source)** | **Convex (Reactivity)** |
|:---|:---|:---|:---|
| **Underlying Database** | NoSQL documents (Firestore) | **Full relational PostgreSQL** | Document/relational hybrid |
| **Complex Query Capabilities** | Weak (difficult table joins and multi-condition filtering) | **Very strong** (full SQL, JOINs, aggregations, and triggers) | Very strong through TypeScript functions |
| **Cost Traps at Scale** | ⚠️ **Extremely risky:** Charges for individual database `reads/writes`. Chris once incurred 74 million reads because of a repetitive query. | ✅ **Predictable:** Charges based on disk storage and bandwidth rather than individual query counts. | ✅ Predictable based on the number of function calls. |
| **Real-Time Capabilities** | Very good (Firebase's specialty) | Very good through Postgres Changes | Excellent (the entire app is reactive state) |
| **Vendor Lock-In** | High (very difficult to migrate to another database) | **Low** (export an SQL dump and move it to any PostgreSQL server) | Medium |
| **When Should You Use It?** | Simple chat apps and prototypes built in a few hours. | **Long-term commercial SaaS products and applications with complex data relationships.** | Multi-user apps that support simultaneous real-time editing (like Figma/Notion). |

---

## 🛠️ PART 3: ESSENTIAL SDKs TO INSTALL ON DAY ONE

Do not wait until your app has 10,000 users before installing monitoring tools. These are the four SDKs that every application should integrate:

```
                  ┌─────────────────────────────────────────────────────────┐
                  │                THE SOLO FOUNDER'S SDK TOOLKIT           │
                  └─────────────────────────────────────────────────────────┘
                                                │
         ┌──────────────────────────────────────┼──────────────────────────────────────┐
         ▼                                      ▼                                      ▼
[1. PostHog (Analytics)]              [2. Sentry (Error Tracking)]          [3. Resend (Email API)]
• Track user journeys                 • Report crashes immediately          • Send welcome emails/invoices
• Record screens (Session Replay)    • Identify the exact faulty code line • 99% inbox placement rate
• Toggle features (Feature Flags)    • Alert via Telegram/Discord          • Create templates with React Email
```

- **Fourth SDK: Clerk (Auth & User Management):**
  - Provides complete, polished sign-in and sign-up interfaces for Apple, Google, and GitHub in just five minutes.
  - Automatically integrates two-factor authentication (2FA), bot detection, and device session management.

---

## 🐍 PART 4: PYTHON MASTERCLASS FOR AI DEVELOPERS (ARJAY MCCANDLESS)

In his in-depth Python video series, Arjay McCandless recommends **"Fluent Python" (1,000 pages)** as an essential reference and explains how to write professional Python:

### 1. The Power of Dunder (Magic) Methods
Instead of requiring users to memorize arbitrary custom method names, use magic methods to make your classes behave naturally like Python's built-in data types:

```python
class DataPipeline:
    def __init__(self, items):
        self._items = list(items)

    # Enable len(pipeline)
    def __len__(self):
        return len(self._items)

    # Enable square-bracket indexing [idx], for-each loops, and slicing [:5]!
    def __getitem__(self, position):
        return self._items[position]

    # Provide a readable string representation for debugging
    def __repr__(self):
        return f"DataPipeline(items={len(self._items)})"

# Use it naturally, just like a genuine Python list:
pipe = DataPipeline(["vid_01", "vid_02", "vid_03"])
print(len(pipe))        # 3
print(pipe[0])          # 'vid_01'
print(pipe[:2])         # ['vid_01', 'vid_02']
```

### 2. Save RAM with Generators (`yield`)
When extracting data from thousands of transcript files or videos, **never load the entire dataset into one enormous list**. Use a generator to process the data as a stream:
```python
def stream_transcripts(file_paths):
    for path in file_paths:
        with open(path, "r", encoding="utf-8") as f:
            yield json.load(f) # Free up memory after each iteration
```

---

## ⚖️ PART 5: TOP 20 LEGAL & APP PROTECTION CHECKS (MILLEE'S LEGAL SHIELD)

According to **Millee.md (92 videos)**, over 40% of indie hackers' apps are rejected by Apple or removed from the App Store for violating basic legal requirements:

| No. | Legal Requirement / Mandatory Check | Risk If Ignored | Concrete Implementation |
|:---:|:---|:---|:---|
| **1** | **Account Deletion Button (Apple Guideline 5.1.1(v))** | **Apple will immediately reject the app in 100% of cases!** | If the app allows account creation, it **must include a "Permanently delete account" button** on the Settings screen, removing user data from the database. |
| **2** | **Privacy Policy URL** | Rejected during App Store / Google Play submission. | Place a public Privacy Policy link in the website footer and in the App Store listing metadata. |
| **3** | **Terms of Service** | Customer lawsuits when a service is interrupted or experiences problems. | Add a limitation-of-liability provision (e.g., *"The service is provided 'AS IS'..."*). |
| **4** | **Cookie Rejection Button (GDPR Compliance)** | Severe fines from European Union (EU) regulators. | A cookie banner must offer two equally accessible choices: *"Accept all"* and *"Reject optional cookies"*. |
| **5** | **AI Disclaimer** | Lawsuits if AI provides inaccurate medical, financial, or legal advice. | Display a clear label: *"AI-generated content is for informational purposes only. Please verify it before making decisions."* |
| **6** | **Commercial Font Copyright** | Font foundries send legal demand letters seeking tens of thousands of US dollars in compensation. | Use only openly licensed fonts (Google Fonts / SIL Open Font License), such as Inter, Geist, or Roboto. |
| **7** | **Audio and Video Background Music Copyright** | Promotional videos are muted or TikTok/Instagram accounts receive copyright strikes. | Use only music libraries that are royalty-free for commercial use. |
| **8** | **Automatic Subscription Cancellation Rights (Auto-Renewal Disclosure)** | Bank chargebacks resulting in a locked Stripe payment account. | Clearly state the next renewal date and provide a *"Cancel subscription in one click"* button in account management. |
| **9** | **Slopsquatting Prevention (Brand Name Theft)** | Bad actors register domains or social accounts that match your app's name before you do. | As soon as you choose the app name, register the .com domain, Twitter handle, TikTok handle, and GitHub organization together. |
| **10** | **Open-Source License Compliance** | You may be required to release your entire source code if you inadvertently use a GPL v3-licensed library. | Give absolute priority to libraries licensed under **MIT, Apache 2.0, or BSD**. |
| **11** | **Age Verification (COPPA Compliance)** | Violation of laws protecting children's online privacy. | If your application is not specifically intended for children, ask users to confirm they are at least 13 years old (or 18, as applicable). |
| **12** | **Cryptocurrency / Encryption Export Compliance** | Your app is held up by the encryption compliance review when submitted to Apple's App Store. | Declare accurately in `Info.plist`: `ITSAppUsesNonExemptEncryption = false` if the app uses only ordinary HTTPS. |
| **13** | **Cross-Border Data Storage (Data Residency)** | Violations of data privacy laws in certain countries. | Choose a cloud storage region (AWS/Supabase Region) close to your largest target customer base. |
| **14** | **Mechanism for Reporting Inappropriate Content (UGC Reporting - Apple 1.2)** | An app with social features is removed if users post harmful content. | Provide *"Report"* and *"Block user"* buttons for all user-generated content. |
| **15** | **Stock Image and Mockup Copyright** | Financial penalties from image copyright holders. | Use CC0-licensed images from Unsplash/Pexels or images you photograph or render yourself. |
| **16** | **Clear Refund Policy** | Customers request refunds without clear terms, leading to disputes. | Publish a policy, for example: *"Get a 100% refund within 14 days if you are not satisfied, no questions asked."* |
| **17** | **Apple / Google Brand Protection in Copywriting** | App review rejection due to improper use of Apple's logo. | Do not write *"iPhone app"*; use *"App for iPhone"* instead. Do not alter the Apple logo. |
| **18** | **Data Breach Notification** | Severe penalties under cybersecurity laws for concealing a data breach. | Have a procedure ready to notify all users by email within 72 hours of discovering that the database has been compromised. |
| **19** | **Camera / Microphone / Location Permission Controls** | Poor app reviews because of excessive or unnecessary permission requests. | Request permissions only when users initiate a feature that requires them (just-in-time permission requests), with a clear explanation. |
| **20** | **User Consent Logging** | No evidence confirming that a user clicked "I agree." | Record the precise timestamp at which a user selects the Terms of Service agreement checkbox in your database. |

---

## 🧭 PART 6: LLM CLOUD BIAS MAP, TECH STACK PARADOX & REMOTE MOBILE OPERATIONS (LATEST UPDATE)

Synthesized from the latest empirical lessons by **Arjay McCandless** and **The Lazy Developer**:

### 1. Cloud Bias Matrix Across LLM Families (Arjay - #7709223533968117006)
Empirical tests of 16 models from six leading labs demonstrate that each AI family exhibits an underlying infrastructure bias:

| AI Model Family | Preferred Cloud Platform | Languages & Default Tendencies |
|:---|:---|:---|
| **OpenAI (GPT-4o, o1, o3)** | **Microsoft Azure** (>50%) | Strongly favors the C# / .NET ecosystem when asked about enterprise applications. |
| **Claude (Sonnet 3.5/3.7, Opus)** | **AWS** (83% - 100% for Sonnet) | Recommends AWS Lambda, DynamoDB, S3, and ECS Fargate. |
| **Gemini (Google)** | **AWS** (95% - mentioned GCP only once) | Surprisingly, Google's own model prefers to recommend AWS! |
| **DeepSeek & Grok** | **Bare Metal (Hetzner)** | Never mentions the three major cloud providers; favors inexpensive self-hosted VPSs. |
| **All models when prompted with "Solo Dev"** | **Vercel** (73%) | Automatically converge on Next.js + Vercel + Supabase/Neon. |

### 2. The Paradox of AI Recommending One Stack but Using Another (Arjay - #7708479688921894157)
- **Empirical measurements:**
  - When asked: *"Which stack should I use to build a to-do app with user accounts?"* $\rightarrow$ 98% of the AI models recommend TypeScript + Next.js + PostgreSQL.
  - But when instructed: *"Code that to-do app yourself right now"* $\rightarrow$ Claude automatically generates JavaScript + Express (66%), GPT generates Python + Flask (80%), and 88% of models use local SQLite without being asked instead of PostgreSQL!
- **The hard-earned lesson:** Never allow AI to determine the architecture freely when generating code. Always **lock the exact tech stack into your initial instruction prompt (System Rules)**: *"This project must use Next.js 15 App Router, strict TypeScript, and Supabase Postgres through Drizzle ORM."*

### 3. Full Application Operations from a Mobile Device (The Lazy Dev - #7707343705748917536)
- **Real-world incident:** A partner API provider suffers a security breach and automatically rotates all its API keys in the early morning without warning $\rightarrow$ the associated features in your production app immediately stop working.
- **Remote Mobile Ops standards:**
  - Make sure hosting dashboards (Vercel/Fly.io/AWS Console) remain signed in and save shortcuts on your phone's home screen so you can change environment variables (`ENV_VARS`) within two minutes while away from your desk.
  - Build a dedicated, mobile-optimized admin maintenance page or integrate a simple Telegram bot webhook so the founder can instantly toggle feature flags, reset caches, or switch the app to maintenance mode without opening a laptop.
