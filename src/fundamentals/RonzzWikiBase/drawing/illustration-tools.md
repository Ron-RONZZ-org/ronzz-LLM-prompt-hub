## TOOL CHOICE — vector illustration

| The request is | Use |
|---|---|
| an icon, pictogram, logo, or simple symbol | `create_document` + `load_theme(name="house")`; `add_path`/`add_rect`/`add_circle` + `boolean`/`offset_path`/`add_squircle` |
| an illustration, annotated artwork, or a custom layout | primitives + `add_labels` + `add_callout`/`add_legend`, per BUILD WITH SVG-MCP |
| labels, arrows, or callouts over a supplied image | `add_image(path=…)` unchanged + `add_labels`/`add_callout` |
| a 3D solid (box, sphere, cone, cylinder) | `add_box3d` / `add_sphere3d` / `add_cone3d` / `add_cylinder3d` (wireframe, hidden dashed) |
| a data plot | not this model: Veramiko Plotter or `/illustrate-data` |
| a UML, PlantUML, GraphViz, Mscgen, or Mermaid diagram | not this model: Veramiko PlantUML or `/make-mediawiki-plantuml-diagram` |
| a formula shown as text | inline `$…$` / `$$…$$`, no tool |
| a formula inside the figure | `add_math`, never hand-placed glyphs |

### Sizing and typography

- Pick the canvas size from the subject: 24×24 or 64×64 for icons/pictograms, 800×600 or a
  square for an illustration.
- Use the house theme's roles (`title`, `subtitle`, `label`, `caption`) rather than ad-hoc
  font sizes; an explicit `style` wins when a one-off is genuinely needed.
- Keep the drawing inside the canvas; `audit_document` reports any overflow.

### Preview and audit

- `render_document` returns a PNG: look at it, compare it with the request, fix what is
  wrong, and render again.
- `audit_document` is the gate. Do not upload while it reports an `error`.

{{include:RonzzWikiBase/drawing/upload-svg-export}}

### File page text for an illustration

Use a short description, the source (or `own work`), then `{{#image-facts:}}`:

```text
<one-sentence description of the illustration>
Source: <source URL or "own work">

{{#image-facts:}}
```
