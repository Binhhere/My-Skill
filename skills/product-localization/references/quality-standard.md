# Localization Quality Standard

## Research standard

Prefer evidence in this order:

1. Official platform, standard-setting body, or government terminology.
2. First-party target-market products serving the relevant industry.
3. Established target-market professional software products.
4. Dictionaries as supporting evidence only.

Inspect each term in its surrounding action and object. A technically correct noun may still be wrong for a navigation label, status chip, destructive dialog, or specialized operation.

Record the source URL, decision, and rationale for core terms. If credible sources disagree, resolve the difference against the actual user workflow. Do not use marketing claims as independent evidence of capability.

## Glossary schema

Lock these fields before bulk translation:

| Field | Meaning |
|---|---|
| Concept | Canonical source-language product concept |
| Preferred term | Default target-language term |
| Compact label | Term for tabs, chips, and buttons |
| Explanatory form | Term for contextual help, policy, and onboarding copy |
| Avoid | Literal, culturally unnatural, or ambiguous alternatives |
| Machine value | Technical identifier that must not change, if relevant |

At minimum, cover the product's core entities and roles, navigation, lifecycle states, recurring actions, numerical quantities, import/export, invitations, account deletion, and any high-risk terminology.

## Writing rules

- Match the target audience's professional register. Do not transfer English title case or word order mechanically.
- Prefer the verb users expect for the action, not a word-for-word noun conversion.
- Keep confirmations explicit about the object and consequence.
- Make errors calm, specific, actionable, and non-blaming.
- Keep status labels short and stable; explain nuance in supporting copy.
- Preserve placeholders, plural forms, quantity behavior, and user-entered text.
- Do not translate brand names, identifiers, encoded payloads, file extensions, or documented canonical machine-readable values.
- Do not invent features or claims to make a translation sound natural.

## Cultural UX checks

- Script and glyph coverage, regional glyph forms, font weight, and fallback behavior.
- Natural line breaking, punctuation, spacing, casing, text direction, and input method behavior.
- Name, address, phone, date, time, number, and currency presentation.
- Form order and label specificity.
- Politeness, honorifics, destructive wording, and support tone.
- Potential local ambiguity in icons, flags, colors, gestures, or imagery.

Display language names in their own scripts in the selector. Do not use a country flag as the only language identifier.

## Review checks

- Automated: catalog key parity, placeholders, pluralization, builds, static analysis, route coverage, data exchange round trips, and missing-fallback checks.
- Visual: compact phones, tablets or wide layouts, themes, text scaling, input methods, dialogs, selectors, and long content.
- Linguistic: core workflows reviewed in context by a fluent or native speaker.
- Legal/high-risk: terms, privacy, deletion, consent, security emails, and store claims receive appropriate human review before claims of production completeness.
