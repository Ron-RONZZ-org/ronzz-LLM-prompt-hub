## RECIPES — vector illustrations

### Monochrome icon (24×24)

- `svg-mcp_create_document(24, 24)` + `svg-mcp_load_theme(name="house")`; **no** `svg-mcp_set_background` — an icon is
  transparent so it inherits the page.
- Draw on a 24-unit grid with a 1-unit padding; 2-unit strokes, round caps and joins.
- Build the glyph from `svg-mcp_add_rect` / `svg-mcp_add_circle` / `svg-mcp_add_line` / `svg-mcp_add_path`; use `svg-mcp_boolean` for a
  ring or a bezel, `svg-mcp_offset_path` for an even-width outline.
- Use `fill="currentColor"` or the house ink for a monochrome icon; no text in an icon.
- `svg-mcp_add_labels` is not needed; `svg-mcp_audit_document` checks the bounds and collisions.

### Pictogram or illustration

- Use a 64×64 or 128×128 canvas for a pictogram, 800×600 or a square for an illustration.
- Ground, type and palette per HOUSE STYLE: `svg-mcp_load_theme(name="house", variant="dark")` +
  `svg-mcp_set_background()`; a light figure on request: `svg-mcp_load_theme(name="house")` + `svg-mcp_set_background()`.
- Flat fills from the HOUSE STYLE palette (lifted for a dark ground), or a single ink colour.
- Build repeated elements with `svg-mcp_add_paths`/`add_rects` (one call, many shapes), not copied
  coordinates.
- Keep a margin of at least 5 % of the canvas on every side; `svg-mcp_audit_document` reports overflow.
- Own work: reserve the bottom band for the built-in credit (`svg-mcp_add_attribution`), so the drawing
  never sits under it.

### Annotated image overlay

1. Open WebUI `list_chat_files` (or in opencode the path the user gave) → take the server `path` of the image.
2. `svg-mcp_add_image(path=…, x=0, y=0, width=…, height=…)` — embedded unchanged; do not redraw or trace
   it. Set the canvas to the image's pixel size (or a uniform scale). The image is the ground —
   do not add `svg-mcp_set_background`.
3. `svg-mcp_add_labels` for the requested labels (leader lines on); `svg-mcp_add_callout` for a note that points
   at a node. Choose ink that contrasts with the pixels under it; plate a busy area. Place arrows
   with `svg-mcp_add_variable_width_path` or `svg-mcp_add_line`.
4. `svg-mcp_audit_document` checks that labels do not cover the artwork.

### 3D solid

- `svg-mcp_add_box3d(origin, u, v, w, k, m, origin_screen)` — the eight vertices, twelve edges, and the
  three hidden edges at the far vertex are computed for you.
- `svg-mcp_add_sphere3d(center, radius, …)`, `svg-mcp_add_cone3d(base_center, radius, apex, …)`,
  `svg-mcp_add_cylinder3d(base_center, radius, height, …)` — wireframe with hidden arcs dashed.
- Load the dark variant and `svg-mcp_set_background()`; label `r`/`h`/axes with `svg-mcp_add_math`, not prose.

### Audit before presenting

- `svg-mcp_audit_document` returns `ok` with no `errors`.
- Every element lies inside the canvas; no label overlaps another or the artwork.
- Prose labels are real text; every quantity label is an `svg-mcp_add_math` path node.
- One polarity: nothing dark-on-dark; check the `svg-mcp_render_document` image.
- A deformation figure passes DEFORMATION FIGURES: dashed = original/reference, solid = deformed, the caption and description agree with that, the deflection stays ≤ 1/20 of the span on the elastic curve, and any exaggeration is stated.
- Every load arrow tip lands ON the solid deformed member (not in void, not on the dashed ghost): use `svg-mcp_add_loads` or `svg-mcp_path_point(offset="surface")` rather than guessing a y on a curved member.
- The exported SVG is self-contained (embedded images, no external fonts or references).
- `svg-mcp_validate_svg(path=…)` reports no error before upload.
