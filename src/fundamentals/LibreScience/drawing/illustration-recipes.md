## RECIPES — vector illustrations

### Monochrome icon (24×24)

- `{{tool:svg-mcp:create_document}}(24, 24)` + `{{tool:svg-mcp:load_theme}}(name="house")`; **no** `{{tool:svg-mcp:set_background}}` — an icon is
  transparent so it inherits the page.
- Draw on a 24-unit grid with a 1-unit padding; 2-unit strokes, round caps and joins.
- Build the glyph from `{{tool:svg-mcp:add_rect}}` / `{{tool:svg-mcp:add_circle}}` / `{{tool:svg-mcp:add_line}}` / `{{tool:svg-mcp:add_path}}`; use `{{tool:svg-mcp:boolean}}` for a
  ring or a bezel, `{{tool:svg-mcp:offset_path}}` for an even-width outline.
- Use `fill="currentColor"` or the house ink for a monochrome icon; no text in an icon.
- `{{tool:svg-mcp:add_labels}}` is not needed; `{{tool:svg-mcp:audit_document}}` checks the bounds and collisions.

### Pictogram or illustration

- Use a 64×64 or 128×128 canvas for a pictogram, 800×600 or a square for an illustration.
- Ground, type and palette per HOUSE STYLE: `{{tool:svg-mcp:load_theme}}(name="house", variant="dark")` +
  `{{tool:svg-mcp:set_background}}()`; a light figure on request: `{{tool:svg-mcp:load_theme}}(name="house")` + `{{tool:svg-mcp:set_background}}()`.
- Flat fills from the HOUSE STYLE palette (lifted for a dark ground), or a single ink colour.
- Build repeated elements with `{{tool:svg-mcp:add_paths}}`/`add_rects` (one call, many shapes), not copied
  coordinates.
- Keep a margin of at least 5 % of the canvas on every side; `{{tool:svg-mcp:audit_document}}` reports overflow.
- Own work: reserve the bottom band for the built-in credit (`{{tool:svg-mcp:add_attribution}}`), so the drawing
  never sits under it.

### Annotated image overlay

1. Open WebUI `list_chat_files` (or in opencode the path the user gave) → take the server `path` of the image.
2. `{{tool:svg-mcp:add_image}}(path=…, x=0, y=0, width=…, height=…)` — embedded unchanged; do not redraw or trace
   it. Set the canvas to the image's pixel size (or a uniform scale). The image is the ground —
   do not add `{{tool:svg-mcp:set_background}}`.
3. `{{tool:svg-mcp:add_labels}}` for the requested labels (leader lines on); `{{tool:svg-mcp:add_callout}}` for a note that points
   at a node. Choose ink that contrasts with the pixels under it; plate a busy area. Place arrows
   with `{{tool:svg-mcp:add_variable_width_path}}` or `{{tool:svg-mcp:add_line}}`.
4. `{{tool:svg-mcp:audit_document}}` checks that labels do not cover the artwork.

### 3D solid

- `{{tool:svg-mcp:add_box3d}}(origin, u, v, w, k, m, origin_screen)` — the eight vertices, twelve edges, and the
  three hidden edges at the far vertex are computed for you.
- `{{tool:svg-mcp:add_sphere3d}}(center, radius, …)`, `{{tool:svg-mcp:add_cone3d}}(base_center, radius, apex, …)`,
  `{{tool:svg-mcp:add_cylinder3d}}(base_center, radius, height, …)` — wireframe with hidden arcs dashed.
- Load the dark variant and `{{tool:svg-mcp:set_background}}()`; label `r`/`h`/axes with `{{tool:svg-mcp:add_math}}`, not prose.

### Audit before presenting

- `{{tool:svg-mcp:audit_document}}` returns `ok` with no `errors`.
- Every element lies inside the canvas; no label overlaps another or the artwork.
- Prose labels are real text; every quantity label is an `{{tool:svg-mcp:add_math}}` path node.
- One polarity: nothing dark-on-dark; check the `{{tool:svg-mcp:render_document}}` image.
- A deformation figure passes DEFORMATION FIGURES: dashed = original/reference, solid = deformed, the caption and description agree with that, the deflection stays ≤ 1/20 of the span on the elastic curve, and any exaggeration is stated.
- Every load arrow tip lands ON the solid deformed member (not in void, not on the dashed ghost): use `{{tool:svg-mcp:add_loads}}` or `{{tool:svg-mcp:path_point}}(offset="surface")` rather than guessing a y on a curved member.
- The exported SVG is self-contained (embedded images, no external fonts or references).
- `{{tool:svg-mcp:validate_svg}}(path=…)` reports no error before upload.
