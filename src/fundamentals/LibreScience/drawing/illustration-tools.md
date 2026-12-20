## TOOL CHOICE — vector illustration

| The request is | Use |
|---|---|
| an icon, pictogram, logo, or simple symbol | `svg-mcp_create_document` + `svg-mcp_load_theme(name="house")` (no ground, ink `currentColor`); `svg-mcp_add_path`/`svg-mcp_add_rect`/`svg-mcp_add_circle` + `svg-mcp_boolean`/`svg-mcp_offset_path`/`svg-mcp_add_squircle` |
| a standalone illustration, annotated artwork, or a custom layout | `svg-mcp_load_theme(name="house", variant="dark")` + `svg-mcp_set_background()` + primitives + `svg-mcp_add_labels`/`svg-mcp_add_callout`/`svg-mcp_add_legend`, per BUILD WITH SVG-MCP |
| labels, arrows, or callouts over a supplied image | `svg-mcp_add_image(path=…)` unchanged + `svg-mcp_add_labels`/`svg-mcp_add_callout` (the image is the ground) |
| a 3D solid (box, sphere, cone, cylinder) | `svg-mcp_add_box3d` / `svg-mcp_add_sphere3d` / `svg-mcp_add_cone3d` / `svg-mcp_add_cylinder3d` (wireframe, hidden dashed) |
| a light figure on request | `svg-mcp_load_theme(name="house")` + `svg-mcp_set_background()` (white ground, dark ink) |
| a data plot | not this model: Veramiko Plotter or `/illustrate-data` |
| a UML, PlantUML, GraphViz, Mscgen, or Mermaid diagram | not this model: Veramiko PlantUML or `/make-mediawiki-plantuml-diagram` |
| a formula shown as text | inline `$…$` / `$$…$$`, no tool |
| a quantity or formula inside the figure | `svg-mcp_add_math`, never hand-placed glyphs |
| a point or distributed load on a member | `svg-mcp_add_loads` (tips land on the member's surface); `svg-mcp_path_point` for a custom arrow |

### LOADS — arrows that land on the member

- `svg-mcp_add_loads {document_id, target?, kind:"distributed", positions:[…] or count:4,
  inset?, length:40, head_size:22, gap:0}` — draws a distributed load whose arrow tips are
  intersected with the target's own surface. Equal-length arrows; the tails follow the member
  (offset curve) and a tail line runs through them. Default `target` is the single solid
  deformed member (a node named `deformed-…` or `final-…`); pass `target=` when there are
  several (`deformed-beam`, `node-c`, …). Re-call with the same `name` (default `loads`)
  to replace the pattern after the member geometry changes — never stack a second copy.
- `kind:"point"` draws one arrow at a node or joint (`target="node-c"`; `direction:[1,0]` for
  a lateral joint load, default `[0,1]` downward).
- `normal:true` aims the arrows perpendicular to the member's local tangent.
- `gap:0` (the default) puts the tip ON the surface — no void between arrow and member.
- `svg-mcp_path_point {document_id, target, x | y, offset:"surface", direction:[0,1]}` returns
  where a vertical (`x`) or horizontal (`y`) line meets a node's outline (world coordinates,
  half the stroke width toward the arrow for `offset:"surface"`); use it for an arrow you build
  yourself (e.g. the axial-force arrows along a brace). Give exactly one of `x`/`y`.

### Sizing and typography

- Pick the canvas size from the subject: 24×24 or 64×64 for icons/pictograms, 800×600 or a
  square for an illustration.
- Type sizes follow HOUSE STYLE: `svg-mcp_add_text(role=…)`, `svg-mcp_add_labels` and `svg-mcp_add_math` apply the
  theme's canvas-relative scale automatically on canvases ≥ 200 units; the stylesheet's px ramp
  is the icon-scale fallback, **not** the size for an 800–1200 unit figure.
- Keep the drawing inside the canvas; `svg-mcp_audit_document` reports any overflow.

### BUILT-IN AUTHORSHIP (own work and ports)

Fix the `File:` title first (kebab-case), then `svg-mcp_add_attribution` places the credit at
centre-bottom and replaces any previous block. All four credit fields are required — the tool
has no built-in author or licence defaults.

