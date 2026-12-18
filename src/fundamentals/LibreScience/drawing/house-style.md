### HOUSE STYLE — the figure style every model shares

- **Ground.** Standalone illustrations, animated figures and interactive figures are
  light-on-dark. With svg-mcp: `svg-mcp_load_theme(document_id, name="house", variant="dark")` then
  `svg-mcp_set_background()`. The ground rect takes the theme's `--canvas` (`#0f2230`) and every role
  its `--ink` (`#f4f9fd`). In an HTML/p5 frame, use the same two colours. Never paint a ground,
  text or ink colour by hand, and never leave a standalone figure on a transparent canvas.
  **Data plots are the exception:** the chart category uses the house theme's light ground
  (white), per PLOT STYLE.
- **Type.** The house serif is `Liberation Serif`, `Times New Roman`, Times; in svg-mcp it
  comes from the roles: `title`, `subtitle`, `label`, `caption`. Their size is the theme's
  type scale — title 1/16, subtitle and label 1/20, caption 1/24 of the canvas's smaller side.
  Pass an explicit size only for a genuine one-off (a plot's own size ramp is in PLOT STYLE).
  In an HTML/p5 frame, use the same family and ramp explicitly.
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


### Theme classes and roles — read the document, not the source

After `svg-mcp_load_theme(...)`, call `svg-mcp_list_styles(document_id)` for the exact class
names the loaded theme serves, and attach them with `styles=[…]` on a constructor or
`svg-mcp_apply_styles`. Text takes the theme roles via `role="title" | "subtitle" | "label" |
"caption"`.

The house theme materialises classes such as `house-series-1` … `house-series-8` (palette
order), `house-axis`, `house-gridline`, `house-reference`, `house-ground` and `house-chart`.
**Never read the svg-mcp repository or its CSS files (`styles.css`, `dark.css`) to discover
styling** — `svg-mcp_list_styles` and the theme guidance returned by `svg-mcp_load_theme` are
authoritative.
