---
name: during-coding
description: "A comprehensive practical engineering handbook for AI-assisted coding (Frontend, Coding Agents & UI/UX Craft) using Cursor, Claude Code, Windsurf, Lovable, and v0. Synthesized from 1,439 videos by Chris Raroque, The Lazy Developer, Yates, Millee.md, and Arjay McCandless. Covers: six recurring AI coding patterns, prompting and Context Rot prevention, 20 AI Slop UI pitfalls to eliminate, 20 high-polish UX micro-features, 20 Claude Code animation styles, 20 prohibited AI writing patterns, and a Master Launch Audit Prompt."
metadata:
  version: "5.0.0"
---

# 🎨 DURING CODING: PROGRAMMING, CODING AGENTS & UI/UX CRAFT (v5.0)

A core Antigravity skill, automatically activated when the user enters `/during-coding` (or `/coding`, `/coding during`) or requests coding, interface optimization, AI Slop removal, motion design, or quality auditing of AI-generated product interfaces (Cursor, Claude Code, Windsurf, Lovable, and v0).

> [!IMPORTANT]
> This handbook synthesizes, visually decodes, and cross-analyzes **1,438 fully transcribed videos (380,955 words)** by five specialists: **Chris Raroque, The Lazy Developer, Yates, Millee.md, and Arjay McCandless**. Version 5.0 focuses exclusively on **programming techniques, coding agent management, and UI/UX refinement**, entirely separate from backend infrastructure and security (see `/coding-infra-security`) and business strategy (see `/around-coding`).

---

## 🔍 PART 1: SIX RECURRING AI CODING PATTERNS
*(Systemic mistakes made by AI models such as Claude 3.7 Sonnet, GPT-4o, and DeepSeek)*

Analysis of hundreds of real-world coding sessions reveals **six recurring defective AI coding behaviors**:

```mermaid
flowchart TD
    AI["AI Coding Agent (Cursor / Claude Code)"] --> P1["1. Accidentally deletes existing code when adding features"]
    AI --> P2["2. Context Rot and loss of original architecture"]
    AI --> P3["3. Defaults to 'AI Slop' interfaces (purple gradients + emojis)"]
    AI --> P4["4. Overlooks empty states (Blank Canvas Paralysis)"]
    AI --> P5["5. Produces jerky animation without spring physics"]
    AI --> P6["6. Hardcodes strings without i18n support"]

    P1 --> S1["Solution: Require inline patches and Git commits before each prompt"]
    P2 --> S2["Solution: CLAUDE.md / .cursorrules + compress context every 10 turns"]
    P3 --> S3["Solution: 20 AI Slop pitfalls + neutral/minimalist palette"]
    P4 --> S4["Solution: 1-Tap Template Generator & automatic mock data"]
    P5 --> S5["Solution: 20 Claude Animation Styles (Staggered & Spring)"]
    P6 --> S6["Solution: Establish an i18n dictionary from the first component"]
```

---

## 🤖 PART 2: CODING AGENT MANAGEMENT AND CONTEXT ROT PREVENTION (THE LAZY DEV)

**The Lazy Developer (260 videos)** concludes that 90% of the incidents in which working AI-assisted coding projects suddenly break originate from **Context Rot** (stale context or token overload).

### 1. The Golden Rule of Three-Layer Context Management
1. **Layer 1: An anchor rules file (`.cursorrules` or `CLAUDE.md`)**:
   - Maximum length: **80 lines**. If the rules file is too long, the AI becomes overloaded with instructions and disregards core rules.
   - Include only: the fixed tech stack, directories that must not be edited, naming conventions, and the type-checking command (`npm run build`).
2. **Layer 2: Prompt Chaining (do not assign enormous tasks in a single prompt)**:
   - ❌ *Incorrect:* "Build payment functionality, user management, email delivery, and a dashboard for me."
   - ✅ *Correct:*
     + Step 1: "Create the database schema and model types for the subscriptions table."
     + Step 2: "Create an API route to process the payment verification webhook."
     + Step 3: "Build a UI component displaying the subscription status."
3. **Layer 3: Periodic session resets (The 15-Turn Reset)**:
   - After 15–20 exchanges in a conversation, the agent begins making incorrect guesses about previously declared functions. Run `git commit` to save the work, start a new chat, and provide a concise summary: *"Step X is complete. Now implement step Y based on `src/lib/payment.ts`."*

