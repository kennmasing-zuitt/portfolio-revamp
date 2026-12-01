---
version: alpha
name: Kenneth Masing Portfolio
description: The portfolio in the "Tender Tectonics" language. An architect's drafting sheet turning into software. Rigor made warm, drafted volumes with hard shadows, and one yellow "go".
colors:
  primary: "#F2D378"
  on-primary: "#212529"
  secondary: "#706993"
  secondary-text: "#5A547D"
  on-secondary: "#FAF7EF"
  tertiary: "#2E4C46"
  on-tertiary: "#FAF7EF"
  background: "#F3EDE0"
  surface: "#FAF7EF"
  ink: "#212529"
  text: "#212529"
  text-muted: "#5C6B73"
  construction: "#C4BFD6"
  lattice: "#C8C6BE"
  error: "#A6382B"
typography:
  display:
    fontFamily: Gloock
    fontSize: 8rem
    fontWeight: 400
    lineHeight: 0.85
    letterSpacing: "0.01em"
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
  shadow-offset: 6px
components:
  page:
    backgroundColor: "{colors.background}"
    textColor: "{colors.text}"
    typography: "{typography.body-md}"
  hero-heading:
    backgroundColor: "{colors.background}"
    textColor: "{colors.ink}"
    typography: "{typography.display}"
  hero-heading-fallback:
    backgroundColor: "{colors.background}"
    textColor: "{colors.text}"
  digital-numeral:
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
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    padding: 16px 28px
    height: 52px
  button-primary-hover:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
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
  nav-link:
    backgroundColor: "{colors.background}"
    textColor: "{colors.text-muted}"
    typography: "{typography.label}"
    padding: 8px
  nav-link-active:
    backgroundColor: "{colors.background}"
    textColor: "{colors.text}"
  card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 24px
  card-title:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text}"
    typography: "{typography.title}"
  card-meta:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text-muted}"
    typography: "{typography.data-md}"
  card-human:
    backgroundColor: "{colors.secondary}"
    textColor: "{colors.on-secondary}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    padding: 24px
  card-shipped:
    backgroundColor: "{colors.tertiary}"
    textColor: "{colors.on-tertiary}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    padding: 24px
  metric:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text}"
    typography: "{typography.data-lg}"
  chip:
    backgroundColor: "{colors.background}"
    textColor: "{colors.text}"
    typography: "{typography.data-md}"
    rounded: "{rounded.full}"
    padding: 4px 12px
  status-shipped:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.tertiary}"
    typography: "{typography.label}"
  drafting-line:
    backgroundColor: "{colors.construction}"
    textColor: "{colors.ink}"
    size: 1px
  lattice-dot:
    backgroundColor: "{colors.lattice}"
    textColor: "{colors.ink}"
    size: 4px
  field:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: 14px 16px
    height: 52px
  field-label:
    backgroundColor: "{colors.background}"
    textColor: "{colors.text-muted}"
    typography: "{typography.label}"
  field-error:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.error}"
    typography: "{typography.body-sm}"
---

## Overview

Tender Tectonics is the portfolio of a licensed architect who became a full-stack and AI engineer. The look is an architect's drafting sheet turning into software. The page is warm paper with a faint drafting grid. Content sits on drafted volumes: solid cards with soft corners and a hard, unblurred ink shadow, like thick card raised a few millimetres off the sheet. The rule is "rigor made warm": exact alignment and a strict grid, softened by warm colour and one or two deliberate tilts.

The source canvas is the "BUILD" poster (1 Dec 2026). Its hollow serif letters turn into pixel blocks from left to right; the eleven loop cards and the single tilted yellow "go" card carry the human-approved workflow. This file turns that poster into product rules.

## Colors

The palette is small and every colour has one job.

