---
version: alpha
name: Kenneth Masing Portfolio
description: The portfolio in the "Tender Tectonics" language, on blueprint. An architect's drawing turning into software. Rigor made warm, drafted volumes with violet hard shadows, and one yellow "go".
colors:
  primary: "#F2D378"
  on-primary: "#14304F"
  secondary: "#706993"
  secondary-text: "#5A547D"
  on-secondary: "#F6F9FC"
  tertiary: "#2E4C46"
  on-tertiary: "#F6F9FC"
  background: "#E9EFF5"
  surface: "#F6F9FC"
  tile: "#FFFFFF"
  ink: "#14304F"
  text: "#14304F"
  text-muted: "#4F6478"
  shadow: "#706993"
  grid: "#9DB8D6"
  deep: "#173B6C"
  mid: "#2C5A93"
  error: "#A6382B"
typography:
  display:
    fontFamily: Gloock
    fontSize: 15.625rem
    fontWeight: 400
    lineHeight: 0.92
  display-section:
    fontFamily: Gloock
    fontSize: 5.75rem
    fontWeight: 400
    lineHeight: 0.92
  display-digital:
    fontFamily: Silkscreen
    fontSize: 3rem
    fontWeight: 400
    lineHeight: 1
    letterSpacing: "0.02em"
  headline:
    fontFamily: Gloock
    fontSize: 2.5rem
    fontWeight: 400
    lineHeight: 1.05
  title:
    fontFamily: Instrument Sans
    fontSize: 1.25rem
    fontWeight: 600
    lineHeight: 1.3
  body-md:
    fontFamily: Instrument Sans
    fontSize: 1rem
    fontWeight: 400
    lineHeight: 1.6
  body-sm:
    fontFamily: Instrument Sans
    fontSize: 0.875rem
    fontWeight: 400
    lineHeight: 1.5
  label:
    fontFamily: Instrument Sans
    fontSize: 0.75rem
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "0.24em"
  data-lg:
    fontFamily: JetBrains Mono
    fontSize: 2.5rem
    fontWeight: 400
    lineHeight: 1
    letterSpacing: "-0.01em"
  data-md:
    fontFamily: JetBrains Mono
    fontSize: 0.875rem
    fontWeight: 400
    lineHeight: 1.4
rounded:
  none: 0px
  sm: 6px
  md: 12px
  full: 9999px
spacing:
  hairline: 1px
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 40px
  xxl: 64px
  module: 120px
  gutter: 24px
  margin-desktop: 80px
  margin-mobile: 20px
  rail: 320px
  shadow-sm: 4px
  shadow-md: 6px
  shadow-lg: 10px
components:
  page:
    backgroundColor: "{colors.background}"
    textColor: "{colors.text}"
    typography: "{typography.body-md}"
  hero:
    backgroundColor: "{colors.deep}"
    textColor: "{colors.on-secondary}"
    typography: "{typography.display}"
  hero-fallback:
    backgroundColor: "{colors.deep}"
    textColor: "{colors.on-tertiary}"
  section-hero:
    backgroundColor: "{colors.mid}"
    textColor: "{colors.on-secondary}"
    typography: "{typography.display-section}"
  footer:
    backgroundColor: "{colors.deep}"
    textColor: "{colors.on-secondary}"
    typography: "{typography.display-section}"
  pixel-word:
    backgroundColor: "{colors.background}"
    textColor: "{colors.tertiary}"
    typography: "{typography.display-digital}"
  section-title:
    backgroundColor: "{colors.background}"
    textColor: "{colors.text}"
    typography: "{typography.headline}"
  section-label:
    backgroundColor: "{colors.background}"
    textColor: "{colors.secondary-text}"
    typography: "{typography.label}"
  rail:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text}"
    typography: "{typography.label}"
    width: 320px
  nav-link:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text-muted}"
    typography: "{typography.label}"
    padding: 8px
  nav-link-active:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text}"
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    padding: 16px 28px
    height: 52px
  button-secondary:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    padding: 16px 28px
    height: 52px
  link:
    backgroundColor: "{colors.background}"
    textColor: "{colors.secondary-text}"
    typography: "{typography.body-md}"
  card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 24px
  card-meta:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text-muted}"
    typography: "{typography.data-md}"
  project-media:
    backgroundColor: "{colors.background}"
    textColor: "{colors.text-muted}"
    rounded: "{rounded.sm}"
  link-tile:
    backgroundColor: "{colors.tile}"
    textColor: "{colors.ink}"
    rounded: "{rounded.sm}"
    size: 44px
  tech-tile:
    backgroundColor: "{colors.tile}"
    textColor: "{colors.text-muted}"
    typography: "{typography.data-md}"
    rounded: "{rounded.md}"
    size: 96px
  chip:
    backgroundColor: "{colors.background}"
    textColor: "{colors.text}"
    typography: "{typography.data-md}"
    rounded: "{rounded.full}"
    padding: 4px 12px
  status:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.tertiary}"
    typography: "{typography.label}"
  step-node:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text}"
    typography: "{typography.data-md}"
    rounded: "{rounded.full}"
    size: 48px
  step-node-me:
    backgroundColor: "{colors.secondary}"
    textColor: "{colors.on-secondary}"
  step-node-gate:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
  step-node-repeat:
    backgroundColor: "{colors.tertiary}"
    textColor: "{colors.on-tertiary}"
  title-block:
    backgroundColor: "{colors.deep}"
    textColor: "{colors.on-secondary}"
    typography: "{typography.data-md}"
  blueprint-grid:
    backgroundColor: "{colors.grid}"
    textColor: "{colors.ink}"
    size: 1px
  hard-shadow:
    backgroundColor: "{colors.shadow}"
    textColor: "{colors.on-secondary}"
  field:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: 14px 16px
    height: 52px
  field-error:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.error}"
    typography: "{typography.body-sm}"
