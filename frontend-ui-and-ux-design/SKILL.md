---
name: frontend-ui-and-ux-design
description: Device-aware frontend visual design and UI/UX guidance for building, reviewing, fixing, or redesigning websites, web apps, desktop interfaces, native apps, mobile-first products, and tablet experiences. Use for visual direction, information architecture, responsive behavior, dashboards, landing pages, forms, navigation, interaction states, accessibility, behavioral UX, design systems, AI-generated interface audits, and stack-specific implementation guidance. For web visual direction, prevent generic template-like output through a brief-led design read, proportional layout/motion/density choices, coherent systems, and pre-flight checks. Classify every task into shared knowledge plus desktop, handheld, or both so desktop assumptions are not applied mechanically to touch-first phone and tablet interfaces.
---

# Frontend UX Design

Use one device-aware workflow instead of treating every frontend as the same surface.

## Knowledge layers

Classify the target before loading detailed guidance.

### Common

Use `references/common.md` for principles that apply across all interfaces:

- task framing and information architecture;
- hierarchy, spacing, color, typography, icons, and surfaces;
- controls, forms, validation, microcopy, and states;
- behavioral UX, accessibility, trust, and autonomy;
- review of AI-generated or template-like interfaces.

Read this file for any substantial design, review, or implementation task.

### Desktop

Use `references/desktop.md` when the primary experience is operated with a pointer and keyboard or relies on a wide canvas:

- desktop browsers and desktop applications;
- dashboards, tables, analytics, admin systems, and dense tools;
- sidebars, top navigation, breadcrumbs, tabs, dialogs, drawers, and deep links;
- landing pages, marketing pages, and web visual direction;
- responsive web behavior from laptop to wide screens.

For a landing page, portfolio, editorial site, marketing surface, or visual redesign, also read `references/web-art-direction.md`. It supplies the web-specific brief analysis, visual-system, asset, motion, redesign, and pre-flight discipline that does not apply to every product interface.

Do not apply desktop density, hover-only behavior, or persistent sidebar assumptions to phone interfaces.

### Handheld

Use `references/handheld.md` when the primary experience is touch-first:

- phones, foldables, native apps, and mobile-first web apps;
- tablets used primarily by touch;
- bottom navigation, sheets, gestures, safe areas, reachability, keyboards, and OTP;
- adaptive phone-to-tablet layouts;
- SwiftUI, Jetpack Compose, React Native, and Flutter interfaces.

Treat tablet as handheld by default. Load both desktop and handheld guidance only when a tablet workflow is genuinely hybrid, such as a keyboard-and-pointer productivity app with multi-pane layouts.

### Adaptive or cross-device

For responsive products that must work well on both desktop and handheld:

1. read `references/common.md`;
2. read both device references;
3. define what changes by input mode, width, task scope, navigation, density, and container behavior;
4. do not merely shrink or stack the desktop interface.

Resolve conflicts by the actual input model and platform convention, not viewport width alone.

## Workflow

1. Identify the product, audience, primary task, risk level, stack, target devices, and whether the work is product UI, marketing/editorial web, or a redesign.
2. Classify the work as `desktop`, `handheld`, or `adaptive`.
3. Load only the relevant knowledge layers.
4. Inspect the existing product language, routes, components, tokens, assets, platform conventions, and constraints before proposing replacements.
5. For marketing/editorial web or a visual redesign, read `references/web-art-direction.md`, declare the design read, and set a proportional direction for layout variance, motion, and density.
6. Use searchable data when the task needs style, color, typography, chart, UX, landing-page, product, icon, performance, or stack-specific guidance.
7. For substantial motion design, gesture work, animation audits, or motion-code review, invoke `$web-and-app-animation`; for an explicit dependency choice, invoke `$frontend-package-chooser`; for high-stakes visual direction, a rigorous UI critique, durable `PRODUCT.md`/`DESIGN.md` documentation, or an evidence-based craft pass, invoke `$frontend-design-review-and-checks`.
8. Define a compact design plan before substantial implementation:
   - task and screen purpose;
   - content priority and navigation model;
   - palette and semantic color roles;
   - typography roles;
   - layout and interaction model;
   - one product-specific signature element;
   - required empty, loading, error, success, disabled, and destructive states.
9. Implement or propose the smallest coherent change that fixes the user problem.
10. Verify with the device-specific checklist before delivery. For marketing/editorial web or redesign work, also run the web-art-direction pre-flight.