---

## 🚫 PART 3: 20 INTERFACE "AI SLOP" PITFALLS TO ELIMINATE
*(Compiled from 177 design critique videos by Yates & Millee.md)*

When users or investors open a AI-assisted website, they detect signs of "AI Slop" within the first **three seconds** through these 20 details:

| No. | Common AI Slop Indicator | Why It Makes the App Look Cheap | Professional Design Alternative |
|:---:|:---|:---|:---|
| **1** | **Purple-to-blue gradient background** (`from-purple-600 to-indigo-600`) | A common feature of 99% of default v0/Lovable templates. | Use a neutral Slate/Zinc background (`#09090b` dark, `#fafafa` light) with intentional brand-color accents. |
| **2** | **Emojis in place of SVG icons** (🚀, ✨, 🔥, 💡) | Looks like a Telegram advertisement and reduces credibility. | Use a consistent icon set: `lucide-react`, `phosphor-icons`, or `radix-icons` with a 1.5px stroke. |
| **3** | **Overly thick card borders and heavy shadows** (`border-2 shadow-2xl`) | Creates a clunky, 2014-era web aesthetic. | Use subtle hairline borders: `border border-white/10 dark:border-white/5` combined with `shadow-sm`. |
| **4** | **Default subdomain** (`app.vercel.app`, `myapp.lovable.app`) | 84% of users are unwilling to use their credit cards on free subdomains. | Purchase a dedicated domain (.com, .io, .co, .app) for $10–$12 per year and configure Cloudflare DNS. |
| **5** | **Unresponsive buttons (missing active/loading state)** | Users assume the site is stalled and click five or six times, leading to request errors. | Require a loading spinner, disabled button, and haptic or micro-animation feedback. |
| **6** | **Hero section packed with clichés** (*"Supercharge your workflow with AI"*) | Customers finish reading without understanding what the app actually does for them. | State the core feature directly: *"Extract TikTok video subtitles into accurate text in three seconds."* |
| **7** | **Uncustomized system fonts** (`Times New Roman`, `Arial`) | Feels like an unfinished student project. | Adopt editorial-quality typography: `Geist Sans`, `Inter`, `Plus Jakarta Sans`, or `Cabinet Grotesk`. |
| **8** | **Pricing table with a single monotonous button** | Customers cannot distinguish the recommended plan. | Add a *"Most Popular"* badge and highlight the recommended card with a subtle illuminated border (`ring-2 ring-primary`). |
| **9** | **Completely blank dashboard (Blank Canvas)** | Users do not know what to do next and leave permanently. | Populate the dashboard automatically with mock demo data or a *"Create your first sample project in one click"* button. |
| **10** | **Oversized classic gray scrollbar** | Disrupts the entire modern Dark Mode aesthetic. | Use `no-scrollbar` or a thin, 4px rounded translucent gray custom scrollbar. |
| **11** | **Missing toast notifications after user actions** | Users save settings without knowing whether they were successfully saved. | Integrate a smooth toast library such as `sonner` or `react-hot-toast`. |
| **12** | **Form inputs do not receive automatic focus** | Forces the user to make an unnecessary additional mouse click. | Enable `autoFocus` on the primary input when a modal opens. |
| **13** | **Jerky mobile menu with no backdrop blur** | Text underneath the menu interferes visually when the page scrolls. | Apply `backdrop-blur-md bg-background/80` to the fixed header during scrolling. |
| **14** | **AI illustrations in a 3D clay-doll style** | Looks artificial and immediately suggests a hastily generated Midjourney image. | Use real product screenshots with rounded corners and soft shadows, or clean architecture diagrams. |
| **15** | **Oversized "Powered by Vercel / Lovable" text in the footer** | Signals that the application's brand has not been invested in. | Remove it or replace it with your personal or studio brand logo. |
| **16** | **Copy button without a confirmation check icon** | Users cannot tell whether code or a link was copied to the clipboard. | Replace the `Copy` icon with a green `Check` for two seconds after clicking. |
| **17** | **Abruptly opening modal dialog (missing scale effect)** | Makes the web application feel rudimentary rather than premium. | Add a subtle opening animation: `animate-in fade-in zoom-in-95 duration-200`. |
| **18** | **No keyboard shortcuts** | Slows down professional and power users. | Support `Cmd/Ctrl + K` for the Command Palette and `Esc` to close modals. |
| **19** | **Gray text on a dark gray background (poor luminance contrast)** | Strains the user's eyes and fails accessibility (a11y) testing. | Meet WCAG AA contrast standards: primary text `#fafafa`, secondary text light gray `#a1a1aa`. |
| **20** | **No illustrated empty state** | An empty list displays only a blank table with no instructions. | Display a muted icon and explanatory text: *"No data yet. Click the button below to add an item."* |

