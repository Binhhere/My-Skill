# Japanese (`ja`) Localization Guidance

## Locale configuration

- Use BCP 47 `ja` for Japanese unless platform requirements or regional needs call for a different tag.
- Use HTML `lang="ja"` for Japanese pages and Google Play locale `ja-JP` when targeting its Japanese listing.
- Display the language as `日本語`.
- Use Gregorian year-month-day date ordering unless the product's requirements explicitly call for Japanese eras.

## Voice and register

- Authenticated business applications: calm, compact, natural professional Japanese.
- Navigation labels and statuses: nouns or short state descriptions without repetitive politeness endings.
- Buttons: direct, recognizable actions such as `保存` (Save), `編集` (Edit), and `削除` (Delete).
- Help, empty states, and errors: a neutral `です／ます` style with an explicit next step where possible.
- Confirmations: use natural `〜しますか？` questions, naming the affected object and consequence.
- Public marketing and onboarding: warmer, more polite language appropriate to the target audience.
- Avoid excessive padding such as repeated `恐れ入りますが`, `させていただきます`, or `お願いいたします`.

## Glossary examples

These are illustrative cross-product choices. Validate them against the actual industry, UI context, and platform instead of assuming they are a universal glossary.

| Concept | Example Japanese | Context or caution |
|---|---|---|
| Save | `保存` | Short action label |
| Settings | `設定` | General settings navigation |
| Search | `検索` | Use for search rather than browsing |
| Loading | `読み込み中` | In-progress state |
| Complete | `完了` | Short final state |
| Import | `インポート` / `ファイルから読み込む` | Prefer the explanatory form when the user may not know the term |
| Export | `エクスポート` / `ファイルに書き出す` | Distinguish from physical export of goods |
| Account deletion | `アカウント削除` / `アカウントを削除` | Distinguish deletion from sign-out or cancellation |
| Closed testing | `クローズド テスト` | Verify current Google Play terminology |
| Pilot rollout | `試験導入（パイロット）` | Use a simpler form on later mentions when appropriate |

Do not translate internal identifiers or create a product capability solely to match a term's literal meaning. Research domain-specific terminology using first-party examples and confirm that the intended concept, action, or state actually matches.

## Typography and layout

- Consider Japanese-specific fonts such as Noto Sans JP for workhorse interface text and Noto Serif JP where a serif editorial style is intended. Use a Japanese monospaced family only where genuinely required.
- Avoid applying Latin-style uppercase and artificial letter-spacing treatments to Japanese.
- Use natural Japanese line-breaking rules, including avoiding line starts with closing punctuation.
- Allow controls to grow or reflow instead of squeezing text below accessibility targets.
- Verify Japanese IME input, text scaling (including 200% where supported), narrow phones, wider layouts, and light/dark themes.

## Public reference sources

- Japan Digital Agency, design system button guidance: https://design.digital.go.jp/dads/components/button/
- Google Play, closed testing terminology: https://support.google.com/googleplay/android-developer/answer/9859751?hl=ja
- Google Play, account deletion terminology: https://support.google.com/googleplay/android-developer/answer/13327111?hl=ja
- Google Play, supported listing languages: https://support.google.com/googleplay/android-developer/answer/9844778
- Unicode CLDR, Japanese Gregorian date formatting: https://unicode.org/cldr/charts/46.1/verify/dates/ja.html
- Noto, language-specific font guidance: https://notofonts.github.io/noto-docs/website/use/

### Optional examples of first-party industry language research

The following public references illustrate how to inspect terminology in the context of businesses and operators. They are examples of a research method, not a required glossary, private project reference, or claim that the terms apply to all products.

- Assetment Neo: https://www.assetment.net/lending/
- Convi.BASE: https://convibase.jp/product/function/ and https://convibase.jp/wp-content/uploads/2023/06/cb-stock-op_202304-1.pdf
- Rakusyo: https://www.rakusyo.jp/service/rental/
- zaico: https://www.zaico.co.jp/features/receiving_shipping/
- Toyo Rental: https://www.toyo-rental.co.jp/delivery.html
- National Photo: https://www.nationalphoto.co.jp/rental/usage/
