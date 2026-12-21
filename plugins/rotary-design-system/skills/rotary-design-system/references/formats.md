# Formats: web pages, slides, documents

The logo, color, and font rules below are the Brand Center's. The sizes, layouts, and slide recipes are this skill's guidance, not Rotary rules; say so if asked.

Pick the standard first, then the format.

- **Marketing standard:** a finished piece an audience sees (web page, flyer, poster, social graphic, newsletter, event deck). Full palette, display type, components.
- **Document standard:** something people work from or read for information (handout, worksheet, report, memo, agenda, roster, tracker, form). Plain formatting, no display type, one accent. This zone's house choice; the Brand Center publishes no document template.

## Reserved logo zone (every format)

This skill never draws, generates, traces, types, or rebuilds a Rotary mark: no wheel, no wordmark, no Masterbrand Signature, no Mark of Excellence, no lockup, no End Polio Now logo, and no Rotaract or Interact logo. A circle with spokes or gear teeth counts as a mark. Writing the word "Rotary" in a logo position also counts.

Instead, leave a zone and label it. A full zone spec names:

1. **Element:** the club, district, or zone logo (the customized Masterbrand Signature). Never the bare Masterbrand Signature on club material, and never the Mark of Excellence alone.
2. **Version:** full color on light grounds, reverse (white) on Royal Blue or dark grounds, one-color when printing in one ink. Regular or Simplified; Simplified is recommended below 1.25 cm (0.5 in) or for embroidery.
3. **Size and position:** for example "top left, 40 px tall" or "top left, 1.5 in wide."
4. **Clear space:** the height of the capital "R" in the wordmark kept empty on all sides.
5. **Label in the zone:** "Logo zone: club, district, or zone logo from the Brand Center (brandcenter.rotary.org), placed unaltered."

If the user supplies an official logo file, place it unaltered: proportional scaling and choosing the issued color version are the only operations. Decline recoloring, cropping, stretching, outlining, shadows, or adding text to it, and say why in one sentence.

A lockup carries exactly one other entity (a partner, sponsor, program, or event) to the right of a vertical line. Equal partners get no lockup; list them separately, away from the logo. Nothing joins a logo: no motto, theme, or event name.

Photos: leave a labeled photo zone for a real photo of the club's own people ("Photo zone: a real photo of our members at work, with signed releases for every visible person"). Never generate or describe a synthetic Rotarian.

## Web page

1. Start from `assets/rotary-tokens.css`. Inline it in a `<style>` tag for a single-file page, or link it. Load Open Sans from Google Fonts in the head (the link is in the file's header comment).
2. Structure for a club or district home page: Header (logo zone, nav, Gold call to action), Hero (Royal Blue band), a content section on White, one on Cloud, optionally AreasOfFocus or StatsBand, Footer (Royal Blue, reverse logo zone).
3. Headings in Royal Blue, body in Charcoal at 16px or larger, links in Azure.
4. Buttons: Gold with Royal Blue text for the main action, Royal Blue with White text for secondary, 4px corners.
5. One main call to action per screen.
6. Use the React components from `assets/components/` when the user wants React; otherwise rebuild the pattern in HTML with the token classes.

## Slides

Size 16:9 (1920 by 1080 px, or 13.33 by 7.5 in in PowerPoint and Google Slides).

- **Title slide:** Royal Blue background, White headline in Open Sans or Arial bold at 54pt or more, one White line of support, a Gold rule, and a reverse logo zone in a corner (bottom right or top left).
- **Content slides:** White background, Royal Blue title at 36pt or more, Charcoal body at 24pt or more, at most about six lines, a logo zone or a plain footer line naming the club and date.
- **Section divider:** Azure or Royal Blue background with a White title. One color per divider; no gradients.
- **Numbers slide:** up to three numbers in Gold on Royal Blue at 60pt or more, each with a White sentence.
- **Quote slide:** Georgia italic quote in Charcoal on Cloud or White, Gold rule, speaker's name and role.
- **Areas of focus slide:** the seven in order, each in its color, with the logo zone on the same slide.
- Fonts: Arial or Open Sans for titles, Georgia or Arial for body. Nothing smaller than 18pt anywhere.
- For an HTML deck, set each slide as a 1920 by 1080 section with the tokens. For a PowerPoint file, set the theme colors to Royal Blue, Gold, Azure, Sky Blue, Cranberry, and Charcoal, and the theme fonts to Arial (headings) and Georgia (body).

## Documents

Word, Google Docs, PDF handouts, reports, memos, agendas.

- Logo zone top left on page one (or the supplied logo file, unaltered).
- Title and headings in Open Sans bold, or Arial bold if Open Sans is not installed, in Royal Blue #17458f.
- One Gold #f7a81b rule under the title, at most.
- Body in Calibri or Arial, 11 to 12pt, in near-black or Charcoal. Calibri is this zone's house choice; Arial is a Brand Center font.
- Tables: Royal Blue header row with White bold text, Silver borders, no fills in body rows or Cloud for alternate rows.
- A plain one-line footer naming the club, district, or program, and the page number.
- Do not use display type, colored body text, a second accent color, or serif body text in a document.

## Print pieces (flyer, poster, program)

Follow the marketing standard with the slide sizes swapped for the page size. Body 12pt or more (14pt preferred), captions 10pt or more. Give the printer the CMYK or Pantone values from the color table, not hex. Keep 0.125 in bleed if the piece prints edge to edge.
