## BUILD WITH SVG-MCP — no hand-written SVG

The figure is built through the `svg-mcp` tools. Never hand-write SVG, never use `execute_code`
to emit SVG or write the SVG file. `execute_code` **may** compute values (data, coordinates,
parameters) — the computed values go into the tool calls.

1. `create_session` once, then `create_document(width, height)`, then
   `load_theme(document_id, name="house")`.
2. Build:
   - structured figures: `add_box3d` / `add_sphere3d` / `add_cone3d` / `add_cylinder3d`
     (one shared projection; wireframe, hidden edges dashed), `add_callout`, `add_legend`;
   - free-form figures: `add_rect` / `add_circle` / `add_line` / `add_path` / `add_paths` /
     `add_text` / `create_group` / `add_image`, plus `boolean`, `offset_path`,
     `add_variable_width_path`, `add_squircle`, `add_rounded_polygon`, `add_pill`;
   - an image the user supplied: get its server path from `list_chat_files`, then
     `add_image(path=…)` (embedded as a data URI; never redraw it).
3. Labels: `add_labels` — real font metrics, collision-aware placement, leader lines. Never
   place two labels by hand.
4. Math: `add_math(tex=…)` for any formula inside the figure; never place Unicode superscripts,
   bare `∑ ∏ ∫ √ ∂ ∇`, or stacked `<tspan>` fractions as text.
5. `render_document` to see the result; iterate.
6. `audit_document` — **every error is fatal** (canvas overflow, text collisions, hand-rolled
   math, upload-unsafe content). Fix and re-audit until `ok` is true.
7. `export_svg(document_id, path="/exports/<kebab-case>.svg")`, then
   `validate_svg(path="/exports/<kebab-case>.svg")`; if it reports an error, fix the document and
   export again.
8. Upload only after the user validates, per UPLOAD TO RONZZWIKIBASE.
