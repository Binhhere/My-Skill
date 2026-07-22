# Web Art Direction for Marketing, Portfolio, and Redesign Work

Use this reference with `common.md` and `desktop.md` for landing pages, portfolios, editorial sites, campaign surfaces, and visual redesigns. Also load `handheld.md` whenever the result must work on phones or touch-first tablets.

Do not apply this reference mechanically to dense operational UI, public-service transactions, native apps, or data-heavy tools. Those surfaces need clarity, task completion, and platform conventions before expressive composition.

## Contents

1. Establish the design read
2. Choose the visual foundation
3. Build a coherent visual language
4. Compose the page around evidence
5. Use assets and copy honestly
6. Add interaction and motion deliberately
7. Adapt the art direction across devices
8. Redesign without accidental breakage
9. Run the web pre-flight

## 1. Establish the design read

Before designing, identify:

- page kind: landing, portfolio, editorial, campaign, or redesign;
- audience and the decision they need to make;
- brand assets, references, product evidence, and current visual language;
- quiet constraints: accessibility, regulation, trust, performance, SEO, localization, or a conservative audience;
- whether the work preserves an existing brand or establishes a new visual language.

State a one-line design read before substantial visual work. Use this format:

`Reading this as: [page kind] for [audience], with a [design language], grounded in [brand/product evidence or chosen system].`

Infer from existing material whenever possible. Ask one focused question only when two genuinely different directions would materially change the work.

Set three proportional directions, expressed in plain language or on a 1-10 scale:

- **Layout variance**: predictable and structured to asymmetric and expressive.
- **Motion intensity**: static feedback to choreographed storytelling.
- **Visual density**: sparse editorial pacing to compact information-rich composition.

Treat them as constraints, not targets. A trust-first page may need low variance and restrained motion. A creative portfolio may need stronger composition. Never force “premium” to mean dark, sparse, animated, or asymmetrical.

## 2. Choose the visual foundation

Start with the project that exists.

1. Preserve a coherent existing system unless the brief authorizes a change.
2. When the domain calls for an official design system, verify the product fit, official documentation, license, accessibility model, and installed dependencies before adding it.
3. When the direction is an aesthetic rather than a system, say so honestly. Use the existing stack and tokens rather than pretending that an inspiration has an official component package.
4. Do not mix unrelated design systems for visual novelty. Define one token model for color, typography, spacing, radii, elevation, focus, and motion.

Examples of system-fit reasoning:

- A public-sector service may need its mandated or recognized system.
- A Shopify embedded app should respect Shopify surface conventions.
- A technical product may benefit from its established component library rather than a decorative marketing treatment.
- A portfolio may need native CSS and a small set of owned components, not a large UI library.

Do not assume React, Next.js, Tailwind, an icon library, or an animation package. Inspect the project first. Add a dependency only when its user-facing value and maintenance cost justify it.

## 3. Build a coherent visual language

### Typography

Assign display, body, utility, numeric, and code roles only when the content needs them. Choose type for audience, readability, licensing, platform support, and brand, not because a font is fashionable or absent from the previous page.

Use a controlled scale and line length. Check actual words, long translations, italics, ascenders, descenders, and text scaling. Do not fake personality through random font-family changes, arbitrary letter spacing, forced line breaks, or tiny uppercase labels above every section.

Use serif, mono, italic, or kinetic type only when the content and brand support it. A type contrast must make a semantic or compositional contribution, not merely signal “creative.”

### Color, theme, surface, and shape

Define named semantic roles: canvas, surface, elevated surface, primary text, secondary text, border, focus, success, warning, danger, and accent. Keep accents purposeful and status colors semantic.

Do not default to purple glows, beige-and-brass “luxury,” black-on-everything, or a generic gradient. Those choices are valid only when grounded in the brief or brand. Keep warm/cool neutrals, contrast, and theme changes intentional.

Use a clear radius and elevation logic. Cards should express grouping, independence, or elevation. Prefer spacing, alignment, dividers, and section structure when a container adds no meaning. Avoid nested cards and untinted black shadows on light surfaces.

If supporting light and dark modes, define tokens and verify hierarchy, focus, imagery, and contrast in both. A deliberate single-theme site is valid when it is brand-appropriate and accessible. Do not insert unmotivated inverted sections halfway through a page.

### Anti-template discipline

Do not reach automatically for a centered hero, three identical feature cards, generic glass panels, fake dashboards, stock metrics, or repeated small-label-plus-heading patterns.

Use a recognizable visual device only when it serves the page's story. Good devices include a product crop, a material close-up, a workflow transition, a typographic idea, or a compositional rule tied to the brand. Spend boldness in one or two places and keep the rest disciplined.

## 4. Compose the page around evidence

### Hero and page thesis

The hero must make the page's primary value, audience, and next action understandable without accidental clipping, crowding, or forced scrolling. Pair headline scale, copy length, media size, navigation height, and viewport behavior as one composition.

Prefer the strongest available proof: a real product screen, workflow crop, product object, meaningful result, short demonstration, or brand-specific visual. A text-only hero can work for an editorial or manifesto direction, but it must be intentional rather than a missing asset.

Keep primary actions distinct. Do not repeat the same CTA under different labels. At supported widths, ensure action labels remain readable, tappable, and free of accidental wrapping or collision.

