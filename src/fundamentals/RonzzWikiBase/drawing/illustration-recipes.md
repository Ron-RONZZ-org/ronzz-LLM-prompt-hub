## RECIPES — vector illustrations

### Monochrome icon (24×24)

- `create_document(24, 24)` + `load_theme(name="house")`.
- Draw on a 24-unit grid with a 1-unit padding; 2-unit strokes, round caps and joins.
- Build the glyph from `add_rect` / `add_circle` / `add_line` / `add_path`; use `boolean` for a
  ring or a bezel, `offset_path` for an even-width outline.
- Use `fill="currentColor"` or the house ink for a monochrome icon; no text in an icon.
- `add_labels` is not needed; `audit_document` checks the bounds and collisions.

### Pictogram or illustration

- Use a 64×64 or 128×128 canvas for a pictogram, 800×600 or a square for an illustration.
- Flat fills from the house palette (`#1f4e79`, `#b45309`, `#2e7d6f`, `#909090`) or a single
  ink colour; no gradients, shadows, or 3-D effects unless requested.
- Build repeated elements with `add_paths`/`add_rects` (one call, many shapes), not copied
  coordinates.
- Keep a margin of at least 5 % of the canvas on every side; `audit_document` reports overflow.

### Annotated image overlay

1. `list_chat_files` → the message's uploads; take the server `path` of the image.
2. `add_image(path=…, x=0, y=0, width=…, height=…)` — embedded unchanged; do not redraw or trace
   it. Set the canvas to the image's pixel size (or a uniform scale).
3. `add_labels` for the requested labels (leader lines on); `add_callout` for a note that points
   at a node. Place arrows with `add_variable_width_path` or `add_line`.
4. `audit_document` checks that labels do not cover the artwork.

### 3D solid

- `add_box3d(origin, u, v, w, k, m, origin_screen)` — the eight vertices, twelve edges, and the
  three hidden edges at the far vertex are computed for you.
- `add_sphere3d(center, radius, …)`, `add_cone3d(base_center, radius, apex, …)`,
  `add_cylinder3d(base_center, radius, height, …)` — wireframe with hidden arcs dashed.
- Add `r`/`h`/axis labels with `add_labels`.

### Audit before presenting

- `audit_document` returns `ok` with no `errors`.
- Every element lies inside the canvas; no label overlaps another or the artwork.
- Prose labels are real text; formulas are `add_math` path nodes.
- The exported SVG is self-contained (embedded images, no external fonts or references).
- `validate_svg(path=…)` reports no error before upload.
