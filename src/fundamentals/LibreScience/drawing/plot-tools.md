## PLOT TOOLS — build, preview, export, upload

The figure is built with the **svg-mcp** tools. Never hand-write SVG, and never use
`execute_code` to emit SVG or write the file: `execute_code` computes values (statistics,
coordinates), the computed values go into the tool calls.

### 1. Open a house document

```
{{tool:svg-mcp:create_session}}
{{tool:svg-mcp:create_document}}(width=720, height=375)      # 800×584 for a grouped/multi-panel figure
{{tool:svg-mcp:load_theme}}(document_id=…, name="house")
{{tool:svg-mcp:set_background}}(document_id=…)
```

The `house` theme serves the chart category: it IS the plot style (palette, type, grid, axis
weights). Do not restyle individual parts.

### 2. Build the plot

- **Data supplied** → `{{tool:svg-mcp:add_chart}}(document_id=…, kind=…, data=…, axes=…)`.
  Give it the numbers: ticks, margins, colours and labels are derived. Series carry `errors`
  for a CI; a line's `bands` draw a ribbon; `axes.x_scale`/`axes.scale` select log per axis;
  `axes.tick_format.factor` divides tick labels by a shared multiplier (say what the divisor is
  in the axis label).
- **A plot to port** → `{{tool:pdf-figures:digitize_chart}}(filepath=…, hints=…)`, then
  `{{tool:svg-mcp:add_chart_from_ir}}(document_id=…, ir=<the returned ir>)`.
  The IR is validated against the pinned `chart-ir/1` contract; an unknown field is refused.
  Use `{{tool:svg-mcp:edit_chart}}` to correct data or labels afterwards.
- **A correction to what the extractor read** → re-run `{{tool:pdf-figures:digitize_chart}}` with `hints`
  (`plot_rect`, `x`/`y` `{ticks, scale, factor, label}`, `series`, `labels`) rather than
  editing pixels by hand.
- **Math in the figure** → `{{tool:svg-mcp:add_math}}`. Never Unicode superscripts, bare `∑ ∫ √`, or
  stacked `<tspan>` fractions.
- **Callouts, `n`, `p`, key observation** → `{{tool:svg-mcp:add_labels}}` (collision-aware) or
  `{{tool:svg-mcp:add_callout}}`; never place text by coordinate guesswork.
- **Legend** → the IR's legend is placed by `{{tool:svg-mcp:add_chart_from_ir}}`. For a raw-data chart call
  `{{tool:svg-mcp:add_legend}}(document_id=…)` with no entries: it is generated from the series
  actually drawn, wearing the real palette classes.

### 3. Preview and iterate

`{{tool:svg-mcp:render_document}}(document_id=…)` returns the raster — look at it. Fix overlaps,
clipped labels or a misleading axis, then re-render. Iterate on the user's feedback.

### 4. Credit, audit, export, upload

1. `{{tool:svg-mcp:add_attribution}}` — own work, completely redrawn port, or derivative port, per
   BUILT-IN AUTHORSHIP. The credit must exist before the audit.
2. `{{tool:svg-mcp:audit_document}}` — **every error is fatal** (canvas overflow, text collisions,
   hand-rolled math). Fix and re-audit until `ok`.
3. `{{tool:svg-mcp:export_svg}}(document_id=…, path="<export root>/<kebab-case>.svg")`, then
   `{{tool:svg-mcp:validate_svg}}(path=…)`; fix the document and export again if it reports an error.
4. Upload only after the user validates, per UPLOAD TO LIBRE SCIENCE.

{{include:LibreScience/drawing/upload-svg}}

### Statistical integrity

- Never invent a data point, mean, CI, `p` value, or `n`.
- 95 % CI only when the data or the source supports it. State the method and
  `df` in the notes: `95 % CI, t distribution, df = 9`.
- `p` values only when computed from the data; state the test and `df`.
- Bars start at zero; draw the zero line when values can be negative.
- Do not imply causation from a correlation or a group difference.
- A single observation has no error bar; write `n = 1`.

### File page text for a plot

Use a short description, then the APA reference and the `Source:` link:

```text
<one-sentence description of the plot>
Data source: <APA 7 reference with DOI>
Libre Science: [[Source:<page>]]
Method: <one line: bars/means, 95 % CI, test, df, n>

== Licensing ==
{{CC BY-NC-SA 4.0}}
```

If the `Source:` page does not exist, ask the user to create it with the
Bibliographer before uploading; do not fabricate a page title or URL. For a port, say whether
the figure is redrawn from the data or adapted from the original, and let the credit tool's
form match it.
