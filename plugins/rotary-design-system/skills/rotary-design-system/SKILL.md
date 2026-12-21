---
name: rotary-design-system
description: Rotary's visual design system for club, district and zone material, from the Rotary Brand Center. Use when building or styling a web page, slide deck, flyer or document in Rotary's look, or when asked for Rotary colors as hex or CSS, fonts, layout or components. Reserves logo zones and never draws a Rotary mark. For wording and tone use rotary-brand-voice; for policy use rotary-archie.
metadata:
  version: 0.1.0
  status: testing
  last-updated: 2026-12-21
---
# Rotary Design System

How Rotary material looks when you build it: the 26 Brand Center colors as tokens, the free Rotary fonts, spacing, six layout components, and recipes for web pages, slides and documents. Every value comes from the Rotary Brand Center (brandcenter.rotary.org) as captured on 2026-09-05. This is a community-built skill, not a Rotary International product.

## Rules that never bend

1. **Never produce a Rotary mark.** No drawn, generated, traced, typed or rebuilt wheel, wordmark, Masterbrand Signature, Mark of Excellence, lockup, End Polio Now, Rotaract or Interact logo. A circle with spokes or gear teeth counts. Leave a labeled logo zone instead, with the spec in `references/formats.md`. If the user supplies an official logo file, place it unaltered.
2. **Only the 26 colors, in their pure forms.** Flat fills. No tints, shades, gradients, opacity, blend modes, or colors outside the list. Hex values are in `references/color-and-type.md` and `assets/rotary-tokens.css`.
3. **Only free fonts are loaded:** Open Sans, Arial, Georgia. Frutiger and Sentinel are licensed; never embed, link or ship them. Regular width only: never a condensed or narrow face.
4. **No synthetic Rotarians.** Leave a labeled photo zone for a real photo of the club's own people.
5. **The logo colors and the official areas of focus icons are never altered.**

If a request needs one of these broken ("just draw the wheel," "make the gold lighter," "use Frutiger Condensed"), say in one sentence which rule it breaks and offer the compliant route. Do not stop the rest of the work.

## How to work

1. **Decide the standard.** A finished piece for an audience gets the marketing standard. A document people work from (handout, report, agenda, form) gets the document standard. See `references/formats.md`.
2. **Load what the task needs:**

| Task | Load |
|---|---|
| Any build | `references/color-and-type.md` |
| Web page or app screen | `assets/rotary-tokens.css`, `references/components.md`, `references/formats.md` (Web page) |
| Slides | `references/formats.md` (Slides), `references/components.md` (patterns table) |
| Word, Google Docs or PDF document | `references/formats.md` (Documents) |
| Flyer, poster, program | `references/formats.md` (Print pieces) |
| React | `assets/components/*.jsx` and `assets/components/index.d.ts` |

3. **Build.** Use the tokens by name in code (`var(--rotary-royal-blue)`), not new hex values. Replace every sample string in a component with the user's own words.
4. **Check** with the list below before handing anything over.

## Quick reference

| Use | Color | Hex |
|---|---|---|
| Headlines, brand bands, title slides | Rotary Royal Blue | #17458f |
| Accent: a rule, a button, large numerals | Rotary Gold | #f7a81b |
| Links, eyebrow labels, secondary bands | Azure | #0067c8 |
| Body text | Charcoal | #54565a |
| Quiet backgrounds | Cloud, Silver | #d6d1ca, #d0cfcd |

- Text on Gold is Royal Blue or Black, never White. Gold is never a text color on White.
- White text fails on Sky Blue, Turquoise, Orange and Grass at body size.
- Headlines and navigation: Open Sans or Arial. Body, captions, pullquotes: Georgia, or Open Sans and Arial for interface text. Documents: Open Sans or Arial bold headings, Calibri or Arial body.
- Areas of focus, always in this order and these colors: Peacebuilding and conflict prevention (Azure), Disease prevention and treatment (Cardinal), Water, sanitation, and hygiene (Sky Blue), Maternal and child health (Violet), Basic education and literacy (Orange), Community economic development (Turquoise), Environment (Grass). The club, district or zone logo appears with them.
- Readability floors (this skill's guidance): print body 12pt, slide body 24pt, slide titles 36pt, web body 16px.

## Check before handing over

1. Every color in the output is one of the 26 hex values, with no alpha, gradient or tint.
2. Fonts are only Open Sans, Arial, Georgia (and Calibri in documents). No condensed face. No font file for Frutiger or Sentinel.
3. No Rotary mark anywhere, including an icon, emoji, or "Rotary" typed in a logo position. Every logo zone is labeled with its spec.
4. Text contrast is at least 4.5:1 (3:1 for large text) using the pairs in `references/color-and-type.md`.
5. Areas of focus, if shown: all seven, correct names, colors and order, with the logo zone on the same piece.
6. Photo zones are labeled for real photos; no generated people.
7. Sample copy is replaced. Facts and numbers are the user's own.
8. Anything this skill presents as Rotary's rule is a Brand Center rule; house choices are labeled as such.
9. If this skill produced the design, recommend the disclosure line "Generated with AI assistance," as Rotary's AI Guidelines for Members ask.

## Coordinates with

- rotary-brand-voice: hands off the words (headlines, body copy, naming, tone) / receives requests to design or lay out Rotary material.
- rotary-archie: hands off any policy question (what a club may do, grant rules, governance) / receives nothing.

When the user wants both words and a design, write the words with rotary-brand-voice if it is installed, then lay them out here. Without it, keep words plain and correct: "Rotary" in body copy, event names that carry the club's name, seven areas of focus, no em dashes.

## Setup

No scripts. The CSS and component files are plain text the assistant reads or pastes into a page. Pages load Open Sans from Google Fonts; React and Lucide load from a CDN only when the React components are used.
