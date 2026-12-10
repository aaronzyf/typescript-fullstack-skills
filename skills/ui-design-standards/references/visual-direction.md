# Visual Direction

Starting directions by product type. A row is a candidate, not a rule: adapt it to the brand, keep the project's tokens, and verify contrast before using any value below.

## Twelve Starting Points

| Product type | Direction | Palette start | Type | Avoid |
|---|---|---|---|---|
| SaaS / productivity | Quiet neutral surfaces, one accent, density 4–5; product screens rather than landing pages | `#2563EB` accent on `#F8FAFC`, slate text `#0F172A` | Grotesque, 4 steps, 16px body | Gradient hero with abstract blobs; marketing scale inside the app |
| Internal tool / admin | Dense 7–8, compact rows, status color only for status | `#0F172A` text on `#F1F5F9`, green/amber/red semantic | Tabular numerals; mono for ids and timestamps | Blur and glass; decorative illustration; 12px gray body text |
| E-commerce | Photo-led, warm neutral ground, the CTA is the only saturated element | `#111827` on `#FAFAF9`, CTA `#EA580C` | Neutral sans; prices in tabular numerals | Patterned backgrounds behind products; three competing accents |
| Content / media | Type hierarchy carries the page, chrome recedes | `#111827` on `#FFFFFF`, one accent for links | Serif display plus sans body, 1.6 line height | Card grid for everything; low-contrast captions |
| Education | Friendly but structured; progress and the next step always visible | `#4F46E5` on `#F8FAFC` | Rounded sans, 3 weights | Clip-art; badges and confetti as motivation |
| Healthcare | Calm, high contrast, nothing decorative near a decision | `#0F766E` on `#F8FAFC` | Humanist sans, 17px body | Pink wellness cliché; light gray body text |
| Finance | Restraint and precision; the numbers are the interface | `#1D4ED8` on `#FFFFFF`, dark mode first-class | Tabular numerals, tight headers | Neon; crypto gradients; icon-only actions |
| Developer tool | Dark-friendly, data first, mono for code and identifiers | `#0B1220` ground, `#E2E8F0` text, `#38BDF8` accent | Mono for data, grotesque for prose | Marketing gloss; emoji; an oversized empty hero |
| Social / community | Warm surfaces, avatars carry identity, light chrome | `#F59E0B` accent on `#FFFBEB` | Neutral sans, one display step | Heavy chrome; hover-only actions |
| Portfolio / agency | Expressive type, asymmetric grid, one bold color, work first | `#111111` on `#FAFAFA`, one bold accent | Display type, 2 sizes only | Template sameness; a hero with no work in it |
| Booking / marketplace | Search-first, photo cards, trust signals next to price and action | `#0EA5E9` on `#F8FAFC` | Neutral sans with a clear price hierarchy | A decorative hero before search; hidden filters |
| Mobile consumer (H5 and RN) | Thumb-zone actions, bottom navigation of at most five, density 3–4 | `#2563EB` on `#FFFFFF` | 16–17px body, 44px targets | Desktop density; hover-dependent states; small tap targets |

## Density

Choose one band and keep it across the product:

| Band | Value | Use for |
|---|---|---|
| Spacious | 1–3 | Marketing, onboarding, reading |
| Product | 4–6 | Authenticated app screens, settings, forms |
| Dense | 7–8 | Dashboards, admin, tables with many columns |
| Maximum | 9–10 | Data grids, logs, monitoring consoles |

Density changes spacing, row height, and how much is shown before scrolling. It does not change type size below the readable floor.

## Palette

Build a palette from three parts, not five equal brand colors:

- One accent, used for the primary action and selection.
- A neutral ramp of 5–7 steps for surfaces, borders, and text.
- Three status colors — success, warning, danger — reserved for status.

Roughly 60% neutral surface, 30% secondary surface and text, 10% accent. A screen where the accent covers more than a tenth has no primary action left.

Dark mode values are chosen against the dark ground, not computed by inverting light mode. Contrast is verified in both modes.

## Typography

- 4–6 steps, ratio around 1.2–1.25, base body 16px on web and 17px on mobile.
- Line height 1.5 for body, 1.15–1.25 for display.
- One family for prose, one for data when the product shows numbers or identifiers.
- Money, tables, and timestamps use tabular numerals so columns do not shift.

## How to Apply a Row

1. Pick the row that matches the product, not the row that looks best.
2. Replace its values with the brand's, keeping the structure: one accent, one ramp, one hierarchy.
3. Verify contrast in both modes before the first component is written.
4. Write one sentence naming the default that was rejected, and keep it in the design notes.

The twelve rows are a distilled subset. For a specific palette, font pairing, style, or UX rule, query the dataset in `../vendor/` instead of extending this table.
