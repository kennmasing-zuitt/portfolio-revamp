# portfolio-revamp

Kenneth Masing's portfolio, live at [kenneth.masings.com](https://kenneth.masings.com) (replaces portfolio.masings.com, which redirects here), designed in the **Tender Tectonics** language: an architect's drafting sheet turning into software.

## Design

- [`DESIGN.md`](DESIGN.md): the design system and source of truth (tokens + rules, Google DESIGN.md spec, lints clean).
- [`docs/design/`](docs/design/): theme summary, `theme.css` (Tailwind v4 `@theme` export, Sheet mode), `theme-modes.css` (Deep and Mid modes), `tokens.json` (W3C DTCG), the theme preview page and the Figma theme boards (`theme-board-v2-*.jpg`; `theme-board-v1.jpg` is the superseded cream version).
- [`docs/design/source-canvas/`](docs/design/source-canvas/): the poster the design came from, its philosophy and the script that redraws it.
- Figma: [Tender Tectonics — Portfolio](https://www.figma.com/design/vBz92oszjc6LmBYQ8lDVmv) (pages: `00 Source canvas`, `Theme`, `Prototypes` (v1, superseded), `Prototypes v2` (approved desktop page, phone version, How I work and footer options)).

## Static site

The approved v2 portfolio lives in [`site/`](site/). It is plain HTML, CSS and vanilla JavaScript: no framework, package install or build step is needed to serve it.

```sh
python3 -m http.server 8000 --directory site
```

Open `http://localhost:8000`. Fonts load from Google Fonts. The site copies the Sheet tokens from `docs/design/theme.css` into `site/assets/css/tokens.css` as ordinary `:root` custom properties, followed by the Deep and Mid mode definitions. Keep that export aligned when changing `DESIGN.md`.

- `site/index.html`: semantic page, project links, inline workflow diagram and screen-reader sequence.
- `site/assets/css/site.css`: responsive layout, blueprint grid and component styling.
- `site/assets/js/site.js`: modal navigation, scroll-aware rail, single-action visibility and reduced-motion media fallback.
- `site/assets/media/`: H.264 looping previews, posters, compressed project images, full-size diagram and Open Graph image.
- `site/assets/icons/`: local official technology logos and project-link icons.

## Verification

The page was checked in Chromium at 1440×900, 1280×720, 1024×768, 820×1180, 390×844 and 360×740. Each viewport's document scroll width equals its client width. Desktop and phone screenshots were compared with the approved Figma frames; full copy and browser font rendering introduce small differences in wrapping and total page height.

Additional checks: modal focus containment and Escape return, mobile anchor landing below the bar, scroll-aware active navigation, sticky rail, equal-height sibling cards, no simultaneous yellow actions in a desktop scroll sweep, playing muted loops, and paused poster-only previews under reduced motion. Axe WCAG A/AA checks found no violations at desktop and phone sizes. A separate text/background check, including SVG node fills, found a minimum contrast of 4.69:1 across 194 rendered text elements on desktop.

Optional authoring checks (Node 22, not required for deployment):

```sh
npx --yes html-validate@10.4.0 site/index.html
npx --yes prettier@3.6.2 --check site/index.html site/assets/css/*.css site/assets/js/site.js .github/workflows/pages.yml .htmlvalidate.json
```

The HTML validator follows Prettier's void-element/doctype style. Muted autoplay is an intentional design requirement, so the `no-autoplay` authoring rule is disabled. JavaScript removes sources and autoplay when the visitor requests reduced motion.

## GitHub Pages

[`.github/workflows/pages.yml`](.github/workflows/pages.yml) deploys **only `site/`** on pushes to `main`, or a manual workflow dispatch. Design documents and local study material are not included in the Pages artifact. The workflow uses the `github-pages` environment and a single `pages` concurrency group.

The PR does not deploy or change repository settings. After merge, configure the Pages custom domain as `kenneth.masings.com` and add the DNS CNAME:

```text
kenneth -> kennmasing-zuitt.github.io.
```

`site/CNAME` already contains the domain. Confirm domain verification and HTTPS availability in Pages after DNS resolves. The public CV is `site/cv.pdf`, built from `~/documents/cv/cv_content.py` with `CV_PUBLIC=1 make_cv.py` (no phone number).