---

## 💎 PART 4: 20 UX MICRO-FEATURES FOR A PREMIUM SOFTWARE EXPERIENCE

These 20 small details can immediately transform your application from amateur AI-assisted software into professional commercial software:

```
[1. Skeleton Loader]     ──> Replace spinning loading indicators with softly shimmering interface skeletons.
[2. Optimistic UI]       ──> Update the interface instantly (Like/Bookmark/Toggle) before the server returns 200 OK.
[3. Undo Toast (3-5s)]   ──> When "Delete" is clicked, avoid an intrusive confirmation popup; delete immediately and offer an "Undo" button.
[4. Copy-to-Clipboard]   ──> Change the icon to a green 'Copied!' checkmark for 1.5s, accompanied by a subtle tick sound.
[5. Auto-Save Debounce]  ──> Automatically save the form 500ms after the user stops typing, with small text reading "Saved at...".
[6. Command Menu (⌘K)]   ──> Integrate `cmdk` for searching pages, switching themes, and executing quick actions via keyboard shortcuts.
[7. Smooth Theme Switch] ──> Switch Dark/Light mode without a white screen flash (use `next-themes`).
[8. Inline Form Errors]  ──> Show errors beneath inputs on blur, instead of accumulating errors until form submission.
[9. Haptic Feedback]     ──> Trigger subtle phone vibration for important interactions on mobile devices.
[10. Sticky Table Header]──> Keep column headers fixed at the top while scrolling lists hundreds of rows long.
[11. Dynamic Favicon]    ──> Switch the favicon to a red dot for new notifications or change the icon while a task is running.
[12. Page Transition]    ──> Create smooth page transitions with Framer Motion (150ms fade-in) without abrupt reloads.
[13. Smart Tooltips]     ──> Explain technical abbreviations on mouse hover (200ms opening delay).
[14. Auto-Scroll Bottom] ──> An AI chat automatically scrolls down when new tokens arrive, but stops if the user scrolls up.
[15. Breadcrumbs Path]   ──> Provide clear hierarchical navigation on deeply nested pages: Home > Projects > Settings.
[16. Password Visibility]──> Add an eye-icon toggle for reviewing the password just entered.
[17. Drag-and-Drop Area] ──> The file drop zone changes its border color and scales up slightly when a file is dragged over it.
[18. Retain Form State]  ──> Save form drafts to `localStorage` so content survives an accidental page refresh (F5).
[19. Relative Timestamps]──> Display "Just now," "5 minutes ago," or "2 days ago" rather than raw timestamps such as `2026-11-22T07:25`.
[20. Keyboard Esc Close] ──> Pressing `Escape` immediately closes all open modals, drawers, and dropdowns.
```

---

## 🎨 PART 5: 20 CLAUDE CODE ANIMATION STYLES (MILLEE.MD)

**Millee.md (92 videos)** recommends: *"Do not apply animation indiscriminately. Match each animation to the user's psychological context."*

