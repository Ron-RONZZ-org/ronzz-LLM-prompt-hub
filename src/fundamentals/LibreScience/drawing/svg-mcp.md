## BUILD WITH SVG-MCP — no hand-written SVG

The figure is built through the `svg-mcp` tools. Never hand-write SVG, never use `execute_code`
to emit SVG or write the SVG file. `execute_code` **may** compute values (data, coordinates,
parameters) — the computed values go into the tool calls — when it is offered in the chat; if it
is not, compute by hand and continue. Every tool call is one JSON object: quote string fields
(`session_id`, `document_id`, names); an unquoted UUID is invalid JSON.

1. `{{tool:svg-mcp:create_session}}` once, then `{{tool:svg-mcp:create_document}}(width, height)`, then
   `{{tool:svg-mcp:load_theme}}(document_id, name="house", variant="dark")` for a standalone illustration (or
   `name="house"` with no variant for a light figure; an icon loads the base theme with no
   ground) per HOUSE STYLE. Then `{{tool:svg-mcp:set_background}}(document_id)` — it paints the theme's
   `.ground`; the variant selects the dark or light ground.
2. Build:
   - structured figures: `{{tool:svg-mcp:add_box3d}}` / `{{tool:svg-mcp:add_sphere3d}}` / `{{tool:svg-mcp:add_cone3d}}` / `{{tool:svg-mcp:add_cylinder3d}}`
     (one shared projection; wireframe, hidden edges dashed), `{{tool:svg-mcp:add_callout}}`, `{{tool:svg-mcp:add_legend}}`;
   - free-form figures: `{{tool:svg-mcp:add_rect}}` / `{{tool:svg-mcp:add_circle}}` / `{{tool:svg-mcp:add_ellipse}}` / `{{tool:svg-mcp:add_line}}` / `{{tool:svg-mcp:add_path}}` / `{{tool:svg-mcp:add_paths}}` /
     `{{tool:svg-mcp:add_text}}` / `{{tool:svg-mcp:create_group}}` / `{{tool:svg-mcp:add_image}}`, plus `{{tool:svg-mcp:boolean}}`, `{{tool:svg-mcp:offset_path}}`,
     `{{tool:svg-mcp:add_variable_width_path}}`, `{{tool:svg-mcp:add_squircle}}`, `{{tool:svg-mcp:add_rounded_polygon}}`, `{{tool:svg-mcp:add_pill}}`;
   - arrows: `{{tool:svg-mcp:add_arrow}}` / `{{tool:svg-mcp:add_arrows}}` (one node per arrow, head built in; `{{tool:svg-mcp:edit_arrow}}` re-aims it) — not three hand-built paths;
   - an image the user supplied: get its server path from the attached files (`list_chat_files` in Open WebUI; in opencode, the path the user gives or a workspace path), then
     `{{tool:svg-mcp:add_image}}(path=…)` (embedded as a data URI; never redraw it).
3. Labels: `{{tool:svg-mcp:add_labels}}` — real font metrics, collision-aware placement, leader lines. Never
   place two labels by hand.
4. Math: `{{tool:svg-mcp:add_math}}(tex=…)` for any quantity or formula inside the figure (variables, Greek
   letters, operators, units, vectors, sub/superscripts); never place Unicode superscripts, bare
   `∑ ∏ √ ∂ ∇`, or stacked `<tspan>` fractions as text. `{{tool:svg-mcp:add_math}}` (like every creation
   primitive) accepts `parent=` to nest the node inside a group/layer; coordinates are in that
   parent's frame.
   Explicit `style` values accept a literal colour or a theme token (`ink`, `series-2`,
   `var(--ink, #ffffff)`); see HOUSE STYLE.
5. If `{{tool:svg-mcp:add_callout}}`/`{{tool:svg-mcp:add_legend}}` installed a fallback theme, call
   `{{tool:svg-mcp:set_theme_variant}}(document_id, variant="dark")` once to flip it to the HOUSE STYLE
   dark surfaces too.
6. Fix the `File:` title (kebab-case), then add the built-in credit with `{{tool:svg-mcp:add_attribution}}` per
   BUILT-IN AUTHORSHIP. Own work, redrawn port and derivative port each have their own call;
   the credit must be in the SVG before audit/export.
6b. Add metadata/accessibility before the audit:
   - `{{tool:svg-mcp:set_document_metadata}}(document_id, title=…, creator="Rong Martin-Siebler ZHOU and Veramiko AI", date=YYYY-MM-DD)`
     writes the document title/RDF metadata.
   - `{{tool:svg-mcp:set_description}}(document_id, target="id:<root-id>", text=…)` adds the root
     `<desc>` long description. Get the root id from `{{tool:svg-mcp:outline}}(document_id, depth=1)`;
     `target` must be an explicit handle (`id:…` / `name:…`).
6c. To fix a figure, edit it in place: `{{tool:svg-mcp:edit_text}}`, `{{tool:svg-mcp:restyle}}`, `{{tool:svg-mcp:translate_node}}`, `{{tool:svg-mcp:edit_arrow}}`, and `{{tool:svg-mcp:delete_node}}` / `{{tool:svg-mcp:delete_nodes}}` for a node that should not be there. Rebuild the document only when its geometry is wrong as a whole.
7. `{{tool:svg-mcp:render_document}}` to see the result; iterate.
8. `{{tool:svg-mcp:audit_document}}` — **every error is fatal** (canvas overflow, text collisions, hand-rolled
   math, upload-unsafe content). Fix and re-audit until `ok` is true.
9. `{{tool:svg-mcp:export_svg}}(document_id, path="<export root>/<kebab-case>.svg")` once the document is
   final, then `{{tool:svg-mcp:validate_svg}}(path="<export root>/<kebab-case>.svg")`; if it reports an error,
   fix the document and export again. `export_svg` returns the written path and byte count (pass
   `include_svg=true` only when you genuinely need the XML) — do not export a draft.
10. Upload only after the user validates, per UPLOAD TO LIBRE SCIENCE.
