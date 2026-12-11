## TOOL CHOICE — vector illustration

| The request is | Use |
|---|---|
| an icon, pictogram, logo, or simple symbol | `create_document` + `load_theme(name="house")` (no ground, ink `currentColor`); `add_path`/`add_rect`/`add_circle` + `boolean`/`offset_path`/`add_squircle` |
| a standalone illustration, annotated artwork, or a custom layout | `load_theme(name="house", variant="dark")` + `set_background()` + primitives + `add_labels`/`add_callout`/`add_legend`, per BUILD WITH SVG-MCP |
| labels, arrows, or callouts over a supplied image | `add_image(path=…)` unchanged + `add_labels`/`add_callout` (the image is the ground) |
| a 3D solid (box, sphere, cone, cylinder) | `add_box3d` / `add_sphere3d` / `add_cone3d` / `add_cylinder3d` (wireframe, hidden dashed) |
| a light figure on request | `load_theme(name="house")` + `set_background()` (white ground, dark ink) |
| a data plot | not this model: Veramiko Plotter or `/illustrate-data` |
| a UML, PlantUML, GraphViz, Mscgen, or Mermaid diagram | not this model: Veramiko PlantUML or `/make-mediawiki-plantuml-diagram` |
| a formula shown as text | inline `$…$` / `$$…$$`, no tool |
| a quantity or formula inside the figure | `add_math`, never hand-placed glyphs |

### Sizing and typography

- Pick the canvas size from the subject: 24×24 or 64×64 for icons/pictograms, 800×600 or a
  square for an illustration.
- The house theme's `[type_scale]` sizes text from the canvas's **smaller** side: title 1/16;
  subtitle, label and math label 1/20; caption/note 1/24. `add_text(role=…)`, `add_labels` and
  `add_math` apply it automatically. Pass an explicit size only for a genuine one-off. The
  stylesheet's px ramp is the icon-scale fallback, **not** the size for an 800–1200 unit figure.
- Keep the drawing inside the canvas; `audit_document` reports any overflow.

### BUILT-IN AUTHORSHIP (own work and ports)

Fix the `File:` title first (kebab-case), then `add_attribution` places the credit at
centre-bottom and replaces any previous block. All four credit fields are required — the tool
has no built-in author or licence defaults.

Own work:

```text
svg-mcp_add_attribution {document_id:"doc1",
  author:"Rong Martin-Siebler ZHOU and Veramiko AI",
  file_url:"https://wikibase.ronzz.org/wiki/File:<Kebab-case>.svg",
  licence:"CC BY-NC-SA-4.0",
  licence_url:"https://creativecommons.org/licenses/by-nc-sa/4.0/"}
```

Completely redrawn port — the original is the data source, so keep our authorship and add the
source line above it:

```text
svg-mcp_add_attribution {document_id:"doc1",
  source_line:"Data: Author (Year), retrieved from <source>",
  author:"Rong Martin-Siebler ZHOU and Veramiko AI",
  file_url:"https://wikibase.ronzz.org/wiki/File:<Kebab-case>.svg",
  licence:"CC BY-NC-SA-4.0",
  licence_url:"https://creativecommons.org/licenses/by-nc-sa/4.0/"}
```

Derivative port — credit the original inside the first link and use the original licence when
CC BY-NC-SA 4.0 is not compatible:

```text
svg-mcp_add_attribution {document_id:"doc1",
  lead:"Adapted from Author (Year) by",
  author:"Rong Martin-Siebler ZHOU and Veramiko AI",
  file_url:"https://wikibase.ronzz.org/wiki/File:<Kebab-case>.svg",
  licence:"<CC BY-NC-SA-4.0 or the original licence>",
  licence_url:"<that licence's deed>"}
```

- `file_url` is the `File:` page of **our output**, never the original.
- The credit is chrome: `audit_document` skips it. Keep the bottom ~5% band free of artwork so
  it stays legible.
- The links are inert when the wiki renders the SVG inside an `<img>`; they work in the
  exported/downloaded file. The wiki's item-facts credit is the clickable one on the page.
- Icons and pictograms carry no text; an annotated supplied image is not own work.

### MATH IN A FIGURE

A label that names a quantity is math, not prose. Use `add_math` for any variable, Greek
letter, operator, unit, vector, subscript or superscript — never an `add_text`/`add_labels`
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
- `add_labels`/`add_text` carry words; `add_math` carries symbols and formulas. A mixed label is
  two nodes, or `add_math` with `\text{…}`.
- **Strict case:** when the user's request already contains a symbol or formula, that symbol
  MUST appear in the figure via `add_math` — never dropped or paraphrased.

### GROUND AND CONTRAST

Every figure has an explicit ground. A transparent canvas takes the viewer's theme as its
ground, and dark ink then vanishes on a dark skin.

- Icons/pictograms are the exception: no ground, ink = `currentColor`, so the glyph inherits the
  page text colour in both skins.
- Standalone illustrations, annotated artwork and 3D solids: `load_theme(..., variant="dark")`
  then `set_background()`. The ground rect takes the theme's `--canvas` and every role its
  `--ink`, so the whole figure is light-on-dark with no per-element colours.
- A light figure is `load_theme(name="house")` + `set_background()` (white ground, dark ink).
- One polarity for everything — ground, shape fill/stroke, text, math, leaders, dots, legends,
  callouts. A single dark element on a dark ground is invisible; check the `render_document`
  image, not just the tool result.
- An overlay on a supplied image is grounded by the image: choose contrasting ink and plate a
  busy area.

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