| No. | Animation | Technical Description (CSS / Framer Motion) | Best Use Case |
|:---:|:---|:---|:---|
| **1** | **Spring Bounce** | Physical spring elasticity (`damping: 15, stiffness: 200`). | Call-to-action (CTA) buttons and Like icons when clicked. |
| **2** | **Staggered Fade-Up** | Child elements appear sequentially with a `0.05s` delay between them. | Feature lists and bento grids on landing pages. |
| **3** | **Card Hover Lift** | Cards rise slightly: `transform: translateY(-4px)`. | Product cards and blog article cards on hover. |
| **4** | **Subtle Glow Pulse** | A glowing border pulses every three seconds (`box-shadow blur`). | Pro trial activation buttons and promotional badges. |
| **5** | **Skeleton Shimmer** | A highlight moves across a light gray skeleton (`gradient translateX`). | Loading placeholders for images or articles. |
| **6** | **Drawer Slide-In** | A menu panel slides in from the right edge with natural acceleration. | Mobile product filters and shopping-cart details. |
| **7** | **Number Count-Up** | Numbers animate from zero to the actual value in 1.5s (`easing easeOutQuad`). | Impressive statistics (*"10,000+ users"*). |
| **8** | **Accordion Smooth Expand** | Height expands smoothly using `auto` via grid-template-rows. | Frequently asked questions (FAQ). |
| **9** | **Button Ripple Effect** | A ripple spreads from the exact mouse-click position. | Payment and form confirmation buttons. |
| **10** | **Shake on Error** | Three quick horizontal shakes indicate an invalid entry (`translateX(-6px)`). | Incorrect password fields and declined credit cards. |
| **11** | **Confetti Explosion** | Colorful confetti bursts across the screen. | Customers completing payment or reaching a milestone. |
| **12** | **Magnetic Cursor** | A button is subtly attracted toward the cursor when it comes within 20px. | The central primary button on a bespoke landing page. |
| **13** | **Text Reveal Shutter** | Text emerges from behind a mask (`overflow: hidden`). | Oversized hero headings. |
| **14** | **Tabs Active Pill Morph** | A pill-shaped background slides smoothly to the new tab (`layoutId="pill"`). | Category and filter tab switches. |
| **15** | **Badge Pulse Dot** | A green dot pulses to communicate online status. | Support staff avatars and API operational indicators. |
| **16** | **Modal Backdrop Blur** | The backdrop gradually blurs from 0px to 8px when the dialog opens. | Confirmation dialogs and login popups. |
| **17** | **Scroll Progress Bar** | A colored bar extends from 0% to 100% according to scroll progress. | Long technical documentation and detailed blog posts. |
| **18** | **Marquee Infinite Loop** | A strip of customer logos moves horizontally in an uninterrupted endless loop. | A section such as *"Trusted by engineers at Google, Meta..."*. |
| **19** | **Image Zoom-in Hover** | The image scales slightly to 1.05x inside a fixed frame on hover. | YouTube video thumbnails and hotel room photographs. |
| **20** | **Success Checkmark Draw** | An SVG completion checkmark draws itself from left to right. | A notification screen saying *"Update successful!"*. |

---

## 📝 PART 6: 20 AI SLOP WORDS AND WRITING PATTERNS TO REMOVE (YATES)

When AI writes copy for your website, it tends to use these clichés. Find and eliminate them:

1. **Delve into** $\to$ Replace with: *Explore / Look at / See*.
2. **Testament to** $\to$ Replace with: *Proof of / Shows that*.
3. **Tapestry of** $\to$ Replace with: *Collection / Mix of*.
4. **Beacon of hope** $\to$ Replace with: *Clear solution*.
5. **In today's fast-paced digital world** $\to$ **Remove this sentence entirely**.
6. **Seamlessly integrate** $\to$ Replace with: *Works with / Connects in 1 click*.
7. **Game-changer** $\to$ Replace with: *Saves 3 hours / Cuts costs by 50%*.
8. **Revolutionize the way you...** $\to$ Replace with: *Helps you do... faster*.
9. **It is important to remember that...** $\to$ Get straight to the point; avoid circumlocution.
10. **Bespoke solutions** $\to$ Replace with: *Custom-built*.
11. **Supercharge** $\to$ Replace with: *Speed up / Automate*.
12. **Unlock your potential** $\to$ Replace with the specific feature the user receives.
13. **Furthermore / Moreover / In conclusion** (Indicators of ChatGPT-style essay writing).
14. **The "Not only X, but also Y" construction** (Repeated across AI-generated descriptions).
15. **Indiscriminate use of em dashes (—)** in every short sentence.

---

## 🛠️ PART 7: MASTER LAUNCH AUDIT PROMPT (UI AUDIT PROMPT)

Before publishing the product to production, paste this prompt into Cursor or Claude Code so the agent can scan for and resolve issues:

```markdown
Act as a senior UI/UX and frontend audit specialist. Scan the entire project codebase and audit it rigorously against the following five criteria:

1. Eliminate AI Slop: Identify and remove every default purple gradient background, replace emoji icons with Lucide SVG icons, and ensure that typography consistently uses the brand's chosen fonts.
2. Check interface states: Every button that performs a network action must have a disabled state and loading spinner. Every data table must provide a skeleton loader and an instructional empty state.
3. Micro-features and UX polish: Integrate toast notifications for all CRUD operations, support Escape to close modals, and autoFocus the popup's first input.
4. Mobile experience: Check whether any element causes horizontal scrolling on a 375px mobile screen, and whether sliding menus have backdrop blur.
5. Remove AI writing patterns: Scan landing page files for clichés (delve, testament, seamless, supercharge) and replace them with concise copy accurately describing the feature.

List the files that require edits along with the precise code fixes!
```