If context is missing, infer conservatively from the project and state the assumption briefly. Do not ask for information that can be grounded from the codebase or existing interface.

## Web art-direction route

Apply `references/web-art-direction.md` only to landing pages, portfolios, editorial sites, campaign surfaces, and visual redesigns. It is a full fusion of device-aware frontend UX and anti-generic web art direction. Do not apply its composition rules mechanically to dashboards, operational tools, public-service transactions, native apps, or dense data UI.

## Searchable design data

Run commands from the skill folder.

### Device-aware search

```bash
python scripts/search.py "data table keyboard navigation" --device desktop --domain ux
python scripts/search.py "bottom navigation safe area" --device handheld --domain ux
python scripts/search.py "dark trustworthy asset management" --device all --design-system -p "Project Name"
```

`--device desktop` searches common knowledge plus desktop-specific UX data.

`--device handheld` searches common knowledge plus phone and tablet UX data.

`--device all` searches every layer and is useful for adaptive products.

### Domains

- `product`
- `style`
- `typography`
- `color`
- `chart`
- `ux`
- `icons`
- `landing`
- `react`
- `web`

The `landing`, `react`, and `web` domains are primarily desktop or web-oriented. Use them for handheld work only when the task truly overlaps with responsive web implementation.

### Desktop stacks

- `html-tailwind`
- `react`
- `nextjs`
- `astro`
- `vue`
- `nuxtjs`
- `nuxt-ui`
- `svelte`
- `shadcn`

```bash
python scripts/search.py "accessible combobox" --device desktop --stack react
```

### Handheld stacks

- `swiftui`
- `jetpack-compose`
- `react-native`
- `flutter`

```bash
python scripts/search.py "keyboard-safe form and sheet" --device handheld --stack react-native
```

### Design-system generation

```bash
python scripts/search.py "B2B rental operations dashboard" --device desktop --design-system -p "Project Name"
python scripts/search.py "warehouse transfer mobile app" --device handheld --design-system -p "Project Name"
```

Persist a reusable system inside the active project, not inside this skill:

```bash
python scripts/search.py "warehouse operations" --device handheld --design-system --persist -p "Project Name"
```

## Visual examples

Open images only when text is insufficient for a visual judgment.

- Shared examples are indexed in `references/common.md`.
- Desktop examples are indexed in `references/desktop.md`.
- Handheld examples are indexed in `references/handheld.md`.

Do not inspect every image by default. Open only the comparisons relevant to the current decision.

## Build and redesign rules

Ground visual direction in the product's real domain, users, workflows, evidence, and brand tone. Avoid generic AI defaults and unsupported decorative features.

Spend boldness in one place and keep the rest disciplined. A signature element must be connected to the product rather than added as arbitrary decoration.

Preserve working conventions that are clear, accessible, and appropriate. Do not redesign merely to make the interface look less AI-generated.

For web pages, use the art-direction reference to check visual rhythm, asset truthfulness, interaction purpose, mobile collapse, and redesign preservation. Do not substitute visual novelty for a usable information architecture.

Do not invent data, metrics, customer outcomes, routes, backend capabilities, or comparison semantics to imitate a reference.

## Review output

For a UI/UX review, provide:

1. target classification: desktop, handheld, or adaptive;
2. strengths worth preserving;
3. findings grouped by structure, interaction, visual language, states, and product presentation;
4. evidence from the current interface or code;
5. a redesign plan ordered by impact and dependency;
6. accessibility and device-specific risks;
7. verification steps.

For implementation work, synthesize search findings into concrete choices. Do not dump raw CSV search results unless requested.

## Final verification

Always verify common requirements:

- screen purpose and next action are clear;
- hierarchy and action priority are visible;
- controls have complete states and feedback;
- loading, empty, error, success, disabled, and destructive states are covered;
- labels, validation, and microcopy explain outcomes and recovery;
- contrast, focus, semantic structure, scalable text, and reduced motion are supported;
- defaults, pricing, warnings, permissions, and comparisons are truthful and non-coercive;
- fixed or floating controls do not cover critical content.

Then apply the relevant device checklist from `references/desktop.md` or `references/handheld.md`.

For marketing sites, portfolios, and visual redesigns, run the pre-flight in `references/web-art-direction.md` after the common and device-specific checks.
