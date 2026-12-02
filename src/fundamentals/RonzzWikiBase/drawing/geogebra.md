## GeoGebra on RonzzWikiBase

A GeoGebra worksheet can be authored as **raw commands** with the `<geogebra>`
parser tag — no file upload. Usage reference:
https://wikibase.ronzz.org/wiki/Help:Contributing/richMediaContent#GeoGebra_commands_without_a_file

### The tag

```wikitext
<geogebra width=640 app=graphing>
A = (1, 2)
f(x) = x^2
</geogebra>
```

- One complete command per line; the player runs each non-empty line through
  `evalCommand` in order.
- `width` / `height` are pixels. The default is 800 × 600; a width alone keeps
  the 4:3 ratio. Do not exceed the article width (usually ≤ 800).
- `app` selects the GeoGebra app: `classic` (default), `graphing`, `geometry`,
  `3d`, `suite`, `evaluator`, `scientific`, `notes`.
- The tag content is capped at **20 000 bytes**; a longer tag renders an error
  notice instead of an applet.
- The player is fixed: menu bar off, tool bar on, algebra input on, right-click
  and file features off. Readers can pan, zoom and type in the algebra input.
- Commands run in a sandboxed, cookie-less cross-origin iframe. JavaScript from
  a material file is disabled; do not rely on `ggbOnInit` or object scripts.

### Command rules

- **One object per line**, with explicit meaningful labels (`A`, `P`, `f`,
  `c_1`, `alpha`), not auto-generated names.
- Create with algebra where possible (`Circle(A, B)`, `Segment(A, B)`,
  `Intersect(f, g)`, `Slider(a, 1, 10)`, `Sequence(...)`); do not draw
  point-by-point.
- **Presentation commands that work**: `ShowLabel(A, false)`,
  `SetCaption(A, "…")`, `SetColor(A, "red")`. Hide incidental auto-labels
  (intersections, helper points) and keep labels on what the reader must name.
- For reader-facing annotations, prefer a named text object:
  `t = Text("Point A", (1, 2))` — it is an ordinary object and is easy to
  validate. A `SetCaption` changes the caption, but whether it is displayed
  depends on the label mode.
- **Presentation commands that are unreliable in the web player**:
  `SetGridVisible`, `SetAxesVisible`, `SetLabelMode`, `SetVisibleInView`. Do not
  build the figure around them. Choose the `app` instead (`geometry` for a clean
  construction, `graphing` for functions, `3d` for spatial).
- The first rendered frame must read as a complete still.
- `evalCommand` returns `false` for valid scripting commands; never use its
  return value as a success signal. Check the resulting object state.
- No JavaScript, `Execute`, external URLs, `ggbOnInit`, or object scripts.

### VALIDATE — the exact snippet, in the real applet

1. `parse-wikitext` the exact `<geogebra>` snippet. The output must contain
   `<iframe class="ggb-embed"` and must **not** contain `ggb-embed-error`.
2. Copy the iframe's `src` (unescape `&amp;` to `&`) and `browser_navigate` to
   it. This is the exact URL the wiki will serve.
3. Wait for `window.ggbApplet`, then `browser_evaluate`:
   - `window.ggbApplet.getAllObjectNames()` must contain every label the
     construction defines;
   - `document.getElementById('ggb-error').hidden` must be `true`;
   - the values and attributes you claimed (for example
     `window.ggbApplet.getValueString('A')`,
     `getLabelVisible('A')`, `getCaption('A')`) must match.
4. `browser_console_messages({level:"error"})` and `browser_network_requests`
   must be clean. Ignore benign GeoGebra noise
   (`No version information available for component`, favicon, jQuery UI).
5. `browser_take_screenshot` and check the figure reads correctly.
6. Fix and repeat. A snippet that has not passed this check is not done.

### DELIVER

- **Snippet (default):** reply with the `<geogebra>` tag in a code block and one
  sentence around it.
- **Page edit (only when the user asks):** `get-page` first and pass its
  `latestRevisionId` to `update-page`; `parse-wikitext` the final page text.
- Do not upload a `.ggb`; this workflow authors the tag only.
