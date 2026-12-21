# Components

Six web components, as React source in `assets/components/` with prop types in `assets/components/index.d.ts`. They are flattened copies of the Rotary Design System components: every color is one of the 26, with no gradients, tints, or opacity. Each one is also a layout pattern you can rebuild in plain HTML and CSS, in slides, or in a document.

The components load React 18 and Lucide icons from a CDN, read `React` from the page, and set colors inline. In a plain HTML page you can skip React and rebuild the same structure with the classes in `assets/rotary-tokens.css`.

**Sample copy is a placeholder.** Every default string (headlines, the stats, footer links, "Donate") is sample text. Replace it with the user's own words and facts before handing anything over. Never present a sample statistic as fact.

## Header

A white bar with a bottom border in Silver: a reserved logo zone on the left, navigation labels in Royal Blue, and a Gold call-to-action button with Royal Blue text on the right.

- Props: `links` (nav labels), `ctaLabel` (button label), `logoSrc` (an official logo file the user supplies, placed unaltered; leave it out to show the reserved zone).
- Logo zone: 160 by 40 px, dashed Smoke border, labeled "Logo zone: club, district, or zone lockup from the Brand Center."

## Hero

A Royal Blue band with White text: an eyebrow label, a display headline, one paragraph, a Gold primary button with Royal Blue text, and an outlined White secondary button. A labeled photo zone marks where a real photo of the club's own people goes.

- Props: `eyebrow`, `headline`, `body`, `primaryLabel`, `secondaryLabel`.
- Do not put text on a photo unless the photo area under the text is dark enough for 4.5:1; otherwise keep text on the flat Royal Blue.

## AreasOfFocus

A white section: Azure eyebrow, Royal Blue heading, intro paragraph, then a grid of seven cards. Each card has a round medallion in the area's official color with a White icon, and the area's name.

- Props: `eyebrow`, `heading`, `intro`, `areas` (defaults to the seven in the fixed published order).
- The icons are Lucide stand-ins and must be labeled as stand-ins in any draft. For a finished piece, place the official icon files the user supplies, unaltered, or keep plain medallions with the names.
- The club, district, or zone logo must appear on the same piece. Reserve its zone if the header does not already carry it.

## PeopleOfAction

A two-column editorial panel: on a Cloud section, a photo zone (Silver, labeled for a real photo) on one side, and on the other an Azure eyebrow, a Royal Blue heading, a Georgia italic pullquote set off by a Gold rule, and a Royal Blue button.

- Props: `eyebrow`, `heading`, `quote` (quote marks are added), `ctaLabel`.
- The quote must be a real member's words, with permission. Do not invent a quote.

## StatsBand

A Royal Blue band with three large numerals in Gold (Open Sans 800) and a White sentence under each.

- Props: `items`, a list of `{ n, t }` (numeral and sentence).
- Gold numerals on Royal Blue pass 4.63:1 only as large text. Keep them at 32px or larger.
- Use the club's or district's own numbers, each with a source the user can name.

## Footer

A Royal Blue footer: a reserved logo zone (192 by 48 px, dashed White border), a one-line description, four link columns, and a bottom line, all in White, with a Slate divider.

- Props: `blurb`, plus the link columns in the source.
- The footer's reserved zone is for the reverse (white) version of the club, district, or zone logo.

## Using the patterns outside the web

| Pattern | In slides | In a document |
|---|---|---|
| Header | Not used. The logo zone sits in a corner of the title slide. | Logo zone top left on page one. |
| Hero | Title slide: Royal Blue background, White headline, one line of support. | Not used. |
| AreasOfFocus | One slide with seven colored medallions and names in order, logo zone in a corner. | A table with a color chip column, in order. |
| PeopleOfAction | Photo zone left, quote right in Georgia italic, Gold rule. | A pull quote set in Georgia italic. |
| StatsBand | Up to three numbers per slide, Gold on Royal Blue, 60pt or larger. | Plain table; numbers in Royal Blue bold. |
| Footer | A plain line with the club name and date on content slides. | A one-line footer naming the club or program. |
