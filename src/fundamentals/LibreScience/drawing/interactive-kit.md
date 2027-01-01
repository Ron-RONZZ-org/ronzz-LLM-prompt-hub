### LIBRE SCIENCE SIMULATE KIT — controls, state, caption

Use the shared runtime instead of hand-rolling controls, ARIA, keyboard paths and
state wiring. The page loads the versioned runtime from the wiki endpoint:

```html
<script src="/wiki/Special/Simulate/lssim-1.0.0.js"></script>
<meta name="animation-kit" content="1.0.0">
```

- Custom elements: `<lss-stage>` (root), `<lss-button>` (action `toggle` |
  `reset` | `step` | `custom`), `<lss-slider>`, `<lss-toggle>`, `<lss-select>`,
  `<lss-segmented>`, `<lss-stepper>`, `<lss-tabs>`, `<lss-drag-surface>`,
  `<lss-readout>`, `<lss-math>`. Controls carry a unique `name` attribute;
  they dispatch `lss-change` / `lss-drag` detail `{name, value}` and the
  controller exposes `LibreScienceSimulate.create({root})` with
  `sim.model({init, step, draw})`, `sim.set/get`, `sim.on`, `sim.start/stop`,
  `sim.reset`, `sim.state`. Readouts with `name="…"` update from that state key.
- Write the model body only (`init(state)`, `step(state, dt)`,
  `draw(state)`); no `fetch`, storage, `window.open` or modals. On the server
  side use `librescience-simulate-mcp` tools (`create_document`, control ops,
  `scene_*`, `set_model`, `audit`, `export_document`, `suggest_tests`) rather
  than hand-writing the document; `export_document` writes the draft file for
  `{{tool:mediawiki-mcp:animation-create}}(sourcePath=…)`. `audit` must be clean before publishing.
- **Caption** is semantic data on the animation's item, not in the HTML: pass
  `caption` (wikitext; `$…$`/`$$…$$` math, links, `[[File:…]]` allowed) and
  `captionLang` (language code, e.g. `en`, `fr`, `eo`, any supported language)
  to `{{tool:mediawiki-mcp:animation-create}}`/`{{tool:mediawiki-mcp:animation-update}}`; one claim per language is kept.
  `<title>` and `<meta name="description">` stay plain text (no TeX or HTML):
  they feed the iframe `title` attribute, the item description and fallback.
