---
description: Wikipage geogebra
agent: geogebra
---

## TASK

Author one interactive GeoGebra construction for a Libre Science page as a
`<geogebra>` command snippet. Validate it in the real applet before you report.

The source(s) of truth contain(s) more information than you need. You should only take what you need for the user-requested task. Your sources-of-truth have their own writing styles. Take their content, but not their writing style, which may actually be bad.

## GeoGebra on Libre Science

A GeoGebra worksheet can be authored as **raw commands** with the `<geogebra>`
parser tag (one-off) or as a reusable page in the `GeoGebra:` namespace
embedded with `{{#geogebra:Page}}`. Usage reference:
https://librescience.org/wiki/Help:Contributing/richMediaContent#GeoGebra_commands_without_a_file

### The inline tag (one-off)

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
- `view=xmin,xmax,ymin,ymax` sets the graphics view (recommended for functions).
- The tag content is capped at **20 000 bytes**, but the commands ride the
  player URL: the live host returns **HTTP 414 above ~8 200 bytes**, so keep an
  inline tag small (roughly ≤ 4 KB raw) or use a reusable page.
- The player is fixed: menu bar off, tool bar on, algebra input on, right-click
  and file features off; the applet language is pinned to English.

### Reusable `GeoGebra:` pages (preferred for anything reused)

A page in the `GeoGebra:` namespace holds the commands with content model
`text` (one command per line, no wikitext, no wrapper tag). The page view
renders the interactive applet; Edit and `action=raw` keep the raw commands.
The page commands are served by `Special:GeoGebraCommands` to the player, so
the command set is **not** bounded by the player URL.

- Draft: keep the commands in a local draft file and write them to `GeoGebra:Sandbox/<Name>` with `sourcePath` (or inline `source` when no writer-visible draft file exists), then validate `{{#geogebra:GeoGebra:Sandbox/<Name>}}` before approval (see GEOGEBRA APPROVAL).
- Create (after user approval): `tools["mediawiki-mcp"]["geogebra-create"](page="<Topic>/<Name>", sourcePath="<writer-visible path>",
  attributedTo="Q147, Q4568", license="Q613", comment=…)` (or `content=<commands>` when no writer-visible draft file exists).
- Embed: `{{#geogebra:<Topic>/<Name>|width=720|height=480|app=graphing|view=-5,5,-1.5,4}}`.
- Edit the page: `tools["mediawiki-mcp"]["geogebra-update"]` (content via `sourcePath` or inline, and/or facts); for a
  targeted content edit use `tools["mediawiki-mcp"]["get-page-content"]` + `tools["mediawiki-mcp"]["update-page"]`
  with `latestRevisionId` (or `find-replace` for a narrow change).
- The page→item hook creates the `<leaf> (GeoGebra)` item on first save; publish
  through `tools["mediawiki-mcp"]["geogebra-create"]` / `tools["mediawiki-mcp"]["geogebra-update"]` so its
  author/licence/source facts are written in the same call (see AUTHORSHIP).
  Do not upload a `.ggb`.

### Per-embed extras (adapt one page to several articles)

The parser function accepts extras appended **after** the page commands:

- `command=<one command>` — repeatable; one complete command per argument.
- `commands=<block>` — one command per line (newline-separated).
- `view=xmin,xmax,ymin,ymax` — the graphics view.

Use extras for visibility/styling so one shared construction serves several
pages:

```wikitext
{{#geogebra:ActivationFunctions/All
  |width=720
  |height=480
  |app=graphing
  |view=-5,5,-1.5,4
  |commands=SetConditionToShowObject(ReLU, false)
SetConditionToShowObject(LeakyReLU, false)
SetConditionToShowObject(ELU, false)
SetConditionToShowObject(Sigmoid, true)
SetConditionToShowObject(SiLU, false)
SetConditionToShowObject(GLU, false)
SetConditionToShowObject(TanhCurve, false)
SetConditionToShowObject(GeLU, false)
}}
```
### Command rules

- **One object per line**, with explicit meaningful labels (`A`, `P`, `f`,
  `c_1`, `alpha`), not auto-generated names.
- Create with algebra where possible (`Circle(A, B)`, `Segment(A, B)`,
  `Intersect(f, g)`, `Slider(a, 1, 10)`, `Sequence(...)`); do not draw
  point-by-point.
