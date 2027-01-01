### HOUSE STYLE

- **Ground.** Standalone illustrations, animated figures and interactive figures are
  light-on-dark. With svg-mcp: `{{tool:svg-mcp:load_theme}}(document_id, name="house", variant="dark")` then
  `{{tool:svg-mcp:set_background}}()`. The ground rect takes the theme's `--canvas` (`#0f2230`) and every role
  its `--ink` (`#f4f9fd`). In an HTML/p5 frame, use the same two colours. Never paint a ground,
  text or ink colour by hand, and never leave a standalone figure on a transparent canvas.
  **Data plots are the exception:** the chart category uses the house theme's light ground
  (white), per PLOT STYLE.
- **Type.** The house serif is `Liberation Serif`, `Times New Roman`, Times; in svg-mcp it
  comes from the roles: `title`, `subtitle`, `label`, `caption`. Their size is the theme's
  type scale — title 1/16, subtitle and label 1/20, caption 1/24 of the canvas's smaller side.
  Pass an explicit size only for a genuine one-off (a plot's own size ramp is in PLOT STYLE).
  In an HTML/p5 frame, use the same family and ramp explicitly.
- **Readable type — floors, not suggestions.** Never shrink text to fit a crowded
  canvas. On a 1280-wide figure, caption/explanatory sentences and math labels/math
  text are at least 34 px, section headings at least the caption size, tick labels at
  least 20 px, and the title larger still. If a line overflows, wrap it onto a second
  line, shorten it, or enlarge the canvas. Measure with `{{tool:svg-mcp:measure_text}}` first and
  inspect the 1:1 render.
- **Credit line = caption size.** The credit line must be exactly the figure's caption
  text size — never larger or smaller. `{{tool:svg-mcp:add_attribution}}` auto-sizes from the
  theme caption scale (smaller side ÷ 24) and then shrinks to fit the canvas width,
  returning `size` and `credit_id`; when that differs from the caption size, overwrite
  `credit_id` with `{{tool:svg-mcp:edit_text}}` to the caption `font-size` and re-render to
  confirm it stays centred and collision-free.
- **Text and math.** Start every sentence or prose phrase with a capital letter
  whenever possible (captions, notes, annotations); keep lowercase only for symbols,
  units and math variables. Show the mathematics instead of explaining it in prose:
  write the equation with `{{tool:svg-mcp:add_math}}` and let the symbols carry the statement —
  do not restate in prose what a formula already says.
- **Palette.** Series colours, in order: `#1f4e79` navy, `#b45309` amber, `#c55a11` orange,
  `#2e7d6f` teal, `#909090` grey. Strokes and leaders are ink; captions are ink-muted. No
  rainbow, no gradient, no shadow, no 3-D effect. In an HTML/p5 frame, use these same hex
  values.
- **Tokens in tool calls.** A `style` value or animation keyframe may name a theme token
  instead of a literal: `"ink"`, `"series-2"`, `"--ink"`, or `"var(--ink, #ffffff)"`; an optional
  `var()` fallback is honoured. Inline `style` tokens resolve when applied; keyframe tokens resolve
  at every materialisation, so a variant switch follows. Unknown tokens are rejected — use the
  palette above or a token the loaded theme actually defines.
- **One polarity.** Ground, strokes, text, leaders and annotations all read against the same
  ground. A single dark element on a dark ground is invisible — check the rendered image.
- **A moving figure is still the same figure.** The ground, the labels and every static
  annotation keep the still's style; motion changes position, opacity or stroke extent, not
  the design language.
- **Editing an existing figure — edit in place, don't rebuild.** When changing only
  text, labels, colours or positions in a figure that already has motion, import it
  with `{{tool:svg-mcp:import_svg}}` and mutate its nodes in place (`{{tool:svg-mcp:edit_text}}`,
  `{{tool:svg-mcp:translate_node}}`, `{{tool:svg-mcp:restyle}}`, `{{tool:svg-mcp:edit_arrow}}`,
  `{{tool:svg-mcp:delete_node}}`, …). `import_svg` restores the
  `data-svgmcp-motion` tracks, `@keyframes` and inline animation bindings — verify with
  `{{tool:svg-mcp:list_animations}}`. Never regenerate the SVG from a hand-written script:
  raw markup that omits `data-svgmcp-motion`/keyframes imports with zero animation
  tracks, forcing every track to be replayed. If geometry that animated nodes depend
  on moves (e.g. a dial centre or bar baseline), re-issue only the affected tracks
  with new `transform_origin` values.


### Theme classes and roles — read the document, not the source

After `{{tool:svg-mcp:load_theme}}(...)`, call `{{tool:svg-mcp:list_styles}}(document_id)` for the exact class
names the loaded theme serves, and attach them with `styles=[…]` on a constructor or
`{{tool:svg-mcp:apply_styles}}`. Text takes the theme roles via `role="title" | "subtitle" | "label" |
"caption"`.

The house theme materialises classes such as `house-series-1` … `house-series-8` (palette
order), `house-axis`, `house-gridline`, `house-reference`, `house-ground` and `house-chart`.
**Never read the svg-mcp repository or its CSS files (`styles.css`, `dark.css`) to discover
styling** — `{{tool:svg-mcp:list_styles}}` and the theme guidance returned by `{{tool:svg-mcp:load_theme}}` are
authoritative.

### Math

{{include:writing/katex-math-requirements}}

### Caption/text comment

{{include:writing/English}}