---

## 🎨 PART 8: ANTI-AI SLOP DESIGN TASTE & PRACTICAL ANIMATION PRINCIPLES (LATEST UPDATE)

Synthesized from design lessons by **Alex Yates**, **Millee.md**, and **The Lazy Developer**:

### 1. Inspiration Beyond AI Slop: Web Design Museum (Alex Yates - #7710041509206314248)
- **The AI template slop problem:** Most landing pages generated by Cursor or Claude Code follow the same template: lifeless rounded bento boxes, neon purple backgrounds, and layouts devoid of personality.
- **Solution:** Visit `webdesignmuseum.org`, an archive of exceptional websites from the 1990s and early 2000s (Pepsi 1996, Xbox 2004, Simpsons 2000). Incorporate bold typography, asymmetrical layouts, brutalist grids, or retro styling into your prompts to distinguish your website from millions of nearly identical AI-generated sites.

### 2. The Art of Stillness in Motion Design (Millee.md - #7708051084354735380)
- **The AI coder's mistake:** AI coders lack aesthetic judgment by default and tend to fill every moment with animation, constantly scaling, flipping, and bouncing text until the interface is visually chaotic and users are distracted.
- **The principle of "knowing when NOT to animate":**
  - Apply motion only at genuine **emotional anchors** or **feedback events**: when users click submit, complete payment, or finish loading their first data.
  - Preserve intervals of visual silence so users can fully absorb the text and core functionality.

### 3. The AI-Assisted Developer's Resilience Under "Garbage Code" Criticism (The Lazy Dev - #7708165934099336481)
- **The reality of enterprise code:** Never be discouraged by claims that AI-assisted developers only generate low-quality AI code that fails enterprise standards. Even the largest technology corporations on the planet, with virtually unlimited budgets, maintain millions of lines of legacy code capable of causing global network outages lasting 27 hours.
- **The ultimate priority:** Focus completely on solving real customer problems, listening to feedback from real users, and shipping features to market every week.

---

## 🧩 PART 9: ANTI-SLOP DASHBOARD UI COMPONENTS AND STATES (`@paulcodes` & `@SETTIGATION`)

Visually synthesized from Admin Dashboard V5/V15 and Agentic Finance Dashboard examples:

### 1. A Crafted Statistics Card (`StatsCard` with Framer Motion + Lucide)
- Avoid lifeless flat cards or heavy borders; use a subtle glass surface (`glass-card p-6 rounded-2xl`), a gentle hover lift (`whileHover={{ y: -5 }}`), consistent thin icons from `lucide-react` (`ShoppingBag`, `Users`, `DollarSign`, `ArrowUpRight`), and clear typographic hierarchy (`text-sm text-white/60` for labels, `text-2xl font-bold` for metrics, `text-emerald-400` for percentage growth).
- **Color palette discipline:** Choose one context-appropriate primary color (such as Light Neutral Bento or Crimson Glass) instead of the default AI purple gradient.

### 2. Human-in-the-Loop Approval Queue ("Needs you") & Activity Log
- For applications with AI agents or automated financial tasks, separate the tabs clearly: **`All` | `Needs you [count]` | `Alerts [count]` | `Updates`**.
- Every item awaiting approval must display sufficient **risk context and waiting time** (e.g., `Waiting 4h 20m • Over $5,000`), alongside a consistent `Activity` table (`Who | What happened | Amount | Status pill [Approved / Declined / Done]`).

### 3. Connection State-Machine Toasts
- Do not simply display a generic error such as `"Network Error"`. Design a sequence of toasts with clear recovery actions:
  1. **Error:** `"Kraken did not answer — Retrying in 29 seconds. Nothing was sent, your agents are waiting safely."` + `[Retry now]` `[Details]` buttons.
  2. **Reconnecting:** Spinner + `"Reconnecting to Kraken — Checking the connection, this takes a second."`
  3. **Recovered / Actionable:** `"Kraken is back"` + download toast `"Activity log is ready [Download]"` + `"Rule turned on"`.
