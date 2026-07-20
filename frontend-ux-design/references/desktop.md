# Desktop and Wide-Screen UI/UX Knowledge

Use this reference for desktop browsers, desktop applications, laptop-first tools, wide dashboards, data-dense admin systems, and interfaces primarily operated with a pointer and keyboard. Read `common.md` first.

Do not use desktop density, hover behavior, sidebar assumptions, or two-dimensional scanning as defaults for phone and touch-first tablet interfaces.

## Contents

1. Desktop interaction model
2. Wide-screen layout and density
3. Navigation and information architecture
4. Pointer and keyboard behavior
5. Dashboards, tables, and analytics
6. Desktop forms
7. Dialogs, drawers, popovers, and pages
8. Responsive web adaptation
9. Landing pages and visual direction
10. Reviewing desktop product and marketing UI
11. Desktop stack routing
12. Desktop visual examples
13. Desktop review checklist

## 1. Desktop interaction model

Desktop interfaces can support:

- precise pointer input;
- hover as supplementary feedback;
- persistent keyboard access;
- wider simultaneous context;
- denser comparison;
- multi-column scanning;
- stable URLs, browser history, deep links, and multiple windows.

Use these capabilities only when they help the task. Do not increase density simply because space is available.

Identify whether the experience is primarily:

- a marketing or content page;
- a productivity application;
- an admin or operations tool;
- an analytics or monitoring surface;
- a creation environment;
- a responsive web application shared with mobile.

Each type requires a different balance of density, navigation persistence, and visual expression.

## 2. Wide-screen layout and density

A desktop layout may scan in two dimensions when users compare objects, columns, states, or tools. Use grids and columns to communicate relationships rather than to fill the viewport.

- Align related edges and repeated columns.
- Keep content width appropriate to reading and task complexity.
- Let tables, timelines, canvases, or editors use width when it improves comparison.
- Avoid stretching short forms or prose across the entire screen.
- Keep primary actions near the object or scope they affect.
- Preserve visible hierarchy when several panels coexist.

Use split views when users genuinely benefit from keeping a source and detail, list and preview, or controls and canvas visible together. Do not create permanent side panels for low-frequency content.

For dense interfaces, reduce ornament before reducing legibility. Restraint in shadows, card borders, and decoration creates room for useful information.

## 3. Navigation and information architecture

Use persistent primary navigation for stable, high-frequency destinations.

A sidebar works well when:

- several product destinations must remain visible;
- labels are important;
- vertical space is less constrained than horizontal space;
- nested groups or workspace switching are meaningful.

A top navigation works well when:

- the destination set is small;
- content benefits from full width;
- the experience is closer to a site than a complex tool.

Move low-frequency account actions such as profile, billing, usage, and settings into a clearly labeled account menu when this improves focus without harming discoverability.

Do not preserve a route merely because a generator created it. Each destination must represent a distinct task, information space, or permission boundary.

Use breadcrumbs for location in a deep hierarchy and tabs for switching between sibling views at the same level. Do not use tabs to imitate a deep path or breadcrumbs for simple peer switching.

Preserve active states, predictable back behavior, addressable routes, and keyboard access.

## 4. Pointer and keyboard behavior

Hover can preview affordance or reveal secondary detail, but it must not be the only way to discover essential functionality.

For clickable elements:

- use an appropriate pointer cursor where the platform expects it;
- provide hover, pressed, focus, disabled, and loading states;
- keep the hit target larger than the visible icon when needed;
- preserve visible focus even when hover styling exists.

Support logical tab order, skip links where useful, keyboard activation, escape behavior for overlays, and predictable focus return.

Use keyboard shortcuts only for frequent tasks, expose them through menus or help, avoid conflicts with browser and assistive-technology shortcuts, and provide a non-shortcut path.

## 5. Dashboards, tables, and analytics

Every metric must support a decision. Remove KPIs that repeat a number without adding comparison, trend, status, threshold, or context.

Select charts by the analytical question, not by novelty. Search chart guidance before choosing a visualization:

```bash
python scripts/search.py "trend over time" --domain chart --device desktop
```

Use microcharts for compact trend context. Use maps only when geography is material. Use part-to-whole charts only for a small number of clear proportions. Provide labels or a table alternative when exact values or accessibility require them.

For data tables:

- align comparable numbers to a shared right edge or decimal position;
- use tabular numerals when proportional digits visibly jitter;
- keep descriptive text left-aligned unless locale requires otherwise;
- preserve column headers during long scans when useful;
- expose sorting, filtering, and selection states clearly;
- keep row actions discoverable without making every row visually noisy;
- use horizontal scrolling or column prioritization deliberately rather than compressing data into illegibility.

Keep frequent, time-sensitive, safety-critical, or primary actions visible. Move infrequent row-level actions into an overflow menu when labels remain understandable.

## 6. Desktop forms

Wide desktop tools may use aligned horizontal label-and-field layouts when labels are predictable and the form is dense. Prefer labels above fields for ordinary forms, long labels, responsive layouts, or localization-heavy products.

Do not stretch input fields beyond the expected value length merely to fill a column.

Use multiple columns only when fields are short, logically related, and the reading order remains clear. Keep consequential or error-prone forms on a stable vertical path.

Desktop autocomplete and comboboxes must support pointer, keyboard, and assistive-technology interaction. Keep the current query visible and preserve selection after filtering.

Use inline validation for local problems and a summary when several errors must be resolved across a long form. Move focus or scroll to the first invalid field without hiding the remaining issues.