---

## Overview

Tender Tectonics is the portfolio of a licensed architect who became a full-stack and AI engineer. Version 2 puts it on a blueprint: the page is a set of drawing sheets. Deep blueprint blue opens and closes the page, a lighter blue carries the second hero ("How I work"), and pale blueprint paper holds the reading sections in between. Content sits on drafted volumes: solid cards with soft corners, a 2px ink border and a hard, unblurred violet shadow. The rule is still "rigor made warm": exact alignment on a strict grid, softened by warm accents (one yellow, violet, teal).

Sources: the "BUILD" source canvas (1 Dec 2026, `docs/design/source-canvas/`) and the approved desktop prototype v2 (Figma `Prototypes v2`, approved 1 Dec 2026). The study notes behind it are in `.tastemaker/` (not committed).

## Colors

Three colour modes share the same token names. The front matter holds the **Sheet** mode (pale paper). **Deep** and **Mid** are listed below; in code they are the same custom properties redefined on the hero/footer and on the "How I work" band. Every pair listed was checked against WCAG AA (4.5:1 for text).

- **Primary, Butter Yellow (#F2D378):** the human decision. The one main action per screen ("Let's build", "Email me"), plus the three approval steps in "How I work" (04, 07, 08). Text on it is Ink (9.2:1). Never used for warnings.
- **Secondary, Dusk Violet (#706993):** "my steps" fills and every hard shadow. Card text on it is 4.8:1. Too light for small text on paper.
- **Secondary Text (#5A547D):** violet for links and section labels on Sheet (6.1:1 on background, 6.6:1 on surface).
- **Tertiary, Pine Teal (#2E4C46):** shipped/done states and pixel numerals (8.1:1).
- **Background, Blueprint Paper (#E9EFF5)** and **Surface (#F6F9FC):** reading sections and cards.
- **Tile (#FFFFFF):** tech logo tiles and project link tiles.
- **Ink / Text (#14304F):** dark blueprint navy for text, borders and hollow outlines (11.6:1 on background).
- **Text Muted (#4F6478):** secondary text (5.3:1).
- **Shadow (#706993):** the hard shadow colour; lighter per mode (below).
- **Grid (#9DB8D6):** blueprint grid lines. Decorative only, never text.
- **Deep (#173B6C)** and **Mid (#2C5A93):** the band backgrounds, also given as tokens so components can reference them.
- **Error, Brick (#A6382B):** form errors on Sheet (5.6:1), always with an icon and words.

### Deep mode (hero, footer)

background `#173B6C` · surface `#1F4A82` · text `#F3F6FA` (10.3:1) · text-muted `#B9CBE0` (6.8:1; 5.4:1 on surface) · secondary-text `#D2CDF0` (7.3:1) · tertiary `#7FD1C0` (6.3:1; 5.0:1 on surface) · shadow `#9C95C4` · grid `#4C77AC` · error `#FFA08F` (5.7:1). Primary and on-primary unchanged. Tiles `#F6F9FC`.

### Mid mode ("How I work")

background `#2C5A93` · surface `#30609C` · text `#F3F6FA` (6.5:1) · text-muted `#D6E2F0` (5.4:1; 4.9:1 on surface) · secondary-text `#E4E0F7` (5.5:1) · tertiary `#A8E8DA` (5.1:1; 4.6:1 on surface) · shadow `#B3ADE0` · grid `#6E94C4` · error `#FFD2CA` (5.1:1). Mid surface sits close to its background on purpose: Mid surfaces always carry the 2px border.

## Typography

Type carries the architect-to-developer story.

- **Display (Gloock):** the real hero heading, hollow (`color: transparent; -webkit-text-stroke: 3px var(--color-text)`), stretched with `transform: scaleY(1.3); transform-origin: top left`, `font-size: clamp(4.5rem, 1rem + 12vw, 15.625rem)` (250px at 1440). Reserve the stretch with a bottom margin of about `0.3em`. Its violet shadow is `text-shadow: 10px 10px 0 var(--color-shadow)`. Fallback without text-stroke: solid text colour.
- **Display Section (Gloock, 92px):** the hollow heading of the second hero and the footer ("AI does the legwork.", "Let's build."). Same stretch. Shadow 6px in "How I work", 10px in the footer.
- **Display Digital (Silkscreen, 3rem base):** the pixel-stepped counterpart, for numerals and one word per hero ("SOFTWARE" at 6.5rem, "CALLS" at 3.75rem, "6 DAYS" at 2.75rem in cards, years at 2.5rem). When it follows a Gloock line ("Now I build SOFTWARE"), both are one text element with two spans on a shared baseline.
- **Headline (Gloock):** names in the rail, project titles, the footer sign-off.
- **Title / Body (Instrument Sans):** card text, at most 3 lines per block.
- **Label (Instrument Sans Bold, uppercase, 0.24em tracking):** nav, section labels, buttons, status.
- **Data (JetBrains Mono):** years, project numbers (_01), chips, title-block values.

## Layout

- **Page skeleton (desktop, 1440):** full-width Deep hero (about 1160px tall) → a two-column body with a 320px sticky rail on the left and content on a 960px column (x 400–1360) → the Mid "How I work" band to the right of the rail → the Toolbelt → a full-width Deep footer. The rail ends where the footer starts.
- **Rail:** `position: sticky; top: 0; height: 100vh`. Name, role, licence, the nav (Story, Work, How I work, Toolbelt, Contact, with the active link underlined at text width), "Open for work", coordinates, the yellow "Let's build", the CV link, then "Elsewhere" (GitHub, LinkedIn, Email).
- **Hero:** top bar (name, the same five links, yellow "Let's build"), then "I drew buildings." in Display, then "Now I build SOFTWARE". A 40px blueprint grid (stronger every 200px), a dimension line with the licence line, and a drafting title block (Drawn 2015 · PRC, Built 2026 · TS + AI, Sheet 01 / 05, location) bottom right. On desktop (1024px and wider) a pixel chibi of Kenneth stands right of "buildings.", as tall as that line (see `hero-chibi`); tablet and phone show no chibi.
- **Story:** five dated chapters on a timeline (2013, 2015, 2019, 2021, 2026), years in Display Digital.
- **Selected work:** one featured card (Masing's Business Platform), then two in-progress projects side by side (Agentic Loop, Amplified Hollow), then three static sites in a row (Kisetsu Spa, Hiraya, AltMobility). Sibling cards share the tallest card's height. Text adjusts; cards never widen past the column.
- **How I work (second hero):** the Mid band. Hollow "AI does the legwork." and "I make the CALLS", then two lanes, ME and AI, with the 11 steps as nodes passing between them; ME+AI steps sit on the line between the lanes; the three approvals are yellow nodes. Plan / Build / Ship brackets under the lanes, and three numbers (98 ticketed PRs, 3 approval gates, 2 AI models). Step labels are at most 76px wide and never cross a path.
- **Toolbelt:** four rows (Frontend, Backend & Data, Cloud & DevOps, AI & Automation), each a row of 96px logo tiles with the name under each tile.
- **Footer:** Deep band. "Let's build." in Display Section, one line, with a pixel chibi lying on its baseline to the right (see `footer-chibi`, 1640px and wider only), the yellow "Email me", links (GitHub, LinkedIn, CV), and a title block on the right (Drawn by, Sheet 05 / 05, Updated, Scale, Location, ©). It replaces a separate contact card.
- **Rhythm:** sections are separated by `module` (120px). The page alternates loud and calm: Deep, Sheet, Mid, Sheet, Deep.
- **Phone (390):** see the `Prototypes v2` page in Figma. The rail becomes a sticky top bar with a menu; everything stacks in one column with 20px margins; the two lanes turn into one vertical spine (ME steps on the left, AI on the right).

## Elevation & Depth

Depth is a hard violet shadow, never blur and never ink. Cards and buttons: `box-shadow: 6px 6px 0 var(--color-shadow)`; link tiles 4px; hollow display type uses `text-shadow` at 10px (hero, footer) or 6px ("How I work"). The shadow colour changes per mode (Sheet `#706993`, Deep `#9C95C4`, Mid `#B3ADE0`). On hover a card moves 2px towards its shadow and the shadow shrinks by 2px, so it feels pressed. No glow, no gradients.

## Shapes

- Cards and buttons: 12px corners and a 2px Ink border. Tiles (tech, link) have no border, only the shadow.
- Project media windows and fields: 6px corners.
- Chips: full pills. Step nodes: circles.
- Pixel shapes (Display Digital, status squares) stay square.
- Nothing is rotated.

## Components

- `button-primary`: Butter Yellow, Ink label, 2px border, violet hard shadow. One per viewport.
- `button-secondary`: Surface with Ink label and border.
- `card`: project card. Media window on top (or left in the featured card), project number and dates in Data, title in Headline, one short line of text, up to three tech chips, a status (teal square + label), and link tiles bottom right.
- `project-media`: a framed window that plays the project's GIF. In code, ship it as a short looping muted video (`autoplay muted loop playsinline`) with a poster frame; fall back to the poster under reduced motion. Agentic Loop shows its diagram.
- `link-tile`: 44px white tile, 24px icon, 4px violet shadow, with an `aria-label` per link (Figma design, Inspect demo, Source code, Server source, Full diagram). Brand icons in brand colour; generic icons (open, code, server) in On Primary navy `#14304F`, which stays dark on the light tile in every mode.
- `tech-tile`: 96px white tile with the official logo in its own colours (Iconify `logos` set; LangGraph from Simple Icons in `#1C3C3C`; Express as its wordmark), the tool name under it in Data.
- `chip`, `status`: tech stack tags and live/in-progress states.
- `step-node` and variants: the "How I work" lanes. ME = violet, AI = surface, approvals = yellow, Repeat = teal.
- `title-block`: the drafting table in the hero and footer, 2px ruled cells, labels over Data values.
- `footer-chibi`: the same character lying on his stomach, typing on a laptop (`site/assets/media/kenneth-chibi-lying.png`, 122×77). Drawn as the footer heading's `::after`, sized in em (1.697em × 0.824em before `scaleY(1.3)`) so one sprite pixel matches the hero chibi's at 1440×900. Sits right of the full stop, its bottom 32px below the "Let's build." baseline at the 140px heading; shown only at 1640px and wider, where it clears the title block. `image-rendering: pixelated`, no shadow, decorative.
- `hero-chibi`: decorative pixel sprite of Kenneth waving (`site/assets/media/kenneth-chibi.png`, 83×148, muted palette, darker skin). Drawn as the heading's `::after`, sized in em so it follows the screen-fit heading: 0.664em × 0.911em before the heading's `scaleY(1.3)`, so it spans 1.184em, from just above the ascenders of "buildings." to just below its baseline. Shown with `image-rendering: pixelated`, no hard shadow, not announced to screen readers, desktop only.
- `blueprint-grid`: decorative grid lines, `aria-hidden`.
- `field`, `field-error`: for a future contact form.

## Do's and Don'ts

- Do keep exactly one yellow action per viewport; yellow otherwise only marks approval steps.
- Do give every card, button and tile a hard violet shadow; don't use ink or blurred shadows.
- Do keep the order of bands: Deep, Sheet, Mid, Sheet, Deep. Don't add another blue band.
- Do set the hero and section headings hollow and stretched; don't add literal copies of the poster (the giant BUILD word, the 98 squares).
- Do use Display Digital for numerals and one word per hero only.
- Do use real numbers and links from the CV and the live site; don't invent metrics.
- Don't rotate anything.
- Don't use pure white text on Mid surfaces at small sizes without the border; don't put body text on Grid.
- Don't write paragraphs where a number, a chip or a card can say it.
