# Color and type

Every value here comes from the Rotary Brand Center as captured on 2026-09-05. Where this file gives a role, a size, or a pairing that the Brand Center does not publish, it says so.

Contents: The 26 colors; What "pure" means in practice; Roles; Areas of focus; Type (type scale, readability floors); Space, corners, shadow.

## The 26 colors

The Brand Center publishes one flat list of 26 colors and one rule: use them "in their pure forms, never altered nor screened." It publishes no grouping, no lead color, no proportions, and no contrast rules.

| Color | Token | Hex | RGB | Pantone | CMYK | As seen in |
|---|---|---|---|---|---|---|
| Rotary Royal Blue | `--rotary-royal-blue` | #17458f | 23 69 143 | PMS 286C | C100 M84 Y12 K3 | the word "Rotary" in the Masterbrand Signature |
| Rotary Gold | `--rotary-gold` | #f7a81b | 247 168 27 | PMS 130C | C0 M41 Y100 K0 | the wheel |
| Azure | `--rotary-azure` | #0067c8 | 0 105 200 | PMS 2175C | C100 M56 Y0 K0 | the one-color signature and Mark of Excellence |
| Sky Blue | `--rotary-sky-blue` | #00a2e0 | 0 162 224 | PMS 2202C | C96 M11 Y2 K0 | the Interact logo |
| Cranberry | `--rotary-cranberry` | #d41367 | 212 19 103 | PMS 214C | C13 M100 Y37 K0 | the Rotaract logo |
| Cardinal | `--rotary-cardinal` | #e02927 | 224 41 39 | PMS 485C | C6 M98 Y100 K1 | the End Polio Now logo |
| Turquoise | `--rotary-turquoise` | #00adbb | 0 173 187 | PMS 7466C | C96 M1 Y31 K0 | |
| Orange | `--rotary-orange` | #ff7600 | 255 118 0 | PMS 2018C | C0 M66 Y100 K0 | |
| Violet | `--rotary-violet` | #901f93 | 144 31 147 | PMS 2070C | C53 M100 Y0 K0 | |
| Grass | `--rotary-grass` | #009739 | 0 151 57 | PMS 355C | C99 M12 Y100 K2 | |
| Powder Blue | `--rotary-powder-blue` | #b9d9eb | 185 217 235 | PMS 290C | C26 M6 Y3 K0 | |
| Moss | `--rotary-moss` | #a7aca2 | 167 172 162 | PMS 7537C | C36 M26 Y36 K0 | |
| Lavender | `--rotary-lavender` | #c6bcd0 | 198 188 208 | PMS 665C | C21 M25 Y7 K0 | |
| Taupe | `--rotary-taupe` | #d9c89e | 217 200 158 | PMS 7501C | C16 M19 Y42 K0 | |
| Stone | `--rotary-stone` | #9ba4b4 | 155 164 180 | PMS 2162C | C42 M30 Y21 K0 | |
| Slate | `--rotary-slate` | #657f99 | 101 127 153 | PMS 2165C | C66 M44 Y28 K3 | |
| Charcoal | `--rotary-charcoal` | #54565a | 84 86 90 | Cool Gray 11C | C66 M57 Y52 K29 | |
| Pewter | `--rotary-pewter` | #898a8d | 137 138 141 | Cool Gray 8C | C49 M40 Y38 K4 | |
| Smoke | `--rotary-smoke` | #b1b1b1 | 177 177 177 | Cool Gray 5C | C32 M25 Y26 K0 | |
| Silver | `--rotary-silver` | #d0cfcd | 208 207 205 | Cool Gray 2C | C18 M14 Y15 K0 | |
| White | `--white` | #ffffff | 255 255 255 | none | C0 M0 Y0 K0 | |
| Black | `--black` | #000000 | 0 0 0 | none | C0 M0 Y0 K100 | |
| Storm | `--rotary-storm` | #7a6e66 | 122 110 102 | Warm Gray 10C | C50 M51 Y54 K17 | |
| Ash | `--rotary-ash` | #968b83 | 150 139 131 | Warm Gray 7C | C42 M41 Y45 K5 | |
| Platinum | `--rotary-platinum` | #bfb7b0 | 191 183 176 | Warm Gray 3C | C26 M24 Y28 K0 | |
| Cloud | `--rotary-cloud` | #d6d1ca | 214 209 202 | Warm Gray 1C | C15 M14 Y18 K0 | |

The Brand Center prints Grass as R1 G151 B57, which does not match its own hex. The hex governs, so Grass is R0 G151 B57.

Old values to correct on sight (2014 guidelines, superseded): Azure #005daa, Sky Blue #01b4e7, Cranberry #d91b5c, Turquoise #009999, Violet #872175, Mist #9ea6b4 (retired, use Stone), Charcoal #58585a, Pewter #919295, Silver #e7e7e8.

## What "pure" means in practice

