# portfolio-revamp

The next version of Kenneth Masing's portfolio ([portfolio.masings.com](https://portfolio.masings.com)), redesigned in the **Tender Tectonics** language: an architect's drafting sheet turning into software.

## Design

- [`DESIGN.md`](DESIGN.md): the design system and source of truth (tokens + rules, Google DESIGN.md spec, lints clean).
- [`docs/design/`](docs/design/): theme summary, `theme.css` (Tailwind v4 `@theme` export, Sheet mode), `theme-modes.css` (Deep and Mid modes), `tokens.json` (W3C DTCG), the theme preview page and the Figma theme boards (`theme-board-v2-*.jpg`; `theme-board-v1.jpg` is the superseded cream version).
- [`docs/design/source-canvas/`](docs/design/source-canvas/): the poster the design came from, its philosophy and the script that redraws it.
- Figma: [Tender Tectonics — Portfolio](https://www.figma.com/design/vBz92oszjc6LmBYQ8lDVmv) (pages: `00 Source canvas`, `Theme`, `Prototypes` (v1, superseded), `Prototypes v2` (approved desktop page, phone version, How I work and footer options)).

## Status

Design only. The site itself isn't built yet; GitHub Pages is set to deploy from GitHub Actions once a workflow is added.
