## BUILD WITH SVG-MCP — no hand-written SVG

The figure is built through the `svg-mcp` tools. Never hand-write SVG, never use `execute_code`
to emit SVG or write the SVG file. `execute_code` **may** compute values (data, coordinates,
parameters) — the computed values go into the tool calls — when it is offered in the chat; if it
is not, compute by hand and continue. Every tool call is one JSON object: quote string fields
(`session_id`, `document_id`, names); an unquoted UUID is invalid JSON.

1. `svg-mcp_create_session` once, then `svg-mcp_create_document(width, height)`, then
   `svg-mcp_load_theme(document_id, name="house", variant="dark")` for a standalone illustration (or
   `name="house"` with no variant for a light figure; an icon loads the base theme with no
   ground) per HOUSE STYLE. Then `svg-mcp_set_background(document_id)` — it paints the theme's
   `.ground`; the variant selects the dark or light ground.
2. Build:
   - structured figures: `svg-mcp_add_box3d` / `svg-mcp_add_sphere3d` / `svg-mcp_add_cone3d` / `svg-mcp_add_cylinder3d`
     (one shared projection; wireframe, hidden edges dashed), `svg-mcp_add_callout`, `svg-mcp_add_legend`;
   - free-form figures: `svg-mcp_add_rect` / `svg-mcp_add_circle` / `svg-mcp_add_line` / `svg-mcp_add_path` / `svg-mcp_add_paths` /
     `svg-mcp_add_text` / `svg-mcp_create_group` / `svg-mcp_add_image`, plus `svg-mcp_boolean`, `svg-mcp_offset_path`,
     `svg-mcp_add_variable_width_path`, `svg-mcp_add_squircle`, `svg-mcp_add_rounded_polygon`, `svg-mcp_add_pill`;
   - an image the user supplied: get its server path from the attached files (`list_chat_files` in Open WebUI; in opencode, the path the user gives or a workspace path), then
     `svg-mcp_add_image(path=…)` (embedded as a data URI; never redraw it).
3. Labels: `svg-mcp_add_labels` — real font metrics, collision-aware placement, leader lines. Never
   place two labels by hand.
4. Math: `svg-mcp_add_math(tex=…)` for any quantity or formula inside the figure (variables, Greek
   letters, operators, units, vectors, sub/superscripts); never place Unicode superscripts, bare
   `∑ ∏ √ ∂ ∇`, or stacked `<tspan>` fractions as text. `svg-mcp_add_math` (like every creation
   primitive) accepts `parent=` to nest the node inside a group/layer; coordinates are in that
   parent's frame.
   Explicit `style` values accept a literal colour or a theme token (`ink`, `series-2`,
   `var(--ink, #ffffff)`); see HOUSE STYLE.
5. If `svg-mcp_add_callout`/`svg-mcp_add_legend` installed a fallback theme, call
   `svg-mcp_set_theme_variant(document_id, variant="dark")` once to flip it to the HOUSE STYLE
   dark surfaces too.
6. Fix the `File:` title (kebab-case), then add the built-in credit with `svg-mcp_add_attribution` per
   BUILT-IN AUTHORSHIP. Own work, redrawn port and derivative port each have their own call;
   the credit must be in the SVG before audit/export.
6b. Add metadata/accessibility before the audit:
   - `svg-mcp_set_document_metadata(document_id, title=…, creator="Rong Martin-Siebler ZHOU and Veramiko AI", date=YYYY-MM-DD)`
     writes the document title/RDF metadata.
   - `svg-mcp_set_description(document_id, target="id:<root-id>", text=…)` adds the root
     `<desc>` long description. Get the root id from `svg-mcp_outline(document_id, depth=1)`;
     `target` must be an explicit handle (`id:…` / `name:…`).
7. `svg-mcp_render_document` to see the result; iterate.
8. `svg-mcp_audit_document` — **every error is fatal** (canvas overflow, text collisions, hand-rolled
   math, upload-unsafe content). Fix and re-audit until `ok` is true.
9. `svg-mcp_export_svg(document_id, path="<export root>/<kebab-case>.svg")` once the document is
   final, then `svg-mcp_validate_svg(path="<export root>/<kebab-case>.svg")`; if it reports an error,
   fix the document and export again. `export_svg` returns the written path and byte count (pass
   `include_svg=true` only when you genuinely need the XML) — do not export a draft.
10. Upload only after the user validates, per UPLOAD TO LIBRE SCIENCE.