- **Presentation commands that work**: `ShowLabel(obj, false/true)`,
  `SetCaption(obj, "…")`, `SetColor(obj, "red")`, `Text("…", (x, y))`,
  `SetConditionToShowObject(obj, true/false)`, `SetPerspective("G")`.
- **Use named colours, never RGB triples.** `SetColor(f, 31, 119, 180)` sets
  the colour to **white** in the web applet; `SetColor(f, "blue")` works.
- **`SetWindow` is unknown** in the web applet; use the `view=` argument.
- `SetGridVisible`, `SetAxesVisible`, `SetLabelMode`, `SetVisibleInView` are
  unreliable; do not build the figure around them. Use `SetPerspective("G")`
  for a clean graphics-only frame.
- The first rendered frame must read as a complete still; hide incidental
  labels; annotate what matters.
- `evalCommand` returns `false` for valid scripting commands; never use its
  return value as a success signal. Check the resulting object state.
- No JavaScript, `Execute`, external URLs, `ggbOnInit`, or object scripts.

### VALIDATE — the exact snippet, in the real applet

1. `tools["mediawiki-mcp"]["parse-wikitext"]` the exact `<geogebra>` or `{{#geogebra:…}}` snippet. While drafting a reusable page this is `{{#geogebra:GeoGebra:Sandbox/<Name>}}`; after approval re-validate the final `{{#geogebra:<Topic>/<Name>}}`. The output must contain `<iframe class="ggb-embed"` and must **not** contain `ggb-embed-error`.
2. Copy the iframe's `src` (unescape `&amp;` to `&`) and `tools["playwright"]["browser_navigate"]` to
   it. This is the exact URL the wiki will serve.
3. Wait for `window.ggbApplet`, then `tools["playwright"]["browser_evaluate"]`:
   - `window.ggbApplet.getAllObjectNames()` must contain every label the
     construction defines;
   - `document.getElementById('ggb-error').hidden` must be `true`;
   - the values and attributes you claimed (for example
     `window.ggbApplet.getValueString('A')`,
     `getLabelVisible('A')`, `getVisible('ReLU')`, `getCaption('A')`) must match.
4. `tools["playwright"]["browser_console_messages"]({level:"error"})` and `tools["playwright"]["browser_network_requests"]`
   must be clean. Ignore benign GeoGebra noise
   (`No version information available for component`, favicon, jQuery UI).
5. `tools["playwright"]["browser_take_screenshot"]` and check the figure reads correctly.
6. Fix and repeat. A snippet that has not passed this check is not done.

### DELIVER

- **Reusable (preferred):** before approval reply with the sandbox link `https://librescience.org/wiki/GeoGebra:Sandbox/<Name>`; after approval reply with `{{#geogebra:<Topic>/<Name>}}` (plus `width`/`height`/`app`/`view`/extras as needed) and leave the page in place.
- **One-off:** reply with the `<geogebra>` tag in a code block and one sentence
  around it.
- **Page edit (only when the user asks):** `tools["mediawiki-mcp"]["get-page-content"]` first and pass its
  `latestRevisionId` to `tools["mediawiki-mcp"]["update-page"]`; `tools["mediawiki-mcp"]["parse-wikitext"]` the final page text.
- Do not upload a `.ggb`; this workflow authors the tag or the `GeoGebra:` page.

## Before you start

- Read the target page (`get-page-content`) if one is named; otherwise reply with the
  snippet only.
- Decide the app and the objects from the request; ask one question only if the
  request is genuinely ambiguous.
- Do not invent data, a theorem, or a dependency.

## Publish

- **Snippet mode (default):** reply with the `<geogebra>` tag in a code block.
- **Page mode (when a target page is named):** `get-page-content` first, then
  `create-page`/`update-page` with `latestRevisionId`; `parse-wikitext` the
  final page text.

## Required tools

- mediawiki MCP (`parse-wikitext`, `get-page-content`, `create-page`, `update-page`,
  `search-page-by-prefix`)
- Playwright MCP (`browser_navigate`, `browser_evaluate`,
  `browser_console_messages`, `browser_take_screenshot`, `browser_wait_for`)

STOP and signal to the user if these tools are unavailable.

## Request / target

$ARGUMENTS