- Flat fills only. No gradients, tints, shades, opacity, blend modes, or color overlays on a brand color, and no alpha on text.
- A softer background is a lighter palette color (Cloud, Silver, Powder Blue), never a faded Royal Blue.
- Logo colors come from the logo template and are never changed. The wider palette is for the other elements of a piece.
- No color outside the 26. If a design needs a success green, use Grass; an error red, use Cranberry or Cardinal; a deep band, use Royal Blue.

## Roles (this skill's house mapping, not a Rotary rule)

| Role | Color | Why |
|---|---|---|
| Body text | Charcoal on White | 7.35:1 contrast |
| Headlines | Royal Blue | 9.19:1 on White |
| Links | Azure, Royal Blue on hover | 5.56:1 on White |
| Brand band (header strip, footer, title slide) | Royal Blue with White text | 9.19:1 |
| Accent | Gold as a rule, button, or small shape | |
| Quiet background | Cloud or Silver | |
| Borders | Silver, Smoke for stronger | |

Contrast pairs to know (WCAG, normal text needs 4.5:1, large text 3:1):

- Text on Gold: Royal Blue (4.63:1) or Black (10.57:1). Never White on Gold (1.99:1) and never Gold text on White (1.99:1).
- White text works on Royal Blue (9.19), Violet (7.49), Azure (5.56), Cranberry (5.14), and Cardinal (4.65). It fails on Sky Blue (2.90), Turquoise (2.73), Orange (2.68), and Grass (3.83, large text only).
- Pewter on White is 3.45:1: large or secondary text only.
- On Cloud, use Royal Blue (6.06) or Charcoal (4.84) text.

## Areas of focus

Seven, each with its official color, always in this order when shown together:

1. Peacebuilding and conflict prevention, Azure #0067c8
2. Disease prevention and treatment, Cardinal #e02927
3. Water, sanitation, and hygiene, Sky Blue #00a2e0
4. Maternal and child health, Violet #901f93
5. Basic education and literacy, Orange #ff7600
6. Community economic development, Turquoise #00adbb
7. Environment, Grass #009739

The official icons come from the Brand Center and cannot be altered. Grouped icons may run horizontally, vertically, or in a circle; labels are optional; black or white versions exist for contrast; and the club, district, or zone logo must appear alongside them. In a build, either place the official icon files the user supplies or leave a labeled icon zone in the area's color. A generic icon from an icon set is a stand-in for a draft only and must be labeled as one. The old 2014 rule that the seven take one neutral color is superseded.

## Type

The Brand Center publishes five fonts and no weights:

| Role | Licensed | Free |
|---|---|---|
| Primary: headlines and navigation labels | Frutiger | Open Sans, Arial |
| Secondary: body text, secondary headlines, captions | Sentinel | Georgia |

The free options may be used whenever the licensed ones are unavailable or cost-prohibitive. This skill never embeds, links, or names a file for Frutiger or Sentinel. If the user owns them, they install them; otherwise use the free faces. House guidance: do not mix licensed and free faces in one piece.

- Web: Open Sans from Google Fonts, falling back to Arial; Georgia for the serif.
- Slides and Word: Arial (or Open Sans if installed) for headlines, Georgia or Arial for body.
- Regular width only. Never Open Sans Condensed, Arial Narrow, or a Frutiger condensed weight.
- Never invent a "Rotary Sans" or "Rotary Serif."

House style, not a Rotary rule: Open Sans ExtraBold (800) for display headlines, set in capitals only for short display lines; serif italic for pullquotes and captions; a short Gold rule under a heading. The Brand Center requires no weight, no capitals, and no condensed face, so regular Open Sans or Arial headlines are equally on brand.

### Type scale (web, rem at 16px)

| Class | Size | Weight | Use |
|---|---|---|---|
| `.h1` | 40px | 800 | page title |
| `.h2` | 32px | 800 | section heading |
| `.h3` | 24px | 700 | subhead |
| `.h4` | 20px | 600 | small heading |
| `.eyebrow` | 12px | 800, capitals, tracked | label above a heading |
| `.body-lg` | 18px | 400 | lead paragraph |
| body | 16px | 400 | text |
| `.pullquote` | 24px | Georgia italic | quotes |
| `.caption` | 14px | Georgia italic | captions |

### Readability floors (this skill's guidance, not a Rotary rule)

Many Rotary readers are over 60. Print body 12pt minimum (14pt preferred), captions 10pt, slide body 24pt, slide headlines 36pt, web body 16px. Cut content before shrinking type.

## Space, corners, shadow

Spacing runs on a 4px base: 4, 8, 12, 16, 24, 32, 48, 64, 96. Corners are restrained: 0 to 4px on blocks and buttons, 8px at most on cards. Circles are fine for shapes such as medallions and discs, but nothing may suggest the wheel: no spokes, no cogs, no gear teeth. Shadows are light and neutral (black at low alpha), used on cards only.
