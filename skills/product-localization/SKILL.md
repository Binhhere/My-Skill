---
name: product-localization
description: Add, audit, or complete a product language across application UI, marketing and policy websites, data exchange, server-delivered messages, authentication emails, and distribution channels. Use for locale rollouts, translation quality reviews, cultural UX adaptation, and localization QA.
---

# Product Localization

Create a complete, usable product language, not merely a translated string file. Preserve current product behavior, information architecture, and visual identity unless localization correctness requires a responsive, accessibility, or typographic adjustment.

This skill is a public-safe adaptation of a personal product-localization workflow. It is framework-neutral and contains no private product source, architecture, or domain-specific implementation details.

## Required references

Read these before editing:

- [Localization surface map](references/surface-map.md) to identify relevant product surfaces.
- [Localization quality standard](references/quality-standard.md) for research, glossary, writing, and review.
- [Japanese locale guidance](references/ja.md) when the target is Japanese.

Read the repository's own instructions and current canonical product documentation. Current code and maintained product documents outrank generic guidance in this skill.

## Workflow

### 1. Resolve the locale

- Identify the BCP 47 language tag and the locale identifiers required by supported distribution platforms.
- Prefer a language-only tag unless regional differences materially affect language, formatting, law, or the product's audience.
- Resolve audience and terminology questions from the product context and first-party market research. Ask the owner only when a consequential choice remains unresolved.

### 2. Audit before editing

- Preserve unrelated user changes. Identify the canonical source language and all supported locales.
- Inventory UI, public pages, data exchange, server-side content, distribution copy, and relevant tests using the surface map.
- Search for hard-coded user-visible copy, binary language branches, formatting assumptions, embedded text in images, and unsupported fonts.
- For simple JSON string catalogs, the bundled read-only helper can check key parity and blank translations:

  ```bash
  python <skill-directory>/scripts/audit_locale_catalogs.py --source locales/en.json --target locales/fr.json --strict
  ```

  Replace <skill-directory> with this skill's path and the catalog paths with those of the product. Add --simple-placeholders for ordinary {name} tokens. Adapt the audit to the actual localization format. For ICU messages, plurals, or other complex resource types, use the framework's native tooling. The helper does not establish linguistic quality or replace a full surface audit.

### 3. Research the language in context

- Consult official standards, platform terminology, government guidance, and first-party products serving the target market.
- Examine how local practitioners name the same concepts in real workflows, not just dictionary entries.
- Determine the appropriate professional register, politeness, capitalization, punctuation, date and number conventions, line breaking, and accepted loanwords.
- Record direct public source links for material terminology decisions.

### 4. Lock a glossary before bulk translation

- Record the canonical English concept, preferred term, compact label, explanatory form, and terminology to avoid.
- Include immutable values when they matter to localization. Keep brand names, technical identifiers, format tokens, placeholders, email addresses, and URLs unchanged unless the owning platform requires a different representation.
- Translate human-readable labels, not machine-readable values. Preserve the original form of user-supplied names and data.

### 5. Implement every applicable surface

- Use the product's existing localization architecture and apply the glossary consistently.
- Do not accept silent source-language fallback or concatenate translated sentence fragments.
- Preserve placeholders, plural categories, interpolation, and formatting behavior; verify them with real examples.
- Use forward-compatible schema changes when server data requires them. Never rewrite an applied migration. Verify authorization and backward compatibility when applicable.
- Localize public links for terms, privacy, consent, support, and account deletion where those surfaces exist.
- Keep imported/exported canonical data values stable unless the product explicitly versions a new format.

### 6. Adapt cultural UX without redesigning the product

- Provide suitable glyph coverage and locale-specific font fallbacks.
- Adjust wrapping, line height, letter spacing, control width, and truncation only where needed.
- Verify narrow phones, wide or tablet layouts, light/dark themes, text scaling, keyboard/input methods, and accessibility labels.
- Prefer flexible controls to reducing text size. Support right-to-left directionality and bidirectional text when relevant.

### 7. Verify completeness

- Repeat the inventory and catalog audit after implementation. Require key and placeholder parity, the appropriate unit tests, static analysis, build checks, and route and alternate-language link checks.
- Verify locale formatting, language switching and persistence, import/export round trips where applicable, and server-delivered messages and emails.
- Build the app and website for the actual release targets. Where relevant, generate the release package or store artifacts and smoke-test a representative installation on a supported device.
- Inspect at least one complete user journey, including validation, empty states, confirmations, and failure handling.
- Distinguish completed repository work from unverified live store listings, emails, deployed routes, or other external services.
- Flag legal, privacy, security, distribution, or high-risk copy that still needs native-speaker or qualified human review. Machine translation is a draft, not evidence of such review.

### 8. Report the results

State the surfaces completed, tests actually run and their outcomes, any owner-approved fallback, and remaining native or legal review. Do not report the language as complete while applicable surfaces silently use an unintended fallback.

## Completion contract

A locale is complete only when the applicable UI, public and policy routes, data exchange, server-delivered content, authentication and security communications, metadata, locale formatting, fonts, supported layouts, and distribution materials have been handled, or an explicit owner-approved exception has been documented.