- **Primary, Butter Yellow (#F2D378):** the human decision. It's the fill of the one main action per screen ("Let's build", "Download CV") and nothing else. Text on it is Ink (10.6:1).
- **Secondary, Dusk Violet (#706993):** what governs. Fills for "my step" cards in the workflow loop, plus the hard shadow under the hero heading. With Surface text it's 4.75:1, so it works as a fill with text, but it is too light for small text on paper (4.36:1).
- **Secondary Text (#5A547D):** the deeper violet for links and section labels on paper (6.0:1).
- **Tertiary, Pine Teal (#2E4C46):** what is settled and proven. Shipped status, "done" cards, and the pixel numerals (8.0:1 on paper).
- **Background, Paper (#F3EDE0):** the page. Never pure white.
- **Surface, Card (#FAF7EF):** cards and fields, a shade lighter than the paper.
- **Ink (#212529):** text, outlines of hollow type, card borders and every hard shadow (13.2:1 on paper).
- **Text Muted, Slate (#5C6B73):** secondary text and inactive nav (4.7:1 on paper, 5.2:1 on card).
- **Construction (#C4BFD6):** pale violet for drafting lines (axis lines, compass circles) behind the serif side of the hero. Decorative only; never text.
- **Lattice (#C8C6BE):** pale grey for the pixel dot grid behind the digital side. Decorative only; never text.
- **Error, Brick (#A6382B):** the one colour added to the canvas palette, for form errors only (5.6:1 on paper). Always shown with an icon and words. Yellow is never used for errors or warnings, because yellow means "go".

## Typography

Type carries the architect-to-developer story, so the story never needs a sentence.

- **Display (Gloock):** the real hero heading, set as a hollow outline (`color: transparent; -webkit-text-stroke: 2px var(--color-ink)`) and stretched tall with `transform: scaleY(1.45); transform-origin: top left`. Use `clamp(3.5rem, 1.5rem + 6.5vw, 9rem)` and reserve the stretch with `margin-bottom: calc(1.2em + 16px)`. Fallback with `@supports not (-webkit-text-stroke: 1px black)`: solid Ink.
- **Display Digital (Silkscreen):** the pixel-stepped counterpart. Used only for big numerals (250+, 98, 6) and at most one word per screen. It's where the serif "turns into software".
- **Headline (Gloock):** solid section titles.
- **Title / Body (Instrument Sans):** card titles and short paragraphs; body text stays under about 3 lines per block.
- **Label (Instrument Sans Bold, uppercase, 0.24em tracking):** nav, section labels, buttons. Short words only.
- **Data (JetBrains Mono):** dates, counts, versions, tech stacks, commit hashes. Use tabular figures.

## Layout

- **Grid:** 12 columns, 1200px content width, 80px outer margin on desktop and 20px on phones, 24px gutters. Spacing follows the 8px scale; sections are separated by `module` (120px) on desktop and 64px on phones.
- **Drafting grid:** a faint 60px grid on the paper behind the hero only. Darker every fifth line, fading out from left to right.
- **Hero:** the hollow display heading sits on the hard left edge. The pixel numerals and the primary action sit below it. The single tilted element on the page (−4° to −7°) is the primary action card or the "go" step in the workflow.
- **Workflow loop:** eleven equal square cards in one row on desktop (wrapping 4 + 4 + 3 on tablets, a 2-column grid on phones). Violet for my steps, Card for the AI steps, Teal for the last step, and the one yellow "approve" card, tilted.
- **Project cards:** equal-height siblings in a row; text adjusts, containers never widen.
- **Key screens:** Home (hero, metrics, toolbelt, workflow, selected work, contact) and the CV download.
- Short rows of equal items (metrics, icon rows) are centred on every width; headings and forms stay on the hard left edge.

## Elevation & Depth

Depth is a hard ink shadow, never blur. Cards and buttons use `box-shadow: 6px 6px 0 var(--color-ink)` (`spacing.shadow-offset`). On hover the card moves 2px towards its shadow (`translate(2px, 2px)`, shadow 4px), so it feels pressed. The hollow hero heading casts a solid Dusk Violet copy of itself offset by 6px (`text-shadow: 6px 6px 0 var(--color-secondary)`); the outline stays Ink on top. Nothing floats without its shadow, and nothing uses blur or glow.

## Shapes

- Cards and buttons: 12px corners (`rounded.md`) with a 2px Ink border.
- Fields: 6px corners (`rounded.sm`).
- Chips: fully rounded pills.
- Pixel shapes (numerals, the dot lattice, small status squares) stay square: 0px corners. Square vs rounded is the digital vs drafted signal.

## Components

- `button-primary`: Butter Yellow with Ink label, 2px Ink border, hard shadow. One per viewport.
- `button-secondary`: Card with Ink label and border, hard shadow. Use it for every other action.
- `card`: drafted volume (Surface fill, Ink border, hard shadow). `card-human` (violet) and `card-shipped` (teal) are for the workflow loop and status only.
- `metric`: a big JetBrains Mono or Silkscreen number with a label above it. The number is the information; the label is one or two words.
- `chip`: tech stack tags in JetBrains Mono.
- `status-shipped`: a small teal square plus a label, for "live", "CI passing" and similar states.
- `drafting-line` and `lattice-dot`: the hero's background patterns. A drafting line is a 1px Construction line; a lattice dot is a 4px Lattice square. Both are drawn as fills (the token's background colour), never as text. Decorative, `aria-hidden`.
- `field`, `field-label`, `field-error`: the contact form.

## Do's and Don'ts

- Do keep exactly one yellow element per viewport, and only for the main action or the "approve" step.
- Do give every card and button the hard ink shadow; don't add blur, glow or gradients.
- Do let the hero heading be hollow, stretched Gloock; don't add a literal copy of the poster (the giant BUILD word, the 98 squares) to the site.
- Do use Silkscreen for numerals only; don't set sentences in it.
- Do use Secondary Text (#5A547D), not Dusk Violet, for violet text on paper.
- Don't tilt more than one element per screen.
- Don't use pure white or pure black anywhere.
- Don't write paragraphs where a number, a chip or a card can say it.