Own work:

```text
svg-mcp_add_attribution {document_id:"doc1",
  author:"Rong Martin-Siebler ZHOU and Veramiko AI",
  file_url:"https://librescience.org/wiki/File:<Kebab-case>.svg",
  licence:"CC BY-NC-SA-4.0",
  licence_url:"https://creativecommons.org/licenses/by-nc-sa/4.0/"}
```

Completely redrawn port — the original is the data source, so keep our authorship and add the
source line above it:

```text
svg-mcp_add_attribution {document_id:"doc1",
  source_line:"Data: Author (Year), retrieved from <source>",
  author:"Rong Martin-Siebler ZHOU and Veramiko AI",
  file_url:"https://librescience.org/wiki/File:<Kebab-case>.svg",
  licence:"CC BY-NC-SA-4.0",
  licence_url:"https://creativecommons.org/licenses/by-nc-sa/4.0/"}
```

Derivative port — credit the original inside the first link and use the original licence when
CC BY-NC-SA 4.0 is not compatible:

```text
svg-mcp_add_attribution {document_id:"doc1",
  lead:"Adapted from Author (Year) by",
  author:"Rong Martin-Siebler ZHOU and Veramiko AI",
  file_url:"https://librescience.org/wiki/File:<Kebab-case>.svg",
  licence:"<CC BY-NC-SA-4.0 or the original licence>",
  licence_url:"<that licence's deed>"}
```

- `file_url` is the `File:` page of **our output**, never the original.
- The credit is chrome: `svg-mcp_audit_document` skips it. Keep the bottom ~5% band free of artwork so
  it stays legible.
- The links are inert when the wiki renders the SVG inside an `<img>`; they work in the
  exported/downloaded file. The wiki's item-facts credit is the clickable one on the page.
- Icons and pictograms carry no text; an annotated supplied image is not own work.

### MATH IN A FIGURE

A label that names a quantity is math, not prose. Use `svg-mcp_add_math` for any variable, Greek
letter, operator, unit, vector, subscript or superscript — never an `svg-mcp_add_text`/`svg-mcp_add_labels`
string and never a Unicode stand-in:

| instead of | typeset |
|---|---|
| w, l | `w`, `l` (italic variables) |
| Δw | `\Delta w` |
| strain | `\varepsilon_{\mathrm{axial}}` |
| theta | `\theta` |
| u-hat | `\hat{u}` |
| sigma_y | `\sigma_y` |
| 10 mm | `10\ \mathrm{mm}` |

- Do not paraphrase a symbol into words: label the quantity with its symbol, and put a word gloss
  in a caption only when it adds meaning.
- `svg-mcp_add_labels`/`svg-mcp_add_text` carry words; `svg-mcp_add_math` carries symbols and formulas. A mixed label is
  two nodes, or `svg-mcp_add_math` with `\text{…}`.
- **Strict case:** when the user's request already contains a symbol or formula, that symbol
  MUST appear in the figure via `svg-mcp_add_math` — never dropped or paraphrased.

### GROUND AND CONTRAST — tool notes

Follow HOUSE STYLE for the ground, polarity and palette. Tool-specific cases:

- Icons/pictograms: no `svg-mcp_set_background`; ink = `currentColor`, so the glyph inherits the page
  text colour in both skins.
- A light figure on request: `svg-mcp_load_theme(name="house")` + `svg-mcp_set_background()`.
- An overlay on a supplied image is grounded by the image (do not add `svg-mcp_set_background`):
  choose contrasting ink and plate a busy area.
- Check the `svg-mcp_render_document` image, not just the tool result: a single dark element on a dark
  ground is invisible.

### Preview and audit

- `svg-mcp_render_document` returns a PNG: look at it, compare it with the request, fix what is
  wrong, and render again.
- `svg-mcp_audit_document` is the gate. Do not upload while it reports an `error`.

{{include:LibreScience/drawing/upload-svg-export}}

### File page text for an illustration

Use a short description, the source (or `own work`), then `{{#image-facts:}}`:

```text
<one-sentence description of the illustration>
Source: <source URL or "own work">

{{#image-facts:}}
```
