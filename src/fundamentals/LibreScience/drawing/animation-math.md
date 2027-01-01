### Math content — KaTeX in HTML, path outlines in SVG

- **HTML text** (captions, labels, controls, readouts): write TeX with `$…$`
  (inline) or `$$…$$` on its own line (display), per the KaTeX requirements
  below. The page loads the wiki-hosted KaTeX
  (`/wiki/Special:Simulate/katex-0.19.6/katex.min.css` +
  `katex-0.19.6/katex.min.js`) and marks math containers with
  `data-math` (or `<lss-math tex="…">`); the runtime (`LibreScienceSimulate.renderMath`)
  typesets them. Never hand-write `<sub>`/`<sup>` or `<math>` for real math.
  The TeX source stays visible if the library fails to load.
- **Inline SVG**: formulas are path outlines (STIX) produced by the
  LibreScienceSimulate server (`scene_math`, via `svgMathGeometry`), stamped
  `data-math-spec` + `aria-label`; never `<text>` with Unicode superscripts,
  bare `^`/`_`, or `foreignObject`. Plain SVG `<text>` is only for words,
  numbers and units.
- **Canvas**: draw numbers/units in plain text; put formulas in an absolutely
  positioned HTML overlay (KaTeX), never rasterise TeX into the bitmap.

{{include:writing/katex-math-requirements}}

#### Access and tests

- Keep a plain-text equivalent in `aria-label` or a visually hidden status line
  for anything that exists only on the canvas.
- Assert the typeset markup (`querySelectorAll(".katex").length > 0`) and that
  no literal `$` remains in rendered text; assert `path[data-math-spec]` for
  SVG formulas.
