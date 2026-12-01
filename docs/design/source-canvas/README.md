# Source canvas: Tender Tectonics

The poster that set the art direction for the portfolio revamp. Made 1 Dec 2026 from the visual philosophy in [`philosophy.md`](philosophy.md) (v2, with Kenneth's typography brief). [`DESIGN.md`](../../../DESIGN.md), the theme and the Figma file all come from it.

![Tender Tectonics poster](poster.jpg)

## Files

- `poster.jpg`: 3000×4200 (JPEG q90 of the original PNG).
- `poster.pdf`: the same poster at 300 dpi.
- `philosophy.md`: the visual philosophy, verbatim.
- `render.py`: redraws the poster with Pillow. `python3 render.py` writes `poster.png` (set `OUT` for another path, `CANVAS_FONTS` for another font folder). Output is pixel-identical to the original.
- `fonts/`: Gloock and Instrument Sans (SIL Open Font License, licence files included).

Figma: page `00 Source canvas — Tender Tectonics` in [Tender Tectonics — Portfolio](https://www.figma.com/design/vBz92oszjc6LmBYQ8lDVmv).

## How it became the design system

- The tilted yellow card (step 04, "I approve") → Butter Yellow `#F2D378`: the one main action per screen, and the only tilted element.
- Violet cards and the violet offset shadow on BUILD → Dusk Violet `#706993` fills and the hero heading's shadow; `#5A547D` for violet text.
- Teal (step 11, the filled pixels in the D, the 98 squares) → Pine Teal `#2E4C46`: shipped and done states, pixel numerals.
- Warm drafting paper and its fading grid → Paper `#F3EDE0`, Card `#FAF7EF`, the Construction and Lattice patterns.
- Cards with a hard, unblurred ink shadow → drafted volumes: 2px Ink border, 12px corners, 6px hard shadow.
- Hollow serif B-U turning into pixel I-L-D → hollow, stretched Gloock headings and Silkscreen pixel numerals.
- Small tracked sans labels → Instrument Sans labels; JetBrains Mono for data.

## Hidden references

- 11 cards: the 11 steps of the AI-assisted workflow on portfolio.masings.com (violet = Kenneth's steps 01, 07, 08; teal = 11, repeat).
- The tilted yellow 04: "I approve. Nothing changes until I reply go."
- 98 teal squares: the 98 ticketed pull requests shipped through that loop.
- DRAWN 2015 / BUILT 2026: the PRC architect licence (UST architecture) and the current platform.
- 14.5794 N, 121.0359 E: Mandaluyong City.
- The 3 filled rows in the D are invented (a build still running), not a real count.