## 7. Dialogs, drawers, popovers, and pages

Choose the container from task scope and context dependence.

### Popover

Use for a small contextual choice, compact menu, tooltip-like detail, or lightweight control set attached to a trigger.

### Dialog or modal

Use for a bounded task, confirmation, or short edit that can be completed without leaving the current context.

Do not turn a dialog into a miniature application. Avoid long multi-section forms, deep navigation, or extensive reference content inside a modal.

### Drawer or side panel

Use when users benefit from keeping the underlying list, canvas, or object visible while reviewing details or making a bounded edit. Ensure the remaining workspace is still useful.

### Full page

Use for multi-step work, dense reference material, creation flows, tasks requiring stable URLs, long keyboard sessions, or workflows with several sections and secondary actions.

Overlays must have accessible titles, predictable dismissal, focus containment where appropriate, escape behavior, and focus return to the trigger.

## 8. Responsive web adaptation

Responsive design is not a sequence of scaled screenshots. Define what changes as width, pointer precision, and input mode change.

For each breakpoint or layout mode, specify:

- navigation transformation;
- column and panel behavior;
- content priority;
- action placement;
- table strategy;
- overlay behavior;
- typography and spacing adjustments;
- touch target requirements when coarse input is present.

Do not hide essential actions merely because the viewport narrows. Move them to a suitable location or container.

When adapting a desktop product to mobile, load `handheld.md` and redesign task scope instead of only stacking columns. A tablet may use a desktop-like multi-pane layout while still requiring handheld touch, safe-area, and keyboard rules.

Test at representative narrow, medium, laptop, and wide widths. Also test with zoom, long labels, large text, actual data, and both pointer and touch when supported.

## 9. Landing pages and visual direction

Ground the page in the product's real subject, users, materials, workflows, evidence, and brand tone.

Before implementation, define a compact design plan:

- palette with named roles;
- display, body, and utility typography roles;
- layout concept and scan path;
- one signature element tied to the product;
- the real product evidence the page will show.

The hero must state the page's thesis. Lead with the most characteristic proof or idea from the product's world: a focused headline, real screenshot, interactive demo, workflow crop, result, or visual object.

Do not default to a large number, small label, gradient, and generic supporting statistics unless that structure genuinely fits the brief.

Typography carries personality. Choose display and body roles deliberately and use a controlled type scale. Structural devices such as numbering, labels, dividers, or timelines must encode real content structure rather than decorate it.

Use motion deliberately. One orchestrated moment often communicates more than scattered hover and scroll effects. Respect reduced motion and do not let animation conceal weak content.

Prefer real product evidence over generic feature icon grids:

- product screenshots;
- focused workflow crops;
- annotated states;
- real analytics or result views;
- short demonstrations;
- before-and-after outcomes that can be substantiated.

Do not fabricate screens, metrics, capabilities, customers, or outcomes.

## 10. Reviewing desktop product and marketing UI

### Desktop product interfaces

Look for:

- repeated dashboard modules across unrelated pages;
- sidebars with destinations that do not represent distinct tasks;
- excessive card grids where lists, tables, or grouped sections would scan better;
- row actions that overwhelm the primary task;
- modals used for complex workflows;
- wide layouts that still behave like stretched mobile screens;
- missing keyboard, hover, focus, deep-link, or browser-history behavior.

### Billing and plan pages

Emphasize price, billing interval, important limits, intended customer, and the real difference between plans. Show total cost, discount duration, renewal terms, payment method, invoices, and usage clearly.

Do not let plan names, decorative badges, or a visually dominant recommendation hide the actual decision criteria.

### Dashboards

Ask what decision each metric, chart, filter, and comparison enables. Do not add comparison controls when the data model has no meaningful entities, periods, campaigns, or segments to compare.

### Landing pages

Verify that marketing claims match the application, screenshots are current, crops are legible, and the visual language is coherent with the product users will receive.

## 11. Desktop stack routing

Desktop and web stacks:

- `html-tailwind`
- `react`
- `nextjs`
- `astro`
- `vue`
- `nuxtjs`
- `nuxt-ui`
- `svelte`
- `shadcn`

Examples:

```bash
python scripts/search.py "accessible data table" --device desktop --stack react
python scripts/search.py "responsive navigation" --device desktop --stack html-tailwind
python scripts/search.py "landing page product evidence" --device desktop --domain landing
```

Use `--design-system --device desktop` for a desktop or web-focused design-system recommendation.

## 12. Desktop visual examples

- Grid alignment: `../assets/visual-examples/desktop/grid-alignment-good-vs-bad.png`
- Numeric columns: `../assets/visual-examples/desktop/numeric-column-alignment.png`

Use the shared examples in `common.md` for hierarchy, color, typography, controls, forms, and states.

## 13. Desktop review checklist

- Does the interface use wide space for comparison or context rather than empty stretching?
- Is density appropriate to the users' frequency and expertise?
- Are primary destinations stable and low-frequency account actions separated appropriately?
- Do breadcrumbs, tabs, sidebars, and top navigation match the information architecture?
- Are hover and keyboard behavior supplementary rather than required for discovery?
- Are focus order, escape behavior, deep links, and browser history predictable?
- Do metrics and charts support real decisions?
- Are numeric columns, tables, filters, sorting, selection, and row actions easy to scan?
- Are forms readable and aligned without stretching fields or creating a zig-zag path?
- Is each popover, dialog, drawer, or page chosen according to task scope?
- Does responsive behavior define task and component changes rather than only size changes?
- Does the visual direction come from the product rather than from a generic template?