### Section rhythm and layout families

Give every section a job: explain the product, show proof, answer a risk, reveal a workflow, establish credibility, or invite action. Remove sections that only repeat the headline in a new layout.

Vary composition when it improves the reading journey. Do not create empty bento cells, alternate image/text rows indefinitely, add numbered labels without structural meaning, or use dividers and micro-labels as decoration. A repeated layout is acceptable when repeated content genuinely needs comparison.

For a grid, use exactly the amount of structure the content needs. Avoid equal-card grids when the items differ in importance, but do not force asymmetry where comparison is the point. Let image treatment, background, scale, and grouping create hierarchy only when those differences express content.

Manage density by the reader's task. Summarize long evidence, specifications, awards, or testimonials into useful groups and offer access to detail. Do not turn marketing pages into data dumps, and do not hide the information a buyer genuinely needs to decide.

## 5. Use assets and copy honestly

Use real, licensed, approved, or clearly marked placeholder assets. Prefer:

- current product screenshots and focused workflow crops;
- real product photography or provided brand assets;
- generated visual assets only when appropriate and clearly within the task;
- a functioning component preview when it demonstrates real behavior.

Never fabricate customer logos, testimonials, analytics, metrics, product capabilities, route states, or precise specifications. Do not simulate a screenshot with decorative rectangles when a real screen, a meaningful component, or an explicit placeholder would be more honest.

Treat logo walls as evidence, not filler. Use only brands the product may truthfully name, retain accessible text alternatives, and do not add invented industry labels to make the row look busier.

Read all visible copy before delivery. Replace unsupported claims, generic startup language, filler metaphors, fake precision, and unclear references with concrete, truthful language. Use punctuation naturally; do not impose stylistic character bans that damage clear writing.

## 6. Add interaction and motion deliberately

Every animation needs a stated job: establish hierarchy, reveal a relationship, provide feedback, preserve spatial continuity, or support a narrative. If it has no job, remove it.

Prefer the smallest motion technique that works. Use CSS transitions or platform-native behavior for simple feedback; use the project’s existing animation approach for UI transitions; use heavier scroll or canvas techniques only for a clearly justified storytelling surface.

Before importing a library, inspect the project. Isolate expensive or client-only motion, clean up listeners and observers, and avoid competing libraries in the same component tree. Do not drive per-frame visual work through application state. Prefer compositor-friendly `transform` and `opacity` changes and reserve layout space for images, fonts, and embeds.

Honor reduced-motion preferences. The complete page must remain understandable and usable with motion disabled. Avoid scroll hijacking, perpetual animation, custom cursors, magnetic effects, marquees, and parallax unless they provide enough value to justify their accessibility and performance cost.

## 7. Adapt the art direction across devices

Read `handheld.md` for any touch-first or responsive work. High-variance desktop composition must collapse deliberately, not merely shrink.

- Define the mobile order, media crop, navigation behavior, touch targets, safe-area handling, keyboard behavior, and primary action placement for each complex section.
- Preserve the page thesis and evidence while reducing nonessential decoration, competing motion, and wide-screen-only empty space.
- Do not require hover, horizontal wheel behavior, precision dragging, or animation to discover essential content.
- Test narrow, medium, laptop, and wide widths with long labels, large text, actual imagery, and both touch and pointer behavior where supported.

## 8. Redesign without accidental breakage

Classify the work before changing it:

- **Preserve**: evolve the existing brand and structure with the least risky changes.
- **Overhaul**: introduce a new visual language while retaining approved content and information architecture.
- **Greenfield**: establish both the visual language and structure from the brief.

Audit before touching implementation:

- brand tokens, logo treatment, typography, imagery, and distinctive interactions;
- routes, anchors, primary navigation, conversion paths, forms, analytics, SEO metadata, and structured data;
- accessibility behavior, keyboard paths, focus states, content meaning, and legal or consent copy;
- current visual debt, performance issues, stale assets, and patterns worth preserving.

State what will change and what will remain stable. Modernize in increasing-risk order: typography, spacing/rhythm, token calibration, component states, key-section composition, then structural replacement. Do not silently change URLs, nav labels, form fields, tracking hooks, claims, product meaning, legal content, or brand marks.

## 9. Web pre-flight

Before delivery, verify:

- The design read matches the actual audience, constraints, brand, and available evidence.
- The chosen system or aesthetic is honest, coherent, and compatible with the project.
- Layout variance, motion, and density are intentional and appropriate rather than default “premium” styling.
- Typography, color, radius, surface, and focus decisions form a repeatable visual language.
- The hero communicates the thesis and next action without broken navigation, clipping, crowding, or misleading proof.
- Section rhythm supports the story; grids, labels, cards, and dividers encode real structure rather than filler.
- CTAs, forms, loading, empty, error, success, disabled, and destructive states are truthful, accessible, and complete.
- Screenshots, logos, testimonials, metrics, claims, and placeholders are real, approved, or explicitly labeled.
- Motion is motivated, reduced-motion-safe, performant, and absent where it adds no value.
- Handheld adaptation is intentional; essential content and actions do not depend on desktop composition or hover.
- A redesign preserves approved routes, information architecture, content meaning, tracking, accessibility, SEO, and legal constraints.
