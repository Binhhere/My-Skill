# Localization Surface Map

Use this routing checklist with the actual repository structure. Do not assume a particular framework, database, directory layout, or feature set.

## Application UI

- Canonical source-language catalog and existing translated catalogs.
- Supported locale registry, runtime locale delegates, language selectors, locale persistence, and startup behavior.
- All user-visible text: labels, buttons, navigation, success/error messages, confirmations, empty states, validation, notifications, accessibility labels, and dynamic content.
- Text in graphics, date/time/number formatting helpers, currency and units, pluralization, and locale-sensitive input.
- Search source files for hard-coded strings and logic that assumes only two languages.

Verify language switching and persistence before and after authentication, where applicable. Confirm localized policy and support links choose the correct public route.

## Typography and responsive layout

- Font assets, licensing, locale-specific font selection and fallback.
- Application themes, website typography, regional script variants, weights, and text metrics.
- Language selector labels, natural line breaks, text scaling, contrast, keyboard/IME behavior, and text direction.

Check actual glyph coverage, not just the existence of a fallback font. Test narrow and wide screens.

## Import/export and data exchange (if applicable)

- Spreadsheet/CSV instructions, visible headers, examples, and validation, preview, correction, and retry messages.
- Canonical file extensions, schema, identifiers, codes, and documented accepted values.
- Decoders and format-specific aliases, where supported.

Keep machine values stable unless the data contract is deliberately versioned. Verify Unicode, mapping, locale-sensitive numeric values, round trips, and failure behavior on representative files.

## Server-delivered and authentication content

- Notification/announcement templates, locale selection, constraints, API response formats, and fallbacks.
- Sign-in, password-reset, verification, security and transactional emails: body text, subjects, links, and accessible rendering.

Use forward-compatible migrations for schema changes and verify authorization boundaries. Decide whether each message is locale-aware, uses multilingual copy, or has an explicit, reviewed fallback. Document and test that choice. Do not assume translating the client UI changes server-generated content.

## Public website and policies

- Localized navigation and footer, language switching, marketing pages, support pages, help, policy routes, and account deletion instructions, as applicable.
- Form labels and validation, interactive state, accessibility attributes, localized URLs, callback pages, and text in graphics.
- Page titles/descriptions, canonical URLs, HTML language attributes, alternate-language links (including `hreflang` when appropriate), and sitemaps.

Build and inspect representative routes. Verify deep links and locale-preserving navigation. Avoid publishing unreviewed legal or privacy text as approved legal copy.

## Distribution and external surfaces

- Each supported store's locale identifiers, title, short/full description, release notes, screenshots and captions.
- Public invitations, onboarding materials, support content, and account deletion instructions.

Repository changes do not prove that an external dashboard, store listing, or production deployment changed. Record those surfaces separately until they are directly updated and verified.

## Verification matrix

| Surface | Verify | Evidence |
|---|---|---|
| App UI | Key coverage, interpolation, pluralization, switching/persistence | Automated tests and representative screens |
| Formatting and fonts | Locale formats, glyphs, text direction, accessibility | Locale-specific tests and visual smoke checks |
| Data exchange | Unicode parsing, IDs preserved, success/error round trips | Representative import/export tests |
| Server messages and email | Correct locale, subject/body rendering, links, fallback | Rendered sample and integration evidence |
| Public site | Routes, navigation, metadata, accessibility | Build and route/link checks |
| Distribution | Localized store copy and media | Direct platform verification |
| High-risk text | Native review, qualified legal review where needed | Documented review status |
